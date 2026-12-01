# CIS Red Hat Enterprise Linux 9 STIG Benchmark v1.0.0

[Back to index](../README.md)

<a id="rec-1-229"></a>

### 1.229 RHEL-09-255135 (Automated)

*PDF pages 360-361*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must not allow GSSAPI authentication.

```
GROUP ID: V-258003
RULE ID: SV-258003r1045065
```

#### Rationale

Generic Security Service Application Program Interface (GSSAPI) authentication is used to provide additional authentication mechanisms to applications. Allowing GSSAPI authentication through SSH exposes the system's GSSAPI to remote hosts, increasing the attack surface of the system.

Satisfies: SRG-OS-000364-GPOS-00151, SRG-OS-000480-GPOS-00227

#### Audit

Verify the SSH daemon does not allow GSSAPI authentication with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*gssapiauthentication'

GSSAPIAuthentication no
```

If the value is returned as "yes", the returned line is commented out, no output is returned, and the use of GSSAPI authentication has not been documented with the information system security officer (ISSO), this is a finding. If the required value is not set, this is a finding.

#### Remediation

Configure the SSH daemon to not allow GSSAPI authentication. Add or uncomment the following line to "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d" and set the value to "no":

```
GSSAPIAuthentication no
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-001813 Enforce access restrictions using organization-defined mechanisms.

- NIST SP 800-53 Revision 4 :: CM-5 (1)

- NIST SP 800-53 Revision 5 :: CM-5 (1) (a)

<a id="rec-1-230"></a>

### 1.230 RHEL-09-255140 (Automated)

*PDF pages 362-363*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must not allow Kerberos authentication.

```
GROUP ID: V-258004
RULE ID: SV-258004r1045067
```

#### Rationale

Kerberos authentication for SSH is often implemented using Generic Security Service Application Program Interface (GSSAPI). If Kerberos is enabled through SSH, the SSH daemon provides a means of access to the system's Kerberos implementation. Vulnerabilities in the system's Kerberos implementations may be subject to exploitation.

Satisfies: SRG-OS-000364-GPOS-00151, SRG-OS-000480-GPOS-00227

#### Audit

Verify the SSH daemon does not allow Kerberos authentication with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*kerberosauthentication'

KerberosAuthentication no
```

If the value is returned as "yes", the returned line is commented out, no output is returned, and the use of Kerberos authentication has not been documented with the information system security officer (ISSO), this is a finding.

#### Remediation

Configure the SSH daemon to not allow Kerberos authentication. Add the following line in "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d", or uncomment the line and set the value to "no":

```
KerberosAuthentication no
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-001813 Enforce access restrictions using organization-defined mechanisms.

- NIST SP 800-53 Revision 4 :: CM-5 (1)

- NIST SP 800-53 Revision 5 :: CM-5 (1) (a)

<a id="rec-1-231"></a>

### 1.231 RHEL-09-255145 (Automated)

*PDF pages 364-364*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must not allow rhosts authentication.

```
GROUP ID: V-258005
RULE ID: SV-258005r1045069
```

#### Rationale

SSH trust relationships mean a compromise on one host can allow an attacker to move trivially to other hosts.

#### Audit

Verify the SSH daemon does not allow rhosts authentication with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*ignorerhosts'

IgnoreRhosts yes
```

If the value is returned as "no", the returned line is commented out, or no output is returned, this is a finding.

#### Remediation

Configure the SSH daemon to not allow rhosts authentication. Add the following line to "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d", or uncomment the line and set the value to "yes":

```
IgnoreRhosts yes
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-232"></a>

### 1.232 RHEL-09-255150 (Automated)

*PDF pages 365-365*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must not allow known hosts authentication.

```
GROUP ID: V-258006
RULE ID: SV-258006r1045071
```

#### Rationale

Configuring the IgnoreUserKnownHosts setting for the SSH daemon provides additional assurance that remote login via SSH will require a password, even in the event of misconfiguration elsewhere.

#### Audit

Verify the SSH daemon does not allow known hosts authentication with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*ignoreuserknownhosts'

IgnoreUserKnownHosts yes
```

If the value is returned as "no", the returned line is commented out, or no output is returned, this is a finding.

#### Remediation

Configure the SSH daemon to not allow known hosts authentication. Add the following line to "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d", or uncomment the line and set the value to "yes":

```
IgnoreUserKnownHosts yes
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-233"></a>

### 1.233 RHEL-09-255155 (Automated)

*PDF pages 366-367*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must disable remote X connections for interactive users.

```
GROUP ID: V-258007
RULE ID: SV-258007r1045073
```

#### Rationale

When X11 forwarding is enabled, there may be additional exposure to the server and client displays if the sshd proxy display is configured to listen on the wildcard address. By default, sshd binds the forwarding server to the loopback address and sets the hostname part of the DISPLAY environment variable to localhost. This prevents remote hosts from connecting to the proxy display.

#### Audit

Verify the SSH daemon does not allow X11Forwarding with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*x11forwarding'

X11forwarding no
```

If the value is returned as "yes", the returned line is commented out, or no output is returned, and X11 forwarding is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Configure the SSH daemon to not allow X11 forwarding. Add the following line to "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d", or uncomment the line and set the value to "no":

```
X11forwarding no
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-234"></a>

### 1.234 RHEL-09-255160 (Automated)

*PDF pages 368-368*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must perform strict mode checking of home directory configuration files.

```
GROUP ID: V-258008
RULE ID: SV-258008r1045075
```

#### Rationale

If other users have access to modify user-specific SSH configuration files, they may be able to log into the system as another user.

#### Audit

Verify the SSH daemon performs strict mode checking of home directory configuration files with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*strictmodes'

StrictModes yes
```

If the "StrictModes" keyword is set to "no", the returned line is commented out, or no output is returned, this is a finding.

#### Remediation

Configure the SSH daemon to perform strict mode checking of home directory configuration files. Add the following line to "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d", or uncomment the line and set the value to "yes":

```
StrictModes yes
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-235"></a>

### 1.235 RHEL-09-255165 (Automated)

*PDF pages 369-369*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must display the date and time of the last successful account logon upon an SSH logon.

```
GROUP ID: V-258009
RULE ID: SV-258009r1045077
```

#### Rationale

Providing users feedback on when account accesses last occurred facilitates user recognition and reporting of unauthorized account use.

#### Audit

Verify the SSH daemon provides users with feedback on when account accesses last occurred with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*printlastlog'

PrintLastLog yes
```

If the "PrintLastLog" keyword is set to "no", the returned line is commented out, or no output is returned, this is a finding.

#### Remediation

Configure the SSH daemon to provide users with feedback on when account accesses last occurred. Add the following line to "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d", or uncomment the line and set the value to "yes":

```
PrintLastLog yes
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-236"></a>

### 1.236 RHEL-09-255175 (Automated)

*PDF pages 370-371*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must prevent remote hosts from connecting to the proxy display.

```
GROUP ID: V-258011
RULE ID: SV-258011r1045079
```

#### Rationale

When X11 forwarding is enabled, there may be additional exposure to the server and client displays if the sshd proxy display is configured to listen on the wildcard address. By default, sshd binds the forwarding server to the loopback address and sets the hostname part of the "DISPLAY" environment variable to localhost. This prevents remote hosts from connecting to the proxy display.

#### Audit

Verify the SSH daemon prevents remote hosts from connecting to the proxy display with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*x11uselocalhost'

X11UseLocalhost yes
```

If the "X11UseLocalhost" keyword is set to "no", is missing, or is commented out, this is a finding.

#### Remediation

Configure the SSH daemon to prevent remote hosts from connecting to the proxy display. Add the following line to "/etc/ssh/sshd_config" or to a file in "/etc/ssh/sshd_config.d", or uncomment the line and set the value to "yes":

```
X11UseLocalhost yes
```

The SSH service must be restarted for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-237"></a>

### 1.237 RHEL-09-271010 (Automated)

*PDF pages 372-375*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a graphical user logon.

```
GROUP ID: V-258012
RULE ID: SV-258012r1014855
```

#### Rationale

Display of a standardized and approved use notification before granting access to the operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

For U.S. Government systems, system use notifications are required only for access via login interfaces with human users and are not required when such human interfaces do not exist.

Satisfies: SRG-OS-000023-GPOS-00006, SRG-OS-000228-GPOS-00088

#### Audit

Verify RHEL 9 displays the Standard Mandatory DOD Notice and Consent Banner before granting access to the operating system via a graphical user logon. Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Determine if the operating system displays a banner at the logon screen with the following command:

```
$ gsettings get org.gnome.login-screen banner-message-enable

true
```

If the result is "false", this is a finding.

#### Remediation

Configure RHEL 9 to display the Standard Mandatory DOD Notice and Consent Banner before granting access to the system via a graphical user logon. Create a database to contain the system-wide graphical user logon settings (if it does not already exist) with the following command:

```
$ sudo touch /etc/dconf/db/local.d/01-banner-message
```

Add the following lines to the [org/gnome/login-screen] section of the "/etc/dconf/db/local.d/01-banner-message":

```
[org/gnome/login-screen]

banner-message-enable=true
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000048 Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a

- NIST SP 800-53 Revision 4 :: AC-8 a

- NIST SP 800-53 Revision 5 :: AC-8 a

- NIST SP 800-53A :: AC-8.1 (ii)

CCI-001384 For publicly accessible systems, display system use information with organization-defined conditions before granting further access to the publicly accessible system.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 1

- NIST SP 800-53 Revision 5 :: AC-8 c 1

- NIST SP 800-53A :: AC-8.2 (i)

CCI-001385 For publicly accessible systems, displays references, if any, to monitoring that are consistent with privacy accommodations for such systems that generally prohibit those activities.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 2

- NIST SP 800-53 Revision 5 :: AC-8 c 2

- NIST SP 800-53A :: AC-8.2 (ii)

CCI-001386 For publicly accessible systems, displays references, if any, to recording that are consistent with privacy accommodations for such systems that generally prohibit those activities.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 2

- NIST SP 800-53 Revision 5 :: AC-8 c 2

- NIST SP 800-53A :: AC-8.2 (ii)

CCI-001387 For publicly accessible systems, displays references, if any, to auditing that are consistent with privacy accommodations for such systems that generally prohibit those activities.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 2

- NIST SP 800-53 Revision 5 :: AC-8 c 2

- NIST SP 800-53A :: AC-8.2 (ii) CCI-001388 For publicly accessible systems, includes a description of the authorized uses of the system.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 3

- NIST SP 800-53 Revision 5 :: AC-8 c 3

- NIST SP 800-53A :: AC-8.2 (iii)

<a id="rec-1-238"></a>

### 1.238 RHEL-09-271015 (Automated)

*PDF pages 376-378*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the banner-message-enable setting for the graphical user interface.

```
GROUP ID: V-258013
RULE ID: SV-258013r1045082
```

#### Rationale

Display of a standardized and approved use notification before granting access to the operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

For U.S. Government systems, system use notifications are required only for access via login interfaces with human users and are not required when such human interfaces do not exist.

Satisfies: SRG-OS-000023-GPOS-00006, SRG-OS-000228-GPOS-00088

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 prevents a user from overriding settings for graphical user interfaces. Determine if the org.gnome.login-screen banner-message-enable key is writable with the following command:

```
$ gsettings writable org.gnome.login-screen banner-message-enable


false
```

If "banner-message-enable" is writable or the result is "true", this is a finding.

#### Remediation

Configure RHEL 9 to prevent a user from overriding the banner setting for graphical user interfaces. Create a database to contain the systemwide graphical user logon settings (if it does not already exist) with the following command:

```
$ sudo touch /etc/dconf/db/local.d/locks/session
```

Add the following setting to prevent nonprivileged users from modifying it:

```
/org/gnome/login-screen/banner-message-enable
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000048 Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a

- NIST SP 800-53 Revision 4 :: AC-8 a

- NIST SP 800-53 Revision 5 :: AC-8 a

- NIST SP 800-53A :: AC-8.1 (ii)

CCI-001384 For publicly accessible systems, display system use information with organization-defined conditions before granting further access to the publicly accessible system.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 1

- NIST SP 800-53 Revision 5 :: AC-8 c 1

- NIST SP 800-53A :: AC-8.2 (i)

CCI-001385 For publicly accessible systems, displays references, if any, to monitoring that are consistent with privacy accommodations for such systems that generally prohibit those activities.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 2

- NIST SP 800-53 Revision 5 :: AC-8 c 2

- NIST SP 800-53A :: AC-8.2 (ii) CCI-001386 For publicly accessible systems, displays references, if any, to recording that are consistent with privacy accommodations for such systems that generally prohibit those activities.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 2

- NIST SP 800-53 Revision 5 :: AC-8 c 2

- NIST SP 800-53A :: AC-8.2 (ii)

CCI-001387 For publicly accessible systems, displays references, if any, to auditing that are consistent with privacy accommodations for such systems that generally prohibit those activities.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 2

- NIST SP 800-53 Revision 5 :: AC-8 c 2

- NIST SP 800-53A :: AC-8.2 (ii)

CCI-001388 For publicly accessible systems, includes a description of the authorized uses of the system.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 3

- NIST SP 800-53 Revision 5 :: AC-8 c 3

- NIST SP 800-53A :: AC-8.2 (iii)

<a id="rec-1-239"></a>

### 1.239 RHEL-09-271020 (Automated)

*PDF pages 379-380*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the graphical user interface automount function unless required.

```
GROUP ID: V-258014
RULE ID: SV-258014r1045084
```

#### Rationale

Automatically mounting file systems permits easy introduction of unknown devices, thereby facilitating malicious activity.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 disables the graphical user interface automount function with the following command:

```
$ gsettings get org.gnome.desktop.media-handling automount-open

false
```

If "automount-open" is set to "true", and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Configure the GNOME desktop to disable automated mounting of removable media. The dconf settings can be edited in the /etc/dconf/db/* location. Update the [org/gnome/desktop/media-handling] section of the "/etc/dconf/db/local.d/00-security-settings" database file and add or update the following lines:

```
[org/gnome/desktop/media-handling]
automount-open=false
```

Then update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000778 Uniquely identify organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 :: IA-3

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

- NIST SP 800-53A :: IA-3.1 (ii)

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

<a id="rec-1-240"></a>

### 1.240 RHEL-09-271025 (Manual)

*PDF pages 381-382*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the disabling of the graphical user interface automount function.

```
GROUP ID: V-258015
RULE ID: SV-258015r1045086
```

#### Rationale

A nonprivileged account is any operating system account with authorizations of a nonprivileged user.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 disables the ability of the user to override the graphical user interface automount setting. Determine which profile the system database is using with the following command:

```
$ sudo grep system-db /etc/dconf/profile/user

system-db:local
```

Check that the automount setting is locked from nonprivileged user modification with the following command: Note: The example below is using the database "local" for the system, so the path is "/etc/dconf/db/local.d". This path must be modified if a database other than "local" is being used.

```
$ grep 'automount-open' /etc/dconf/db/local.d/locks/*

/org/gnome/desktop/media-handling/automount-open
```

If the command does not return at least the example result, this is a finding.

#### Remediation

Configure the GNOME desktop to not allow a user to change the setting that disables automated mounting of removable media. Add the following line to "/etc/dconf/db/local.d/locks/00-security-settings-lock" to prevent user modification:

```
/org/gnome/desktop/media-handling/automount-open
```

Then update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000778 Uniquely identify organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 :: IA-3

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

- NIST SP 800-53A :: IA-3.1 (ii)

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

<a id="rec-1-241"></a>

### 1.241 RHEL-09-271030 (Automated)

*PDF pages 383-384*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the graphical user interface autorun function unless required.

```
GROUP ID: V-258016
RULE ID: SV-258016r958804
```

#### Rationale

Allowing autorun commands to execute may introduce malicious code to a system. Configuring this setting prevents autorun commands from executing.

#### Audit

Verify RHEL 9 disables the graphical user interface autorun function with the following command: Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable.

```
$ gsettings get org.gnome.desktop.media-handling autorun-never

true
```

If "autorun-never" is set to "false", and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Configure the GNOME desktop to disable the autorun function on removable media. The dconf settings can be edited in the /etc/dconf/db/* location. Update the [org/gnome/desktop/media-handling] section of the "/etc/dconf/db/local.d/00-security-settings" database file and add or update the following lines:

```
[org/gnome/desktop/media-handling]
autorun-never=true
```

Then update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-242"></a>

### 1.242 RHEL-09-271035 (Automated)

*PDF pages 385-386*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the disabling of the graphical user interface autorun function.

```
GROUP ID: V-258017
RULE ID: SV-258017r1045088
```

#### Rationale

Techniques used to address this include protocols using nonces (e.g., numbers generated for a specific one-time use) or challenges (e.g., TLS, WS_Security). Additional techniques include time-synchronous or challenge-response one-time authenticators.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 disables ability of the user to override the graphical user interface autorun setting. Determine which profile the system database is using with the following command:

```
$ gsettings writable org.gnome.desktop.media-handling autorun-never

false
```

If "autorun-never" is writable, the result is "true". If this is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Configure the GNOME desktop to not allow a user to change the setting that disables autorun on removable media. Add the following line to "/etc/dconf/db/local.d/locks/00-security-settings-lock" to prevent user modification:

```
/org/gnome/desktop/media-handling/autorun-never
```

Then update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000778 Uniquely identify organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 :: IA-3

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

- NIST SP 800-53A :: IA-3.1 (ii)

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

<a id="rec-1-243"></a>

### 1.243 RHEL-09-271040 (Automated)

*PDF pages 387-387*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must not allow unattended or automatic logon via the graphical user interface.

```
GROUP ID: V-258018
RULE ID: SV-258018r1045090
```

#### Rationale

Failure to restrict system access to authenticated users negatively impacts operating system security.

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 does not allow an unattended or automatic logon to the system via a graphical user interface. Check for the value of the "AutomaticLoginEnable" in the "/etc/gdm/custom.conf" file with the following command:

```
$  grep -i automaticlogin /etc/gdm/custom.conf

AutomaticLoginEnable=false
```

If the value of "AutomaticLoginEnable" is not set to "false", this is a finding.

#### Remediation

Configure the GNOME desktop display manager to disable automatic login. Set AutomaticLoginEnable to false in the [daemon] section in /etc/gdm/custom.conf. For example:

```
[daemon]
AutomaticLoginEnable=false
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-244"></a>

### 1.244 RHEL-09-271045 (Automated)

*PDF pages 388-389*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be able to initiate directly a session lock for all connection types using smart card when the smart card is removed.

```
GROUP ID: V-258019
RULE ID: SV-258019r1045092
```

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined. Rather than be forced to wait for a period of time to expire before the user session can be locked, RHEL 9 needs to provide users with the ability to manually invoke a session lock so users can secure their session if it is necessary to temporarily vacate the immediate physical vicinity.

Satisfies: SRG-OS-000028-GPOS-00009, SRG-OS-000030-GPOS-00011

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 enables a user's session lock until that user reestablishes access using established identification and authentication procedures with the following command:

```
$ gsettings get org.gnome.settings-daemon.peripherals.smartcard removal-action

'lock-screen'
```

If the result is not 'lock-screen', this is a finding.

#### Remediation

Configure RHEL 9 to enable a user's session lock until that user re-establishes access using established identification and authentication procedures. Select or create an authselect profile and incorporate the "with-smartcard-lock-on-removal" feature with the following example:

```
$ sudo authselect select sssd with-smartcard with-smartcard-lock-on-removal
```

Alternatively, the dconf settings can be edited in the /etc/dconf/db/* location. Add or update the [org/gnome/settings-daemon/peripherals/smartcard] section of the /etc/dconf/db/local.d/00-security-settings" database file and add or update the following lines:

```
[org/gnome/settings-daemon/peripherals/smartcard] removal-action='lock-screen'
```

Then update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000056 Retain the device lock until the user reestablishes access using established identification and authentication procedures.

- NIST SP 800-53 :: AC-11 b

- NIST SP 800-53 Revision 4 :: AC-11 b

- NIST SP 800-53 Revision 5 :: AC-11 b

- NIST SP 800-53A :: AC-11.1 (iii)

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

CCI-000058 The information system provides the capability for users to directly initiate session lock mechanisms.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53A :: AC-11

<a id="rec-1-245"></a>

### 1.245 RHEL-09-271050 (Automated)

*PDF pages 390-391*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the disabling of the graphical user smart card removal action.

```
GROUP ID: V-258020
RULE ID: SV-258020r1045094
```

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined. Rather than be forced to wait for a period of time to expire before the user session can be locked, RHEL 9 needs to provide users with the ability to manually invoke a session lock so users can secure their session if it is necessary to temporarily vacate the immediate physical vicinity.

Satisfies: SRG-OS-000028-GPOS-00009, SRG-OS-000030-GPOS-00011

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 disables ability of the user to override the smart card removal action setting.

```
$ gsettings writable org.gnome.settings-daemon.peripherals.smartcard removal-action

false
```

If "removal-action" is writable and the result is "true", this is a finding.

#### Remediation

Add the following line to "/etc/dconf/db/local.d/locks/00-security-settings-lock" to prevent user override of the smart card removal action:

```
/org/gnome/settings-daemon/peripherals/smartcard/removal-action
```

Then update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000056 Retain the device lock until the user reestablishes access using established identification and authentication procedures.

- NIST SP 800-53 :: AC-11 b

- NIST SP 800-53 Revision 4 :: AC-11 b

- NIST SP 800-53 Revision 5 :: AC-11 b

- NIST SP 800-53A :: AC-11.1 (iii)

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

CCI-000058 The information system provides the capability for users to directly initiate session lock mechanisms.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53A :: AC-11

<a id="rec-1-246"></a>

### 1.246 RHEL-09-271055 (Automated)

*PDF pages 392-393*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enable a user session lock until that user re-establishes access using established identification and authentication procedures for graphical user sessions.

```
GROUP ID: V-258021
RULE ID: SV-258021r1015088
```

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined.

Regardless of where the session lock is determined and implemented, once invoked, the session lock must remain in place until the user reauthenticates. No other activity aside from reauthentication must unlock the system.

Satisfies: SRG-OS-000028-GPOS-00009, SRG-OS-000030-GPOS-00011

#### Audit

Verify RHEL 9 enables a user's session lock until that user re-establishes access using established identification and authentication procedures with the following command: Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable.

```
$ gsettings get org.gnome.desktop.screensaver lock-enabled

true
```

If the setting is "false", this is a finding.

#### Remediation

Configure RHEL 9 to enable a user's session lock until that user re-establishes access using established identification and authentication procedures. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following example:

```
$ sudo vi /etc/dconf/db/local.d/00-screensaver
```

Edit the "[org/gnome/desktop/screensaver]" section of the database file and add or update the following lines:

```
# Set this to true to lock the screen when the screensaver activates lock-enabled=true
```

Update the system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000056 Retain the device lock until the user reestablishes access using established identification and authentication procedures.

- NIST SP 800-53 :: AC-11 b

- NIST SP 800-53 Revision 4 :: AC-11 b

- NIST SP 800-53 Revision 5 :: AC-11 b

- NIST SP 800-53A :: AC-11.1 (iii)

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

CCI-000058 The information system provides the capability for users to directly initiate session lock mechanisms.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53A :: AC-11

<a id="rec-1-247"></a>

### 1.247 RHEL-09-271060 (Automated)

*PDF pages 394-395*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the screensaver lock-enabled setting for the graphical user interface.

```
GROUP ID: V-258022
RULE ID: SV-258022r1045097
```

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not log out because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, operating systems need to be able to identify when a user's session has idled and take action to initiate the session lock.

The session lock is implemented at the point where session activity can be determined and/or controlled.

Implementing session settings will have little value if a user is able to manipulate these settings from the defaults prescribed in the other requirements of this implementation guide.

Satisfies: SRG-OS-000028-GPOS-00009, SRG-OS-000030-GPOS-00011

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, Gnome Shell. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 prevents a user from overriding settings for graphical user interfaces.

```
$ gsettings writable org.gnome.desktop.screensaver lock-enabled

false
```

If "lock-enabled" is writable and the result is "true", this is a finding.

#### Remediation

Configure RHEL 9 to prevent a user from overriding settings for graphical user interfaces. Create a database to contain the systemwide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database "local" for the system. If the system is using another database in "/etc/dconf/profile/user", the file should be created under the appropriate subdirectory.

```
$ sudo touch /etc/dconf/db/local.d/locks/session
```

Add the following setting to prevent nonprivileged users from modifying it:

```
/org/gnome/desktop/screensaver/lock-enabled
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000056 Retain the device lock until the user reestablishes access using established identification and authentication procedures.

- NIST SP 800-53 :: AC-11 b

- NIST SP 800-53 Revision 4 :: AC-11 b

- NIST SP 800-53 Revision 5 :: AC-11 b

- NIST SP 800-53A :: AC-11.1 (iii)

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

CCI-000058 The information system provides the capability for users to directly initiate session lock mechanisms.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53A :: AC-11

<a id="rec-1-248"></a>

### 1.248 RHEL-09-271065 (Automated)

*PDF pages 396-397*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must automatically lock graphical user sessions after 15 minutes of inactivity.

GROUP ID: V-258023 RULE ID: SV-258023r958402

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not logout because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, the GNOME desktop can be configured to identify when a user's session has idled and take action to initiate a session lock.

Satisfies: SRG-OS-000029-GPOS-00010, SRG-OS-000031-GPOS-00012

#### Audit

Verify RHEL 9 initiates a session lock after a 15-minute period of inactivity for graphical user interfaces with the following command: Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable.

```
$ sudo gsettings get org.gnome.desktop.session idle-delay

uint32 900
```

If "idle-delay" is set to "0" or a value greater than "900", this is a finding.

#### Remediation

Configure RHEL 9 to initiate a screensaver after a 15-minute period of inactivity for graphical user interfaces. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command:

```
$ sudo touch /etc/dconf/db/local.d/00-screensaver
```

Edit /etc/dconf/db/local.d/00-screensaver and add or update the following lines:

```
[org/gnome/desktop/session]
# Set the lock time out to 900 seconds before the session is considered idle idle-delay=uint32 900
```

Update the system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

CCI-000060 Conceal, via the device lock, information previously visible on the display with a publicly viewable image.

- NIST SP 800-53 :: AC-11 (1)

- NIST SP 800-53 Revision 4 :: AC-11 (1)

- NIST SP 800-53 Revision 5 :: AC-11 (1)

- NIST SP 800-53A :: AC-11 (1).1

<a id="rec-1-249"></a>

### 1.249 RHEL-09-271070 (Automated)

*PDF pages 398-399*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the session idle-delay setting for the graphical user interface.

```
GROUP ID: V-258024
RULE ID: SV-258024r1045100
```

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not logout because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, the GNOME desktop can be configured to identify when a user's session has idled and take action to initiate the session lock. As such, users should not be allowed to change session settings.

Satisfies: SRG-OS-000029-GPOS-00010, SRG-OS-000031-GPOS-00012

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 prevents a user from overriding settings for graphical user interfaces.

```
$ gsettings writable org.gnome.desktop.session idle-delay

false
```

If "idle-delay" is writable and the result is "true", this is a finding.

#### Remediation

Configure RHEL 9 to prevent a user from overriding settings for graphical user interfaces. Create a database to contain the systemwide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database "local" for the system. If the system is using another database in "/etc/dconf/profile/user", the file should be created under the appropriate subdirectory.

```
$ sudo touch /etc/dconf/db/local.d/locks/session
```

Add the following setting to prevent nonprivileged users from modifying it:

```
/org/gnome/desktop/session/idle-delay
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

CCI-000060 Conceal, via the device lock, information previously visible on the display with a publicly viewable image.

- NIST SP 800-53 :: AC-11 (1)

- NIST SP 800-53 Revision 4 :: AC-11 (1)

- NIST SP 800-53 Revision 5 :: AC-11 (1)

- NIST SP 800-53A :: AC-11 (1).1

<a id="rec-1-250"></a>

### 1.250 RHEL-09-271075 (Automated)

*PDF pages 400-401*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must initiate a session lock for graphical user interfaces when the screensaver is activated.

```
GROUP ID: V-258025
RULE ID: SV-258025r958402
```

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to logout because of the temporary nature of the absence.

#### Audit

Verify RHEL 9 initiates a session lock for graphical user interfaces when the screensaver is activated with the following command: Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable.

```
$ gsettings get org.gnome.desktop.screensaver lock-delay

uint32 5
```

If the "uint32" setting is not set to "5" or less, or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to initiate a session lock for graphical user interfaces when a screensaver is activated. Create a database to contain the system-wide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database "local" for the system, so if the system is using another database in "/etc/dconf/profile/user", the file should be created under the appropriate subdirectory.

```
$ sudo touch /etc/dconf/db/local.d/00-screensaver

[org/gnome/desktop/screensaver]
lock-delay=uint32 5
```

The "uint32" must be included along with the integer key values as shown. Update the system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

<a id="rec-1-251"></a>

### 1.251 RHEL-09-271080 (Automated)

*PDF pages 402-403*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the session lock-delay setting for the graphical user interface.

```
GROUP ID: V-258026
RULE ID: SV-258026r1045103
```

#### Rationale

A session time-out lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not logout because of the temporary nature of the absence. Rather than relying on the user to manually lock their operating system session prior to vacating the vicinity, the GNOME desktop can be configured to identify when a user's session has idled and take action to initiate the session lock. As such, users should not be allowed to change session settings.

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 prevents a user from overriding settings for graphical user interfaces.

```
$ gsettings writable org.gnome.desktop.screensaver lock-delay

false
```

If "lock-delay" is writable and the result is "true", this is a finding.

#### Remediation

Configure RHEL 9 to prevent a user from overriding settings for graphical user interfaces. Create a database to contain the systemwide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database "local" for the system. If the system is using another database in "/etc/dconf/profile/user", the file should be created under the appropriate subdirectory.

```
$ sudo touch /etc/dconf/db/local.d/locks/session
```

Add the following setting to prevent nonprivileged users from modifying it:

```
/org/gnome/desktop/screensaver/lock-delay
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

<a id="rec-1-252"></a>

### 1.252 RHEL-09-271085 (Automated)

*PDF pages 404-405*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must conceal, via the session lock, information previously visible on the display with a publicly viewable image.

```
GROUP ID: V-258027
RULE ID: SV-258027r1045106
```

#### Rationale

Setting the screensaver mode to blank-only conceals the contents of the display from passersby.

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. To ensure the screensaver is configured to be blank, run the following command:

```
$ gsettings writable org.gnome.desktop.screensaver picture-uri

false
```

If "picture-uri" is writable and the result is "true", this is a finding.

#### Remediation

Configure RHEL 9 to prevent a user from overriding the picture-uri setting for graphical user interfaces. In the file "/etc/dconf/db/local.d/00-security-settings", add or update the following lines:

```
[org/gnome/desktop/screensaver]
picture-uri=''
```

Prevent user modification by adding the following line to "/etc/dconf/db/local.d/locks/00-security-settings-lock":

```
/org/gnome/desktop/screensaver/picture-uri
```

Update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000060 Conceal, via the device lock, information previously visible on the display with a publicly viewable image.

- NIST SP 800-53 :: AC-11 (1)

- NIST SP 800-53 Revision 4 :: AC-11 (1)

- NIST SP 800-53 Revision 5 :: AC-11 (1)

- NIST SP 800-53A :: AC-11 (1).1

<a id="rec-1-253"></a>

### 1.253 RHEL-09-271090 (Manual)

*PDF pages 406-407*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 effective dconf policy must match the policy keyfiles.

```
GROUP ID: V-258028
RULE ID: SV-258028r991589
```

#### Rationale

Unlike text-based keyfiles, the binary database is impossible to check through most automated and all manual means; therefore, in order to evaluate dconf configuration, both have to be true at the same time - configuration files have to be compliant, and the database needs to be more recent than those keyfiles, which gives confidence that it reflects them.

#### Audit

Check the last modification time of the local databases, comparing it to the last modification time of the related keyfiles. The following command will check every dconf database and compare its modification time to the related system keyfiles: Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable.

```
$ function dconf_needs_update { for db in $(find /etc/dconf/db -maxdepth 1 -type f); do db_mtime=$(stat -c %Y "$db"); keyfile_mtime=$(stat -c %Y "$db".d/* | sort -n | tail -1); if [ -n "$db_mtime" ] && [ -n "$keyfile_mtime" ] && [ "$db_mtime" -lt "$keyfile_mtime" ]; then echo "$db needs update"; return 1; fi; done; }; dconf_needs_update
```

If the command has any output, then a dconf database needs to be updated, and this is a finding.

#### Remediation

Update the dconf databases by running the following command:

```
$ sudo dconf update
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-254"></a>

### 1.254 RHEL-09-271095 (Automated)

*PDF pages 408-408*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the ability of a user to restart the system from the login screen.

```
GROUP ID: V-258029
RULE ID: SV-258029r1045109
```

#### Rationale

A user who is at the console can reboot the system at the login screen. If restart or shutdown buttons are pressed at the login screen, this can create the risk of short-term loss of availability of systems due to reboot.

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, Gnome Shell. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 disables a user's ability to restart the system with the following command:

```
$ gsettings get org.gnome.login-screen disable-restart-buttons

true
```

If "disable-restart-buttons" is "false", this is a finding.

#### Remediation

Configure RHEL 9 to disable a user's ability to restart the system.

```
$ gsettings set org.gnome.login-screen disable-restart-buttons true
```

Update the dconf system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-255"></a>

### 1.255 RHEL-09-271100 (Automated)

*PDF pages 409-410*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the disable-restart-buttons setting for the graphical user interface.

```
GROUP ID: V-258030
RULE ID: SV-258030r1045112
```

#### Rationale

A user who is at the console can reboot the system at the login screen. If restart or shutdown buttons are pressed at the login screen, this can create the risk of short-term loss of availability of systems due to reboot.

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 prevents a user from overriding the disable-restart-buttons setting for graphical user interfaces.

```
$ gsettings writable org.gnome.login-screen disable-restart-buttons

false
```

If "disable-restart-buttons" is writable and the result is "true", this is a finding.

#### Remediation

Configure RHEL 9 to prevent a user from overriding the disable-restart-buttons setting for graphical user interfaces. Create a database to contain the systemwide graphical user logon settings (if it does not already exist) with the following command:

```
$ sudo touch /etc/dconf/db/local.d/locks/session
```

Add the following line to prevent nonprivileged users from modifying it:

```
/org/gnome/login-screen/disable-restart-buttons
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-256"></a>

### 1.256 RHEL-09-271105 (Manual)

*PDF pages 411-412*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the ability of a user to accidentally press Ctrl-Alt-Del and cause a system to shut down or reboot.

```
GROUP ID: V-258031
RULE ID: SV-258031r1045114
```

#### Rationale

A locally logged-in user who presses Ctrl-Alt-Del, when at the console, can reboot the system. If accidentally pressed, as could happen in the case of mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot.

#### Audit

Verify RHEL 9 is configured to ignore the Ctrl-Alt-Del sequence in the GNOME desktop with the following command: Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable.

```
$ gsettings get org.gnome.settings-daemon.plugins.media-keys logout

"['']"
```

If the GNOME desktop is configured to shut down when Ctrl-Alt-Del is pressed, this is a finding.

#### Remediation

Configure RHEL 9 to ignore the Ctrl-Alt-Del sequence in the GNOME desktop. Run the following command to set the media-keys logout setting:

```
$ gsettings set org.gnome.settings-daemon.plugins.media-keys logout "['']"
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-257"></a>

### 1.257 RHEL-09-271110 (Automated)

*PDF pages 413-414*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent a user from overriding the Ctrl-Alt-Del sequence settings for the graphical user interface.

```
GROUP ID: V-258032
RULE ID: SV-258032r1045117
```

#### Rationale

A locally logged-in user who presses Ctrl-Alt-Del, when at the console, can reboot the system. If accidentally pressed, as could happen in the case of mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot.

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify that users cannot enable the Ctrl-Alt-Del sequence in the GNOME desktop with the following command:

```
$ gsettings writable org.gnome.settings-daemon.plugins.media-keys logout

false
```

If "logout" is writable and the result is "true", this is a finding.

#### Remediation

Configure RHEL 9 to disallow the user changing the Ctrl-Alt-Del sequence in the GNOME desktop. Create a database to contain the systemwide graphical user logon settings (if it does not already exist) with the following command:

```
$ sudo touch /etc/dconf/db/local.d/locks/session
```

Add the following line to the session locks file to prevent nonprivileged users from modifying the Ctrl-Alt-Del setting:

```
/org/gnome/settings-daemon/plugins/media-keys/logout
```

Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-258"></a>

### 1.258 RHEL-09-271115 (Automated)

*PDF pages 415-416*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the user list at logon for graphical user interfaces.

```
GROUP ID: V-258033
RULE ID: SV-258033r1045120
```

#### Rationale

Leaving the user list enabled is a security risk since it allows anyone with physical access to the system to enumerate known user accounts without authenticated access to the system.

#### Audit

Note: This requirement assumes the use of the RHEL 9 default graphical user interface, the GNOME desktop environment. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify that RHEL 9 disables the user logon list for graphical user interfaces with the following command:

```
$ gsettings get org.gnome.login-screen disable-user-list

true
```

If the setting is "false", this is a finding.

#### Remediation

Configure RHEL 9 to disable the user list at logon for graphical user interfaces. Create a database to contain the systemwide screensaver settings (if it does not already exist) with the following command: Note: The example below is using the database "local" for the system. If the system is using another database in "/etc/dconf/profile/user", the file should be created under the appropriate subdirectory.

```
$ sudo touch /etc/dconf/db/local.d/02-login-screen

[org/gnome/login-screen]
disable-user-list=true
```

Update the system databases:

```
$ sudo dconf update
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-259"></a>

### 1.259 RHEL-09-291010 (Automated)

*PDF pages 417-418*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to disable USB mass storage.

```
GROUP ID: V-258034
RULE ID: SV-258034r1051267
```

#### Rationale

USB mass storage permits easy introduction of unknown devices, thereby facilitating malicious activity.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Audit

Verify that RHEL 9 disables the ability to load the USB Storage kernel module with the following command:

```
$ grep -r usb-storage /etc/modprobe.conf /etc/modprobe.d/*

install usb-storage /bin/false
blacklist usb-storage
```

If the command does not return any output, or either line is commented out, and use of USB Storage is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

To configure the system to prevent the usb-storage kernel module from being loaded, add the following lines to the file "/etc/modprobe.d/usb-storage.conf" (or create "usb-storage.conf" if it does not exist):

```
install usb-storage /bin/false
blacklist usb-storage
```

#### Additional Information

CCI-000778 Uniquely identify organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 :: IA-3

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

- NIST SP 800-53A :: IA-3.1 (ii)

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

CCI-003959 Prohibit the use or connection of unauthorized hardware components.

- NIST SP 800-53 Revision 5 :: CM-7 (9) (b)

<a id="rec-1-260"></a>

### 1.260 RHEL-09-291015 (Automated)

*PDF pages 419-420*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the USBGuard package installed.

```
GROUP ID: V-258035
RULE ID: SV-258035r1045125
```

#### Rationale

The USBguard-daemon is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices. The policy is defined by a set of rules using a rule language described in the usbguard-rules.conf file. The policy and the authorization state of USB devices can be modified during runtime using the usbguard tool.

The system administrator (SA) must work with the site information system security officer (ISSO) to determine a list of authorized peripherals and establish rules within the USBGuard software framework to allow only authorized devices.

#### Audit

Verify USBGuard is installed on the operating system with the following command:

```
$ sudo dnf list installed usbguard
```

Example output:

```
Installed Packages
usbguard.x86_64          1.0.0-10.el9_1.2          @rhel-9-for-x86_64-appstream-rpms
```

If the USBGuard package is not installed, ask the SA to indicate how unauthorized peripherals are being blocked. If there is no evidence that unauthorized peripherals are being blocked before establishing a connection, this is a finding. If the system is virtual machine with no virtual or physical USB peripherals attached, this is not a finding.

#### Remediation

Install the usbguard package with the following command:

```
$ sudo dnf install usbguard
```

Enable the service to start on boot and then start it with the following commands:

```
$ sudo systemctl enable usbguard
$ sudo systemctl start usbguard
```

Verify the status of the service with the following command:

```
$ sudo systemctl status usbguard
```

Note: usbguard will need to be configured to allow authorized devices once it is enabled on RHEL 9.

#### Additional Information

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

CCI-003959 Prohibit the use or connection of unauthorized hardware components.

- NIST SP 800-53 Revision 5 :: CM-7 (9) (b)

<a id="rec-1-261"></a>

### 1.261 RHEL-09-291020 (Automated)

*PDF pages 421-422*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the USBGuard package enabled.

```
GROUP ID: V-258036
RULE ID: SV-258036r1014861
```

#### Rationale

The USBguard-daemon is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices. The policy is defined by a set of rules using a rule language described in the usbguard-rules.conf file. The policy and the authorization state of USB devices can be modified during runtime using the usbguard tool.

The system administrator (SA) must work with the site information system security officer (ISSO) to determine a list of authorized peripherals and establish rules within the USBGuard software framework to allow only authorized devices.

#### Audit

Verify RHEL 9 has USBGuard enabled with the following command:

```
$ systemctl is-active usbguard

active
```

If usbguard is not active, ask the SA to indicate how unauthorized peripherals are being blocked. If there is no evidence that unauthorized peripherals are being blocked before establishing a connection, this is a finding. If the system is virtual machine with no virtual or physical USB peripherals attached, this is not a finding.

#### Remediation

To enable the USBGuard service run the following command:

```
$ sudo systemctl enable --now usbguard
```

#### Additional Information

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

CCI-003959 Prohibit the use or connection of unauthorized hardware components.

- NIST SP 800-53 Revision 5 :: CM-7 (9) (b)

<a id="rec-1-262"></a>

### 1.262 RHEL-09-291025 (Automated)

*PDF pages 423-424*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must enable Linux audit logging for the USBGuard daemon.

```
GROUP ID: V-258037
RULE ID: SV-258037r1014863
```

#### Rationale

Without the capability to generate audit records, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

If auditing is enabled late in the startup process, the actions of some startup processes may not be audited. Some audit systems also maintain state information only available if auditing is enabled before a given process is created.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The list of audited events is the set of events for which audits are to be generated. This set of events is typically a subset of the list of all events for which the system is capable of generating audit records.

DOD has defined the list of events for which RHEL 9 will provide an audit record generation capability as the following:

1. Successful and unsuccessful attempts to access, modify, or delete privileges, security objects, security levels, or categories of information (e.g., classification levels);

2. Access actions, such as successful and unsuccessful logon attempts, privileged activities or other system-level access, starting and ending time for user access to the system, concurrent logons from different workstations, successful and unsuccessful accesses to objects, all program initiations, and all direct access to the information system;

3. All account creations, modifications, disabling, and terminations; and

4. All kernel module load, unload, and restart actions.

#### Audit

To verify that Linux Audit logging is enabled for the USBGuard daemon with the following command:

```
$ sudo grep AuditBackend /etc/usbguard/usbguard-daemon.conf

AuditBackend=LinuxAudit
```

If "AuditBackend" is not set to "LinuxAudit", this is a finding. If the system is virtual machine with no virtual or physical USB peripherals attached, this is not a finding.

#### Remediation

Configure RHEL 9 USBGuard AuditBackend to use the audit system. Add or edit the following line in /etc/usbguard/usbguard-daemon.conf

```
AuditBackend=LinuxAudit
```

#### Additional Information

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

<a id="rec-1-263"></a>

### 1.263 RHEL-09-291030 (Manual)

*PDF pages 425-426*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must block unauthorized peripherals before establishing a connection.

```
GROUP ID: V-258038
RULE ID: SV-258038r1045128
```

#### Rationale

The USBguard-daemon is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices. The policy is defined by a set of rules using a rule language described in the usbguard-rules.conf file. The policy and the authorization state of USB devices can be modified during runtime using the usbguard tool.

The system administrator (SA) must work with the site information system security officer (ISSO) to determine a list of authorized peripherals and establish rules within the USBGuard software framework to allow only authorized devices.

#### Audit

Note: If the system is virtual machine with no virtual or physical USB peripherals attached, this is Not Applicable. Verify the USBGuard has a policy configured with the following command:

```
$ sudo usbguard list-rules

allow id 1d6b:0001 serial
```

If the command does not return results or an error is returned, ask the SA to indicate how unauthorized peripherals are being blocked. If there is no evidence that unauthorized peripherals are being blocked before establishing a connection, this is a finding.

#### Remediation

Configure the operating system to enable the blocking of unauthorized peripherals with the following command: Note: This command must be run from a root shell and will create an allow list for any usb devices currently connected to the system.

```
# usbguard generate-policy --no-hash > /etc/usbguard/rules.conf
```

Note: Enabling and starting usbguard without properly configuring it for an individual system will immediately prevent any access over a usb device such as a keyboard or mouse.

#### Additional Information

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

<a id="rec-1-264"></a>

### 1.264 RHEL-09-291035 (Automated)

*PDF pages 427-428*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 Bluetooth must be disabled.

```
GROUP ID: V-258039
RULE ID: SV-258039r1045131
```

#### Rationale

This requirement applies to wireless peripheral technologies (e.g., wireless mice, keyboards, displays, etc.) used with RHEL 9 systems. Wireless peripherals (e.g., Wi-Fi/Bluetooth/IR keyboards, mice and pointing devices, and near field communications [NFC]) present a unique challenge by creating an open, unsecured port on a computer. Wireless peripherals must meet DOD requirements for wireless data transmission and be approved for use by the Authorizing Official (AO). Even though some wireless peripherals, such as mice and pointing devices, do not ordinarily carry information that need to be protected, modification of communications with these wireless peripherals may be used to compromise the RHEL 9 operating system.

Satisfies: SRG-OS-000095-GPOS-00049, SRG-OS-000300-GPOS-00118

#### Audit

Verify that RHEL 9 disables the ability to load the Bluetooth kernel module with the following command:

```
$ sudo grep -r bluetooth /etc/modprobe.conf /etc/modprobe.d/*

install bluetooth /bin/false
blacklist Bluetooth
```

If the command does not return any output, or the lines are commented out, and use of Bluetooth is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Configure RHEL 9 to disable the Bluetooth adapter when not in use. Create or modify the "/etc/modprobe.d/bluetooth.conf" file with the following lines:

```
install bluetooth /bin/false
blacklist bluetooth
```

Reboot the system for the settings to take effect.

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

CCI-001443 Protect wireless access to the system using authentication of users and/or devices.

- NIST SP 800-53 :: AC-18 (1)

- NIST SP 800-53 Revision 4 :: AC-18 (1)

- NIST SP 800-53 Revision 5 :: AC-18 (1)

- NIST SP 800-53A :: AC-18 (1).1

<a id="rec-1-265"></a>

### 1.265 RHEL-09-291040 (Automated)

*PDF pages 429-430*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 wireless network adapters must be disabled.

```
GROUP ID: V-258040
RULE ID: SV-258040r991568
```

#### Rationale

This requirement applies to wireless peripheral technologies (e.g., wireless mice, keyboards, displays, etc.) used with RHEL 9 systems. Wireless peripherals (e.g., Wi-Fi/Bluetooth/IR keyboards, mice and pointing devices, and near field communications [NFC]) present a unique challenge by creating an open, unsecured port on a computer. Wireless peripherals must meet DOD requirements for wireless data transmission and be approved for use by the Authorizing Official (AO). Even though some wireless peripherals, such as mice and pointing devices, do not ordinarily carry information that need to be protected, modification of communications with these wireless peripherals may be used to compromise the RHEL 9 operating system.

Satisfies: SRG-OS-000299-GPOS-00117, SRG-OS-000300-GPOS-00118, SRG-OS-000424-GPOS-00188, SRG-OS-000481-GPOS-00481

#### Audit

Verify there are no wireless interfaces configured on the system with the following command: Note: This requirement is Not Applicable for systems that do not have physical wireless network radios.

```
$ nmcli device status

DEVICE                    TYPE            STATE                    CONNECTION virbr0                      bridge         connected             virbr0 wlp7s0                    wifi              connected            wifiSSID enp6s0                    ethernet     disconnected        --
p2p-dev-wlp7s0     wifi-p2p     disconnected        --
lo                             loopback    unmanaged           --
virbr0-nic                tun              unmanaged          --
```

If a wireless interface is configured and has not been documented and approved by the information system security officer (ISSO), this is a finding.

#### Remediation

Configure the system to disable all wireless network interfaces with the following command:

```
$ nmcli radio all off
```

#### Additional Information

CCI-001443 Protect wireless access to the system using authentication of users and/or devices.

- NIST SP 800-53 :: AC-18 (1)

- NIST SP 800-53 Revision 4 :: AC-18 (1)

- NIST SP 800-53 Revision 5 :: AC-18 (1)

- NIST SP 800-53A :: AC-18 (1).1

CCI-001444 Protect wireless access to the system using encryption.

- NIST SP 800-53 :: AC-18 (1)

- NIST SP 800-53 Revision 4 :: AC-18 (1)

- NIST SP 800-53 Revision 5 :: AC-18 (1)

- NIST SP 800-53A :: AC-18 (1).1

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002421 Implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (1)

- NIST SP 800-53 Revision 5 :: SC-8 (1)

<a id="rec-1-266"></a>

### 1.266 RHEL-09-411010 (Automated)

*PDF pages 431-432*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 user account passwords for new users or password changes must have a 60-day maximum password lifetime restriction in /etc/login.defs.

```
GROUP ID: V-258041
RULE ID: SV-258041r1038967
```

#### Rationale

Any password, no matter how complex, can eventually be cracked; therefore, passwords need to be changed periodically. If the operating system does not limit the lifetime of passwords and force users to change their passwords, there is the risk that the operating system passwords could be compromised.

Setting the password maximum age ensures users are required to periodically change their passwords. Requiring shorter password lifetimes increases the risk of users writing down the password in a convenient location subject to physical compromise.

#### Audit

Verify that RHEL 9 enforces a 60-day maximum password lifetime for new user accounts by running the following command:

```
$ grep -i pass_max_days /etc/login.defs

PASS_MAX_DAYS 60
```

If the "PASS_MAX_DAYS" parameter value is greater than "60", or commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enforce a 60-day maximum password lifetime. Add or modify the following line in the "/etc/login.defs" file:

```
PASS_MAX_DAYS 60
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000199 The information system enforces maximum password lifetime restrictions.

- NIST SP 800-53 :: IA-5 (1) (d)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (d)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-267"></a>

### 1.267 RHEL-09-411015 (Automated)

*PDF pages 433-433*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 user account passwords must have a 60-day maximum password lifetime restriction.

```
GROUP ID: V-258042
RULE ID: SV-258042r1045133
```

#### Rationale

Any password, no matter how complex, can eventually be cracked; therefore, passwords need to be changed periodically. If RHEL 9 does not limit the lifetime of passwords and force users to change their passwords, there is the risk that RHEL 9 passwords could be compromised.

#### Audit

Verify the maximum time period for existing passwords is restricted to 60 days with the following commands:

```
$ sudo awk -F: '$5 > 60 {printf "%s %d\n", $1, $5}' /etc/shadow

$ sudo awk -F: '$5 <= 0 {printf "%s %d\n", $1, $5}' /etc/shadow
```

If any results are returned that are not associated with a system account, this is a finding.

#### Remediation

Configure noncompliant accounts to enforce a 60-day maximum password lifetime restriction.

```
passwd -x 60 [user]
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000199 The information system enforces maximum password lifetime restrictions.

- NIST SP 800-53 :: IA-5 (1) (d)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (d)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-268"></a>

### 1.268 RHEL-09-411020 (Automated)

*PDF pages 434-434*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local interactive user accounts must be assigned a home directory upon creation.

```
GROUP ID: V-258043
RULE ID: SV-258043r991589
```

#### Rationale

If local interactive users are not assigned a valid home directory, there is no place for the storage and control of files they should own.

#### Audit

Verify all local interactive users on RHEL 9 are assigned a home directory upon creation with the following command:

```
$ grep -i create_home /etc/login.defs

CREATE_HOME yes
```

If the value for "CREATE_HOME" parameter is not set to "yes", the line is missing, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to assign home directories to all new local interactive users by setting the "CREATE_HOME" parameter in "/etc/login.defs" to "yes" as follows.

```
CREATE_HOME yes
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-269"></a>

### 1.269 RHEL-09-411025 (Manual)

*PDF pages 435-436*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must set the umask value to 077 for all local interactive user accounts.

```
GROUP ID: V-258044
RULE ID: SV-258044r1045135
```

#### Rationale

The umask controls the default access mode assigned to newly created files. A umask of 077 limits new files to mode 600 or less permissive. Although umask can be represented as a four-digit number, the first digit representing special access modes is typically ignored or required to be "0". This requirement applies to the globally configured system defaults and the local interactive user defaults for each account on the system.

#### Audit

Verify that the default umask for all local interactive users is "077". Identify the locations of all local interactive user home directories by looking at the "/etc/passwd" file. Check all local interactive user initialization files for interactive users with the following command: Note: The example is for a system that is configured to create users home directories in the "/home" directory.

```
$ sudo find /home -maxdepth 2 -type f -name ".[^.]*" -exec grep -iH -d skip --exclude=.bash_history umask {} \;

/home/wadea/.bash_history:grep -i umask /etc/bashrc /etc/csh.cshrc /etc/profile
/home/wadea/.bash_history:grep -i umask /etc/login.defs
```

If any local interactive user initialization files are found to have a umask statement that sets a value less restrictive than "077", this is a finding.

#### Remediation

Remove the umask statement from all local interactive user's initialization files. If the account is for an application, the requirement for a umask less restrictive than "077" can be documented with the information system security officer, but the user agreement for access to the account must specify that the local interactive user must log on to their account first and then switch the user to the application account with the correct option to gain the account's environment variables.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-270"></a>

### 1.270 RHEL-09-411030 (Automated)

*PDF pages 437-438*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 duplicate User IDs (UIDs) must not exist for interactive users.

```
GROUP ID: V-258045
RULE ID: SV-258045r958482
```

#### Rationale

To ensure accountability and prevent unauthenticated access, interactive users must be identified and authenticated to prevent potential misuse and compromise of the system.

Satisfies: SRG-OS-000104-GPOS-00051, SRG-OS-000121-GPOS-00062, SRG-OS-000042-GPOS-00020

#### Audit

Verify that RHEL 9 contains no duplicate UIDs for interactive users with the following command:

```
$ sudo awk -F ":" 'list[$3]++{print $1, $3}' /etc/passwd
```

If output is produced and the accounts listed are interactive user accounts, this is a finding.

#### Remediation

Edit the file "/etc/passwd" and provide each interactive user account that has a duplicate UID with a unique UID.

#### Additional Information

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000764 Uniquely identify and authenticate organizational users and associate that unique identification with processes acting on behalf of those users.

- NIST SP 800-53 :: IA-2

- NIST SP 800-53 Revision 4 :: IA-2

- NIST SP 800-53 Revision 5 :: IA-2

- NIST SP 800-53A :: IA-2.1

CCI-000804 Uniquely identify and authenticate non-organizational users or processes acting on behalf of non-organizational users.

- NIST SP 800-53 :: IA-8

- NIST SP 800-53 Revision 4 :: IA-8

- NIST SP 800-53 Revision 5 :: IA-8

- NIST SP 800-53A :: IA-8.1

<a id="rec-1-271"></a>

### 1.271 RHEL-09-411035 (Automated)

*PDF pages 439-440*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 system accounts must not have an interactive login shell.

```
GROUP ID: V-258046
RULE ID: SV-258046r991589
```

#### Rationale

Ensuring shells are not given to system accounts upon login makes it more difficult for attackers to make use of system accounts.

#### Audit

Verify that system accounts must not have an interactive login shell with the following command:

```
$ awk -F: '($3<1000){print $1 ":" $3 ":" $7}' /etc/passwd

root:0:/bin/bash
bin:1:/sbin/nologin
daemon:2:/sbin/nologin
adm:3:/sbin/nologin
lp:4:/sbin/nologin
```

Identify the system accounts from this listing that do not have a nologin shell. If any system account (other than the root account) has a login shell and it is not documented with the information system security officer (ISSO), this is a finding.

#### Remediation

Configure RHEL 9 so that all noninteractive accounts on the system do not have an interactive shell assigned to them. If the system account needs a shell assigned for mission operations, document the need with the information system security officer (ISSO). Run the following command to disable the interactive shell for a specific noninteractive user account: Replace with the user that has a login shell.

```
$ sudo usermod --shell /sbin/nologin <user>
```

Do not perform the steps in this section on the root account. Doing so will cause the system to become inaccessible.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-272"></a>

### 1.272 RHEL-09-411040 (Manual)

*PDF pages 441-442*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must automatically expire temporary accounts within 72 hours.

```
GROUP ID: V-258047
RULE ID: SV-258047r958508
```

#### Rationale

Temporary accounts are privileged or nonprivileged accounts that are established during pressing circumstances, such as new software or hardware configuration or an incident response, where the need for prompt account activation requires bypassing normal account authorization procedures. If any inactive temporary accounts are left enabled on the system and are not either manually removed or automatically expired within 72 hours, the security posture of the system will be degraded and exposed to exploitation by unauthorized users or insider threat actors.

Temporary accounts are different from emergency accounts. Emergency accounts, also known as "last resort" or "break glass" accounts, are local logon accounts enabled on the system for emergency use by authorized system administrators to manage a system when standard logon methods are failing or not available. Emergency accounts are not subject to manual removal or scheduled expiration requirements.

The automatic expiration of temporary accounts may be extended as needed by the circumstances but it must not be extended indefinitely. A documented permanent account should be established for privileged users who need long-term maintenance accounts.

Satisfies: SRG-OS-000123-GPOS-00064, SRG-OS-000002-GPOS-00002

#### Audit

Verify temporary accounts have been provisioned with an expiration date of 72 hours. For every existing temporary account, run the following command to obtain its account expiration information:

```
$ sudo chage -l <temporary_account_name> | grep -i "account expires"
```

Verify each of these accounts has an expiration date set within 72 hours. If any temporary accounts have no expiration date set or do not expire within 72 hours, this is a finding.

#### Remediation

Configure the operating system to expire temporary accounts after 72 hours with the following command:

```
$ sudo chage -E $(date -d +3days +%Y-%m-%d) <temporary_account_name>
```

#### Additional Information

CCI-000016 Automatically remove or disable temporary and emergency accounts after an organization-defined time-period for each type of account.

- NIST SP 800-53 :: AC-2 (2)

- NIST SP 800-53 Revision 4 :: AC-2 (2)

- NIST SP 800-53 Revision 5 :: AC-2 (2)

- NIST SP 800-53A :: AC-2 (2).1 (ii)

CCI-001682 Automatically removes or disables emergency accounts after an organization-defined time period for each type of account.

- NIST SP 800-53 :: AC-2 (2)

- NIST SP 800-53 Revision 4 :: AC-2 (2)

- NIST SP 800-53 Revision 5 :: AC-2 (2)

- NIST SP 800-53A :: AC-2 (2).1 (ii)

<a id="rec-1-273"></a>

### 1.273 RHEL-09-411045 (Automated)

*PDF pages 443-443*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 interactive users must have a primary group that exists.

```
GROUP ID: V-258048
RULE ID: SV-258048r1069380
```

#### Rationale

If a user is assigned the Group Identifier (GID) of a group that does not exist on the system, and a group with the GID is subsequently created, the user may have unintended rights to any files associated with the group.

#### Audit

Verify that all RHEL 9 interactive users have a valid GID. Check that the interactive users have a valid GID with the following command:

```
$ sudo pwck -r
```

If pwck reports "no group" for any interactive user, this is a finding.

#### Remediation

Configure the system so that all GIDs are referenced in "/etc/passwd" are defined in "/etc/group". Edit the file "/etc/passwd" and ensure that every user's GID is a valid GID.

#### Additional Information

CCI-000764 Uniquely identify and authenticate organizational users and associate that unique identification with processes acting on behalf of those users.

- NIST SP 800-53 :: IA-2

- NIST SP 800-53 Revision 4 :: IA-2

- NIST SP 800-53 Revision 5 :: IA-2

- NIST SP 800-53A :: IA-2.1

<a id="rec-1-274"></a>

### 1.274 RHEL-09-411050 (Automated)

*PDF pages 444-445*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable account identifiers (individuals, groups, roles, and devices) after 35 days of inactivity.

```
GROUP ID: V-258049
RULE ID: SV-258049r1015092
```

#### Rationale

Inactive identifiers pose a risk to systems and applications because attackers may exploit an inactive identifier and potentially obtain undetected access to the system.

Disabling inactive accounts ensures that accounts which may not have been responsibly removed are not available to attackers who may have compromised their credentials.

Owners of inactive accounts will not notice if unauthorized access to their user account has been obtained.

#### Audit

Verify that RHEL 9 account identifiers (individuals, groups, roles, and devices) are disabled after 35 days of inactivity with the following command: Check the account inactivity value by performing the following command:

```
$ sudo grep -i inactive /etc/default/useradd

INACTIVE=35
```

If "INACTIVE" is set to "-1", a value greater than "35", or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to disable account identifiers after 35 days of inactivity after the password expiration. Run the following command to change the configuration for useradd:

```
$ sudo useradd -D -f 35
```

The recommendation is 35 days, but a lower value is acceptable.

#### Additional Information

CCI-003627 Disable accounts when the accounts have expired.

- NIST SP 800-53 Revision 5 :: AC-2 (3) (a)

CCI-003628 Disable accounts when the accounts are no longer associated to a user.

- NIST SP 800-53 Revision 5 :: AC-2 (3) (b)

CCI-000795 The organization manages information system identifiers by disabling the identifier after an organization-defined time period of inactivity.

- NIST SP 800-53 :: IA-4 e

- NIST SP 800-53 Revision 4 :: IA-4 e

- NIST SP 800-53A :: IA-4.1 (iii)

<a id="rec-1-275"></a>

### 1.275 RHEL-09-411055 (Automated)

*PDF pages 446-447*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Executable search paths within the initialization files of all local interactive RHEL 9 users must only contain paths that resolve to the system default or the users home directory.

```
GROUP ID: V-258050
RULE ID: SV-258050r1045137
```

#### Rationale

The executable search path (typically the PATH environment variable) contains a list of directories for the shell to search to find executables. If this path includes the current working directory (other than the users home directory), executables in these directories may be executed instead of system commands.

This variable is formatted as a colon-separated list of directories. If there is an empty entry, such as a leading or trailing colon or two consecutive colons, this is interpreted as the current working directory. If deviations from the default system search path for the local interactive user are required, they must be documented with the information system security officer (ISSO).

#### Audit

Verify that all local interactive user initialization file executable search path statements do not contain statements that will reference a working directory other than user home directories with the following commands:

```
$ sudo find /home -maxdepth 2 -type f -name ".[^.]*" -exec grep -iH path= {} \;

PATH="$HOME/.local/bin:$HOME/bin:$PATH"
```

If any local interactive user initialization files have executable search path statements that include directories outside of their home directory, and this is not documented with the ISSO as an operational requirement, this is a finding.

#### Remediation

Edit the local interactive user initialization files to change any PATH variable statements that reference directories other than their home directory. If a local interactive user requires path variables to reference a directory owned by the application, it must be documented with the ISSO.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-276"></a>

### 1.276 RHEL-09-411060 (Automated)

*PDF pages 448-448*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local interactive users must have a home directory assigned in the /etc/passwd file.

```
GROUP ID: V-258051
RULE ID: SV-258051r991589
```

#### Rationale

If local interactive users are not assigned a valid home directory, there is no place for the storage and control of files they should own.

#### Audit

Verify that interactive users on the system have a home directory assigned with the following command:

```
$ sudo awk -F: '($3>=1000)&&($7 !~ /nologin/){print $1, $3, $6}' /etc/passwd

smithk:x:1000:1000:smithk:/home/smithk:/bin/bash scsaustin:x:1001:1001:scsaustin:/home/scsaustin:/bin/bash djohnson:x:1002:1002:djohnson:/home/djohnson:/bin/bash
```

Inspect the output and verify that all interactive users (normally users with a user identifier (UID) greater that 1000) have a home directory defined. If users home directory is not defined, this is a finding.

#### Remediation

Create and assign home directories to all local interactive users on RHEL 9 that currently do not have a home directory assigned.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-277"></a>

### 1.277 RHEL-09-411065 (Automated)

*PDF pages 449-450*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local interactive user home directories defined in the /etc/passwd file must exist.

```
GROUP ID: V-258052
RULE ID: SV-258052r991589
```

#### Rationale

If a local interactive user has a home directory defined that does not exist, the user may be given access to the / directory as the current working directory upon logon. This could create a denial of service because the user would not be able to access their logon configuration files, and it may give them visibility to system files they normally would not be able to access.

#### Audit

Verify the assigned home directories of all interactive users on the system exist with the following command:

```
$ sudo pwck -r

user 'mailnull': directory 'var/spool/mqueue' does not exist
```

The output should not return any interactive users. If users home directory does not exist, this is a finding.

#### Remediation

Create home directories to all local interactive users that currently do not have a home directory assigned. Use the following commands to create the user home directory assigned in "/etc/ passwd": Note: The example will be for the user wadea, who has a home directory of "/home/wadea", a user identifier (UID) of "wadea", and a Group Identifier (GID) of "users assigned" in "/etc/passwd".

```
$ sudo mkdir /home/wadea
$ sudo chown wadea /home/wadea
$ sudo chgrp users /home/wadea
$ sudo chmod 0750 /home/wadea
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-278"></a>

### 1.278 RHEL-09-411070 (Automated)

*PDF pages 451-452*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local interactive user home directories must be group-owned by the home directory owner's primary group.

```
GROUP ID: V-258053
RULE ID: SV-258053r991589
```

#### Rationale

If the Group Identifier (GID) of a local interactive users home directory is not the same as the primary GID of the user, this would allow unauthorized access to the users files, and users that share the same group may not be able to access files that they legitimately should.

#### Audit

Verify the assigned home directory of all local interactive users is group-owned by that user's primary GID with the following command: Note: This may miss local interactive users that have been assigned a privileged user identifier (UID). Evidence of interactive use may be obtained from a number of log files containing system logon information. The returned directory "/home/wadea" is used as an example.

```
$ sudo ls -ld $(awk -F: '($3>=1000)&&($7 !~ /nologin/){print $6}' /etc/passwd)

drwxr-x--- 2 wadea admin 4096 Jun 5 12:41 wadea
```

Check the user's primary group with the following command:

```
$ sudo grep $(grep wadea /etc/passwd | awk -F: ‘{print $4}') /etc/group

admin:x:250:wadea,jonesj,jacksons
```

If the user home directory referenced in "/etc/passwd" is not group-owned by that user's primary GID, this is a finding.

#### Remediation

Change the group owner of a local interactive user's home directory to the group found in "/etc/passwd". To change the group owner of a local interactive user's home directory, use the following command: Note: The example will be for the user "wadea", who has a home directory of "/home/wadea", and has a primary group of users.

```
$ sudo chgrp users /home/wadea
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-279"></a>

### 1.279 RHEL-09-411075 (Automated)

*PDF pages 453-454*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must automatically lock an account when three unsuccessful logon attempts occur.

```
GROUP ID: V-258054
RULE ID: SV-258054r958736
```

#### Rationale

By limiting the number of failed logon attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute-force attacks, is reduced. Limits are imposed by locking the account.

Satisfies: SRG-OS-000329-GPOS-00128, SRG-OS-000021-GPOS-00005

#### Audit

Verify RHEL 9 is configured to lock an account after three unsuccessful logon attempts with the command:

```
$ grep 'deny =' /etc/security/faillock.conf

deny = 3
```

If the "deny" option is not set to "3" or less (but not "0"), is missing or commented out, this is a finding.

#### Remediation

Configure RHEL 9 to lock an account when three unsuccessful logon attempts occur. Add/modify the "/etc/security/faillock.conf" file to match the following line:

```
deny = 3
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

CCI-002238 Automatically lock the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next logon prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful logon attempts is exceeded.

- NIST SP 800-53 Revision 4 :: AC-7 b

- NIST SP 800-53 Revision 5 :: AC-7 b

<a id="rec-1-280"></a>

### 1.280 RHEL-09-411080 (Automated)

*PDF pages 455-456*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must automatically lock the root account until the root account is released by an administrator when three unsuccessful logon attempts occur during a 15-minute time period.

```
GROUP ID: V-258055
RULE ID: SV-258055r1045140
```

#### Rationale

By limiting the number of failed logon attempts, the risk of unauthorized system access via user password guessing, also known as brute-forcing, is reduced. Limits are imposed by locking the account.

Satisfies: SRG-OS-000329-GPOS-00128, SRG-OS-000021-GPOS-00005

#### Audit

Verify RHEL 9 is configured to lock the root account after three unsuccessful logon attempts with the command:

```
$ sudo grep even_deny_root /etc/security/faillock.conf

even_deny_root
```

If the "even_deny_root" option is not set or is missing or commented out, this is a finding.

#### Remediation

To configure RHEL 9 to lock out the "root" account after a number of incorrect logon attempts using "pam_faillock.so", first enable the feature using the following command:

```
$ sudo authselect enable-feature with-faillock
```

Edit the "/etc/security/faillock.conf" by uncommenting or adding the following line:

```
even_deny_root
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

CCI-002238 Automatically lock the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next logon prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful logon attempts is exceeded.

- NIST SP 800-53 Revision 4 :: AC-7 b

- NIST SP 800-53 Revision 5 :: AC-7 b

<a id="rec-1-281"></a>

### 1.281 RHEL-09-411085 (Automated)

*PDF pages 457-458*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must automatically lock an account when three unsuccessful logon attempts occur during a 15-minute time period.

```
GROUP ID: V-258056
RULE ID: SV-258056r1045143
```

#### Rationale

By limiting the number of failed logon attempts the risk of unauthorized system access via user password guessing, otherwise known as brute-forcing, is reduced. Limits are imposed by locking the account.

Satisfies: SRG-OS-000329-GPOS-00128, SRG-OS-000021-GPOS-00005

#### Audit

Note: If the system administrator demonstrates the use of an approved centralized account management method that locks an account after three unsuccessful logon attempts within a period of 15 minutes, this requirement is Not Applicable. Verify RHEL 9 locks an account after three unsuccessful logon attempts within a period of 15 minutes with the following command:

```
$ sudo grep fail_interval /etc/security/faillock.conf

fail_interval = 900
```

If the "fail_interval" option is not set to "900" or less (but not "0"), the line is commented out, or the line is missing, this is a finding.

#### Remediation

To configure RHEL 9 to lock out the "root" account after a number of incorrect logon attempts within 15 minutes using "pam_faillock.so", enable the feature using the following command:

```
$ sudo authselect enable-feature with-faillock
```

Then edit the "/etc/security/faillock.conf" file as follows:

```
fail_interval = 900
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

CCI-002238 Automatically lock the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next logon prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful logon attempts is exceeded.

- NIST SP 800-53 Revision 4 :: AC-7 b

- NIST SP 800-53 Revision 5 :: AC-7 b

<a id="rec-1-282"></a>

### 1.282 RHEL-09-411090 (Automated)

*PDF pages 459-460*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must maintain an account lock until the locked account is released by an administrator.

```
GROUP ID: V-258057
RULE ID: SV-258057r1045146
```

#### Rationale

By limiting the number of failed logon attempts the risk of unauthorized system access via user password guessing, otherwise known as brute-forcing, is reduced. Limits are imposed by locking the account.

Satisfies: SRG-OS-000329-GPOS-00128, SRG-OS-000021-GPOS-00005

#### Audit

Verify RHEL 9 is configured to lock an account until released by an administrator after three unsuccessful logon attempts with the command:

```
$ sudo grep -w unlock_time /etc/security/faillock.conf

unlock_time = 0
```

If the "unlock_time" option is not set to "0" or the line is missing or commented out, this is a finding.

#### Remediation

Configure RHEL 9 to lock an account until released by an administrator after three unsuccessful logon attempts with the command:

```
$ sudo authselect enable-feature with-faillock
```

Edit the "/etc/security/faillock.conf" file as follows:

```
unlock_time = 0
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

CCI-002238 Automatically lock the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next logon prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful logon attempts is exceeded.

- NIST SP 800-53 Revision 4 :: AC-7 b

- NIST SP 800-53 Revision 5 :: AC-7 b

<a id="rec-1-283"></a>

### 1.283 RHEL-09-411095 (Manual)

*PDF pages 461-462*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have unauthorized accounts.

```
GROUP ID: V-258058
RULE ID: SV-258058r1045148
```

#### Rationale

Accounts providing no operational purpose provide additional opportunities for system compromise. Unnecessary accounts include user accounts for individuals not requiring access to the system and application accounts for applications not installed on the system.

#### Audit

Verify that there are no unauthorized interactive user accounts with the following command:

```
$ less /etc/passwd

root:x:0:0:root:/root:/bin/bash
...
games:x:12:100:games:/usr/games:/sbin/nologin scsaustin:x:1001:1001:scsaustin:/home/scsaustin:/bin/bash djohnson:x:1002:1002:djohnson:/home/djohnson:/bin/bash
```

Interactive user accounts generally will have a user identifier (UID) of 1000 or greater, a home directory in a specific partition, and an interactive shell. Obtain the list of interactive user accounts authorized to be on the system from the system administrator or information system security officer (ISSO) and compare it to the list of local interactive user accounts on the system. If there are unauthorized local user accounts on the system, this is a finding.

#### Remediation

Remove unauthorized local interactive user accounts with the following command where <unauthorized_user> is the unauthorized account:

```
$ sudo userdel  <unauthorized_user>
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-284"></a>

### 1.284 RHEL-09-411100 (Automated)

*PDF pages 463-463*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The root account must be the only account having unrestricted access to RHEL 9 system.

```
GROUP ID: V-258059
RULE ID: SV-258059r991589
```

#### Rationale

An account has root authority if it has a user identifier (UID) of "0". Multiple accounts with a UID of "0" afford more opportunity for potential intruders to guess a password for a privileged account. Proper configuration of sudo is recommended to afford multiple system administrators access to root privileges in an accountable manner.

#### Audit

Verify that only the "root" account has a UID "0" assignment with the following command:

```
$ awk -F: '$3 == 0 {print $1}' /etc/passwd

root
```

If any accounts other than "root" have a UID of "0", this is a finding.

#### Remediation

Change the UID of any account on the system, other than root, that has a UID of "0". If the account is associated with system commands or applications, the UID should be changed to one greater than "0" but less than "1000". Otherwise, assign a UID of greater than "1000" that has not already been assigned.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-285"></a>

### 1.285 RHEL-09-411105 (Automated)

*PDF pages 464-464*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must ensure account lockouts persist.

```
GROUP ID: V-258060
RULE ID: SV-258060r1045150
```

#### Rationale

Having lockouts persist across reboots ensures that account is only unlocked by an administrator. If the lockouts did not persist across reboots, an attacker could simply reboot the system to continue brute force attacks against the accounts on the system.

#### Audit

Verify the "/etc/security/faillock.conf" file is configured to use a nondefault faillock directory to ensure contents persist after reboot with the following command:

```
$ sudo grep -w dir /etc/security/faillock.conf

dir = /var/log/faillock
```

If the "dir" option is not set to a nondefault documented tally log directory or is missing or commented out, this is a finding.

#### Remediation

Configure RHEL 9 maintain the contents of the faillock directory after a reboot. Add/modify the "/etc/security/faillock.conf" file to match the following line:

```
dir = /var/log/faillock
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

<a id="rec-1-286"></a>

### 1.286 RHEL-09-411110 (Automated)

*PDF pages 465-465*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 groups must have unique Group ID (GID).

```
GROUP ID: V-258061
RULE ID: SV-258061r958482
```

#### Rationale

To ensure accountability and prevent unauthenticated access, groups must be identified uniquely to prevent potential misuse and compromise of the system.

#### Audit

Verify that RHEL 9 contains no duplicate GIDs for interactive users with the following command:

```
 $  cut -d : -f 3 /etc/group | uniq -d
```

If the system has duplicate GIDs, this is a finding.

#### Remediation

Edit the file "/etc/group" and provide each group that has a duplicate GID with a unique GID.

#### Additional Information

CCI-000764 Uniquely identify and authenticate organizational users and associate that unique identification with processes acting on behalf of those users.

- NIST SP 800-53 :: IA-2

- NIST SP 800-53 Revision 4 :: IA-2

- NIST SP 800-53 Revision 5 :: IA-2

- NIST SP 800-53A :: IA-2.1

<a id="rec-1-287"></a>

### 1.287 RHEL-09-411115 (Automated)

*PDF pages 466-466*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Local RHEL 9 initialization files must not execute world-writable programs.

```
GROUP ID: V-258062
RULE ID: SV-258062r991589
```

#### Rationale

If user start-up files execute world-writable programs, especially in unprotected directories, they could be maliciously modified to destroy user files or otherwise compromise the system at the user level. If the system is compromised at the user level, it is easier to elevate privileges to eventually compromise the system at the root and network level.

#### Audit

Verify that local initialization files do not execute world-writable programs with the following command: Note: The example will be for a system that is configured to create user home directories in the "/home" directory.

```
$ sudo find /home -perm -002 -type f -name ".[^.]*" -exec ls -ld {} \;
```

If any local initialization files are found to reference world-writable files, this is a finding.

#### Remediation

Set the mode on files being executed by the local initialization files with the following command:

```
$ sudo chmod 0755 <file>
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-288"></a>

### 1.288 RHEL-09-412035 (Automated)

*PDF pages 467-468*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must automatically exit interactive command shell user sessions after 10 minutes of inactivity.

```
GROUP ID: V-258068
RULE ID: SV-258068r1069388
```

#### Rationale

Terminating an idle interactive command shell user session within a short time period reduces the window of opportunity for unauthorized personnel to take control of it when left unattended in a virtual terminal or physical console.

Satisfies: SRG-OS-000163-GPOS-00072, SRG-OS-000029-GPOS-00010

#### Audit

Verify RHEL 9 is configured to exit interactive command shell user sessions after 10 minutes of inactivity or less with the following command:

```
$ sudo grep -i tmout /etc/profile /etc/profile.d/*.sh

/etc/profile.d/tmout.sh:declare -xr TMOUT=600
```

If "TMOUT" is not set to "600" or less in a script located in the "/etc/'profile.d/ directory, is missing or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to exit interactive command shell user sessions after 10 minutes of inactivity. Add or edit the following line in "/etc/profile.d/tmout.sh":

```
#!/bin/bash

declare -xr TMOUT=600
```

#### Additional Information

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

CCI-001133 Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10

- NIST SP 800-53 Revision 4 :: SC-10

- NIST SP 800-53 Revision 5 :: SC-10

- NIST SP 800-53A :: SC-10.1 (ii)

<a id="rec-1-289"></a>

### 1.289 RHEL-09-412040 (Automated)

*PDF pages 469-470*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must limit the number of concurrent sessions to ten for all accounts and/or account types.

```
GROUP ID: V-258069
RULE ID: SV-258069r958398
```

#### Rationale

Operating system management includes the ability to control the number of users and user sessions that utilize an operating system. Limiting the number of allowed users and sessions per user is helpful in reducing the risks related to denial-of-service (DoS) attacks.

This requirement addresses concurrent sessions for information system accounts and does not address concurrent sessions by single users via multiple system accounts. The maximum number of concurrent sessions must be defined based on mission needs and the operational environment for each system.

#### Audit

Verify RHEL 9 limits the number of concurrent sessions to "10" for all accounts and/or account types with the following command:

```
$ grep -r -s maxlogins /etc/security/limits.conf /etc/security/limits.d/*.conf

/etc/security/limits.conf:* hard maxlogins 10
```

This can be set as a global domain (with the * wildcard) but may be set differently for multiple domains. If the "maxlogins" item is missing, commented out, or the value is set greater than "10" and is not documented with the information system security officer (ISSO) as an operational requirement for all domains that have the "maxlogins" item assigned, this is a finding.

#### Remediation

Configure RHEL 9 to limit the number of concurrent sessions to "10" for all accounts and/or account types. Add the following line to the top of the /etc/security/limits.conf or in a ".conf" file defined in /etc/security/limits.d/:

```
* hard maxlogins 10
```

#### Additional Information

CCI-000054 Limit the number of concurrent sessions for each organization-defined account and/or account type to an organization-defined number.

- NIST SP 800-53 :: AC-10

- NIST SP 800-53 Revision 4 :: AC-10

- NIST SP 800-53 Revision 5 :: AC-10

- NIST SP 800-53A :: AC-10.1 (ii)

<a id="rec-1-290"></a>

### 1.290 RHEL-09-412045 (Automated)

*PDF pages 471-471*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must log username information when unsuccessful logon attempts occur.

```
GROUP ID: V-258070
RULE ID: SV-258070r1045153
```

#### Rationale

Without auditing of these events, it may be harder or impossible to identify what an attacker did after an attack.

#### Audit

Verify the "/etc/security/faillock.conf" file is configured to log username information when unsuccessful logon attempts occur with the following command:

```
$ sudo grep audit /etc/security/faillock.conf

audit
```

If the "audit" option is not set, is missing, or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to log username information when unsuccessful logon attempts occur. Enable the feature using the following command:

```
$ sudo authselect enable-feature with-faillock
```

Add/modify the "/etc/security/faillock.conf" file to match the following line:

```
audit
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

<a id="rec-1-291"></a>

### 1.291 RHEL-09-412050 (Automated)

*PDF pages 472-472*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enforce a delay of at least four seconds between logon prompts following a failed logon attempt.

```
GROUP ID: V-258071
RULE ID: SV-258071r991588
```

#### Rationale

Increasing the time between a failed authentication attempt and reprompting to enter credentials helps to slow a single-threaded brute force attack.

#### Audit

Verify RHEL 9 enforces a delay of at least four seconds between console logon prompts following a failed logon attempt with the following command:

```
$ grep -i fail_delay /etc/login.defs

FAIL_DELAY 4
```

If the value of "FAIL_DELAY" is not set to "4" or greater, or the line is commented out, this is a finding.

#### Remediation

Configure the RHEL 9 to enforce a delay of at least four seconds between logon prompts following a failed console logon attempt. Modify the "/etc/login.defs" file to set the "FAIL_DELAY" parameter to 4 or greater:

```
FAIL_DELAY 4
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-292"></a>

### 1.292 RHEL-09-412055 (Automated)

*PDF pages 473-474*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must define default permissions for the bash shell.

```
GROUP ID: V-258072
RULE ID: SV-258072r1045155
```

#### Rationale

The umask controls the default access mode assigned to newly created files. A umask of 077 limits new files to mode 600 or less permissive. Although umask can be represented as a four-digit number, the first digit representing special access modes is typically ignored or required to be "0". This requirement applies to the globally configured system defaults and the local interactive user defaults for each account on the system.

Satisfies: SRG-OS-000480-GPOS-00228, SRG-OS-000480-GPOS-00227

#### Audit

Verify the "umask" setting is configured correctly in the "/etc/bashrc" file with the following command: Note: If the value of the "umask" parameter is set to "000" "/etc/bashrc" file, the Severity is raised to a CAT I.

```
$ grep umask /etc/bashrc

[ `umask` -eq 0 ] && umask 077
```

If the value for the "umask" parameter is not "077", or the "umask" parameter is missing or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to define default permissions for all authenticated users using the bash shell. Add or edit the lines for the "umask" parameter in the "/etc/bashrc" file to "077":

```
umask 077
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-293"></a>

### 1.293 RHEL-09-412060 (Automated)

*PDF pages 475-476*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must define default permissions for the c shell.

```
GROUP ID: V-258073
RULE ID: SV-258073r1045157
```

#### Rationale

The umask controls the default access mode assigned to newly created files. A umask of 077 limits new files to mode 600 or less permissive. Although umask can be represented as a four-digit number, the first digit representing special access modes is typically ignored or required to be "0". This requirement applies to the globally configured system defaults and the local interactive user defaults for each account on the system.

Satisfies: SRG-OS-000480-GPOS-00228, SRG-OS-000480-GPOS-00227

#### Audit

Verify the "umask" setting is configured correctly in the "/etc/csh.cshrc" file with the following command: Note: If the value of the "umask" parameter is set to "000" "/etc/csh.cshrc" file, the Severity is raised to a CAT I.

```
$ grep umask /etc/csh.cshrc

umask 077
```

If the value for the "umask" parameter is not "077", or the "umask" parameter is missing or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to define default permissions for all authenticated users using the c shell. Add or edit the lines for the "umask" parameter in the "/etc/csh.cshrc" file to "077":

```
umask 077
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-294"></a>

### 1.294 RHEL-09-412065 (Automated)

*PDF pages 477-477*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must define default permissions for all authenticated users in such a way that the user can only read and modify their own files.

```
GROUP ID: V-258074
RULE ID: SV-258074r991590
```

#### Rationale

Setting the most restrictive default permissions ensures that when new accounts are created, they do not have unnecessary access.

#### Audit

Verify RHEL 9 defines default permissions for all authenticated users in such a way that the user can only read and modify their own files with the following command: Note: If the value of the "UMASK" parameter is set to "000" in "/etc/login.defs" file, the Severity is raised to a CAT I.

```
# grep -i umask /etc/login.defs

UMASK 077
```

If the value for the "UMASK" parameter is not "077", or the "UMASK" parameter is missing or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to define default permissions for all authenticated users in such a way that the user can only read and modify their own files. Add or edit the lines for the "UMASK" parameter in the "/etc/login.defs" file to "077":

```
UMASK 077
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-295"></a>

### 1.295 RHEL-09-412070 (Automated)

*PDF pages 478-479*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must define default permissions for the system default profile.

```
GROUP ID: V-258075
RULE ID: SV-258075r991590
```

#### Rationale

The umask controls the default access mode assigned to newly created files. A umask of 077 limits new files to mode 600 or less permissive. Although umask can be represented as a four-digit number, the first digit representing special access modes is typically ignored or required to be "0". This requirement applies to the globally configured system defaults and the local interactive user defaults for each account on the system.

Satisfies: SRG-OS-000480-GPOS-00228, SRG-OS-000480-GPOS-00227

#### Audit

Verify the "umask" setting is configured correctly in the "/etc/profile" file with the following command: Note: If the value of the "umask" parameter is set to "000" "/etc/profile" file, the Severity is raised to a CAT I.

```
$ grep umask /etc/profile

umask 077
```

If the value for the "umask" parameter is not "077", or the "umask" parameter is missing or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to define default permissions for all authenticated users in such a way that the user can only read and modify their own files. Add or edit the lines for the "umask" parameter in the "/etc/profile" file to "077":

```
umask 077
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-296"></a>

### 1.296 RHEL-09-412075 (Automated)

*PDF pages 480-480*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must display the date and time of the last successful account logon upon logon.

```
GROUP ID: V-258076
RULE ID: SV-258076r991589
```

#### Rationale

Users need to be aware of activity that occurs regarding their account. Providing users with information regarding the number of unsuccessful attempts that were made to login to their account allows the user to determine if any unauthorized activity has occurred and gives them an opportunity to notify administrators.

#### Audit

Verify users are provided with feedback on when account accesses last occurred with the following command:

```
$ sudo grep pam_lastlog /etc/pam.d/postlogin

session required pam_lastlog.so showfailed
```

If "pam_lastlog" is missing from "/etc/pam.d/postlogin" file, or the silent option is present, this is a finding.

#### Remediation

Configure RHEL 9 to provide users with feedback on when account accesses last occurred by setting the required configuration options in "/etc/pam.d/postlogin". Add the following line to the top of "/etc/pam.d/postlogin":

```
session required pam_lastlog.so showfailed
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-297"></a>

### 1.297 RHEL-09-412080 (Automated)

*PDF pages 481-481*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must terminate idle user sessions.

```
GROUP ID: V-258077
RULE ID: SV-258077r1014874
```

#### Rationale

Terminating an idle session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended.

#### Audit

Verify that RHEL 9 logs out sessions that are idle for 15 minutes with the following command:

```
$ sudo grep -i ^StopIdleSessionSec /etc/systemd/logind.conf

StopIdleSessionSec=900
```

If "StopIdleSessionSec" is not configured to "900" seconds, this is a finding.

#### Remediation

Configure RHEL 9 to log out idle sessions by editing the /etc/systemd/logind.conf file with the following line:

```
StopIdleSessionSec=900
```

The "logind" service must be restarted for the changes to take effect. To restart the "logind" service, run the following command:

```
$ sudo systemctl restart systemd-logind
```

#### Additional Information

CCI-001133 Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10

- NIST SP 800-53 Revision 4 :: SC-10

- NIST SP 800-53 Revision 5 :: SC-10

- NIST SP 800-53A :: SC-10.1 (ii)

<a id="rec-1-298"></a>

### 1.298 RHEL-09-431010 (Automated)

*PDF pages 482-483*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must use a Linux Security Module configured to enforce limits on system services.

```
GROUP ID: V-258078
RULE ID: SV-258078r958944
```

#### Rationale

Without verification of the security functions, security functions may not operate correctly and the failure may go unnoticed. Security function is defined as the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Security functionality includes, but is not limited to, establishing system accounts, configuring access authorizations (i.e., permissions, privileges), setting events to be audited, and setting intrusion detection parameters.

This requirement applies to operating systems performing security function verification/testing and/or systems and environments that require this functionality.

Satisfies: SRG-OS-000445-GPOS-00199, SRG-OS-000134-GPOS-00068

#### Audit

Ensure that RHEL 9 verifies correct operation of security functions through the use of SELinux with the following command:

```
$ getenforce

Enforcing
```

If SELINUX is not set to "Enforcing", this is a finding. Verify that SELinux is configured to be enforcing at boot.

```
grep "SELINUX=" /etc/selinux/config
# SELINUX= can take one of these three values:
# NOTE: In earlier Fedora kernel builds, SELINUX=disabled would also SELINUX=enforcing
```

If SELINUX line is missing, commented out, or not set to "enforcing", this is a finding.

#### Remediation

Configure RHEL 9 to verify correct operation of security functions. Edit the file "/etc/selinux/config" and add or modify the following line:

```
 SELINUX=enforcing
```

A reboot is required for the changes to take effect.

#### Additional Information

CCI-001084 Isolate security functions from nonsecurity functions.

- NIST SP 800-53 :: SC-3

- NIST SP 800-53 Revision 4 :: SC-3

- NIST SP 800-53 Revision 5 :: SC-3

- NIST SP 800-53A :: SC-3.1 (ii)

CCI-002696 Verify correct operation of organization-defined security functions.

- NIST SP 800-53 Revision 4 :: SI-6 a

- NIST SP 800-53 Revision 5 :: SI-6 a

<a id="rec-1-299"></a>

### 1.299 RHEL-09-431015 (Automated)

*PDF pages 484-484*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enable the SELinux targeted policy.

```
GROUP ID: V-258079
RULE ID: SV-258079r1045159
```

#### Rationale

Setting the SELinux policy to "targeted" or a more specialized policy ensures the system will confine processes that are likely to be targeted for exploitation, such as network or system services.

Note: During the development or debugging of SELinux modules, it is common to temporarily place nonproduction systems in "permissive" mode. In such temporary cases, SELinux policies should be developed, and once work is completed, the system should be reconfigured to "targeted".

#### Audit

Verify the SELINUX on RHEL 9 is using the targeted policy with the following command:

```
$ sestatus | grep "policy name"

Loaded policy name:             targeted
```

If the loaded policy name is not "targeted", this is a finding.

#### Remediation

Configure RHEL 9 to use the targetd SELINUX policy. Edit the file "/etc/selinux/config" and add or modify the following line:

```
 SELINUXTYPE=targeted
```

A reboot is required for the changes to take effect.

#### Additional Information

CCI-002696 Verify correct operation of organization-defined security functions.

- NIST SP 800-53 Revision 4 :: SI-6 a

- NIST SP 800-53 Revision 5 :: SI-6 a

<a id="rec-1-300"></a>

### 1.300 RHEL-09-431016 (Manual)

*PDF pages 485-486*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must elevate the SELinux context when an administrator calls the sudo command.

```
GROUP ID: V-272496
RULE ID: SV-272496r1082184
```

#### Rationale

Without verification of the security functions, security functions may not operate correctly and the failure may go unnoticed. Security function is defined as the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Security functionality includes, but is not limited to, establishing system accounts, configuring access authorizations (i.e., permissions, privileges), setting events to be audited, and setting intrusion detection parameters.

This requirement applies to operating systems performing security function verification/testing and/or systems and environments that require this functionality.

Preventing nonprivileged users from executing privileged functions mitigates the risk that unauthorized individuals or processes may gain unnecessary access to information or privileges.

Privileged functions include, for example, establishing accounts, performing system integrity checks, or administering cryptographic key management activities. Nonprivileged users are individuals who do not possess appropriate authorizations. Circumventing intrusion detection and prevention mechanisms or malicious code protection mechanisms are examples of privileged functions that require protection from nonprivileged users.

#### Audit

Verify that RHEL 9 elevates the SELinux context when an administrator calls the sudo command with the following command: This command must be run as root:

```
# grep -r sysadm_r /etc/sudoers /etc/sudoers.d

%{designated_group_or_user_name} ALL=(ALL) TYPE=sysadm_t ROLE=sysadm_r ALL
```

If conflicting results are returned, this is a finding. If a designated sudoers administrator group or account(s) is not configured to elevate the SELinux type and role to "sysadm_t" and "sysadm_r" with the use of the sudo command, this is a finding.

#### Remediation

Configure RHEL 9 to elevate the SELinux context when an administrator calls the sudo command. Edit a file in the "/etc/sudoers.d" directory with the following command:

```
$ sudo visudo -f /etc/sudoers.d/<customfile>
```

Use the following example to build the in the /etc/sudoers.d directory to allow any administrator belonging to a designated sudoers admin group to elevate their SELinux context with the use of the sudo command:

```
%{designated_group_or_user_name} ALL=(ALL) TYPE=sysadm_t ROLE=sysadm_r ALL
```

Remove any configurations that conflict with the above from the following locations:

```
/etc/sudoers
/etc/sudoers.d/
```

#### Additional Information

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-301"></a>

### 1.301 RHEL-09-431020 (Automated)

*PDF pages 487-488*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must configure SELinux context type to allow the use of a nondefault faillock tally directory.

```
GROUP ID: V-258080
RULE ID: SV-258080r1045162
```

#### Rationale

Not having the correct SELinux context on the faillock directory may lead to unauthorized access to the directory.

#### Audit

Verify the location of the nondefault tally directory for the pam_faillock module with the following command: Note: If the system does not have SELinux enabled and enforcing a targeted policy, or if the pam_faillock module is not configured for use, this requirement is Not Applicable.

```
$ sudo grep -w dir /etc/security/faillock.conf

dir = /var/log/faillock
```

Check the security context type of the nondefault tally directory with the following command:

```
$ ls -Zd /var/log/faillock

unconfined_u:object_r:faillog_t:s0 /var/log/faillock
```

If the security context type of the nondefault tally directory is not "faillog_t", this is a finding.

#### Remediation

Configure RHEL 9 to allow the use of a nondefault faillock tally directory while SELinux enforces a targeted policy. First enable the feature using the following command:

```
$ sudo authselect enable-feature with-faillock
```

Create a nondefault faillock tally directory (if it does not already exist) with the following example:

```
$ sudo mkdir /var/log/faillock
```

Then add/modify the "/etc/security/faillock.conf" file to match the following line:

```
dir = /var/log/faillock
```

Update the /etc/selinux/targeted/contexts/files/file_contexts.local with "faillog_t" context type for the nondefault faillock tally directory with the following command:

```
$ sudo semanage fcontext -a -t faillog_t "/var/log/faillock(/.*)?"
```

Next, update the context type of the nondefault faillock directory/subdirectories and files with the following command:

```
$ sudo restorecon -R -v /var/log/faillock
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

<a id="rec-1-302"></a>

### 1.302 RHEL-09-431025 (Automated)

*PDF pages 489-490*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have policycoreutils package installed.

```
GROUP ID: V-258081
RULE ID: SV-258081r1045164
```

#### Rationale

Without verification of the security functions, security functions may not operate correctly and the failure may go unnoticed. Security function is defined as the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Security functionality includes, but is not limited to, establishing system accounts, configuring access authorizations (i.e., permissions, privileges), setting events to be audited, and setting intrusion detection parameters.

Policycoreutils contains the policy core utilities that are required for basic operation of an SELinux-enabled system. These utilities include load_policy to load SELinux policies, setfile to label filesystems, newrole to switch roles, and run_init to run /etc/init.d scripts in the proper context.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000134-GPOS-00068

#### Audit

Verify RHEL 9 has the policycoreutils package installed with the following command:

```
$ dnf list --installed policycoreutils
```

Example output:

```
policycoreutils.x86_64          3.3-6.el9_0
```

If the "policycoreutils" package is not installed, this is a finding.

#### Remediation

The policycoreutils package can be installed with the following command:

```
$ sudo dnf install policycoreutils
```

#### Additional Information

CCI-001084 Isolate security functions from nonsecurity functions.

- NIST SP 800-53 :: SC-3

- NIST SP 800-53 Revision 4 :: SC-3

- NIST SP 800-53 Revision 5 :: SC-3

- NIST SP 800-53A :: SC-3.1 (ii)

<a id="rec-1-303"></a>

### 1.303 RHEL-09-431030 (Automated)

*PDF pages 491-491*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 policycoreutils-python-utils package must be installed.

```
GROUP ID: V-258082
RULE ID: SV-258082r1045166
```

#### Rationale

The policycoreutils-python-utils package is required to operate and manage an SELinux environment and its policies. It provides utilities such as semanage, audit2allow, audit2why, chcat, and sandbox.

#### Audit

Verify that RHEL 9 policycoreutils-python-utils service package is installed with the following command:

```
$ dnf list --installed policycoreutils-python-utils
```

Example output:

```
policycoreutils-python-utils.noarch          3.3-6.el9_0
```

If the "policycoreutils-python-utils" package is not installed, this is a finding.

#### Remediation

Install the policycoreutils-python-utils service package (if the policycoreutils-python-utils service is not already installed) with the following command:

```
$ sudo dnf install policycoreutils-python-utils
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-304"></a>

### 1.304 RHEL-09-432010 (Automated)

*PDF pages 492-492*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the sudo package installed.

```
GROUP ID: V-258083
RULE ID: SV-258083r1045168
```

#### Rationale

"sudo" is a program designed to allow a system administrator to give limited root privileges to users and log root activity. The basic philosophy is to give as few privileges as possible but still allow system users to get their work done.

#### Audit

Verify that RHEL 9 sudo package is installed with the following command:

```
$ dnf list --installed sudo
```

Example output:

```
sudo.x86_64          1.9.5p2-7.el9
```

If the "sudo" package is not installed, this is a finding.

#### Remediation

The sudo package can be installed with the following command:

```
$ sudo dnf install sudo
```

#### Additional Information

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-305"></a>

### 1.305 RHEL-09-432015 (Automated)

*PDF pages 493-494*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require reauthentication when using the "sudo" command.

```
GROUP ID: V-258084
RULE ID: SV-258084r1050789
```

#### Rationale

Without reauthentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the organization requires the user to reauthenticate when using the "sudo" command.

If the value is set to an integer less than "0", the user's time stamp will not expire and the user will not have to reauthenticate for privileged actions until the user's session is terminated.

#### Audit

Verify RHEL 9 requires reauthentication when using the "sudo" command to elevate privileges with the following command:

```
$ sudo grep -ir 'timestamp_timeout' /etc/sudoers /etc/sudoers.d/

/etc/sudoers:Defaults timestamp_timeout=0
```

If results are returned from more than one file location, this is a finding. If "timestamp_timeout" is set to a negative number, is commented out, or no results are returned, this is a finding.

#### Remediation

Configure RHEL 9 to reauthenticate "sudo" commands after the specified timeout: Add the following line to "/etc/sudoers" or a file in "/etc/sudoers.d":

```
Defaults timestamp_timeout=0
```

#### Additional Information

CCI-004895 Permit users to invoke the trusted communications path for communications between the user and the organization-defined security functions, including at a minimum, authentication and re-authentication.

- NIST SP 800-53 Revision 5 :: SC-11 b

CCI-002038 The organization requires users to reauthenticate upon organization-defined circumstances or situations requiring reauthentication.

- NIST SP 800-53 Revision 4 :: IA-11

<a id="rec-1-306"></a>

### 1.306 RHEL-09-432020 (Manual)

*PDF pages 495-496*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use the invoking user's password for privilege escalation when using "sudo".

```
GROUP ID: V-258085
RULE ID: SV-258085r1045173
```

#### Rationale

If the rootpw, targetpw, or runaspw flags are defined and not disabled, by default the operating system will prompt the invoking user for the "root" user password.

#### Audit

Verify that the sudoers security policy is configured to use the invoking user's password for privilege escalation with the following command:

```
$ sudo egrep -ir '(!rootpw|!targetpw|!runaspw)' /etc/sudoers /etc/sudoers.d/ | grep -v '#'

/etc/sudoers:Defaults !targetpw
/etc/sudoers:Defaults !rootpw
/etc/sudoers:Defaults !runaspw
```

If no results are returned, this is a finding. If results are returned from more than one file location, this is a finding. If "Defaults !targetpw" is not defined, this is a finding. If "Defaults !rootpw" is not defined, this is a finding. If "Defaults !runaspw" is not defined, this is a finding.

#### Remediation

Define the following in the Defaults section of the /etc/sudoers file or a single configuration file in the /etc/sudoers.d/ directory:

```
Defaults !targetpw
Defaults !rootpw
Defaults !runaspw
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-307"></a>

### 1.307 RHEL-09-432025 (Automated)

*PDF pages 497-498*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require users to reauthenticate for privilege escalation.

```
GROUP ID: V-258086
RULE ID: SV-258086r1050789
```

#### Rationale

Without reauthentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical that the user reauthenticate.

Satisfies: SRG-OS-000373-GPOS-00156, SRG-OS-000373-GPOS-00157, SRG-OS-000373-GPOS-00158

#### Audit

Verify that "/etc/sudoers" has no occurrences of "!authenticate" with the following command:

```
$ sudo grep -ir '!authenticate' /etc/sudoers /etc/sudoers.d/
```

If any occurrences of "!authenticate" are returned, this is a finding.

#### Remediation

Configure RHEL 9 to not allow users to execute privileged actions without authenticating. Remove any occurrence of "!authenticate" found in "/etc/sudoers" file or files in the "/etc/sudoers.d" directory.

```
$ sudo sed -i '/\!authenticate/ s/^/# /g' /etc/sudoers /etc/sudoers.d/*
```

#### Additional Information

CCI-004895 Permit users to invoke the trusted communications path for communications between the user and the organization-defined security functions, including at a minimum, authentication and re-authentication.

- NIST SP 800-53 Revision 5 :: SC-11 b

CCI-002038 The organization requires users to reauthenticate upon organization-defined circumstances or situations requiring reauthentication.

- NIST SP 800-53 Revision 4 :: IA-11

<a id="rec-1-308"></a>

### 1.308 RHEL-09-432030 (Automated)

*PDF pages 499-499*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must restrict privilege elevation to authorized personnel.

```
GROUP ID: V-258087
RULE ID: SV-258087r1045177
```

#### Rationale

If the "sudoers" file is not configured correctly, any user defined on the system can initiate privileged actions on the target system.

#### Audit

Verify RHEL 9 restricts privilege elevation to authorized personnel with the following command:

```
$ sudo grep -riw ALL /etc/sudoers /etc/sudoers.d/
```

If the either of the following entries are returned, this is a finding:

```
ALL     ALL=(ALL) ALL
ALL     ALL=(ALL:ALL) ALL
```

#### Remediation

Remove the following entries from the /etc/sudoers file or configuration file under /etc/sudoers.d/:

```
ALL     ALL=(ALL) ALL
ALL     ALL=(ALL:ALL) ALL
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-309"></a>

### 1.309 RHEL-09-432035 (Automated)

*PDF pages 500-501*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must restrict the use of the "su" command.

```
GROUP ID: V-258088
RULE ID: SV-258088r1050789
```

#### Rationale

The "su" program allows to run commands with a substitute user and group ID. It is commonly used to run commands as the root user. Limiting access to such commands is considered a good security practice.

Satisfies: SRG-OS-000373-GPOS-00156, SRG-OS-000312-GPOS-00123

#### Audit

Verify that RHEL 9 requires uses to be members of the "wheel" group with the following command:

```
$ grep pam_wheel /etc/pam.d/su

auth             required        pam_wheel.so use_uid
```

If a line for "pam_wheel.so" does not exist, or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to require users to be in the "wheel" group to run "su" command. In file "/etc/pam.d/su", uncomment the following line: "#auth required pam_wheel.so use_uid"

```
$ sed '/^[[:space:]]*#[[:space:]]*auth[[:space:]]\+required[[:space:]]\+pam_wheel\.so[[:space:]]\+use_uid$/s/^[[:space:]]*#//' -i /etc/pam.d/su
```

If necessary, create a "wheel" group and add administrative users to the group.

#### Additional Information

CCI-004895 Permit users to invoke the trusted communications path for communications between the user and the organization-defined security functions, including at a minimum, authentication and re-authentication.

- NIST SP 800-53 Revision 5 :: SC-11 b

CCI-002165 Enforce organization-defined discretionary access control policies over defined subjects and objects.

- NIST SP 800-53 Revision 4 :: AC-3 (4)

- NIST SP 800-53 Revision 5 :: AC-3 (4)

CCI-002038 The organization requires users to reauthenticate upon organization-defined circumstances or situations requiring reauthentication.

- NIST SP 800-53 Revision 4 :: IA-11

<a id="rec-1-310"></a>

### 1.310 RHEL-09-433010 (Automated)

*PDF pages 502-503*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 fapolicy module must be installed.

```
GROUP ID: V-258089
RULE ID: SV-258089r1045179
```

#### Rationale

The organization must identify authorized software programs and permit execution of authorized software. The process used to identify software programs that are authorized to execute on organizational information systems is commonly referred to as allow listing.

Utilizing an allow list provides a configuration management method for allowing the execution of only authorized software. Using only authorized software decreases risk by limiting the number of potential vulnerabilities. Verification of allow listed software occurs prior to execution or at system startup.

User home directories/folders may contain information of a sensitive nature. Nonprivileged users should coordinate any sharing of information with an SA through shared resources.

RHEL 9 ships with many optional packages. One such package is a file access policy daemon called "fapolicyd". "fapolicyd" is a userspace daemon that determines access rights to files based on attributes of the process and file. It can be used to either blocklist or allow list processes or file access.

Proceed with caution with enforcing the use of this daemon. Improper configuration may render the system nonfunctional. The "fapolicyd" API is not namespace aware and can cause issues when launching or running containers.

Satisfies: SRG-OS-000370-GPOS-00155, SRG-OS-000368-GPOS-00154

#### Audit

Verify that RHEL 9 fapolicyd package is installed with the following command:

```
$ dnf list --installed fapolicyd
```

Example output:

```
fapolicyd.x86_64          1.1-103.el9_0
```

If the "fapolicyd" package is not installed, this is a finding.

#### Remediation

The fapolicyd package can be installed with the following command:

```
$ sudo dnf install fapolicyd
```

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

CCI-001774 Employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs on the system.

- NIST SP 800-53 Revision 4 :: CM-7 (5) (b)

- NIST SP 800-53 Revision 5 :: CM-7 (5) (b)

<a id="rec-1-311"></a>

### 1.311 RHEL-09-433015 (Automated)

*PDF pages 504-505*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 fapolicy module must be enabled.

```
GROUP ID: V-258090
RULE ID: SV-258090r958808
```

#### Rationale

The organization must identify authorized software programs and permit execution of authorized software. The process used to identify software programs that are authorized to execute on organizational information systems is commonly referred to as allowlisting.

Utilizing an allowlist provides a configuration management method for allowing the execution of only authorized software. Using only authorized software decreases risk by limiting the number of potential vulnerabilities. Verification of allowlisted software occurs prior to execution or at system startup.

User home directories/folders may contain information of a sensitive nature. Nonprivileged users should coordinate any sharing of information with an SA through shared resources.

RHEL 9 ships with many optional packages. One such package is a file access policy daemon called "fapolicyd". "fapolicyd" is a userspace daemon that determines access rights to files based on attributes of the process and file. It can be used to either blocklist or allowlist processes or file access.

Proceed with caution with enforcing the use of this daemon. Improper configuration may render the system nonfunctional. The "fapolicyd" API is not namespace aware and can cause issues when launching or running containers.

Satisfies: SRG-OS-000370-GPOS-00155, SRG-OS-000368-GPOS-00154

#### Audit

Verify that RHEL 9 fapolicyd is active with the following command:

```
$ systemctl is-active fapolicyd

active
```

If fapolicyd module is not active, this is a finding.

#### Remediation

Enable the fapolicyd with the following command:

```
$ systemctl enable --now fapolicyd
```

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

CCI-001774 Employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs on the system.

- NIST SP 800-53 Revision 4 :: CM-7 (5) (b)

- NIST SP 800-53 Revision 5 :: CM-7 (5) (b)

<a id="rec-1-312"></a>

### 1.312 RHEL-09-433016 (Manual)

*PDF pages 506-507*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The RHEL 9 fapolicy module must be configured to employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs.

```
GROUP ID: V-270180
RULE ID: SV-270180r1045182
```

#### Rationale

The organization must identify authorized software programs and permit execution of authorized software. The process used to identify software programs that are authorized to execute on organizational information systems is commonly referred to as allow listing.

Using an allow list provides a configuration management method for allowing the execution of only authorized software. Using only authorized software decreases risk by limiting the number of potential vulnerabilities. Verification of allow listed software occurs prior to execution or at system startup.

User home directories/folders may contain information of a sensitive nature. Nonprivileged users should coordinate any sharing of information with an SA through shared resources.

RHEL 9 ships with many optional packages. One such package is a file access policy daemon called "fapolicyd". "fapolicyd" is a userspace daemon that determines access rights to files based on attributes of the process and file. It can be used to either block list or allow list processes or file access.

Proceed with caution with enforcing the use of this daemon. Improper configuration may render the system nonfunctional. The "fapolicyd" API is not namespace aware and can cause issues when launching or running containers.

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000370-GPOS-00155, SRG-OS-000480-GPOS-00232

#### Audit

Verify the RHEL 9 "fapolicyd" employs a deny-all, permit-by-exception policy. Check that "fapolicyd" is in enforcement mode with the following command:

```
$ sudo grep permissive /etc/fapolicyd/fapolicyd.conf

permissive = 0
```

Check that "fapolicyd" employs a deny-all policy on system mounts with the following commands:

```
$ sudo tail /etc/fapolicyd/compiled.rules

allow exe=/usr/bin/python3.7 : ftype=text/x-python
deny_audit perm=any pattern=ld_so : all
deny perm=any all : all
```

If "fapolicyd" is not running in enforcement mode with a deny-all, permit-by-exception policy, this is a finding.

#### Remediation

Configure RHEL 9 to employ a deny-all, permit-by-exception application allow listing policy with "fapolicyd". With the "fapolicyd" installed and enabled, configure the daemon to function in permissive mode until the allow list is built correctly to avoid system lockout. Do this by editing the "/etc/fapolicyd/fapolicyd.conf" file with the following line:

```
permissive = 1
```

Build the allow list in a file within the "/etc/fapolicyd/rules.d" directory, ensuring the last rule is "deny perm=any all : all". Once it is determined the allow list is built correctly, set the "fapolicyd" to enforcing mode by editing the "permissive" line in the /etc/fapolicyd/fapolicyd.conf file.

```
permissive = 0
```

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-313"></a>

### 1.313 RHEL-09-611010 (Automated)

*PDF pages 508-509*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must ensure the password complexity module in the system-auth file is configured for three retries or less.

```
GROUP ID: V-258091
RULE ID: SV-258091r1045185
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. "pwquality" enforces complex password construction configuration and has the ability to limit brute-force attacks on the system.

RHEL 9 uses "pwquality" as a mechanism to enforce password complexity. This is set in both: /etc/pam.d/password-auth /etc/pam.d/system-auth

By limiting the number of attempts to meet the pwquality module complexity requirements before returning with an error, the system will audit abnormal attempts at password changes.

#### Audit

Verify RHEL 9 is configured to limit the "pwquality" retry option to "3". Check for the use of the retry option in the security directory with the following command:

```
$ grep -w retry /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

retry = 3
```

If the value of "retry" is set to "0" or greater than "3", or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to limit the "pwquality" retry option to "3". Add or update the following line in the "/etc/security/pwquality.conf" file or a file in the "/etc/security/pwquality.conf.d/" directory to contain the "retry" parameter:

```
retry = 3
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000192 The information system enforces password complexity by the minimum number of upper case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-314"></a>

### 1.314 RHEL-09-611025 (Automated)

*PDF pages 510-510*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must not allow blank or null passwords.

```
GROUP ID: V-258094
RULE ID: SV-258094r1045187
```

#### Rationale

If an account has an empty password, anyone could log in and run commands with the privileges of that account. Accounts with empty passwords should never be used in operational environments.

#### Audit

Verify that null passwords cannot be used with the following command:

```
$ sudo grep -i nullok /etc/pam.d/system-auth /etc/pam.d/password-auth
```

If output is produced, this is a finding. If the system administrator (SA) can demonstrate that the required configuration is contained in a PAM configuration file included or substacked from the system-auth file, this is not a finding.

#### Remediation

If PAM is managed with authselect, use the following command to remove instances of "nullok":

```
$ sudo authselect enable-feature without-nullok
```

Otherwise, remove any instances of the "nullok" option in the "/etc/pam.d/password-auth" and "/etc/pam.d/system-auth" files to prevent logons with empty passwords. Note: Manual changes to the listed file may be overwritten by the "authselect" program.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-315"></a>

### 1.315 RHEL-09-611030 (Automated)

*PDF pages 511-512*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must configure the use of the pam_faillock.so module in the /etc/pam.d/system-auth file.

```
GROUP ID: V-258095
RULE ID: SV-258095r1045189
```

#### Rationale

If the pam_faillock.so module is not loaded, the system will not correctly lockout accounts to prevent password guessing attacks.

#### Audit

Verify the pam_faillock.so module is present in the "/etc/pam.d/system-auth" file:

```
$ grep pam_faillock.so /etc/pam.d/system-auth

auth required pam_faillock.so preauth
auth required pam_faillock.so authfail
account required pam_faillock.so
```

If the pam_faillock.so module is not present in the "/etc/pam.d/system-auth" file with the "preauth" line listed before pam_unix.so, this is a finding. If the system administrator (SA) can demonstrate that the required configuration is contained in a PAM configuration file included or substacked from the system-auth file, this is not a finding.

#### Remediation

Configure RHEL 9 to include the use of the pam_faillock.so module in the /etc/pam.d/system-auth file. If PAM is managed with authselect, enable the feature with the following command:

```
$ sudo authselect enable-feature with-faillock
```

Otherwise, add/modify the appropriate sections of the "/etc/pam.d/system-auth" file to match the following lines: Note: The "preauth" line must be listed before pam_unix.so.

```
auth required pam_faillock.so preauth
auth required pam_faillock.so authfail
account required pam_faillock.so
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

<a id="rec-1-316"></a>

### 1.316 RHEL-09-611035 (Automated)

*PDF pages 513-514*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must configure the use of the pam_faillock.so module in the /etc/pam.d/password-auth file.

```
GROUP ID: V-258096
RULE ID: SV-258096r1045191
```

#### Rationale

If the pam_faillock.so module is not loaded, the system will not correctly lockout accounts to prevent password guessing attacks.

#### Audit

Verify the pam_faillock.so module is present in the "/etc/pam.d/password-auth" file:

```
$ grep pam_faillock.so /etc/pam.d/password-auth

auth required pam_faillock.so preauth
auth required pam_faillock.so authfail
account required pam_faillock.so
```

If the pam_faillock.so module is not present in the "/etc/pam.d/password-auth" file with the "preauth" line listed before pam_unix.so, this is a finding. If the system administrator (SA) can demonstrate that the required configuration is contained in a PAM configuration file included or substacked from the system-auth file, this is not a finding.

#### Remediation

Configure RHEL 9 to include the use of the pam_faillock.so module in the /etc/pam.d/password-auth file. If PAM is managed with authselect, enable the feature with the following command:

```
$ sudo authselect enable-feature with-faillock
```

Otherwise, add/modify the appropriate sections of the "/etc/pam.d/password-auth" file to match the following lines: Note: The "preauth" line must be listed before pam_unix.so.

```
auth required pam_faillock.so preauth
auth required pam_faillock.so authfail
account required pam_faillock.so
```

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

<a id="rec-1-317"></a>

### 1.317 RHEL-09-611040 (Automated)

*PDF pages 515-516*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must ensure the password complexity module is enabled in the password-auth file.

```
GROUP ID: V-258097
RULE ID: SV-258097r1045193
```

#### Rationale

Enabling PAM password complexity permits enforcement of strong passwords and consequently makes the system less prone to dictionary attacks.

Satisfies: SRG-OS-000069-GPOS-00037, SRG-OS-000070-GPOS-00038, SRG-OS-000480-GPOS-00227

#### Audit

Verify RHEL 9 uses "pwquality" to enforce the password complexity rules in the password-auth file with the following command:

```
$ grep pam_pwquality /etc/pam.d/password-auth

password required pam_pwquality.so
```

If the command does not return a line containing the value "pam_pwquality.so", or the line is commented out, this is a finding. If the system administrator (SA) can demonstrate that the required configuration is contained in a PAM configuration file included or substacked from the system-auth file, this is not a finding.

#### Remediation

Configure RHEL 9 to use "pwquality" to enforce password complexity rules. Add the following line to the "/etc/pam.d/password-auth" file (or modify the line to have the required value):

```
password required pam_pwquality.so
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000192 The information system enforces password complexity by the minimum number of upper case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

CCI-000193 The information system enforces password complexity by the minimum number of lower case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-318"></a>

### 1.318 RHEL-09-611045 (Automated)

*PDF pages 517-517*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must ensure the password complexity module is enabled in the system-auth file.

```
GROUP ID: V-258098
RULE ID: SV-258098r1045195
```

#### Rationale

Enabling PAM password complexity permits enforcement of strong passwords and consequently makes the system less prone to dictionary attacks.

#### Audit

Verify RHEL 9 uses "pwquality" to enforce the password complexity rules in the system-auth file with the following command:

```
$ grep pam_pwquality /etc/pam.d/system-auth

password required pam_pwquality.so
```

If the command does not return a line containing the value "pam_pwquality.so", or the line is commented out, this is a finding. If the system administrator (SA) can demonstrate that the required configuration is contained in a PAM configuration file included or substacked from the system-auth file, this is not a finding.

#### Remediation

Configure RHEL 9 to use "pwquality" to enforce password complexity rules. Add the following line to the "/etc/pam.d/system-auth" file(or modify the line to have the required value):

```
password required pam_pwquality.so
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-319"></a>

### 1.319 RHEL-09-611050 (Automated)

*PDF pages 518-519*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 password-auth must be configured to use a sufficient number of hashing rounds.

```
GROUP ID: V-258099
RULE ID: SV-258099r1045198
```

#### Rationale

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised. Passwords that are encrypted with a weak algorithm are no more protected than if they are kept in plain text.

Using more hashing rounds makes password cracking attacks more difficult.

Satisfies: SRG-OS-000073-GPOS-00041, SRG-OS-000120-GPOS-00061

#### Audit

Verify the number of rounds for the password hashing algorithm is configured with the following command:

```
$ grep rounds /etc/pam.d/password-auth

password sufficient pam_unix.so sha512 rounds=100000
```

If a matching line is not returned or "rounds" is less than "100000", this a finding.

#### Remediation

Configure RHEL 9 to use 100000 hashing rounds for hashing passwords. Add or modify the following line in "/etc/pam.d/password-auth" and set "rounds" to "100000".

```
password sufficient pam_unix.so sha512 rounds=100000
```

Note: Running authselect will overwrite this value unless a custom authselect policy is created.

#### Additional Information

CCI-004062 For password-based authentication, store passwords using an approved salted key derivation function, preferably using a keyed hash.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (d)

CCI-000803 Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7

- NIST SP 800-53 Revision 4 :: IA-7

- NIST SP 800-53 Revision 5 :: IA-7

- NIST SP 800-53A :: IA-7.1

CCI-000196 The information system, for password-based authentication, stores only cryptographically-protected passwords.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-320"></a>

### 1.320 RHEL-09-611055 (Automated)

*PDF pages 520-521*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 system-auth must be configured to use a sufficient number of hashing rounds.

```
GROUP ID: V-258100
RULE ID: SV-258100r1045201
```

#### Rationale

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised. Passwords that are encrypted with a weak algorithm are no more protected than if they are kept in plain text.

Using more hashing rounds makes password cracking attacks more difficult.

Satisfies: SRG-OS-000073-GPOS-00041, SRG-OS-000120-GPOS-00061

#### Audit

Verify the number of rounds for the password hashing algorithm is configured with the following command:

```
$ sudo grep rounds /etc/pam.d/system-auth

password sufficient pam_unix.so sha512 rounds=100000
```

If a matching line is not returned or "rounds" is less than 100000, this a finding.

#### Remediation

Configure RHEL 9 to use 100000 hashing rounds for hashing passwords. Add or modify the following line in "/etc/pam.d/system-auth" and set "rounds" to 100000.

```
password sufficient pam_unix.so sha512 rounds=100000
```

Note: Running authselect will overwrite this value unless a custom authselect policy is created.

#### Additional Information

CCI-004062 For password-based authentication, store passwords using an approved salted key derivation function, preferably using a keyed hash.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (d)

CCI-000803 Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7

- NIST SP 800-53 Revision 4 :: IA-7

- NIST SP 800-53 Revision 5 :: IA-7

- NIST SP 800-53A :: IA-7.1

CCI-000196 The information system, for password-based authentication, stores only cryptographically-protected passwords.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-321"></a>

### 1.321 RHEL-09-611060 (Automated)

*PDF pages 522-524*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enforce password complexity rules for the root account.

```
GROUP ID: V-258101
RULE ID: SV-258101r1045204
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Satisfies: SRG-OS-000072-GPOS-00040, SRG-OS-000071-GPOS-00039, SRG-OS-000070-GPOS-00038, SRG-OS-000266-GPOS-00101, SRG-OS-000078-GPOS-00046, SRG-OS-000480-GPOS-00225, SRG-OS-000069-GPOS-00037

#### Audit

Verify that RHEL 9 enforces password complexity rules for the root account. Check if root user is required to use complex passwords with the following command:

```
$ grep enforce_for_root /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

/etc/security/pwquality.conf:enforce_for_root
```

If "enforce_for_root" is commented or missing, this is a finding.

#### Remediation

Configure RHEL 9 to enforce password complexity on the root account. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "enforce_for_root" parameter:

```
enforce_for_root
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000192 The information system enforces password complexity by the minimum number of upper case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

CCI-000193 The information system enforces password complexity by the minimum number of lower case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

CCI-000194 The information system enforces password complexity by the minimum number of numeric characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

CCI-000195 The information system, for password-based authentication, when new passwords are created, enforces that at least an organization-defined number of characters are changed.

- NIST SP 800-53 :: IA-5 (1) (b)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (b)

- NIST SP 800-53A :: IA-5 (1).1 (v)

CCI-000205 The information system enforces minimum password length.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (i) CCI-001619 The information system enforces password complexity by the minimum number of special characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-322"></a>

### 1.322 RHEL-09-611065 (Automated)

*PDF pages 525-526*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enforce password complexity by requiring that at least one lowercase character be used.

```
GROUP ID: V-258102
RULE ID: SV-258102r1045207
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised. Requiring a minimum number of lowercase characters makes password guessing attacks more difficult by ensuring a larger search space.

#### Audit

Verify that RHEL 9 enforces password complexity by requiring at least one lowercase character. Check the value for "lcredit" with the following command:

```
$ grep lcredit /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

/etc/security/pwquality.conf:lcredit = -1
```

If the value of "lcredit" is a positive number or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enforce password complexity by requiring at least one lowercase character be used by setting the "lcredit" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "lcredit" parameter:

```
lcredit = -1
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000193 The information system enforces password complexity by the minimum number of lower case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-323"></a>

### 1.323 RHEL-09-611070 (Automated)

*PDF pages 527-528*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enforce password complexity by requiring that at least one numeric character be used.

```
GROUP ID: V-258103
RULE ID: SV-258103r1045210
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised. Requiring digits makes password guessing attacks more difficult by ensuring a larger search space.

#### Audit

Verify that RHEL 9 enforces password complexity by requiring at least one numeric character. Check the value for "dcredit" with the following command:

```
$ grep dcredit /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

/etc/security/pwquality.conf:dcredit = -1
```

If the value of "dcredit" is a positive number or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enforce password complexity by requiring at least one numeric character be used by setting the "dcredit" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "dcredit" parameter:

```
dcredit = -1
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

1. NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000194 The information system enforces password complexity by the minimum number of numeric characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-324"></a>

### 1.324 RHEL-09-611075 (Automated)

*PDF pages 529-530*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 passwords for new users or password changes must have a 24 hours minimum password lifetime restriction in /etc/login.defs.

```
GROUP ID: V-258104
RULE ID: SV-258104r1015104
```

#### Rationale

Enforcing a minimum password lifetime helps to prevent repeated password changes to defeat the password reuse or history enforcement requirement. If users are allowed to immediately and continually change their password, then the password could be repeatedly changed in a short period of time to defeat the organization's policy regarding password reuse.

Setting the minimum password age protects against users cycling back to a favorite password after satisfying the password reuse requirement.

#### Audit

Verify RHEL 9 enforces 24 hours as the minimum password lifetime for new user accounts. Check for the value of "PASS_MIN_DAYS" in "/etc/login.defs" with the following command:

```
$ grep -i pass_min_days /etc/login.defs

PASS_MIN_DAYS 1
```

If the "PASS_MIN_DAYS" parameter value is not "1" or greater, or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enforce 24 hours as the minimum password lifetime. Add the following line in "/etc/login.defs" (or modify the line to have the required value):

```
PASS_MIN_DAYS 1
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000198 The information system enforces minimum password lifetime restrictions.

- NIST SP 800-53 :: IA-5 (1) (d)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (d)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-325"></a>

### 1.325 RHEL-09-611080 (Automated)

*PDF pages 531-531*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 passwords must have a 24 hours minimum password lifetime restriction in /etc/shadow.

```
GROUP ID: V-258105
RULE ID: SV-258105r1045212
```

#### Rationale

Enforcing a minimum password lifetime helps to prevent repeated password changes to defeat the password reuse or history enforcement requirement. If users are allowed to immediately and continually change their password, the password could be repeatedly changed in a short period of time to defeat the organization's policy regarding password reuse.

#### Audit

Verify that RHEL 9 has configured the minimum time period between password changes for each user account as one day or greater with the following command:

```
$ sudo awk -F: '$4 < 1 {printf "%s %d\n", $1, $4}' /etc/shadow
```

If any results are returned that are not associated with a system account, this is a finding.

#### Remediation

Configure noncompliant accounts to enforce a 24 hour minimum password lifetime:

```
$ sudo passwd -n 1 [user]
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000198 The information system enforces minimum password lifetime restrictions.

- NIST SP 800-53 :: IA-5 (1) (d)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (d)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-326"></a>

### 1.326 RHEL-09-611085 (Automated)

*PDF pages 532-533*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require users to provide a password for privilege escalation.

```
GROUP ID: V-258106
RULE ID: SV-258106r1050789
```

#### Rationale

Without reauthentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical that the user reauthenticate.

Satisfies: SRG-OS-000373-GPOS-00156, SRG-OS-000373-GPOS-00157, SRG-OS-000373-GPOS-00158

#### Audit

Verify that "/etc/sudoers" has no occurrences of "NOPASSWD" with the following command:

```
$ sudo grep -ri nopasswd /etc/sudoers /etc/sudoers.d/
```

If any occurrences of "NOPASSWD" are returned from the command and have not been documented with the information system security officer (ISSO) as an organizationally defined administrative group using MFA, this is a finding.

#### Remediation

Configure RHEL 9 to not allow users to execute privileged actions without authenticating with a password. Remove any occurrence of "NOPASSWD" found in "/etc/sudoers" file or files in the "/etc/sudoers.d" directory.

```
$ sudo find /etc/sudoers /etc/sudoers.d -type f -exec sed -i '/NOPASSWD/ s/^/# /g' {} \;
```

#### Additional Information

CCI-004895 Permit users to invoke the trusted communications path for communications between the user and the organization-defined security functions, including at a minimum, authentication and re-authentication.

- NIST SP 800-53 Revision 5 :: SC-11 b

CCI-002038 The organization requires users to reauthenticate upon organization-defined circumstances or situations requiring reauthentication.

- NIST SP 800-53 Revision 4 :: IA-11

<a id="rec-1-327"></a>

### 1.327 RHEL-09-611090 (Automated)

*PDF pages 534-535*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 passwords must be created with a minimum of 15 characters.

```
GROUP ID: V-258107
RULE ID: SV-258107r1045218
```

#### Rationale

The shorter the password, the lower the number of possible combinations that need to be tested before the password is compromised.

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password length is one factor of several that helps to determine strength and how long it takes to crack a password. Use of more characters in a password helps to increase exponentially the time and/or resources required to compromise the password.

RHEL 9 uses "pwquality" as a mechanism to enforce password complexity. Configurations are set in the "etc/security/pwquality.conf" file.

The "minlen", sometimes noted as minimum length, acts as a "score" of complexity based on the credit components of the "pwquality" module. By setting the credit components to a negative value, not only will those components be required, but they will not count toward the total "score" of "minlen". This will enable "minlen" to require a 15-character minimum.

The DOD minimum password requirement is 15 characters.

#### Audit

Verify that RHEL 9 enforces a minimum 15-character password length with the following command:

```
$ grep minlen /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

minlen = 15
```

If the command does not return a "minlen" value of "15" or greater, does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enforce a minimum 15-character password length. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "minlen" parameter:

```
minlen = 15
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000205 The information system enforces minimum password length.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (i)

<a id="rec-1-328"></a>

### 1.328 RHEL-09-611100 (Automated)

*PDF pages 536-537*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enforce password complexity by requiring that at least one special character be used.

```
GROUP ID: V-258109
RULE ID: SV-258109r1045220
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised. RHEL 9 utilizes "pwquality" as a mechanism to enforce password complexity. Note that to require special characters without degrading the "minlen" value, the credit value must be expressed as a negative number in "/etc/security/pwquality.conf".

#### Audit

Verify that RHEL 9 enforces password complexity by requiring at least one special character with the following command:

```
$ sudo grep ocredit /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

ocredit = -1
```

If the value of "ocredit" is a positive number or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enforce password complexity by requiring at least one special character be used by setting the "ocredit" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "ocredit" parameter:

```
ocredit = -1
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-001619 The information system enforces password complexity by the minimum number of special characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-329"></a>

### 1.329 RHEL-09-611105 (Automated)

*PDF pages 538-538*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent the use of dictionary words for passwords.

```
GROUP ID: V-258110
RULE ID: SV-258110r1045223
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. If RHEL 9 allows the user to select passwords based on dictionary words, this increases the chances of password compromise by increasing the opportunity for successful guesses, and brute-force attacks.

#### Audit

Verify RHEL 9 prevents the use of dictionary words for passwords with the following command:

```
$ grep dictcheck /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

/etc/security/pwquality.conf:dictcheck = 1
```

If "dictcheck" does not have a value other than "0", or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to prevent the use of dictionary words for passwords. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "dictcheck" parameter:

```
dictcheck=1
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-330"></a>

### 1.330 RHEL-09-611110 (Automated)

*PDF pages 539-540*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enforce password complexity by requiring that at least one uppercase character be used.

```
GROUP ID: V-258111
RULE ID: SV-258111r1045226
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised. Requiring a minimum number of uppercase characters makes password guessing attacks more difficult by ensuring a larger search space.

#### Audit

Verify that RHEL 9 enforces password complexity by requiring that at least one uppercase character be used. Check the value for "ucredit" with the following command:

```
$ grep ucredit /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

ucredit = -1
```

If the value of "ucredit" is a positive number or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enforce password complexity by requiring that at least one uppercase character be used by setting the "ucredit" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "ucredit" parameter:

```
ucredit = -1
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000192 The information system enforces password complexity by the minimum number of upper case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-331"></a>

### 1.331 RHEL-09-611115 (Automated)

*PDF pages 541-542*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require the change of at least eight characters when passwords are changed.

```
GROUP ID: V-258112
RULE ID: SV-258112r1045229
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised. Requiring a minimum number of different characters during password changes ensures that newly changed passwords will not resemble previously compromised ones. Note that passwords changed on compromised systems will still be compromised.

#### Audit

Verify that RHEL 9 requires the change of at least eight of the total number of characters when passwords are changed.

```
$ grep difok /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

difok = 8
```

If the value of "difok" is set to less than "8", or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to require the change of at least eight of the total number of characters when passwords are changed by setting the "difok" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "difok" parameter:

```
difok = 8
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h) CCI-000195 The information system, for password-based authentication, when new passwords are created, enforces that at least an organization-defined number of characters are changed.

- NIST SP 800-53 :: IA-5 (1) (b)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (b)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-332"></a>

### 1.332 RHEL-09-611120 (Automated)

*PDF pages 543-544*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require the maximum number of repeating characters of the same character class be limited to four when passwords are changed.

```
GROUP ID: V-258113
RULE ID: SV-258113r1045232
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex a password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Verify that RHEL 9 requires that passwords can have a maximum of four repeating characters of the same character class.

```
$ grep maxclassrepeat /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

maxclassrepeat = 4
```

If the value of "maxclassrepeat" is set to "0", more than "4", or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to require the change of the number of repeating characters of the same character class when passwords are changed by setting the "maxclassrepeat" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "maxclassrepeat" parameter:

```
maxclassrepeat = 4
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000195 The information system, for password-based authentication, when new passwords are created, enforces that at least an organization-defined number of characters are changed.

- NIST SP 800-53 :: IA-5 (1) (b)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (b)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-333"></a>

### 1.333 RHEL-09-611125 (Automated)

*PDF pages 545-546*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require the maximum number of repeating characters be limited to three when passwords are changed.

```
GROUP ID: V-258114
RULE ID: SV-258114r1045235
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex a password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Verify that RHEL 9 requires that passwords can have a maximum of three of the same consecutive character.

```
$ grep maxrepeat /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

maxrepeat = 3
```

If the value of "maxrepeat" is set to more than "3", or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to require the change of the number of repeating consecutive characters when passwords are changed by setting the "maxrepeat" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "maxrepeat" parameter:

```
maxrepeat = 3
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000195 The information system, for password-based authentication, when new passwords are created, enforces that at least an organization-defined number of characters are changed.

- NIST SP 800-53 :: IA-5 (1) (b)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (b)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-334"></a>

### 1.334 RHEL-09-611130 (Automated)

*PDF pages 547-548*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require the change of at least four character classes when passwords are changed.

```
GROUP ID: V-258115
RULE ID: SV-258115r1045238
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex a password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Verify that RHEL 9 requires passwords to contain at least four character classes.

```
$ grep minclass /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf

minclass = 4
```

If the value of "minclass" is set to less than "4", or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to require the change of at least four character classes when passwords are changed by setting the "minclass" option. Add or update the following line in the "/etc/security/pwquality.conf" file or a configuration file in the "/etc/security/pwquality.conf.d/" directory to contain the "minclass" parameter:

```
minclass = 4
```

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000195 The information system, for password-based authentication, when new passwords are created, enforces that at least an organization-defined number of characters are changed.

- NIST SP 800-53 :: IA-5 (1) (b)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (b)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-335"></a>

### 1.335 RHEL-09-611135 (Automated)

*PDF pages 549-550*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured so that user and group account administration utilities are configured to store only encrypted representations of passwords.

```
GROUP ID: V-258116
RULE ID: SV-258116r1045240
```

#### Rationale

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised. Passwords that are encrypted with a weak algorithm are no more protected than if they are kept in plain text.

This setting ensures user and group account administration utilities are configured to store only encrypted representations of passwords. Additionally, the "crypt_style" configuration option ensures the use of a strong hashing algorithm that makes password cracking attacks more difficult.

#### Audit

Verify the user and group account administration utilities are configured to store only encrypted representations of passwords with the following command:

```
$ grep crypt_style /etc/libuser.conf

crypt_style = sha512
```

If the "crypt_style" variable is not set to "sha512", is not in the defaults section, is commented out, or does not exist, this is a finding.

#### Remediation

Configure RHEL 9 to use the SHA-512 algorithm for password hashing. Add or change the following line in the "[defaults]" section of "/etc/libuser.conf" file:

```
crypt_style = sha512
```

#### Additional Information

CCI-004062 For password-based authentication, store passwords using an approved salted key derivation function, preferably using a keyed hash.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (d)

CCI-000196 The information system, for password-based authentication, stores only cryptographically-protected passwords.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-336"></a>

### 1.336 RHEL-09-611140 (Automated)

*PDF pages 551-552*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to use the shadow file to store only encrypted representations of passwords.

```
GROUP ID: V-258117
RULE ID: SV-258117r1015116
```

#### Rationale

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised. Passwords that are encrypted with a weak algorithm are no more protected than if they are kept in plain text.

This setting ensures user and group account administration utilities are configured to store only encrypted representations of passwords. Additionally, the "crypt_style" configuration option ensures the use of a strong hashing algorithm that makes password cracking attacks more difficult.

#### Audit

Verify the system's shadow file is configured to store only encrypted representations of passwords with a hash value of SHA512 with the following command:

```
# grep -i encrypt_method /etc/login.defs

ENCRYPT_METHOD SHA512
```

If "ENCRYPT_METHOD" does not have a value of "SHA512", or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to store only SHA512 encrypted representations of passwords. Add or update the following line in the "/etc/login.defs" file:

```
ENCRYPT_METHOD SHA512
```

#### Additional Information

CCI-004062 For password-based authentication, store passwords using an approved salted key derivation function, preferably using a keyed hash.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (d)

CCI-000196 The information system, for password-based authentication, stores only cryptographically-protected passwords.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-337"></a>

### 1.337 RHEL-09-611145 (Automated)

*PDF pages 553-553*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not be configured to bypass password requirements for privilege escalation.

```
GROUP ID: V-258118
RULE ID: SV-258118r1050789
```

#### Rationale

Without reauthentication, users may access resources or perform tasks for which they do not have authorization. When operating systems provide the capability to escalate a functional capability, it is critical the user reauthenticate.

Satisfies: SRG-OS-000373-GPOS-00156, SRG-OS-000373-GPOS-00157, SRG-OS-000373-GPOS-00158

#### Audit

Verify the operating system is not configured to bypass password requirements for privilege escalation with the following command:

```
$ sudo grep pam_succeed_if /etc/pam.d/sudo
```

If any occurrences of "pam_succeed_if" are returned, this is a finding.

#### Remediation

Configure the operating system to require users to supply a password for privilege escalation. Remove any occurrences of " pam_succeed_if " in the "/etc/pam.d/sudo" file.

#### Additional Information

CCI-004895 Permit users to invoke the trusted communications path for communications between the user and the organization-defined security functions, including at a minimum, authentication and re-authentication.

- NIST SP 800-53 Revision 5 :: SC-11 b

CCI-002038 The organization requires users to reauthenticate upon organization-defined circumstances or situations requiring reauthentication.

- NIST SP 800-53 Revision 4 :: IA-11

<a id="rec-1-338"></a>

### 1.338 RHEL-09-611155 (Automated)

*PDF pages 554-554*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have accounts configured with blank or null passwords.

```
GROUP ID: V-258120
RULE ID: SV-258120r991589
```

#### Rationale

If an account has an empty password, anyone could log in and run commands with the privileges of that account. Accounts with empty passwords should never be used in operational environments.

#### Audit

Verify that null or blank passwords cannot be used with the following command:

```
$ sudo awk -F: '!$2 {print $1}' /etc/shadow
```

If the command returns any results, this is a finding.

#### Remediation

Configure all accounts on RHEL 9 to have a password or lock the account with the following commands: Perform a password reset:

```
$ sudo passwd [username]
```

To lock an account:

```
$ sudo passwd -l [username]
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-339"></a>

### 1.339 RHEL-09-611160 (Manual)

*PDF pages 555-557*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use the common access card (CAC) smart card driver.

```
GROUP ID: V-258121
RULE ID: SV-258121r1045243
```

#### Rationale

Smart card login provides two-factor authentication stronger than that provided by a username and password combination. Smart cards leverage public key infrastructure to provide and verify credentials. Configuring the smart card driver in use by the organization helps to prevent users from using unauthorized smart cards.

Satisfies: SRG-OS-000104-GPOS-00051, SRG-OS-000106-GPOS-00053, SRG-OS-000107-GPOS-00054, SRG-OS-000109-GPOS-00056, SRG-OS-000108-GPOS-00055, SRG-OS-000112-GPOS-00057, SRG-OS-000113-GPOS-00058

#### Audit

Verify that RHEL loads the CAC driver with the following command:

```
$ sudo opensc-tool --get-conf-entry app:default:card_driver cac

cac
```

If "cac" is not listed as a card driver, or no line is returned for "card_drivers", this is a finding.

#### Remediation

Configure RHEL 9 to load the CAC driver.

```
$ sudo opensc-tool --set-conf-entry app:default:card_driver:cac
```

Restart the pcscd service to apply the changes:

```
$ sudo systemctl restart pcscd
```

#### Additional Information

CCI-000764 Uniquely identify and authenticate organizational users and associate that unique identification with processes acting on behalf of those users.

- NIST SP 800-53 :: IA-2

- NIST SP 800-53 Revision 4 :: IA-2

- NIST SP 800-53 Revision 5 :: IA-2

- NIST SP 800-53A :: IA-2.1

CCI-000766 Implement multifactor authentication for network access to non-privileged accounts.

- NIST SP 800-53 :: IA-2 (2)

- NIST SP 800-53 Revision 4 :: IA-2 (2)

- NIST SP 800-53 Revision 5 :: IA-2 (2)

- NIST SP 800-53A :: IA-2 (2).1

CCI-000765 Implement multifactor authentication for network access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)

- NIST SP 800-53 Revision 4 :: IA-2 (1)

- NIST SP 800-53 Revision 5 :: IA-2 (1)

- NIST SP 800-53A :: IA-2 (1).1

CCI-004045 Require users to be individually authenticated before granting access to the shared accounts or resources.

- NIST SP 800-53 Revision 5 :: IA-2 (5)

CCI-001941 Implement replay-resistant authentication mechanisms for access to privileged accounts and/or non-privileged accounts.

- NIST SP 800-53 Revision 4 :: IA-2 (8)

- NIST SP 800-53 Revision 5 :: IA-2 (8)

CCI-000767 The information system implements multifactor authentication for local access to privileged accounts.

- NIST SP 800-53 :: IA-2 (3)

- NIST SP 800-53 Revision 4 :: IA-2 (3)

- NIST SP 800-53A :: IA-2 (3).1 CCI-000768 The information system implements multifactor authentication for local access to non-privileged accounts.

- NIST SP 800-53 :: IA-2 (4)

- NIST SP 800-53 Revision 4 :: IA-2 (4)

- NIST SP 800-53A :: IA-2 (4).1

CCI-000770 The organization requires individuals to be authenticated with an individual authenticator when a group authenticator is employed.

- NIST SP 800-53 :: IA-2 (5) (b)

- NIST SP 800-53 Revision 4 :: IA-2 (5)

- NIST SP 800-53A :: IA-2 (5).2 (ii)

CCI-001942 The information system implements replay-resistant authentication mechanisms for network access to non-privileged accounts.

- NIST SP 800-53 Revision 4 :: IA-2 (9)

<a id="rec-1-340"></a>

### 1.340 RHEL-09-611165 (Automated)

*PDF pages 558-559*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enable certificate based smart card authentication.

```
GROUP ID: V-258122
RULE ID: SV-258122r1045246
```

#### Rationale

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased. Multifactor authentication requires using two or more factors to achieve authentication. A privileged account is defined as an information system account with authorizations of a privileged user. The DOD Common Access Card (CAC) with DOD-approved PKI is an example of multifactor authentication.

Satisfies: SRG-OS-000375-GPOS-00160, SRG-OS-000105-GPOS-00052

#### Audit

Note: If the system administrator (SA) demonstrates the use of an approved alternate multifactor authentication method, this requirement is Not Applicable. To verify that RHEL 9 has smart cards enabled in System Security Services Daemon (SSSD), run the following command:

```
$ sudo grep -ir pam_cert_auth /etc/sssd/sssd.conf /etc/sssd/conf.d/

pam_cert_auth = True
```

If "pam_cert_auth" is not set to "True", the line is commented out, or the line is missing, this is a finding.

#### Remediation

Edit the file "/etc/sssd/sssd.conf" or a configuration file in "/etc/sssd/conf.d" and add or edit the following line:

```
pam_cert_auth = True
```

#### Additional Information

CCI-000765 Implement multifactor authentication for network access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)

- NIST SP 800-53 Revision 4 :: IA-2 (1)

- NIST SP 800-53 Revision 5 :: IA-2 (1)

- NIST SP 800-53A :: IA-2 (1).1

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-004047 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that the device meets organization-defined strength of mechanism requirements.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (b)

CCI-001948 The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 4 :: IA-2 (11)

<a id="rec-1-341"></a>

### 1.341 RHEL-09-611170 (Automated)

*PDF pages 560-561*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must implement certificate status checking for multifactor authentication.

```
GROUP ID: V-258123
RULE ID: SV-258123r1045248
```

#### Rationale

Using an authentication device, such as a DOD common access card (CAC) or token that is separate from the information system, ensures that even if the information system is compromised, credentials stored on the authentication device will not be affected.

Multifactor solutions that require devices separate from information systems gaining access include, for example, hardware tokens providing time-based or challenge-response authenticators and smart cards such as the U.S. Government Personal Identity Verification (PIV) card and the DOD CAC.

RHEL 9 includes multiple options for configuring certificate status checking, but for this requirement focuses on the System Security Services Daemon (SSSD). By default, SSSD performs Online Certificate Status Protocol (OCSP) checking and certificate verification using a sha256 digest function.

Satisfies: SRG-OS-000375-GPOS-00160, SRG-OS-000377-GPOS-00162

#### Audit

Note: If the system administrator (SA) demonstrates the use of an approved alternate multifactor authentication method, this requirement is Not Applicable. Verify the operating system implements Online Certificate Status Protocol (OCSP) and is using the proper digest value on the system with the following command:

```
$ sudo grep -ir certificate_verification /etc/sssd/sssd.conf /etc/sssd/conf.d/ | grep -v "^#"

certificate_verification = ocsp_dgst=sha512
```

If the certificate_verification line is missing from the [sssd] section, or is missing "ocsp_dgst=sha512", ask the administrator to indicate what type of multifactor authentication is being used and how the system implements certificate status checking. If there is no evidence of certificate status checking being used, this is a finding.

#### Remediation

Configure RHEL 9 to implement certificate status checking for multifactor authentication. Review the "/etc/sssd/conf.d/certificate_verification.conf" file to determine if the system is configured to prevent OCSP or certificate verification. Add the following line to the "/etc/sssd/conf.d/certificate_verification.conf" file:

```
certificate_verification = ocsp_dgst=sha512
```

Set the correct ownership and permissions on the "/etc/sssd/conf.d/certificate_verification.conf" file by running these commands:

```
$ sudo chown root:root "/etc/sssd/conf.d/certificate_verification.conf"
$ sudo chmod 600 "/etc/sssd/conf.d/certificate_verification.conf"
```

The "sssd" service must be restarted for the changes to take effect. To restart the "sssd" service, run the following command:

```
$ sudo systemctl restart sssd.service
```

#### Additional Information

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-001954 Electronically verifies Personal Identity Verification-compliant credentials.

- NIST SP 800-53 Revision 4 :: IA-2 (12)

- NIST SP 800-53 Revision 5 :: IA-2 (12)

CCI-001948 The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 4 :: IA-2 (11)

<a id="rec-1-342"></a>

### 1.342 RHEL-09-611175 (Automated)

*PDF pages 562-562*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the pcsc-lite package installed.

```
GROUP ID: V-258124
RULE ID: SV-258124r1045250
```

#### Rationale

The pcsc-lite package must be installed if it is to be available for multifactor authentication using smart cards.

#### Audit

Note: If the system administrator (SA) demonstrates the use of an approved alternate multifactor authentication method, this requirement is Not Applicable. Verify that RHEL 9 has the pcsc-lite package installed with the following command:

```
$ dnf list --installed pcsc-lite
```

Example output:

```
pcsc-lite.x86_64          1.9.4-1.el9
```

If the "pcsc-lite" package is not installed, this is a finding.

#### Remediation

The pcsc-lite package can be installed with the following command:

```
$ sudo dnf install pcsc-lite
```

#### Additional Information

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-001948 The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 4 :: IA-2 (11)

<a id="rec-1-343"></a>

### 1.343 RHEL-09-611180 (Automated)

*PDF pages 563-563*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The pcscd service on RHEL 9 must be active.

```
GROUP ID: V-258125
RULE ID: SV-258125r1045253
```

#### Rationale

The information system ensures that even if the information system is compromised, that compromise will not affect credentials stored on the authentication device.

The daemon program for pcsc-lite and the MuscleCard framework is pcscd. It is a resource manager that coordinates communications with smart card readers and smart cards and cryptographic tokens that are connected to the system.

#### Audit

Verify that the "pcscd" socket is active with the following command:

```
$ systemctl is-active pcscd.socket

active
```

If the pcscd socket is not active, this is a finding.

#### Remediation

To enable the pcscd socket, run the following command:

```
$ sudo systemctl enable --now pcscd.socket
```

#### Additional Information

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-001948 The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 4 :: IA-2 (11)

<a id="rec-1-344"></a>

### 1.344 RHEL-09-611185 (Automated)

*PDF pages 564-565*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the opensc package installed.

```
GROUP ID: V-258126
RULE ID: SV-258126r1045255
```

#### Rationale

The use of PIV credentials facilitates standardization and reduces the risk of unauthorized access.

The DOD has mandated the use of the common access card (CAC) to support identity management and personal authentication for systems covered under Homeland Security Presidential Directive (HSPD) 12, as well as making the CAC a primary component of layered protection for national security systems.

Satisfies: SRG-OS-000375-GPOS-00160, SRG-OS-000376-GPOS-00161

#### Audit

Verify that RHEL 9 has the opensc package installed with the following command:

```
$ dnf list --installed opensc
```

Example output:

```
opensc.x86_64          0.22.0-2.el9
```

If the "opensc" package is not installed, this is a finding.

#### Remediation

The opensc package can be installed with the following command:

```
$ sudo dnf install opensc
```

#### Additional Information

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-001953 Accepts Personal Identity Verification-compliant credentials.

- NIST SP 800-53 Revision 4 :: IA-2 (12)

- NIST SP 800-53 Revision 5 :: IA-2 (12)

CCI-001948 The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 4 :: IA-2 (11)

<a id="rec-1-345"></a>

### 1.345 RHEL-09-611190 (Manual)

*PDF pages 566-567*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9, for PKI-based authentication, must enforce authorized access to the corresponding private key.

```
GROUP ID: V-258127
RULE ID: SV-258127r958450
```

#### Rationale

If the private key is discovered, an attacker can use the key to authenticate as an authorized user and gain access to the network infrastructure.

The cornerstone of the PKI is the private key used to encrypt or digitally sign information.

If the private key is stolen, this will lead to the compromise of the authentication and nonrepudiation gained through PKI because the attacker can use the private key to digitally sign documents and pretend to be the authorized user.

Both the holders of a digital certificate and the issuing authority must protect the computers, storage devices, or whatever they use to keep the private keys.

#### Audit

Verify the SSH private key files have a passcode. For each private key stored on the system, use the following command:

```
$ sudo ssh-keygen -y -f /path/to/file
```

If the contents of the key are displayed, this is a finding.

#### Remediation

Create a new private and public key pair that utilizes a passcode with the following command:

```
$ sudo ssh-keygen -n [passphrase]
```

#### Additional Information

CCI-000186 For public key-based authentication, enforce authorized access to the corresponding private key.

- NIST SP 800-53 :: IA-5 (2)

- NIST SP 800-53 Revision 4 :: IA-5 (2) (b)

- NIST SP 800-53 Revision 5 :: IA-5 (2) (a) (1)

- NIST SP 800-53A :: IA-5 (2).1

<a id="rec-1-346"></a>

### 1.346 RHEL-09-611195 (Automated)

*PDF pages 568-569*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require authentication to access emergency mode.

```
GROUP ID: V-258128
RULE ID: SV-258128r958472
```

#### Rationale

To mitigate the risk of unauthorized access to sensitive information by entities that have been issued certificates by DOD-approved PKIs, all DOD systems (e.g., web servers and web portals) must be properly configured to incorporate access control methods that do not rely solely on the possession of a certificate for access. Successful authentication must not automatically give an entity access to an asset or security boundary. Authorization procedures and controls must be implemented to ensure each authenticated entity also has a validated and current authorization. Authorization is the process of determining whether an entity, once authenticated, is permitted to access a specific asset. Information systems use access control policies and enforcement mechanisms to implement this requirement.

This requirement prevents attackers with physical access from trivially bypassing security on the machine and gaining root access. Such accesses are further prevented by configuring the bootloader password.

#### Audit

Verify that RHEL 9 requires authentication for emergency mode with the following command:

```
$ grep sulogin /usr/lib/systemd/system/emergency.service

ExecStart=-/usr/lib/systemd/systemd-sulogin-shell emergency
```

If this line is not returned, or is commented out, this is a finding. If the output is different, this is a finding.

#### Remediation

Configure RHEL 9 to require authentication for emergency mode. Add or modify the following line in the "/usr/lib/systemd/system/emergency.service" file:

```
ExecStart=-/usr/lib/systemd/systemd-sulogin-shell emergency
```

#### Additional Information

CCI-000213 Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3

- NIST SP 800-53 Revision 4 :: AC-3

- NIST SP 800-53 Revision 5 :: AC-3

- NIST SP 800-53A :: AC-3.1

<a id="rec-1-347"></a>

### 1.347 RHEL-09-611200 (Automated)

*PDF pages 570-571*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require authentication to access single-user mode.

```
GROUP ID: V-258129
RULE ID: SV-258129r958472
```

#### Rationale

To mitigate the risk of unauthorized access to sensitive information by entities that have been issued certificates by DOD-approved PKIs, all DOD systems (e.g., web servers and web portals) must be properly configured to incorporate access control methods that do not rely solely on the possession of a certificate for access. Successful authentication must not automatically give an entity access to an asset or security boundary. Authorization procedures and controls must be implemented to ensure each authenticated entity also has a validated and current authorization. Authorization is the process of determining whether an entity, once authenticated, is permitted to access a specific asset. Information systems use access control policies and enforcement mechanisms to implement this requirement.

This requirement prevents attackers with physical access from trivially bypassing security on the machine and gaining root access. Such accesses are further prevented by configuring the bootloader password.

#### Audit

Verify that RHEL 9 requires authentication for single-user mode with the following command:

```
$ grep sulogin /usr/lib/systemd/system/rescue.service

ExecStart=-/usr/lib/systemd/systemd-sulogin-shell rescue
```

If this line is not returned, or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to require authentication for single-user mode. Add or modify the following line in the "/usr/lib/systemd/system/rescue.service" file:

```
ExecStart=-/usr/lib/systemd/systemd-sulogin-shell rescue
```

#### Additional Information

CCI-000213 Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3

- NIST SP 800-53 Revision 4 :: AC-3

- NIST SP 800-53 Revision 5 :: AC-3

- NIST SP 800-53A :: AC-3.1

<a id="rec-1-348"></a>

### 1.348 RHEL-09-631010 (Manual)

*PDF pages 572-574*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9, for PKI-based authentication, must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor.

```
GROUP ID: V-258131
RULE ID: SV-258131r1015125
```

#### Rationale

Without path validation, an informed trust decision by the relying party cannot be made when presented with any certificate not already explicitly trusted.

A trust anchor is an authoritative entity represented via a public key and associated data. It is used in the context of public key infrastructures, X.509 digital certificates, and DNSSEC.

When there is a chain of trust, usually the top entity to be trusted becomes the trust anchor; it can be, for example, a certification authority (CA). A certification path starts with the subject certificate and proceeds through a number of intermediate certificates up to a trusted root certificate, typically issued by a trusted CA.

This requirement verifies that a certification path to an accepted trust anchor is used for certificate validation and that the path includes status information. Path validation is necessary for a relying party to make an informed trust decision when presented with any certificate not already explicitly trusted. Status information for certification paths includes certificate revocation lists or online certificate status protocol responses. Validation of the certificate status information is out of scope for this requirement.

Satisfies: SRG-OS-000066-GPOS-00034, SRG-OS-000384-GPOS-00167

#### Audit

Verify RHEL 9 for PKI-based authentication has valid certificates by constructing a certification path (which includes status information) to an accepted trust anchor. Check that the system has a valid DOD root CA installed with the following command:

```
$ sudo openssl x509 -text -in /etc/sssd/pki/sssd_auth_ca_db.pem
```

Example output:

```
Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number: 1 (0x1)
        Signature Algorithm: sha256WithRSAEncryption
        Issuer: C = US, O = U.S. Government, OU = DoD, OU = PKI, CN = DoD Root CA 3
        Validity
        Not Before: Mar 20 18:46:41 2012 GMT
        Not After: Dec 30 18:46:41 2029 GMT
        Subject: C = US, O = U.S. Government, OU = DoD, OU = PKI, CN = DoD Root CA 3
        Subject Public Key Info:
            Public Key Algorithm: rsaEncryption
```

If the root CA file is not a DOD-issued certificate with a valid date and installed in the "/etc/sssd/pki/sssd_auth_ca_db.pem" location, this is a finding.

#### Remediation

Configure RHEL 9, for PKI-based authentication, to validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor. Obtain a valid copy of the DOD root CA file from the PKI CA certificate bundle from cyber.mil and copy the DoD_PKE_CA_chain.pem into the following file:

```
/etc/sssd/pki/sssd_auth_ca_db.pem
```

#### Additional Information

CCI-000185 For public key-based authentication, validate certificates by constructing and verifying a certification path to an accepted trust anchor including checking certificate status information.

- NIST SP 800-53 :: IA-5 (2)

- NIST SP 800-53 Revision 4 :: IA-5 (2) (a)

- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (1)

- NIST SP 800-53A :: IA-5 (2).1

CCI-004068 For public key-based authentication, implement a local cache of revocation data to support path discovery and validation.

- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (2)

CCI-001991 The information system, for PKI-based authentication, implements a local cache of revocation data to support path discovery and validation in case of inability to access revocation information via the network.

- NIST SP 800-53 Revision 4 :: IA-5 (2) (d)

<a id="rec-1-349"></a>

### 1.349 RHEL-09-631015 (Manual)

*PDF pages 575-576*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must map the authenticated identity to the user or group account for PKI-based authentication.

```
GROUP ID: V-258132
RULE ID: SV-258132r1045260
```

#### Rationale

Without mapping the certificate used to authenticate to the user account, the ability to determine the identity of the individual user or group will not be available for forensic analysis.

#### Audit

Verify the certificate of the user or group is mapped to the corresponding user or group in the "sssd.conf" file with the following command:

```
$ sudo find /etc/sssd/sssd.conf /etc/sssd/conf.d/ -type f -exec cat {} \;

[certmap/testing.test/rule_name]
matchrule =<SAN>.*EDIPI@mil
maprule = (userCertificate;binary={cert!bin})
domains = testing.test
```

If the certmap section does not exist, ask the system administrator (SA) to indicate how certificates are mapped to accounts. If there is no evidence of certificate mapping, this is a finding.

#### Remediation

Configure RHEL 9 to map the authenticated identity to the user or group account by adding or modifying the certmap section of the "/etc/sssd/sssd.conf" file based on the following example:

```
[certmap/testing.test/rule_name]
matchrule = .*EDIPI@mil
maprule = (userCertificate;binary={cert!bin})
domains = testing.test
```

The "sssd" service must be restarted for the changes to take effect. To restart the "sssd" service, run the following command:

```
$ sudo systemctl restart sssd.service
```

#### Additional Information

CCI-000187 For public key-based authentication, map the authenticated identity to the account of the individual or group.

- NIST SP 800-53 :: IA-5 (2)

- NIST SP 800-53 Revision 4 :: IA-5 (2) (c)

- NIST SP 800-53 Revision 5 :: IA-5 (2) (a) (2)

- NIST SP 800-53A :: IA-5 (2).1

<a id="rec-1-350"></a>

### 1.350 RHEL-09-631020 (Manual)

*PDF pages 577-578*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prohibit the use of cached authenticators after one day.

```
GROUP ID: V-258133
RULE ID: SV-258133r1045263
```

#### Rationale

If cached authentication information is out-of-date, the validity of the authentication information may be questionable.

#### Audit

Verify that the System Security Services Daemon (SSSD) prohibits the use of cached authentications after one day. Note: Cached authentication settings should be configured even if smart card authentication is not used on the system. Check that SSSD allows cached authentications with the following command:

```
$ sudo grep -ir cache_credentials /etc/sssd/sssd.conf /etc/sssd/conf.d/

cache_credentials = true
```

If "cache_credentials" is set to "false" or missing from the configuration file, this is not a finding and no further checks are required. If "cache_credentials" is set to "true", check that SSSD prohibits the use of cached authentications after one day with the following command:

```
$ sudo grep -ir offline_credentials_expiration /etc/sssd/sssd.conf /etc/sssd/conf.d/

offline_credentials_expiration = 1
```

If "offline_credentials_expiration" is not set to a value of "1", this is a finding.

#### Remediation

Configure the SSSD to prohibit the use of cached authentications after one day. Edit the file "/etc/sssd/sssd.conf" or a configuration file in "/etc/sssd/conf.d" and add or edit the following line just below the line [pam]:

```
offline_credentials_expiration = 1
```

#### Additional Information

CCI-002007 Prohibit the use of cached authenticators after an organization-defined time period.

- NIST SP 800-53 Revision 4 :: IA-5 (13)

- NIST SP 800-53 Revision 5 :: IA-5 (13)

<a id="rec-1-351"></a>

### 1.351 RHEL-09-651010 (Automated)

*PDF pages 579-581*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the AIDE package installed.

```
GROUP ID: V-258134
RULE ID: SV-258134r1045265
```

#### Rationale

Without verification of the security functions, security functions may not operate correctly, and the failure may go unnoticed. Security function is defined as the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Security functionality includes, but is not limited to, establishing system accounts, configuring access authorizations (i.e., permissions, privileges), setting events to be audited, and setting intrusion detection parameters.

Satisfies: SRG-OS-000363-GPOS-00150, SRG-OS-000445-GPOS-00199

#### Audit

Verify that RHEL 9 has the Advanced Intrusion Detection Environment (AIDE) package installed with the following command:

```
$ dnf list --installed aide
```

Example output:

```
aide.x86_64          0.16.100.el9
```

If AIDE is not installed, ask the system administrator (SA) how file integrity checks are performed on the system. If there is no application installed to perform integrity checks, this is a finding. If AIDE is installed, check if it has been initialized with the following command:

```
$ sudo /usr/sbin/aide --check
```

If the output is "Couldn't open file /var/lib/aide/aide.db.gz for reading", this is a finding.

#### Remediation

Install AIDE, initialize it, and perform a manual check. Install AIDE:

```
$ sudo dnf install aide
```

Initialize AIDE:

```
$ sudo /usr/sbin/aide --init
```

Example output:

```
Start timestamp: 2023-06-05 10:09:04 -0600 (AIDE 0.16)
AIDE initialized database at /var/lib/aide/aide.db.new.gz

Number of entries:      86833

---------------------------------------------------
The attributes of the (uncompressed) database(s): ---------------------------------------------------

/var/lib/aide/aide.db.new.gz
  MD5      : coZUtPHhoFoeD7+k54fUvQ==
  SHA1     : DVpOEMWJwo0uPgrKZAygIUgSxeM=
  SHA256   : EQiZH0XNEk001tcDmJa+5STFEjDb4MPE
             TGdBJ/uvZKc=
  SHA512   : 86KUqw++PZhoPK0SZvT3zuFq9yu9nnPP
             toei0nENVELJ1LPurjoMlRig6q69VR8l
             +44EwO9eYyy9nnbzQsfG1g==

End timestamp: 2023-06-05 10:09:57 -0600 (run time: 0m 53s)
```

The new database will need to be renamed to be read by AIDE:

```
$ sudo mv /var/lib/aide/aide.db.new.gz /var/lib/aide/aide.db.gz
```

Perform a manual check:

```
$ sudo /usr/sbin/aide --check
```

Example output:

```
2023-06-05 10:16:08 -0600 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

...
```

#### Additional Information

CCI-001744 Implement organization-defined security responses automatically if baseline configurations are changed in an unauthorized manner.

- NIST SP 800-53 Revision 4 :: CM-3 (5)

- NIST SP 800-53 Revision 5 :: CM-3 (5)

CCI-002696 Verify correct operation of organization-defined security functions.

- NIST SP 800-53 Revision 4 :: SI-6 a

- NIST SP 800-53 Revision 5 :: SI-6 a

<a id="rec-1-352"></a>

### 1.352 RHEL-09-651015 (Automated)

*PDF pages 582-584*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must routinely check the baseline configuration for unauthorized changes and notify the system administrator when anomalies in the operation of any security functions are discovered.

```
GROUP ID: V-258135
RULE ID: SV-258135r1045267
```

#### Rationale

Unauthorized changes to the baseline configuration could make the system vulnerable to various attacks or allow unauthorized access to the operating system. Changes to operating system configurations can have unintended side effects, some of which may be relevant to security.

Detecting such changes and providing an automated response can help avoid unintended, negative consequences that could ultimately affect the security state of the operating system. The operating system's information management officer (IMO)/information system security officer (ISSO) and system administrators (SAs) must be notified via email and/or monitoring system trap when there is an unauthorized modification of a configuration item.

Notifications provided by information systems include messages to local computer consoles, and/or hardware indications, such as lights.

This capability must take into account operational requirements for availability for selecting an appropriate response. The organization may choose to shut down or restart the information system upon security function anomaly detection.

Satisfies: SRG-OS-000363-GPOS-00150, SRG-OS-000446-GPOS-00200, SRG-OS-000447-GPOS-00201

#### Audit

Verify that RHEL 9 routinely executes a file integrity scan for changes to the system baseline. The command used in the example will use a daily occurrence. Check the cron directories for scripts controlling the execution and notification of results of the file integrity application. For example, if AIDE is installed on the system, use the following commands:

```
$ sudo ls -al /etc/cron.* | grep aide

-rwxr-xr-x 1 root root 29 Nov 22 2015 aide

$ sudo grep aide /etc/crontab /var/spool/cron/root

/etc/crontab: 30 04 * * * root usr/sbin/aide
/var/spool/cron/root: 30 04 * * * root usr/sbin/aide

$ sudo more /etc/cron.daily/aide

#!/bin/bash
/usr/sbin/aide --check | /bin/mail -s "$HOSTNAME - Daily aide integrity check run" root@sysname.mil
```

If the file integrity application does not exist, a script file controlling the execution of the file integrity application does not exist, or the file integrity application does not notify designated personnel of changes, this is a finding.

#### Remediation

Configure the file integrity tool to run automatically on the system at least weekly and to notify designated personnel if baseline configurations are changed in an unauthorized manner. The AIDE tool can be configured to email designated personnel with the use of the cron system. The following example output is generic. It will set cron to run AIDE daily and to send email at the completion of the analysis

```
$ sudo more /etc/cron.daily/aide

#!/bin/bash
/usr/sbin/aide --check | /bin/mail -s "$HOSTNAME - Daily aide integrity check run" root@sysname.mil
```

#### Additional Information

CCI-001744 Implement organization-defined security responses automatically if baseline configurations are changed in an unauthorized manner.

- NIST SP 800-53 Revision 4 :: CM-3 (5)

- NIST SP 800-53 Revision 5 :: CM-3 (5)

CCI-002699 Perform verification of the correct operation of organization-defined security functions: when the system is in an organization-defined transitional state; upon command by a user with appropriate privileges; and/or on an organization-defined frequency.

- NIST SP 800-53 Revision 4 :: SI-6 b

- NIST SP 800-53 Revision 5 :: SI-6 b

CCI-002702 Shut the system down, restart the system, and/or initiate organization-defined alternative action(s) when anomalies in the operation of the organization-defined security functions are discovered.

- NIST SP 800-53 Revision 4 :: SI-6 d

- NIST SP 800-53 Revision 5 :: SI-6 d

<a id="rec-1-353"></a>

### 1.353 RHEL-09-651020 (Manual)

*PDF pages 585-586*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use a file integrity tool that is configured to use FIPS 140-3-approved cryptographic hashes for validating file contents and directories.

```
GROUP ID: V-258136
RULE ID: SV-258136r1045270
```

#### Rationale

RHEL 9 installation media ships with an optional file integrity tool called Advanced Intrusion Detection Environment (AIDE). AIDE is highly configurable at install time. This requirement assumes the "aide.conf" file is under the "/etc" directory.

File integrity tools use cryptographic hashes for verifying file contents and directories have not been altered. These hashes must be FIPS 140-3-approved cryptographic hashes.

#### Audit

Verify that AIDE is configured to use FIPS 140-3 file hashing with the following command:

```
$ sudo grep sha512 /etc/aide.conf

All=p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
```

If the "sha512" rule is not being used on all uncommented selection lines in the "/etc/aide.conf" file, or another file integrity tool is not using FIPS 140-3-approved cryptographic hashes for validating file contents and directories, this is a finding.

#### Remediation

Configure the file integrity tool to use FIPS 140-3 cryptographic hashes for validating file and directory contents. If AIDE is installed, ensure the "sha512" rule is present on all uncommented file and directory selection lists. Exclude any log files, or files expected to change frequently, to reduce unnecessary notifications.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-354"></a>

### 1.354 RHEL-09-651025 (Automated)

*PDF pages 587-589*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use cryptographic mechanisms to protect the integrity of audit tools.

```
GROUP ID: V-258137
RULE ID: SV-258137r1045272
```

#### Rationale

Protecting the integrity of the tools used for auditing purposes is a critical step toward ensuring the integrity of audit information. Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

Audit tools include, but are not limited to, vendor-provided and open-source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

It is not uncommon for attackers to replace the audit tools or inject code into the existing tools to provide the capability to hide or erase system activity from the audit logs.

To address this risk, audit tools must be cryptographically signed to provide the capability to identify when the audit tools have been modified, manipulated, or replaced. An example is a checksum hash of the file or files.

Satisfies: SRG-OS-000256-GPOS-00097, SRG-OS-000257-GPOS-00098, SRG-OS-000258-GPOS-00099, SRG-OS-000278-GPOS-00108

#### Audit

Check that AIDE is properly configured to protect the integrity of the audit tools with the following command:

```
$ sudo grep /usr/bin/au /etc/aide.conf

/usr/sbin/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/autrace p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

If AIDE is not installed, ask the system administrator (SA) how file integrity checks are performed on the system. If any of the audit tools listed above do not have a corresponding line, ask the SA to indicate what cryptographic mechanisms are being used to protect the integrity of the audit tools. If there is no evidence of integrity protection, this is a finding.

#### Remediation

Add or update the following lines to "/etc/aide.conf", to protect the integrity of the audit tools.

```
/usr/sbin/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/autrace p+i+n+u+g+s+b+acl+xattrs+sha512
/usr/sbin/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

#### Additional Information

CCI-001493 Protect audit tools from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-001494 Protect audit tools from unauthorized modification.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9

- NIST SP 800-53A :: AU-9.1

CCI-001495 Protect audit tools from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9

- NIST SP 800-53A :: AU-9.1

CCI-001496 Implement cryptographic mechanisms to protect the integrity of audit tools.

- NIST SP 800-53 :: AU-9 (3)

- NIST SP 800-53 Revision 4 :: AU-9 (3)

- NIST SP 800-53 Revision 5 :: AU-9 (3)

- NIST SP 800-53A :: AU-9 (3).1

<a id="rec-1-355"></a>

### 1.355 RHEL-09-651030 (Manual)

*PDF pages 590-590*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must be configured so that the file integrity tool verifies Access Control Lists (ACLs).

```
GROUP ID: V-258138
RULE ID: SV-258138r1045274
```

#### Rationale

RHEL 9 installation media ships with an optional file integrity tool called Advanced Intrusion Detection Environment (AIDE). AIDE is highly configurable at install time. This requirement assumes the "aide.conf" file is under the "/etc" directory.

ACLs can provide permissions beyond those permitted through the file mode and must be verified by the file integrity tools.

#### Audit

Verify that AIDE is verifying ACLs with the following command:

```
$ sudo grep acl /etc/aide.conf

All= p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
```

If the "acl" rule is not being used on all uncommented selection lines in the "/etc/aide.conf" file, or ACLs are not being checked by another file integrity tool, this is a finding.

#### Remediation

Configure the file integrity tool to check file and directory ACLs. If AIDE is installed, ensure the "acl" rule is present on all uncommented file and directory selection lists.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-356"></a>

### 1.356 RHEL-09-651035 (Manual)

*PDF pages 591-591*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must be configured so that the file integrity tool verifies extended attributes.

```
GROUP ID: V-258139
RULE ID: SV-258139r1045276
```

#### Rationale

RHEL 9 installation media ships with an optional file integrity tool called Advanced Intrusion Detection Environment (AIDE). AIDE is highly configurable at install time. This requirement assumes the "aide.conf" file is under the "/etc" directory.

Extended attributes in file systems are used to contain arbitrary data and file metadata with security implications.

#### Audit

Verify that AIDE is configured to verify extended attributes with the following command:

```
$ sudo grep xattrs /etc/aide.conf

All= p+i+n+u+g+s+m+S+sha512+acl+xattrs+selinux
```

If the "xattrs" rule is not being used on all uncommented selection lines in the "/etc/aide.conf" file, or extended attributes are not being checked by another file integrity tool, this is a finding.

#### Remediation

Configure the file integrity tool to check file and directory extended attributes. If AIDE is installed, ensure the "xattrs" rule is present on all uncommented file and directory selection lists.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-357"></a>

### 1.357 RHEL-09-652010 (Automated)

*PDF pages 592-593*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the rsyslog package installed.

```
GROUP ID: V-258140
RULE ID: SV-258140r1045278
```

#### Rationale

rsyslogd is a system utility providing support for message logging. Support for both internet and Unix domain sockets enables this utility to support both local and remote logging. Couple this utility with "gnutls" (which is a secure communications library implementing the SSL, TLS, and DTLS protocols), to create a method to securely encrypt and offload auditing.

Satisfies: SRG-OS-000479-GPOS-00224, SRG-OS-000051-GPOS-00024, SRG-OS-000480-GPOS-00227

#### Audit

Verify that RHEL 9 has the rsyslogd package installed with the following command:

```
$ dnf list --installed rsyslog
```

Example output:

```
rsyslog.x86_64          8.2102.0-101.el9_0.1
```

If the "rsyslogd" package is not installed, this is a finding.

#### Remediation

The rsyslogd package can be installed with the following command:

```
$ sudo dnf install rsyslogd
```

#### Additional Information

CCI-000154 Provide the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 :: AU-6 (4)

- NIST SP 800-53 Revision 4 :: AU-6 (4)

- NIST SP 800-53 Revision 5 :: AU-6 (4)

- NIST SP 800-53A :: AU-6 (4).1

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-358"></a>

### 1.358 RHEL-09-652015 (Automated)

*PDF pages 594-594*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the packages required for encrypting offloaded audit logs installed.

```
GROUP ID: V-258141
RULE ID: SV-258141r1045280
```

#### Rationale

The rsyslog-gnutls package provides Transport Layer Security (TLS) support for the rsyslog daemon, which enables secure remote logging.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000120-GPOS-00061

#### Audit

Verify that RHEL 9 has the rsyslog-gnutls package installed with the following command:

```
$ dnf list --installed rsyslog-gnutls
```

Example output:

```
rsyslog-gnutls.x86_64          8.2102.0-101.el9_0.1
```

If the "rsyslog-gnutls" package is not installed, this is a finding.

#### Remediation

The rsyslog-gnutls package can be installed with the following command:

```
$ sudo dnf install rsyslog-gnutls
```

#### Additional Information

CCI-000803 Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7

- NIST SP 800-53 Revision 4 :: IA-7

- NIST SP 800-53 Revision 5 :: IA-7

- NIST SP 800-53A :: IA-7.1

<a id="rec-1-359"></a>

### 1.359 RHEL-09-652020 (Automated)

*PDF pages 595-595*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The rsyslog service on RHEL 9 must be active.

```
GROUP ID: V-258142
RULE ID: SV-258142r991589
```

#### Rationale

The "rsyslog" service must be running to provide logging services, which are essential to system administration.

#### Audit

Verify that "rsyslog" is active with the following command:

```
$ systemctl is-active rsyslog

active
```

If the rsyslog service is not active, this is a finding.

#### Remediation

To enable the rsyslog service, run the following command:

```
$ sudo systemctl enable --now rsyslog
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-360"></a>

### 1.360 RHEL-09-652025 (Manual)

*PDF pages 596-598*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured so that the rsyslog daemon does not accept log messages from other servers unless the server is being used for log aggregation.

```
GROUP ID: V-258143
RULE ID: SV-258143r1045283
```

#### Rationale

Unintentionally running a rsyslog server accepting remote messages puts the system at increased risk. Malicious rsyslog messages sent to the server could exploit vulnerabilities in the server software itself, could introduce misleading information into the system's logs, or could fill the system's storage leading to a denial of service.

If the system is intended to be a log aggregation server, its use must be documented with the information system security officer (ISSO).

#### Audit

Verify that RHEL 9 is not configured to receive remote logs using rsyslog with the following commands:

```
$ grep -i modload /etc/rsyslog.conf /etc/rsyslog.d/*

$ModLoad imtcp
$ModLoad imrelp
$ModLoad imudp

$ grep -i 'load="imtcp"' /etc/rsyslog.conf /etc/rsyslog.d/*

$ grep -i 'load="imrelp"' /etc/rsyslog.conf /etc/rsyslog.d/*

$ grep -i serverrun /etc/rsyslog.conf /etc/rsyslog.d/*

$InputTCPServerRun 514
$InputRELPServerRun 514
$InputUDPServerRun 514

$ grep -i 'port="\S*"' /etc/rsyslog.conf /etc/rsyslog.d/*

/etc/rsyslog.conf:#input(type="imudp" port="514") /etc/rsyslog.conf:#input(type="imtcp" port="514") /etc/rsyslog.conf:#Target="remote_host" Port="XXX" Protocol="tcp")
```

If any uncommented lines are returned by the commands, rsyslog is configured to receive remote messages, and this is a finding. Note: An error about no files or directories from the above commands may be returned. This is not a finding. If any modules are being loaded in the "/etc/rsyslog.conf" file or in the "/etc/rsyslog.d" subdirectories, ask to see the documentation for the system being used for log aggregation. If the documentation does not exist or does not specify the server as a log aggregation system, this is a finding.

#### Remediation

Configure RHEL 9 to not receive remote logs using rsyslog. Remove the lines in /etc/rsyslog.conf and any files in the /etc/rsyslog.d directory that match any of the following:

```
module(load="imtcp")
module(load="imudp")
module(load="imrelp")
input(type="imudp" port="514")
input(type="imtcp" port="514")
input(type="imrelp" port="514")
```

The rsyslog daemon must be restarted for the changes to take effect:

```
$ sudo systemctl restart rsyslog.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-361"></a>

### 1.361 RHEL-09-652030 (Automated)

*PDF pages 599-599*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 remote access methods must be monitored.

```
GROUP ID: V-258144
RULE ID: SV-258144r1045286
```

#### Rationale

Logging remote access methods can be used to trace the decrease in the risks associated with remote user access management. It can also be used to spot cyberattacks and ensure ongoing compliance with organizational policies surrounding the use of remote access methods.

#### Audit

Verify that RHEL 9 monitors all remote access methods. Check that remote access methods are being logged by running the following command:

```
$ grep -rE '(auth.\*|authpriv.\*|daemon.\*)' /etc/rsyslog.conf /etc/rsyslog.d/

/etc/rsyslog.conf:authpriv.*
```

If "auth.", "authpriv." or "daemon.*" are not configured to be logged, this is a finding.

#### Remediation

Add or update the following lines to the "/etc/rsyslog.conf" file or a file in "/etc/rsyslog.d":

```
auth.*;authpriv.*;daemon.* /var/log/secure
```

The "rsyslog" service must be restarted for the changes to take effect with the following command:

```
$ sudo systemctl restart rsyslog.service
```

#### Additional Information

CCI-000067 Employ automated mechanisms to monitor remote access methods.

- NIST SP 800-53 :: AC-17 (1)

- NIST SP 800-53 Revision 4 :: AC-17 (1)

- NIST SP 800-53 Revision 5 :: AC-17 (1)

- NIST SP 800-53A :: AC-17 (1).1

<a id="rec-1-362"></a>

### 1.362 RHEL-09-652040 (Automated)

*PDF pages 600-601*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must authenticate the remote logging server for offloading audit logs via rsyslog.

```
GROUP ID: V-258146
RULE ID: SV-258146r1045288
```

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Offloading is a common process in information systems with limited audit storage capacity.

RHEL 9 installation media provides "rsyslogd", a system utility providing support for message logging. Support for both internet and Unix domain sockets enables this utility to support both local and remote logging. Coupling this utility with "gnutls" (a secure communications library implementing the SSL, TLS and DTLS protocols) creates a method to securely encrypt and offload auditing.

"Rsyslog" supported authentication modes include: anon - anonymous authentication x509/fingerprint - certificate fingerprint authentication x509/certvalid - certificate validation only x509/name - certificate validation and subject name authentication

Satisfies: SRG-OS-000342-GPOS-00133, SRG-OS-000479-GPOS-00224

#### Audit

Verify RHEL 9 authenticates the remote logging server for offloading audit logs with the following command:

```
$ grep -i 'StreamDriver[\.]*AuthMode' /etc/rsyslog.conf /etc/rsyslog.d/*.conf

/etc/rsyslog.conf:$ActionSendStreamDriverAuthMode x509/name
```

If the variable name "StreamDriverAuthMode" is present in an omfwd statement block, this is not a finding. However, if the "StreamDriverAuthMode" variable is in a module block, this is a finding. If the value of the "$ActionSendStreamDriverAuthMode or StreamDriver.AuthMode" option is not set to "x509/name" or the line is commented out, ask the system administrator (SA) to indicate how the audit logs are offloaded to a different system or media. If there is no evidence that the transfer of the audit logs being offloaded to another system or media is encrypted, this is a finding.

#### Remediation

Configure RHEL 9 to authenticate the remote logging server for offloading audit logs by setting the following option in "/etc/rsyslog.conf" or "/etc/rsyslog.d/[customfile].conf":

```
$ActionSendStreamDriverAuthMode x509/name
```

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-363"></a>

### 1.363 RHEL-09-652045 (Automated)

*PDF pages 602-603*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must encrypt the transfer of audit records offloaded onto a different system or media from the system being audited via rsyslog.

```
GROUP ID: V-258147
RULE ID: SV-258147r1045290
```

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Offloading is a common process in information systems with limited audit storage capacity.

RHEL 9 installation media provides "rsyslogd", a system utility providing support for message logging. Support for both internet and Unix domain sockets enables this utility to support both local and remote logging. Coupling this utility with "gnutls" (a secure communications library implementing the SSL, TLS and DTLS protocols) creates a method to securely encrypt and offload auditing.

"Rsyslog" supported authentication modes include: anon - anonymous authentication x509/fingerprint - certificate fingerprint authentication x509/certvalid - certificate validation only x509/name - certificate validation and subject name authentication

Satisfies: SRG-OS-000342-GPOS-00133, SRG-OS-000479-GPOS-00224

#### Audit

Verify RHEL 9 encrypts audit records offloaded onto a different system or media from the system being audited via rsyslog with the following command:

```
$ grep -i 'StreamDriver[\.]*Mode' /etc/rsyslog.conf /etc/rsyslog.d/*.conf

/etc/rsyslog.conf:$ActionSendStreamDriverMode 1
```

If the value of the "$ActionSendStreamDriverMode or StreamDriver.Mode" option is not set to "1" or the line is commented out, this is a finding. If the variable name "StreamDriverAuthMode" is present in an omfwd statement block, this is not a finding. However, if the "StreamDriverAuthMode" variable is in a module block, this is a finding.

#### Remediation

Configure RHEL 9 to encrypt offloaded audit records via rsyslog by setting the following options in "/etc/rsyslog.conf" or "/etc/rsyslog.d/[customfile].conf":

```
$ActionSendStreamDriverMode 1
```

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-364"></a>

### 1.364 RHEL-09-652050 (Automated)

*PDF pages 604-605*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must encrypt via the gtls driver the transfer of audit records offloaded onto a different system or media from the system being audited via rsyslog.

```
GROUP ID: V-258148
RULE ID: SV-258148r1045292
```

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Offloading is a common process in information systems with limited audit storage capacity.

RHEL 9 installation media provides "rsyslogd", a system utility providing support for message logging. Support for both internet and Unix domain sockets enables this utility to support both local and remote logging. Coupling this utility with "gnutls" (a secure communications library implementing the SSL, TLS and DTLS protocols) creates a method to securely encrypt and offload auditing.

Satisfies: SRG-OS-000342-GPOS-00133, SRG-OS-000479-GPOS-00224

#### Audit

Verify RHEL 9 uses the gtls driver to encrypt audit records offloaded onto a different system or media from the system being audited with the following command:

```
$ grep -Ei 'DefaultNetStreamDriver\b|StreamDriver.Name' /etc/rsyslog.conf /etc/rsyslog.d/*.conf

/etc/rsyslog.conf:$DefaultNetstreamDriver gtls
```

If the value of the "$DefaultNetstreamDriver or StreamDriver" option is not set to "gtls" or the line is commented out, this is a finding. If the variable name "StreamDriver" is present in an omfwd statement block, this is not a finding. However, if the "StreamDriver" variable is in a module block, this is a finding.

#### Remediation

Configure RHEL 9 to use the gtls driver to encrypt offloaded audit records by setting the following options in "/etc/rsyslog.conf" or "/etc/rsyslog.d/[customfile].conf":

```
$DefaultNetstreamDriver gtls
```

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-365"></a>

### 1.365 RHEL-09-652055 (Manual)

*PDF pages 606-607*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to forward audit records via TCP to a different system or media from the system being audited via rsyslog.

```
GROUP ID: V-258149
RULE ID: SV-258149r1045294
```

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Offloading is a common process in information systems with limited audit storage capacity.

RHEL 9 installation media provides "rsyslogd", a system utility providing support for message logging. Support for both internet and Unix domain sockets enables this utility to support both local and remote logging. Coupling this utility with "gnutls" (a secure communications library implementing the SSL, TLS and DTLS protocols) creates a method to securely encrypt and offload auditing.

Rsyslog provides three ways to forward message: the traditional UDP transport, which is extremely lossy but standard; the plain TCP based transport, which loses messages only during certain situations but is widely available; and the RELP transport, which does not lose messages but is currently available only as part of the rsyslogd 3.15.0 and above.

Examples of each configuration: UDP . @remotesystemname TCP . @@remotesystemname RELP . :omrelp:remotesystemname:2514 Note that a port number was given as there is no standard port for RELP.

Satisfies: SRG-OS-000479-GPOS-00224, SRG-OS-000480-GPOS-00227, SRG-OS-000342-GPOS-00133

#### Audit

Verify that RHEL 9 audit system offloads audit records onto a different system or media from the system being audited via rsyslog using TCP with the following command:

```
$ grep -i 'type="omfwd"' /etc/rsyslog.conf /etc/rsyslog.d/*.conf

*.* action(type="omfwd" target="[remoteloggingserver]" protocol="tcp" port="[port]"
```

If a remote server is not configured, or the line is commented out, ask the system administrator (SA) to indicate how the audit logs are offloaded to a different system or media. If there is no evidence that the audit logs are being offloaded to another system or media, this is a finding.

#### Remediation

Configure RHEL 9 to offload audit records onto a different system or media from the system being audited via TCP using rsyslog by specifying the remote logging server in "/etc/rsyslog.conf"" or "/etc/rsyslog.d/[customfile].conf" with the name or IP address of the log aggregation server.

```
*.* @@[remoteloggingserver]:[port]"
```

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-366"></a>

### 1.366 RHEL-09-652060 (Automated)

*PDF pages 608-609*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use cron logging.

```
GROUP ID: V-258150
RULE ID: SV-258150r1045296
```

#### Rationale

Cron logging can be used to trace the successful or unsuccessful execution of cron jobs. It can also be used to spot intrusions into the use of the cron facility by unauthorized and malicious users.

#### Audit

Verify that "rsyslog" is configured to log cron events with the following command: Note: If another logging package is used, substitute the utility configuration file for "/etc/rsyslog.conf" or "/etc/rsyslog.d/*.conf" files.

```
$ grep -s cron /etc/rsyslog.conf /etc/rsyslog.d/*.conf

/etc/rsyslog.conf:*.info;mail.none;authpriv.none;cron.none /var/log/messages /etc/rsyslog.conf:cron.* /var/log/cron
```

If the command does not return a response, check for cron logging all facilities with the following command:

```
$ logger -p local0.info "Test message for all facilities."
```

Check the logs for the test message with:

```
$ sudo tail /var/log/messages
```

If "rsyslog" is not logging messages for the cron facility or all facilities, this is a finding.

#### Remediation

Configure "rsyslog" to log all cron messages by adding or updating the following line to "/etc/rsyslog.conf" or a configuration file in the /etc/rsyslog.d/ directory:

```
cron.* /var/log/cron
```

The rsyslog daemon must be restarted for the changes to take effect:

```
$ sudo systemctl restart rsyslog.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-367"></a>

### 1.367 RHEL-09-653010 (Automated)

*PDF pages 610-615*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit package must be installed.

```
GROUP ID: V-258151
RULE ID: SV-258151r1045298
```

#### Rationale

Without establishing what type of events occurred, the source of events, where events occurred, and the outcome of events, it would be difficult to establish, correlate, and investigate the events leading up to an outage or attack.

Audit record content that may be necessary to satisfy this requirement includes, for example, time stamps, source and destination addresses, user/process identifiers, event descriptions, success/fail indications, filenames involved, and access control or flow control rules invoked.

Associating event types with detected events in audit logs provides a means of investigating an attack, recognizing resource utilization or capacity thresholds, or identifying an improperly configured RHEL 9 system.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000038-GPOS-00016, SRG-OS-000039-GPOS-00017, SRG-OS-000040-GPOS-00018, SRG-OS-000041-GPOS-00019, SRG-OS-000042-GPOS-00021, SRG-OS-000051-GPOS-00024, SRG-OS-000054-GPOS-00025, SRG-OS-000122-GPOS-00063, SRG-OS-000254-GPOS-00095, SRG-OS-000255-GPOS-00096, SRG-OS-000337-GPOS-00129, SRG-OS-000348-GPOS-00136, SRG-OS-000349-GPOS-00137, SRG-OS-000350-GPOS-00138, SRG-OS-000351-GPOS-00139, SRG-OS-000352-GPOS-00140, SRG-OS-000353-GPOS-00141, SRG-OS-000354-GPOS-00142, SRG-OS-000358-GPOS-00145, SRG-OS-000365-GPOS-00152, SRG-OS-000392-GPOS-00172, SRG-OS-000475-GPOS-00220, SRG-OS-000055-GPOS-00026

#### Audit

Verify that the RHEL 9 audit service package is installed. Check that the audit service package is installed with the following command:

```
$ dnf list --installed audit
```

Example output:

```
audit-3.0.7-101.el9_0.2.x86_64
```

If the "audit" package is not installed, this is a finding.

#### Remediation

Install the audit service package (if the audit service is not already installed) with the following command:

```
$ sudo dnf install audit
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000131 Ensure that audit records containing information that establishes when the event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 b

- NIST SP 800-53A :: AU-3.1

CCI-000132 Ensure that audit records containing information that establishes where the event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 c

- NIST SP 800-53A :: AU-3.1

CCI-000133 Ensure that audit records containing information that establishes the source of the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 d

- NIST SP 800-53A :: AU-3.1

CCI-000134 Ensure that audit records containing information that establishes the outcome of the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 e

- NIST SP 800-53A :: AU-3.1 CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000154 Provide the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 :: AU-6 (4)

- NIST SP 800-53 Revision 4 :: AU-6 (4)

- NIST SP 800-53 Revision 5 :: AU-6 (4)

- NIST SP 800-53A :: AU-6 (4).1

CCI-000158 Provide the capability to process, sort, and search audit records for events of interest based on organization-defined audit fields within audit records.

- NIST SP 800-53 :: AU-7 (1)

- NIST SP 800-53 Revision 4 :: AU-7 (1)

- NIST SP 800-53 Revision 5 :: AU-7 (1)

- NIST SP 800-53A :: AU-7 (1).1

CCI-000159 Use internal system clocks to generate time stamps for audit records.

- NIST SP 800-53 :: AU-8

- NIST SP 800-53 Revision 4 :: AU-8 a

- NIST SP 800-53 Revision 5 :: AU-8 a

- NIST SP 800-53A :: AU-8.1

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii) CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-001464 Initiates session audits automatically at system start-up.

- NIST SP 800-53 :: AU-14 (1)

- NIST SP 800-53 Revision 4 :: AU-14 (1)

- NIST SP 800-53 Revision 5 :: AU-14 (1)

- NIST SP 800-53A :: AU-14 (1).1

CCI-001487 Ensure that audit records containing information that establishes the identity of any individuals, subjects, or objects/entities associated with the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 f

- NIST SP 800-53A :: AU-3.1

CCI-003938 Automatically generate audit records of the enforcement actions.

- NIST SP 800-53 Revision 5 :: CM-5 (1) (b)

CCI-001875 Provide an audit reduction capability that supports on-demand audit review and analysis.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001876 Provide an audit reduction capability that supports on-demand reporting requirements.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001877 Provide an audit reduction capability that supports after-the-fact investigations of incidents.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a CCI-001878 Provide a report generation capability that supports on-demand audit review and analysis.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001879 Provide a report generation capability that supports on-demand reporting requirements.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001880 Provide a report generation capability that supports after-the-fact investigations of security incidents.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001881 Provide an audit reduction capability that does not alter original content or time ordering of audit records.

- NIST SP 800-53 Revision 4 :: AU-7 b

- NIST SP 800-53 Revision 5 :: AU-7 b

CCI-001882 Provide a report generation capability that does not alter original content or time ordering of audit records.

- NIST SP 800-53 Revision 4 :: AU-7 b

- NIST SP 800-53 Revision 5 :: AU-7 b

CCI-001889 Record time stamps for audit records that meet organization-defined granularity of time measurement.

- NIST SP 800-53 Revision 4 :: AU-8 b

- NIST SP 800-53 Revision 5 :: AU-8 b

CCI-001914 Provide the capability for organization-defined individuals or roles to change the logging to be performed on organization-defined system components based on organization-defined selectable event criteria within organization-defined time thresholds.

- NIST SP 800-53 Revision 4 :: AU-12 (3)

- NIST SP 800-53 Revision 5 :: AU-12 (3) CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-001814 The Information system supports auditing of the enforcement actions.

- NIST SP 800-53 Revision 4 :: CM-5 (1)

<a id="rec-1-368"></a>

### 1.368 RHEL-09-653015 (Automated)

*PDF pages 616-621*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit service must be enabled.

```
GROUP ID: V-258152
RULE ID: SV-258152r1015127
```

#### Rationale

Without establishing what type of events occurred, it would be difficult to establish, correlate, and investigate the events leading up to an outage or attack. Ensuring the "auditd" service is active ensures audit records generated by the kernel are appropriately recorded.

Additionally, a properly configured audit subsystem ensures that actions of individual system users can be uniquely traced to those users so they can be held accountable for their actions.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000037-GPOS-00015, SRG-OS-000038-GPOS-00016, SRG-OS-000039-GPOS-00017, SRG-OS-000040-GPOS-00018, SRG-OS-000041-GPOS-00019, SRG-OS-000042-GPOS-00021, SRG-OS-000051-GPOS-00024, SRG-OS-000054-GPOS-00025, SRG-OS-000122-GPOS-00063, SRG-OS-000254-GPOS-00095, SRG-OS-000255-GPOS-00096, SRG-OS-000337-GPOS-00129, SRG-OS-000348-GPOS-00136, SRG-OS-000349-GPOS-00137, SRG-OS-000350-GPOS-00138, SRG-OS-000351-GPOS-00139, SRG-OS-000352-GPOS-00140, SRG-OS-000353-GPOS-00141, SRG-OS-000354-GPOS-00142, SRG-OS-000358-GPOS-00145, SRG-OS-000365-GPOS-00152, SRG-OS-000392-GPOS-00172, SRG-OS-000475-GPOS-00220

#### Audit

Verify the audit service is configured to produce audit records with the following command:

```
$ systemctl status auditd.service

auditd.service - Security Auditing Service
Loaded:loaded (/usr/lib/systemd/system/auditd.service; enabled; vendor preset: enabled)
Active: active (running) since Tues 2022-05-24 12:56:56 EST; 4 weeks 0 days ago
```

If the audit service is not "active" and "running", this is a finding.

#### Remediation

To enable the auditd service run the following command:

```
$ sudo systemctl enable --now auditd
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000131 Ensure that audit records containing information that establishes when the event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 b

- NIST SP 800-53A :: AU-3.1

CCI-000132 Ensure that audit records containing information that establishes where the event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 c

- NIST SP 800-53A :: AU-3.1

CCI-000133 Ensure that audit records containing information that establishes the source of the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 d

- NIST SP 800-53A :: AU-3.1

CCI-000134 Ensure that audit records containing information that establishes the outcome of the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 e

- NIST SP 800-53A :: AU-3.1 CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000154 Provide the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 :: AU-6 (4)

- NIST SP 800-53 Revision 4 :: AU-6 (4)

- NIST SP 800-53 Revision 5 :: AU-6 (4)

- NIST SP 800-53A :: AU-6 (4).1

CCI-000158 Provide the capability to process, sort, and search audit records for events of interest based on organization-defined audit fields within audit records.

- NIST SP 800-53 :: AU-7 (1)

- NIST SP 800-53 Revision 4 :: AU-7 (1)

- NIST SP 800-53 Revision 5 :: AU-7 (1)

- NIST SP 800-53A :: AU-7 (1).1

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv) CCI-001464 Initiates session audits automatically at system start-up.

- NIST SP 800-53 :: AU-14 (1)

- NIST SP 800-53 Revision 4 :: AU-14 (1)

- NIST SP 800-53 Revision 5 :: AU-14 (1)

- NIST SP 800-53A :: AU-14 (1).1

CCI-001487 Ensure that audit records containing information that establishes the identity of any individuals, subjects, or objects/entities associated with the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 f

- NIST SP 800-53A :: AU-3.1

CCI-003938 Automatically generate audit records of the enforcement actions.

- NIST SP 800-53 Revision 5 :: CM-5 (1) (b)

CCI-001875 Provide an audit reduction capability that supports on-demand audit review and analysis.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001876 Provide an audit reduction capability that supports on-demand reporting requirements.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001877 Provide an audit reduction capability that supports after-the-fact investigations of incidents.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001878 Provide a report generation capability that supports on-demand audit review and analysis.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a CCI-001879 Provide a report generation capability that supports on-demand reporting requirements.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001880 Provide a report generation capability that supports after-the-fact investigations of security incidents.

- NIST SP 800-53 Revision 4 :: AU-7 a

- NIST SP 800-53 Revision 5 :: AU-7 a

CCI-001881 Provide an audit reduction capability that does not alter original content or time ordering of audit records.

- NIST SP 800-53 Revision 4 :: AU-7 b

- NIST SP 800-53 Revision 5 :: AU-7 b

CCI-001882 Provide a report generation capability that does not alter original content or time ordering of audit records.

- NIST SP 800-53 Revision 4 :: AU-7 b

- NIST SP 800-53 Revision 5 :: AU-7 b

CCI-001889 Record time stamps for audit records that meet organization-defined granularity of time measurement.

- NIST SP 800-53 Revision 4 :: AU-8 b

- NIST SP 800-53 Revision 5 :: AU-8 b

CCI-001914 Provide the capability for organization-defined individuals or roles to change the logging to be performed on organization-defined system components based on organization-defined selectable event criteria within organization-defined time thresholds.

- NIST SP 800-53 Revision 4 :: AU-12 (3)

- NIST SP 800-53 Revision 5 :: AU-12 (3)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a) CCI-004188 Monitor the use of maintenance tools that execute with increased privilege.

- NIST SP 800-53 Revision 5 :: MA-3 (5)

CCI-001814 The Information system supports auditing of the enforcement actions.

- NIST SP 800-53 Revision 4 :: CM-5 (1)

<a id="rec-1-369"></a>

### 1.369 RHEL-09-653020 (Automated)

*PDF pages 622-623*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit system must take appropriate action when an error writing to the audit storage volume occurs.

```
GROUP ID: V-258153
RULE ID: SV-258153r1038966
```

#### Rationale

It is critical that when the operating system is at risk of failing to process audit logs as required, it takes action to mitigate the failure. Audit processing failures include software/hardware errors; failures in the audit capturing mechanisms; and audit storage capacity being reached or exceeded. Responses to audit failure depend upon the nature of the failure mode.

#### Audit

Verify RHEL 9 takes the appropriate action when an audit processing failure occurs. Check that RHEL 9 takes the appropriate action when an audit processing failure occurs with the following command:

```
$ sudo grep disk_error_action /etc/audit/auditd.conf

disk_error_action = HALT
```

If the value of the "disk_error_action" option is not "SYSLOG", "SINGLE", or "HALT", or the line is commented out, ask the system administrator (SA) to indicate how the system takes appropriate action when an audit process failure occurs. If there is no evidence of appropriate action, this is a finding.

#### Remediation

Configure RHEL 9 to shut down by default upon audit failure (unless availability is an overriding concern). Add or update the following line (depending on configuration "disk_error_action" can be set to "SYSLOG" or "SINGLE" depending on configuration) in "/etc/audit/auditd.conf" file:

```
disk_error_action = HALT
```

If availability has been determined to be more important, and this decision is documented with the information system security officer (ISSO), configure the operating system to notify SA staff and ISSO staff in the event of an audit processing failure by setting the "disk_error_action" to "SYSLOG".

#### Additional Information

CCI-000140 Take organization-defined actions upon audit failure include, shutting down the system, overwriting oldest audit records, and stopping the generation of audit records.

- NIST SP 800-53 :: AU-5 b

- NIST SP 800-53 Revision 4 :: AU-5 b

- NIST SP 800-53 Revision 5 :: AU-5 b

- NIST SP 800-53A :: AU-5.1 (iv)

<a id="rec-1-370"></a>

### 1.370 RHEL-09-653025 (Automated)

*PDF pages 624-625*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit system must take appropriate action when the audit storage volume is full.

```
GROUP ID: V-258154
RULE ID: SV-258154r1038966
```

#### Rationale

It is critical that when the operating system is at risk of failing to process audit logs as required, it takes action to mitigate the failure. Audit processing failures include software/hardware errors; failures in the audit capturing mechanisms; and audit storage capacity being reached or exceeded. Responses to audit failure depend upon the nature of the failure mode.

#### Audit

Verify RHEL 9 takes the appropriate action when the audit storage volume is full. Check that RHEL 9 takes the appropriate action when the audit storage volume is full with the following command:

```
$ sudo grep disk_full_action /etc/audit/auditd.conf

disk_full_action = HALT
```

If the value of the "disk_full_action" option is not "SYSLOG", "SINGLE", or "HALT", or the line is commented out, ask the system administrator (SA) to indicate how the system takes appropriate action when an audit storage volume is full. If there is no evidence of appropriate action, this is a finding.

#### Remediation

Configure RHEL 9 to shut down by default upon audit failure (unless availability is an overriding concern). Add or update the following line (depending on configuration "disk_full_action" can be set to "SYSLOG" or "SINGLE" depending on configuration) in "/etc/audit/auditd.conf" file:

```
disk_full_action = HALT
```

If availability has been determined to be more important, and this decision is documented with the information system security officer (ISSO), configure the operating system to notify SA staff and ISSO staff in the event of an audit processing failure by setting the "disk_full_action" to "SYSLOG".

#### Additional Information

CCI-000140 Take organization-defined actions upon audit failure include, shutting down the system, overwriting oldest audit records, and stopping the generation of audit records.

- NIST SP 800-53 :: AU-5 b

- NIST SP 800-53 Revision 4 :: AU-5 b

- NIST SP 800-53 Revision 5 :: AU-5 b

- NIST SP 800-53A :: AU-5.1 (iv)

<a id="rec-1-371"></a>

### 1.371 RHEL-09-653030 (Manual)

*PDF pages 626-627*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must allocate audit record storage capacity to store at least one week's worth of audit records.

```
GROUP ID: V-258155
RULE ID: SV-258155r1045300
```

#### Rationale

To ensure RHEL 9 systems have a sufficient storage capacity in which to write the audit logs, RHEL 9 needs to be able to allocate audit record storage capacity.

The task of allocating audit record storage capacity is usually performed during initial installation of RHEL 9.

Satisfies: SRG-OS-000341-GPOS-00132, SRG-OS-000342-GPOS-00133

#### Audit

Verify RHEL 9 allocates audit record storage capacity to store at least one week of audit records when audit records are not immediately sent to a central audit record storage facility. Note: The partition size needed to capture a week of audit records is based on the activity level of the system and the total storage capacity available. Typically 10.0GB of storage space for audit records should be sufficient. Determine which partition the audit records are being written to with the following command:

```
$ sudo grep -w log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Check the size of the partition that audit records are written to with the following command and verify whether it is sufficiently large:

```
# df -h /var/log/audit/

/dev/sda2 24G 10.4G 13.6G 43% /var/log/audit
```

If the audit record partition is not allocated for sufficient storage capacity, this is a finding.

#### Remediation

Allocate enough storage capacity for at least one week of audit records when audit records are not immediately sent to a central audit record storage facility. If audit records are stored on a partition made specifically for audit records, resize the partition with sufficient space to contain one week of audit records. If audit records are not stored on a partition made specifically for audit records, a new partition with sufficient space will need be to be created.

#### Additional Information

CCI-001849 Allocate audit log storage capacity to accommodate organization-defined audit record retention requirements.

- NIST SP 800-53 Revision 4 :: AU-4

- NIST SP 800-53 Revision 5 :: AU-4

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-372"></a>

### 1.372 RHEL-09-653035 (Automated)

*PDF pages 628-629*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must take action when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity.

```
GROUP ID: V-258156
RULE ID: SV-258156r971542
```

#### Rationale

If security personnel are not notified immediately when storage volume reaches 75 percent utilization, they are unable to plan for audit record storage capacity expansion.

#### Audit

Verify RHEL 9 takes action when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity with the following command:

```
$ sudo grep -w space_left /etc/audit/auditd.conf

space_left = 25%
```

If the value of the "space_left" keyword is not set to 25 percent of the storage volume allocated to audit logs, or if the line is commented out, ask the system administrator (SA) to indicate how the system is providing real-time alerts to the SA and information system security officer (ISSO). If the "space_left" value is not configured to the correct value, this is a finding.

#### Remediation

Configure RHEL 9 to initiate an action to notify the SA and ISSO (at a minimum) when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity by adding/modifying the following line in the /etc/audit/auditd.conf file.

```
space_left  = 25%
```

#### Additional Information

CCI-001855 Provide a warning to organization-defined personnel, roles, and/or locations within an organization-defined time period when allocated audit log storage volume reaches an organization-defined percentage of repository maximum audit log storage capacity.

- NIST SP 800-53 Revision 4 :: AU-5 (1)

- NIST SP 800-53 Revision 5 :: AU-5 (1)

<a id="rec-1-373"></a>

### 1.373 RHEL-09-653040 (Automated)

*PDF pages 630-631*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must notify the system administrator (SA) and information system security officer (ISSO) (at a minimum) when allocated audit record storage volume 75 percent utilization.

```
GROUP ID: V-258157
RULE ID: SV-258157r971542
```

#### Rationale

If security personnel are not notified immediately when storage volume reaches 75 percent utilization, they are unable to plan for audit record storage capacity expansion.

#### Audit

Verify RHEL 9 notifies the SA and ISSO (at a minimum) when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity with the following command:

```
$ sudo grep -w space_left_action /etc/audit/auditd.conf

space_left_action = email
```

If the value of the "space_left_action" is not set to "email", or if the line is commented out, ask the SA to indicate how the system is providing real-time alerts to the SA and ISSO. If there is no evidence that real-time alerts are configured on the system, this is a finding.

#### Remediation

Configure RHEL 9 to initiate an action to notify the SA and ISSO (at a minimum) when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity by adding/modifying the following line in the /etc/audit/auditd.conf file.

```
space_left_action = email
```

#### Additional Information

CCI-001855 Provide a warning to organization-defined personnel, roles, and/or locations within an organization-defined time period when allocated audit log storage volume reaches an organization-defined percentage of repository maximum audit log storage capacity.

- NIST SP 800-53 Revision 4 :: AU-5 (1)

- NIST SP 800-53 Revision 5 :: AU-5 (1)

<a id="rec-1-374"></a>

### 1.374 RHEL-09-653045 (Automated)

*PDF pages 632-632*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must take action when allocated audit record storage volume reaches 95 percent of the audit record storage capacity.

```
GROUP ID: V-258158
RULE ID: SV-258158r971542
```

#### Rationale

If action is not taken when storage volume reaches 95 percent utilization, the auditing system may fail when the storage volume reaches capacity.

#### Audit

Verify RHEL 9 takes action when allocated audit record storage volume reaches 95 percent of the repository maximum audit record storage capacity with the following command:

```
$ sudo grep -w admin_space_left /etc/audit/auditd.conf

admin_space_left = 5%
```

If the value of the "admin_space_left" keyword is not set to 5 percent of the storage volume allocated to audit logs, or if the line is commented out, ask the system administrator (SA) to indicate how the system is taking action if the allocated storage is about to reach capacity. If the "space_left" value is not configured to the correct value, this is a finding.

#### Remediation

Configure RHEL 9 to initiate an action when allocated audit record storage volume reaches 95 percent of the repository maximum audit record storage capacity by adding/modifying the following line in the /etc/audit/auditd.conf file.

```
admin_space_left  = 5%
```

#### Additional Information

CCI-001855 Provide a warning to organization-defined personnel, roles, and/or locations within an organization-defined time period when allocated audit log storage volume reaches an organization-defined percentage of repository maximum audit log storage capacity.

- NIST SP 800-53 Revision 4 :: AU-5 (1)

- NIST SP 800-53 Revision 5 :: AU-5 (1)

<a id="rec-1-375"></a>

### 1.375 RHEL-09-653050 (Automated)

*PDF pages 633-634*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must take action when allocated audit record storage volume reaches 95 percent of the repository maximum audit record storage capacity.

```
GROUP ID: V-258159
RULE ID: SV-258159r971542
```

#### Rationale

If action is not taken when storage volume reaches 95 percent utilization, the auditing system may fail when the storage volume reaches capacity.

#### Audit

Verify that RHEL 9 is configured to take action in the event of allocated audit record storage volume reaches 95 percent of the repository maximum audit record storage capacity with the following command:

```
$ sudo grep admin_space_left_action /etc/audit/auditd.conf

admin_space_left_action = single
```

If the value of the "admin_space_left_action" is not set to "single", or if the line is commented out, ask the system administrator (SA) to indicate how the system is providing real-time alerts to the SA and information system security officer (ISSO). If there is no evidence that real-time alerts are configured on the system, this is a finding.

#### Remediation

Configure "auditd" service to take action in the event of allocated audit record storage volume reaches 95 percent of the repository maximum audit record storage capacity. Edit the following line in "/etc/audit/auditd.conf" to ensure that the system is forced into single user mode in the event the audit record storage volume is about to reach maximum capacity:

```
admin_space_left_action = single
```

The audit daemon must be restarted for changes to take effect.

#### Additional Information

CCI-001855 Provide a warning to organization-defined personnel, roles, and/or locations within an organization-defined time period when allocated audit log storage volume reaches an organization-defined percentage of repository maximum audit log storage capacity.

- NIST SP 800-53 Revision 4 :: AU-5 (1)

- NIST SP 800-53 Revision 5 :: AU-5 (1)

<a id="rec-1-376"></a>

### 1.376 RHEL-09-653055 (Automated)

*PDF pages 635-636*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit system must take appropriate action when the audit files have reached maximum size.

```
GROUP ID: V-258160
RULE ID: SV-258160r1038966
```

#### Rationale

It is critical that when the operating system is at risk of failing to process audit logs as required, it takes action to mitigate the failure. Audit processing failures include software/hardware errors; failures in the audit capturing mechanisms; and audit storage capacity being reached or exceeded. Responses to audit failure depend upon the nature of the failure mode.

#### Audit

Verify that RHEL 9 takes the appropriate action when the audit files have reached maximum size with the following command:

```
$ sudo grep max_log_file_action /etc/audit/auditd.conf

max_log_file_action = ROTATE
```

If the value of the "max_log_file_action" option is not "ROTATE", "SINGLE", or the line is commented out, ask the system administrator (SA)to indicate how the system takes appropriate action when an audit storage volume is full. If there is no evidence of appropriate action, this is a finding.

#### Remediation

Configure RHEL 9 to rotate the audit log when it reaches maximum size. Add or update the following line in "/etc/audit/auditd.conf" file:

```
max_log_file_action = ROTATE
```

#### Additional Information

CCI-000140 Take organization-defined actions upon audit failure include, shutting down the system, overwriting oldest audit records, and stopping the generation of audit records.

- NIST SP 800-53 :: AU-5 b

- NIST SP 800-53 Revision 4 :: AU-5 b

- NIST SP 800-53 Revision 5 :: AU-5 b

- NIST SP 800-53A :: AU-5.1 (iv)

<a id="rec-1-377"></a>

### 1.377 RHEL-09-653060 (Automated)

*PDF pages 637-638*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must label all offloaded audit logs before sending them to the central log server.

```
GROUP ID: V-258161
RULE ID: SV-258161r958416
```

#### Rationale

Enriched logging is needed to determine who, what, and when events occur on a system. Without this, determining root cause of an event will be much more difficult.

When audit logs are not labeled before they are sent to a central log server, the audit data will not be able to be analyzed and tied back to the correct system.

Satisfies: SRG-OS-000039-GPOS-00017, SRG-OS-000342-GPOS-00133, SRG-OS-000479-GPOS-00224

#### Audit

Verify that RHEL 9 Audit Daemon is configured to label all offloaded audit logs, with the following command:

```
$ sudo grep name_format /etc/audit/auditd.conf

name_format = hostname
```

If the "name_format" option is not "hostname", "fqd", or "numeric", or the line is commented out, this is a finding.

#### Remediation

Edit the /etc/audit/auditd.conf file and add or update the "name_format" option:

```
name_format = hostname
```

The audit daemon must be restarted for changes to take effect.

#### Additional Information

CCI-000132 Ensure that audit records containing information that establishes where the event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 c

- NIST SP 800-53A :: AU-3.1

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-378"></a>

### 1.378 RHEL-09-653065 (Automated)

*PDF pages 639-640*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must take appropriate action when the internal event queue is full.

```
GROUP ID: V-258162
RULE ID: SV-258162r958754
```

#### Rationale

The audit system should have an action setup in the event the internal event queue becomes full so that no data is lost. Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Offloading is a common process in information systems with limited audit storage capacity.

Satisfies: SRG-OS-000342-GPOS-00133, SRG-OS-000479-GPOS-00224

#### Audit

Verify that RHEL 9 audit system is configured to take an appropriate action when the internal event queue is full:

```
$ sudo grep -i overflow_action /etc/audit/auditd.conf

overflow_action = syslog
```

If the value of the "overflow_action" option is not set to "syslog", "single", "halt" or the line is commented out, ask the system administrator (SA) to indicate how the audit logs are offloaded to a different system or media. If there is no evidence that the transfer of the audit logs being offloaded to another system or media takes appropriate action if the internal event queue becomes full, this is a finding.

#### Remediation

Edit the /etc/audit/auditd.conf file and add or update the "overflow_action" option:

```
overflow_action = syslog
```

The audit daemon must be restarted for changes to take effect.

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-379"></a>

### 1.379 RHEL-09-653070 (Automated)

*PDF pages 641-642*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 System Administrator (SA) and/or information system security officer (ISSO) (at a minimum) must be alerted of an audit processing failure event.

```
GROUP ID: V-258163
RULE ID: SV-258163r958424
```

#### Rationale

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without this notification, the security personnel may be unaware of an impending failure of the audit capability, and system operation may be adversely affected.

Audit processing failures include software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded.

This requirement applies to each audit data storage repository (i.e., distinct information system component where audit records are stored), the centralized audit storage capacity of organizations (i.e., all audit data storage repositories combined), or both.

Satisfies: SRG-OS-000046-GPOS-00022, SRG-OS-000343-GPOS-00134

#### Audit

Verify that RHEL 9 is configured to notify the SA and/or ISSO (at a minimum) in the event of an audit processing failure with the following command:

```
$ sudo grep action_mail_acct /etc/audit/auditd.conf

action_mail_acct = root
```

If the value of the "action_mail_acct" keyword is not set to "root" and/or other accounts for security personnel, the "action_mail_acct" keyword is missing, or the retuned line is commented out, ask the SA to indicate how they and the ISSO are notified of an audit process failure. If there is no evidence of the proper personnel being notified of an audit processing failure, this is a finding.

#### Remediation

Configure "auditd" service to notify the SA and ISSO in the event of an audit processing failure. Edit the following line in "/etc/audit/auditd.conf" to ensure that administrators are notified via email for those situations:

```
action_mail_acct = root
```

The audit daemon must be restarted for changes to take effect.

#### Additional Information

CCI-000139 Alert organization-defined personnel or roles within an organization-defined time period in the event of an audit logging process failure.

- NIST SP 800-53 :: AU-5 a

- NIST SP 800-53 Revision 4 :: AU-5 a

- NIST SP 800-53 Revision 5 :: AU-5 a

- NIST SP 800-53A :: AU-5.1 (ii)

CCI-001855 Provide a warning to organization-defined personnel, roles, and/or locations within an organization-defined time period when allocated audit log storage volume reaches an organization-defined percentage of repository maximum audit log storage capacity.

- NIST SP 800-53 Revision 4 :: AU-5 (1)

- NIST SP 800-53 Revision 5 :: AU-5 (1)

<a id="rec-1-380"></a>

### 1.380 RHEL-09-653075 (Automated)

*PDF pages 643-644*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit system must audit local events.

```
GROUP ID: V-258164
RULE ID: SV-258164r1045301
```

#### Rationale

Without establishing what type of events occurred, the source of events, where events occurred, and the outcome of events, it would be difficult to establish, correlate, and investigate the events leading up to an outage or attack.

If option "local_events" isn't set to "yes" only events from network will be aggregated.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000480-GPOS-00227

#### Audit

Verify that the RHEL 9 audit system is configured to audit local events with the following command:

```
$ sudo grep local_events /etc/audit/auditd.conf

local_events = yes
```

If "local_events" isn't set to "yes", if the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for local events by adding or updating the following line in "/etc/audit/auditd.conf":

```
local_events = yes
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

<a id="rec-1-381"></a>

### 1.381 RHEL-09-653080 (Automated)

*PDF pages 645-646*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit logs must be group-owned by root or by a restricted logging group to prevent unauthorized read access.

```
GROUP ID: V-258165
RULE ID: SV-258165r958434
```

#### Rationale

Unauthorized disclosure of audit records can reveal system and configuration data to attackers, thus compromising its confidentiality.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029, SRG-OS-000206-GPOS-00084

#### Audit

Verify the audit logs are group-owned by "root" or a restricted logging group. First determine if a group other than "root" has been assigned to the audit logs with the following command:

```
$ sudo grep log_group /etc/audit/auditd.conf
```

Then determine where the audit logs are stored with the following command:

```
$ sudo grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Then using the location of the audit log file, determine if the audit log is group-owned by "root" using the following command:

```
$ sudo stat -c "%G %n" /var/log/audit/audit.log

root /var/log/audit/audit.log
```

If the audit log is not group-owned by "root" or the configured alternative logging group, this is a finding.

#### Remediation

Change the group of the directory of "/var/log/audit" to be owned by a correct group. Identify the group that is configured to own audit log:

```
$ sudo grep -P '^[ ]*log_group[ ]+=.*$' /etc/audit/auditd.conf
```

Change the ownership to that group:

```
$ sudo chgrp ${GROUP} /var/log/audit
```

#### Additional Information

CCI-000162 Protect audit information from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-000163 Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-000164 Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-382"></a>

### 1.382 RHEL-09-653085 (Automated)

*PDF pages 647-648*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit log directory must be owned by root to prevent unauthorized read access.

```
GROUP ID: V-258166
RULE ID: SV-258166r1045303
```

#### Rationale

Unauthorized disclosure of audit records can reveal system and configuration data to attackers, thus compromising its confidentiality.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029, SRG-OS-000206-GPOS-00084

#### Audit

Verify the audit logs directory is owned by "root". Determine where the audit logs are stored with the following command:

```
$ sudo grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Using the location of the audit log file, determine if the audit log directory is owned by "root" using the following command:

```
$ sudo stat -c '%U %n' /var/log/audit

root /var/log/audit
```

If the audit log directory is not owned by "root", this is a finding.

#### Remediation

Configure the audit log to be protected from unauthorized read access by setting the correct owner as "root" with the following command:

```
$ sudo chown root /var/log/audit
```

#### Additional Information

CCI-000162 Protect audit information from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-000163 Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-000164 Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-383"></a>

### 1.383 RHEL-09-653090 (Automated)

*PDF pages 649-650*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit logs file must have mode 0600 or less permissive to prevent unauthorized access to the audit log.

```
GROUP ID: V-258167
RULE ID: SV-258167r1045306
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the RHEL 9 system or platform. Additionally, Personally Identifiable Information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029, SRG-OS-000206-GPOS-00084

#### Audit

Verify the audit logs have a mode of "0600". Determine where the audit logs are stored with the following command:

```
$ sudo grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Using the location of the audit log file, determine the mode of each audit log with the following command:

```
$ sudo find /var/log/audit/ -type f -exec stat -c '%a %n' {} \;

rw-------. 2 root root 237923 Jun 11 11:56 /var/log/audit/audit.log
```

If the audit logs have a mode more permissive than "0600", this is a finding.

#### Remediation

Configure the audit logs to have a mode of "0600" with the following command: Replace "[audit_log_file]" with the path to each audit log file. By default, these logs are located in "/var/log/audit/.

```
$ sudo chmod 0600 /var/log/audit/[audit_log_file]
```

Check the group that owns the system audit logs:

```
$ sudo grep -iw log_group /etc/audit/auditd.conf
```

If log_group is set to a user other than root, configure the permissions the following way:

```
$ sudo chmod 0640 $log_file
$ sudo chmod 0440 $log_file.*
```

Otherwise, configure the permissions the following way:

```
$ sudo chmod 0600 $log_file
$ sudo chmod 0400 $log_file.*
```

#### Additional Information

CCI-000162 Protect audit information from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-000163 Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-000164 Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-384"></a>

### 1.384 RHEL-09-653095 (Automated)

*PDF pages 651-651*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must periodically flush audit records to disk to prevent the loss of audit records.

```
GROUP ID: V-258168
RULE ID: SV-258168r958428
```

#### Rationale

If option "freq" is not set to a value that requires audit records being written to disk after a threshold number is reached, then audit records may be lost.

#### Audit

Verify that audit system is configured to flush to disk after every 100 records with the following command:

```
$ sudo grep freq /etc/audit/auditd.conf

freq = 100
```

If "freq" isn't set to a value between "1" and "100", the value is missing, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to flush audit to disk by adding or updating the following rule in "/etc/audit/auditd.conf":

```
freq = 100
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000154 Provide the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 :: AU-6 (4)

- NIST SP 800-53 Revision 4 :: AU-6 (4)

- NIST SP 800-53 Revision 5 :: AU-6 (4)

- NIST SP 800-53A :: AU-6 (4).1

<a id="rec-1-385"></a>

### 1.385 RHEL-09-653100 (Automated)

*PDF pages 652-653*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must produce audit records containing information to establish the identity of any individual or process associated with the event.

```
GROUP ID: V-258169
RULE ID: SV-258169r991556
```

#### Rationale

Without establishing what type of events occurred, the source of events, where events occurred, and the outcome of events, it would be difficult to establish, correlate, and investigate the events leading up to an outage or attack.

Audit record content that may be necessary to satisfy this requirement includes, for example, time stamps, source and destination addresses, user/process identifiers, event descriptions, success/fail indications, filenames involved, and access control or flow control rules invoked.

Enriched logging aids in making sense of who, what, and when events occur on a system. Without this, determining root cause of an event will be much more difficult.

Satisfies: SRG-OS-000255-GPOS-00096, SRG-OS-000480-GPOS-00227

#### Audit

Verify that RHEL 9 audit system is configured to resolve audit information before writing to disk, with the following command:

```
$ sudo grep log_format /etc/audit/auditd.conf

log_format = ENRICHED
```

If the "log_format" option is not "ENRICHED", or the line is commented out, this is a finding.

#### Remediation

Edit the /etc/audit/auditd.conf file and add or update the "log_format" option:

```
log_format = ENRICHED
```

The audit daemon must be restarted for changes to take effect.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

CCI-001487 Ensure that audit records containing information that establishes the identity of any individuals, subjects, or objects/entities associated with the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 f

- NIST SP 800-53A :: AU-3.1

<a id="rec-1-386"></a>

### 1.386 RHEL-09-653105 (Automated)

*PDF pages 654-654*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must write audit records to disk.

```
GROUP ID: V-258170
RULE ID: SV-258170r991589
```

#### Rationale

Audit data should be synchronously written to disk to ensure log integrity. This setting assures that all audit event data is written disk.

#### Audit

Verify that the audit system is configured to write logs to the disk with the following command:

```
$ sudo grep write_logs /etc/audit/auditd.conf

write_logs = yes
```

If "write_logs" does not have a value of "yes", the line is commented out, or the line is missing, this is a finding.

#### Remediation

Configure the audit system to write log files to the disk. Edit the /etc/audit/auditd.conf file and add or update the "write_logs" option to "yes":

```
write_logs = yes
```

The audit daemon must be restarted for changes to take effect.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-387"></a>

### 1.387 RHEL-09-653110 (Automated)

*PDF pages 655-655*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must allow only the information system security manager (ISSM) (or individuals or roles appointed by the ISSM) to select which auditable events are to be audited.

```
GROUP ID: V-258171
RULE ID: SV-258171r1045308
```

#### Rationale

Without the capability to restrict the roles and individuals that can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events. Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

#### Audit

Verify that the files in directory "/etc/audit/rules.d/" and "/etc/audit/auditd.conf" file have a mode of "0640" or less permissive with the following command:

```
$ sudo find /etc/audit/rules.d/ /etc/audit/audit.rules /etc/audit/auditd.conf -type f -exec stat -c "%a %n" {} \;

600 /etc/audit/rules.d/audit.rules
640 /etc/audit/audit.rules
640 /etc/audit/auditd.conf
```

#### Remediation

Configure the files in directory "/etc/audit/rules.d/" and the "/etc/audit/auditd.conf" file to have a mode of "0640" with the following commands:

```
$ sudo chmod 0640 /etc/audit/rules.d/audit.rules
$ sudo chmod 0640 /etc/audit/rules.d/[customrulesfile].rules
$ sudo chmod 0640 /etc/audit/auditd.conf
```

#### Additional Information

CCI-000171 Allow organization-defined personnel or roles to select the event types that are to be logged by specific components of the system.

- NIST SP 800-53 :: AU-12 b

- NIST SP 800-53 Revision 4 :: AU-12 b

- NIST SP 800-53 Revision 5 :: AU-12 b

- NIST SP 800-53A :: AU-12.1 (iii)

<a id="rec-1-388"></a>

### 1.388 RHEL-09-653115 (Automated)

*PDF pages 656-656*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/audit/auditd.conf file must have 0640 or less permissive to prevent unauthorized access.

```
GROUP ID: V-258172
RULE ID: SV-258172r958444
```

#### Rationale

Without the capability to restrict the roles and individuals that can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events. Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

#### Audit

Verify the mode of /etc/audit/auditd.conf with the command:

```
$ sudo stat -c "%a %n" /etc/audit/auditd.conf

640 /etc/audit/auditd.conf
```

If "/etc/audit/auditd.conf" does not have a mode of "0640", this is a finding.

#### Remediation

Set the mode of /etc/audit/auditd.conf file to 0640 with the command:

```
$ sudo chmod 0640 /etc/audit/auditd.conf
```

#### Additional Information

CCI-000171 Allow organization-defined personnel or roles to select the event types that are to be logged by specific components of the system.

- NIST SP 800-53 :: AU-12 b

- NIST SP 800-53 Revision 4 :: AU-12 b

- NIST SP 800-53 Revision 5 :: AU-12 b

- NIST SP 800-53A :: AU-12.1 (iii)

<a id="rec-1-389"></a>

### 1.389 RHEL-09-653120 (Automated)

*PDF pages 657-658*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must allocate an audit_backlog_limit of sufficient size to capture processes that start prior to the audit daemon.

```
GROUP ID: V-258173
RULE ID: SV-258173r991555
```

#### Rationale

Without the capability to generate audit records, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

If auditing is enabled late in the startup process, the actions of some startup processes may not be audited. Some audit systems also maintain state information only available if auditing is enabled before a given process is created.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Allocating an audit_backlog_limit of sufficient size is critical in maintaining a stable boot process. With an insufficient limit allocated, the system is susceptible to boot failures and crashes.

Satisfies: SRG-OS-000254-GPOS-00095, SRG-OS-000341-GPOS-00132

#### Audit

Verify RHEL 9 allocates a sufficient audit_backlog_limit to capture processes that start prior to the audit daemon with the following command:

```
$ sudo grubby --info=ALL | grep args | grep -v 'audit_backlog_limit=8192'
```

If the command returns any outputs, and audit_backlog_limit is less than "8192", this is a finding.

#### Remediation

Configure RHEL 9 to allocate sufficient audit_backlog_limit to capture processes that start prior to the audit daemon with the following command:

```
$ sudo grubby --update-kernel=ALL --args=audit_backlog_limit=8192
```

#### Additional Information

CCI-001464 Initiates session audits automatically at system start-up.

- NIST SP 800-53 :: AU-14 (1)

- NIST SP 800-53 Revision 4 :: AU-14 (1)

- NIST SP 800-53 Revision 5 :: AU-14 (1)

- NIST SP 800-53A :: AU-14 (1).1

CCI-001849 Allocate audit log storage capacity to accommodate organization-defined audit record retention requirements.

- NIST SP 800-53 Revision 4 :: AU-4

- NIST SP 800-53 Revision 5 :: AU-4

<a id="rec-1-390"></a>

### 1.390 RHEL-09-653125 (Manual)

*PDF pages 659-660*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have mail aliases to notify the information system security officer (ISSO) and system administrator (SA) (at a minimum) in the event of an audit processing failure.

```
GROUP ID: V-258174
RULE ID: SV-258174r958424
```

#### Rationale

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without this notification, the security personnel may be unaware of an impending failure of the audit capability, and system operation may be adversely affected.

Audit processing failures include software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded.

This requirement applies to each audit data storage repository (i.e., distinct information system component where audit records are stored), the centralized audit storage capacity of organizations (i.e., all audit data storage repositories combined), or both.

#### Audit

Verify that RHEL 9 is configured to notify the appropriate interactive users in the event of an audit processing failure. Find the alias maps that are being used with the following command:

```
$ postconf alias_maps

alias_maps = hash:/etc/aliases
```

Query the Postfix alias maps for an alias for the root user with the following command:

```
$ postmap -q root hash:/etc/aliases
isso
```

If an alias is not set, this is a finding.

#### Remediation

Edit the aliases map file (by default /etc/aliases) used by Postfix and configure a root alias (using the user ISSO as an example):

```
root:    ISSO
```

and then update the aliases database with the command:

```
$ sudo newaliases
```

#### Additional Information

CCI-000139 Alert organization-defined personnel or roles within an organization-defined time period in the event of an audit logging process failure.

- NIST SP 800-53 :: AU-5 a

- NIST SP 800-53 Revision 4 :: AU-5 a

- NIST SP 800-53 Revision 5 :: AU-5 a

- NIST SP 800-53A :: AU-5.1 (ii)

<a id="rec-1-391"></a>

### 1.391 RHEL-09-653130 (Automated)

*PDF pages 661-661*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audispd-plugins package must be installed.

```
GROUP ID: V-258175
RULE ID: SV-258175r1045310
```

#### Rationale

"audispd-plugins" provides plugins for the real-time interface to the audit subsystem, "audispd". These plugins can do things like relay events to remote machines or analyze events for suspicious behavior.

#### Audit

Verify that RHEL 9 has the audispd-plugins package installed with the following command:

```
$ dnf list --installed audispd-plugins
```

Example output:

```
audispd-plugins.x86_64          3.0.7-101.el9_0.2
```

If the "audispd-plugins" package is not installed, this is a finding.

#### Remediation

The audispd-plugins package can be installed with the following command:

```
$ sudo dnf install audispd-plugins
```

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-392"></a>

### 1.392 RHEL-09-654010 (Automated)

*PDF pages 662-663*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit uses of the "execve" system call.

```
GROUP ID: V-258176
RULE ID: SV-258176r1045313
```

#### Rationale

Misuse of privileged functions, either intentionally or unintentionally by authorized users, or by unauthorized external entities that have compromised information system accounts, is a serious and ongoing concern and can have significant adverse impacts on organizations. Auditing the use of privileged functions is one way to detect such misuse and identify the risk from insider threats and the advanced persistent threat.

Satisfies: SRG-OS-000326-GPOS-00126, SRG-OS-000327-GPOS-00127

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "execve" system call with the following command:

```
$ sudo auditctl -l | grep execve

-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -F key=execpriv -a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -F key=execpriv -a always,exit -F arch=b32 -S execve -C gid!=egid -F egid=0 -F key=execpriv -a always,exit -F arch=b64 -S execve -C gid!=egid -F egid=0 -F key=execpriv
```

If the command does not return all lines, or the lines are commented out, this is a finding.

#### Remediation

Configure RHEL 9 to audit the execution of the "execve" system call. Add or update the following file system rules to "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -k execpriv
-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -k execpriv
-a always,exit -F arch=b32 -S execve -C gid!=egid -F egid=0 -k execpriv
-a always,exit -F arch=b64 -S execve -C gid!=egid -F egid=0 -k execpriv
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-002233 Prevent the organization-defined software from executing at higher privilege levels than users executing the software.

- NIST SP 800-53 Revision 4 :: AC-6 (8)

- NIST SP 800-53 Revision 5 :: AC-6 (8)

CCI-002234 Log the execution of privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (9)

- NIST SP 800-53 Revision 5 :: AC-6 (9)

<a id="rec-1-393"></a>

### 1.393 RHEL-09-654015 (Automated)

*PDF pages 664-666*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the chmod, fchmod, and fchmodat system calls.

```
GROUP ID: V-258177
RULE ID: SV-258177r1045316
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000064-GPOS-00033, SRG-OS-000466-GPOS-00210, SRG-OS-000458-GPOS-00203

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "chmod", "fchmod", and "fchmodat" system calls with the following command:

```
$ sudo auditctl -l | grep chmod

-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

If both the "b32" and "b64" audit rules are not defined for the "chmod", "fchmod", and "fchmodat" system calls, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "chmod", "fchmod", and "fchmodat" syscalls. Add or update the following rules in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=unset -k perm_mod
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-394"></a>

### 1.394 RHEL-09-654020 (Automated)

*PDF pages 667-669*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the chown, fchown, fchownat, and lchown system calls.

```
GROUP ID: V-258178
RULE ID: SV-258178r1045319
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000064-GPOS-00033, SRG-OS-000466-GPOS-00210, SRG-OS-000458-GPOS-00203, SRG-OS-000474-GPOS-00219

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "chown", "fchown", "fchownat", and "lchown" system calls with the following command:

```
$ sudo auditctl -l | grep chown

-a always,exit -F arch=b32 -S lchown,fchown,chown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b64 -S chown,fchown,lchown,fchownat -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

If both the "b32" and "b64" audit rules are not defined for the "chown", "fchown", "fchownat", and "lchown" system calls, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "chown", "fchown", "fchownat", and "lchown"" system calls. Add or update the following rules in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F arch=b32 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b64 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=unset -k perm_mod
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-395"></a>

### 1.395 RHEL-09-654025 (Automated)

*PDF pages 670-672*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the setxattr, fsetxattr, lsetxattr, removexattr, fremovexattr, and lremovexattr system calls.

```
GROUP ID: V-258179
RULE ID: SV-258179r1069366
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000458-GPOS-00203, SRG-OS-000462-GPOS-00206, SRG-OS-000463-GPOS-00207, SRG-OS-000471-GPOS-00215, SRG-OS-000474-GPOS-00219, SRG-OS-000466-GPOS-00210, SRG-OS-000064-GPOS-00033

#### Audit

Verify RHEL 9 is configured to audit the execution of the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr", and "lremovexattr" system calls with the following command:

```
$ sudo auditctl -l | grep xattr

-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid=0 -F key=perm_mod
-a always,exit -F arch=b64 -S setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr -F auid=0 -F key=perm_mod
```

If both the "b32" and "b64" audit rules are not defined for the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr", and "lremovexattr" system calls, or any of the lines returned are commented out, this is a finding.

#### Remediation

Configure RHEL 9 to audit the execution of the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr", and "lremovexattr" system calls by adding or updating the following lines to "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-396"></a>

### 1.396 RHEL-09-654030 (Automated)

*PDF pages 673-674*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of umount system calls.

```
GROUP ID: V-258180
RULE ID: SV-258180r1045325
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "umount" command with the following command:

```
$ sudo auditctl -l | grep /usr/bin/umount

-a always,exit -S all -F path=/usr/bin/umount -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-mount
```

If the command does not return an audit rule for "umount" or any of the lines returned are commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "umount" command by adding or updating the following rules in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/umount -F perm=x -F auid>=1000 -F auid!=unset -k privileged-mount
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-397"></a>

### 1.397 RHEL-09-654035 (Automated)

*PDF pages 675-677*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the chacl command.

```
GROUP ID: V-258181
RULE ID: SV-258181r1045328
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000466-GPOS-00210

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "chacl" command with the following command:

```
$ sudo auditctl -l | grep chacl

-a always,exit -S all -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "chacl" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_mod
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-398"></a>

### 1.398 RHEL-09-654040 (Automated)

*PDF pages 678-680*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the setfacl command.

```
GROUP ID: V-258182
RULE ID: SV-258182r1045331
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "setfacl" command with the following command:

```
$ sudo auditctl -l | grep setfacl

-a always,exit -S all -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "setfacl" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_mod
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-399"></a>

### 1.399 RHEL-09-654045 (Automated)

*PDF pages 681-683*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the chcon command.

```
GROUP ID: V-258183
RULE ID: SV-258183r1045334
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account that is being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000468-GPOS-00212, SRG-OS-000471-GPOS-00215, SRG-OS-000463-GPOS-00207, SRG-OS-000465-GPOS-00209

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "chcon" command with the following command:

```
$ sudo auditctl -l | grep chcon

-a always,exit -S all -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_mod
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "chcon" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=unset -k perm_mod
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-400"></a>

### 1.400 RHEL-09-654050 (Automated)

*PDF pages 684-686*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the semanage command.

```
GROUP ID: V-258184
RULE ID: SV-258184r1045337
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000463-GPOS-00207, SRG-OS-000465-GPOS-00209

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "semanage" command with the following command:

```
$ sudo auditctl -l | grep semanage

-a always,exit -S all -F path=/usr/sbin/semanage -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "semanage" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/semanage -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

- 

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-401"></a>

### 1.401 RHEL-09-654055 (Automated)

*PDF pages 687-689*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the setfiles command.

```
GROUP ID: V-258185
RULE ID: SV-258185r1045340
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000463-GPOS-00207, SRG-OS-000465-GPOS-00209

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "setfiles" command with the following command:

```
$ sudo auditctl -l | grep setfiles

-a always,exit -S all -F path=/usr/sbin/setfiles -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "setfiles" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/setfiles -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

- 

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-402"></a>

### 1.402 RHEL-09-654060 (Automated)

*PDF pages 690-692*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the setsebool command.

```
GROUP ID: V-258186
RULE ID: SV-258186r1045343
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000463-GPOS-00207, SRG-OS-000465-GPOS-00209

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "setsebool" command with the following command:

```
$ sudo auditctl -l | grep setsebool

-a always,exit -S all -F path=/usr/sbin/setsebool -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate an audit event for any successful/unsuccessful use of the "setsebool " command by adding or updating the following rules in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F path=/usr/sbin/setsebool -F perm=x -F auid>=1000 -F auid!=unset -F key=privileged
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-403"></a>

### 1.403 RHEL-09-654065 (Automated)

*PDF pages 693-695*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the rename, unlink, rmdir, renameat, and unlinkat system calls.

```
GROUP ID: V-258187
RULE ID: SV-258187r1045346
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000466-GPOS-00210, SRG-OS-000467-GPOS-00211, SRG-OS-000468-GPOS-00212

#### Audit

Verify that RHEL 9 is configured to audit successful/unsuccessful attempts to use the "rename", "unlink", "rmdir", "renameat", and "unlinkat" system calls with the following command:

```
$ sudo auditctl -l | grep 'rename\|unlink\|rmdir'

-a always,exit -F arch=b32 -S unlink,rename,rmdir,unlinkat,renameat -F auid>=1000 -F auid!=-1 -F key=delete
-a always,exit -F arch=b64 -S rename,rmdir,unlink,unlinkat,renameat -F auid>=1000 -F auid!=-1 -F key=delete
```

If the command does not return an audit rule for "rename", "unlink", "rmdir", "renameat", and "unlinkat" or any of the lines returned are commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate an audit event for any successful/unsuccessful use of the "rename", "unlink", "rmdir", "renameat", and "unlinkat" system calls by adding or updating the following rules in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F arch=b32 -S rename,unlink,rmdir,renameat,unlinkat -F auid>=1000 -F auid!=unset -k delete
-a always,exit -F arch=b64 -S rename,unlink,rmdir,renameat,unlinkat -F auid>=1000 -F auid!=unset -k delete
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-404"></a>

### 1.404 RHEL-09-654070 (Automated)

*PDF pages 696-699*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the truncate, ftruncate, creat, open, openat, and open_by_handle_at system calls.

```
GROUP ID: V-258188
RULE ID: SV-258188r1045349
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000064-GPOS-00033, SRG-OS-000458-GPOS-00203, SRG-OS-000461-GPOS-00205

#### Audit

Verify that RHEL 9 is configured to audit successful/unsuccessful attempts to use the "truncate", "ftruncate", "creat", "open", "openat", and "open_by_handle_at" system calls with the following command:

```
$ sudo auditctl -l | grep 'open\b\|openat\|open_by_handle_at\|truncate\|creat'

-a always,exit -F arch=b32 -S open,creat,truncate,ftruncate,openat,open_by_handle_at -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=perm_access
-a always,exit -F arch=b64 -S open,truncate,ftruncate,creat,openat,open_by_handle_at -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=perm_access
-a always,exit -F arch=b32 -S open,creat,truncate,ftruncate,openat,open_by_handle_at -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=perm_access
-a always,exit -F arch=b64 -S open,truncate,ftruncate,creat,openat,open_by_handle_at -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=perm_access
```

If the output does not produce rules containing "-F exit=-EPERM", this is a finding. If the output does not produce rules containing "-F exit=-EACCES", this is a finding. If the command does not return an audit rule for "truncate", "ftruncate", "creat", "open", "openat", and "open_by_handle_at" or any of the lines returned are commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate an audit event for any successful/unsuccessful use of the "truncate", "ftruncate", "creat", "open", "openat", and "open_by_handle_at" system calls by adding or updating the following rules in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F arch=b32 -S truncate,ftruncate,creat,open,openat,open_by_handle_at -F exit=-EPERM -F auid>=1000 -F auid!=unset -k perm_access
-a always,exit -F arch=b64 -S truncate,ftruncate,creat,open,openat,open_by_handle_at -F exit=-EPERM -F auid>=1000 -F auid!=unset -k perm_access

-a always,exit -F arch=b32 -S truncate,ftruncate,creat,open,openat,open_by_handle_at -F exit=-EACCES -F auid>=1000 -F auid!=unset -k perm_access
-a always,exit -F arch=b64 -S truncate,ftruncate,creat,open,openat,open_by_handle_at -F exit=-EACCES -F auid>=1000 -F auid!=unset -k perm_access
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-405"></a>

### 1.405 RHEL-09-654075 (Automated)

*PDF pages 700-702*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the delete_module system call.

```
GROUP ID: V-258189
RULE ID: SV-258189r1045352
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000471-GPOS-00216, SRG-OS-000477-GPOS-00222

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "delete_module" system call with the following command:

```
$ sudo auditctl -l | grep delete_module

-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=-1 -F key=module_chng
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=-1 -F key=module_chng
```

If both the "b32" and "b64" audit rules are not defined for the "delete_module" system call, or any of the lines returned are commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate an audit event for any successful/unsuccessful use of the "delete_module" system call by adding or updating the following rules in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=unset -k module_chng
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=unset -k module_chng
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

- 

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-406"></a>

### 1.406 RHEL-09-654080 (Automated)

*PDF pages 703-705*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the init_module and finit_module system calls.

```
GROUP ID: V-258190
RULE ID: SV-258190r1045355
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000471-GPOS-00216, SRG-OS-000477-GPOS-00222

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "init_module" and "finit_module" system calls with the following command:

```
$ sudo auditctl -l | grep init_module

-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -F key=module_chng
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -F key=module_chng
```

If both the "b32" and "b64" audit rules are not defined for the "init_module" system call, or any of the lines returned are commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate an audit event for any successful/unsuccessful use of the "init_module" and "finit_module" system calls by adding or updating the following rules in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k module_chng
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k module_chng
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000130 Ensure that audit records containing information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 a

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

- 

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

