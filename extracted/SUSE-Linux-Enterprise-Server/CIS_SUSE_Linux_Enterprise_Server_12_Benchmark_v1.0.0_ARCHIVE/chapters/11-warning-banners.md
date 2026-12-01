# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 11 Warning Banners

Presenting a warning message prior to the normal user login may assist the prosecution of trespassers on the computer system. Changing some of these login banners also has the side effect of hiding OS version information and other detailed system information from attackers attempting to target specific exploits at a system.

Guidelines published by the US Department of Defense require that warning messages include at least the name of the organization that owns the system, the fact that the system is subject to monitoring and that such monitoring is in compliance with local statutes, and that use of the system implies consent to such monitoring. It is important that the organization's legal counsel review the content of all messages before any system modifications are made, as these warning messages are inherently site-specific. More information (including citations of relevant case law) can be found at http://www.justice.gov/criminal/cybercrime/

**Note:** The text provided in the remediation actions for these items is intended as an example only. Please edit to include the specific text for your organization as approved by your legal department.

<a id="rec-11-1"></a>

### 11.1 Set Warning Banner for Standard Login Services (Scored)

*PDF pages 144-145*

> **Derived for automation** (not CIS text): /etc/motd owner=root group=root; /etc/motd mode=644; /etc/issue owner=root group=root

#### Profile Applicability

  Level 1

#### Description

The contents of the `/etc/issue` file are displayed prior to the login prompt on the system's console and serial devices, and also prior to logins via telnet. The contents of the `/etc/motd` file is generally displayed after all successful logins, no matter where the user is logging in from, but is thought to be less useful because it only provides notification to the user after the machine has been accessed.

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Consult with your organization's legal counsel for the appropriate wording for your specific organization.

#### Audit

Run the following commands and ensure that the files exist and have the correct permissions.

```
# /bin/ls -l /etc/motd
-rw-r--r-- 1 root root 2055 Jan 30 16:30 /etc/motd

# ls /etc/issue
-rw-r--r-- 1 root root 2055 Jan 30 16:30 /etc/issue

# ls /etc/issue.net
-rw-r--r-- 1 root root 2055 Jan 30 16:30 /etc/issue.net
```

The commands above simply validate the presence of the `/etc/motd`, `/etc/issue` and `/etc/issue.net` files. Review the contents of these files with the "`cat`" command and ensure that it is appropriate for your organization.

#### Remediation

```
# touch /etc/motd
# echo "Authorized uses only. All activity may be \
monitored and reported." > /etc/issue
# echo "Authorized uses only. All activity may be \
monitored and reported." > /etc/issue.net

# chown root:root /etc/motd
# chmod 644 /etc/motd
# chown root:root /etc/issue
# chmod 644 /etc/issue
# chown root:root /etc/issue.net
# chmod 644 /etc/issue.net
```

<a id="rec-11-2"></a>

### 11.2 Remove OS Information from Login Warning Banners (Scored)

*PDF pages 145-146*

#### Profile Applicability

  Level 1

#### Description

Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If `mingetty(8)` supports the following options, they display operating system information:

`\m` - machine architecture (`uname -m`) `\r` - operating system release (`uname -r`) `\s` - operating system name `\v` - operating system version (`uname -v`)

#### Rationale

Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the "`uname -a`" command once they have logged in.

#### Audit

Perform the following commands to check if OS information is set to be displayed in the system login banners:

```
# egrep '(\\v|\\r|\\m|\\s)' /etc/issue
# egrep '(\\v|\\r|\\m|\\s)' /etc/motd
# egrep'(\\v|\\r|\\m|\\s)' /etc/issue.net
```

#### Remediation

Edit the `/etc/motd`, `/etc/issue` and `/etc/issue.net` files and remove any lines containing `\m`, `\r`, `\s` or `\v`.

<a id="rec-11-3"></a>

### 11.3 Set Graphical Warning Banner (Not Scored)

*PDF pages 146-147*

#### Profile Applicability

  Level 1

#### Description

Suse can use either the GNOME Display Manager or KDM for login session management.  The remediation action for this item sets a warning message for GDM and KDM users before they log in.

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Consult with your organization's legal counsel for the appropriate wording for your specific organization.

#### Audit

```
# grep GreetString /usr/share/kde4/config/kdm/kdmrc
# gconftool-2 -get /apps/gdm/simple-greeter/banner_message_text
```

Ensure the above commands return results consistent with your organizations policy.

#### Remediation

Set the GreetString parameter under the [X-*-Greeter] section in /usr/share/kde4/config/kdm/kdmrc file:

```
GreetString=Authorized users only. All activity may be monitored and reported.
```

Set GDM warning banner:

```
# /bin/su -s /bin/sh gdm
# gconftool-2 -direct -config-source=xml:readwrite:$HOME/.gconf -type bool -set /apps/gdm/simple-greeter/banner_message_enable true
# gconftool-2 -direct -config-source=xml:readwrite:$HOME/.gconf -t string -s /apps/gdm/simple-greeter/banner_message_text "Authorized uses only. All activity may be monitored and reported."
```

Restart gdm for these settings to take effect.
