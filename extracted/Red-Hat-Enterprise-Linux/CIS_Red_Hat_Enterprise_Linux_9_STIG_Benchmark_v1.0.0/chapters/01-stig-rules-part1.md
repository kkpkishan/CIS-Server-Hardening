# CIS Red Hat Enterprise Linux 9 STIG Benchmark v1.0.0

[Back to index](../README.md)

## 1 STIG RULES

Red Hat Enterprise Linux 9

Secure Technical Implementation Guide (STIG)

Version: 2 Release: 4 Benchmark

Date: 02 Apr 2025

CLASSIFICATION unclassified

<a id="rec-1-1"></a>

### 1.1 RHEL-09-171011 (Manual)

*PDF pages 22-25*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a graphical user logon.

```
GROUP ID: V-270174
RULE ID: SV-270174r1044831
```

#### Rationale

Display of a standardized and approved use notification before granting access to the operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users and are not required when such human interfaces do not exist.

The banner must be formatted in accordance with applicable DOD policy. Use the following verbiage for operating systems that can accommodate banners of 1300 characters:

"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."

Satisfies: SRG-OS-000023-GPOS-00006, SRG-OS-000228-GPOS-00088

#### Audit

**Note:** This requirement assumes the use of the RHEL 9 default graphical user interface, Gnome Shell. If the system does not have any graphical user interface installed, this requirement is Not Applicable. Verify RHEL 9 displays the Standard Mandatory DOD Notice and Consent Banner before granting access to the operating system via a graphical user logon. Check that the operating system displays the exact Standard Mandatory DOD Notice and Consent Banner text with the command:

```
$ gsettings get org.gnome.login-screen banner-message-text

banner-message-text=
'You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.\nBy using this IS (which includes any device attached to this IS), you consent to the following conditions:\n-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.\n-At any time, the USG may inspect and seize data stored on this IS.\n-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.\n-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.\n-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details. '
```

**Note:** The "\n " characters are for formatting only. They will not be displayed on the graphical interface. If the banner does not match the Standard Mandatory DOD Notice and Consent Banner exactly, this is a finding.

#### Remediation

Configure the operating system to display the Standard Mandatory DOD Notice and Consent Banner before granting access to the system. Add the following lines to the [org/gnome/login-screen] section of the "/etc/dconf/db/local.d/01-banner-message":

```
banner-message-text='You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.\nBy using this IS (which includes any device attached to this IS), you consent to the following conditions:\n-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.\n-At any time, the USG may inspect and seize data stored on this IS.\n-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.\n-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.\n-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details. '
```

**Note:** The "\n " characters are for formatting only. They will not be displayed on the graphical interface. Run the following command to update the database:

```
$ sudo dconf update
```

#### Additional Information

CCI-000048 Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a

- NIST SP 800-53 Revision 4 :: AC-8 a

- NIST SP 800-53 Revision 5 :: AC-8 a

- NIST SP 800-53A :: AC-8.1 (ii)

<a id="rec-1-2"></a>

### 1.2 RHEL-09-211010 (Manual)

*PDF pages 26-26*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must be a vendor-supported release.

```
GROUP ID: V-257777
RULE ID: SV-257777r991589
```

#### Rationale

An operating system release is considered "supported" if the vendor continues to provide security patches for the product. With an unsupported release, it will not be possible to resolve security issues discovered in the system software.

Red Hat offers the Extended Update Support (EUS) add-on to a Red Hat Enterprise Linux subscription, for a fee, for those customers who wish to standardize on a specific minor release for an extended period.

#### Audit

Verify that the version or RHEL 9 is vendor supported with the following command:

```
$ cat /etc/redhat-release

Red Hat Enterprise Linux release 9.2 (Plow)
```

If the installed version of RHEL 9 is not supported, this is a finding.

#### Remediation

Upgrade to a supported version of RHEL 9.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-3"></a>

### 1.3 RHEL-09-211015 (Manual)

*PDF pages 27-28*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 vendor packaged system security patches and updates must be installed and up to date.

```
GROUP ID: V-257778
RULE ID: SV-257778r991589
```

#### Rationale

Installing software updates is a fundamental mitigation against the exploitation of publicly known vulnerabilities. If the most recent security patches and updates are not installed, unauthorized users may take advantage of weaknesses in the unpatched software. The lack of prompt attention to patching could result in a system compromise.

#### Audit

Verify RHEL 9 security patches and updates are installed and up to date. Updates are required to be applied with a frequency determined by organizational policy. Obtain the list of available package security updates from Red Hat. The URL for updates is https://access.redhat.com/errata-search/. It is important to note that updates provided by Red Hat may not be present on the system if the underlying packages are not installed. Check that the available package security updates have been installed on the system with the following command:

```
$ dnf history list | more

    ID | Command line | Date and time | Action(s) | Altered -------------------------------------------------------------------------------
   70 | install aide | 2023-03-05 10:58 | Install | 1
   69 | update -y | 2023-03-04 14:34 | Update | 18 EE
   68 | install vlc | 2023-02-21 17:12 | Install | 21
   67 | update -y | 2023-02-21 17:04 | Update | 7 EE
```

Typical update frequency may be overridden by Information Assurance Vulnerability Alert (IAVA) notifications from CYBERCOM. If the system is in noncompliance with the organizational patching policy, this is a finding.

#### Remediation

Install RHEL 9 security patches and updates at the organizationally defined frequency. If system updates are installed via a centralized repository that is configured on the system, all updates can be installed with the following command:

```
$ sudo dnf update
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-4"></a>

### 1.4 RHEL-09-211020 (Manual)

*PDF pages 29-32*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a command line user logon.

```
GROUP ID: V-257779
RULE ID: SV-257779r958390
```

#### Rationale

Display of a standardized and approved use notification before granting access to the operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via login interfaces with human users and are not required when such human interfaces do not exist.

Satisfies: SRG-OS-000023-GPOS-00006, SRG-OS-000228-GPOS-00088

#### Audit

Verify RHEL 9 displays the Standard Mandatory DOD Notice and Consent Banner before granting access to the operating system via a command line user logon. Check that a banner is displayed at the command line login screen with the following command: $ sudo cat /etc/issue If the banner is set correctly it will return the following text:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."

If the banner text does not match the Standard Mandatory DOD Notice and Consent Banner exactly, or the line is commented out, this is a finding.
```

#### Remediation

Configure RHEL 9 to display the Standard Mandatory DOD Notice and Consent Banner before granting access to the system via command line logon. Edit the "/etc/issue" file to replace the default text with the Standard Mandatory DOD Notice and Consent Banner. The DOD-required text is:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests -- not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

#### Additional Information

CCI-000048 Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a

- NIST SP 800-53 Revision 4 :: AC-8 a

- NIST SP 800-53 Revision 5 :: AC-8 a

- NIST SP 800-53A :: AC-8.1 (ii) CCI-001384 For publicly accessible systems, display system use information with organization-defined conditions before granting further access to the publicly accessible system.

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

- NIST SP 800-53A :: AC-8.2 (ii)

CCI-001388 For publicly accessible systems, includes a description of the authorized uses of the system.

- NIST SP 800-53 :: AC-8 c

- NIST SP 800-53 Revision 4 :: AC-8 c 3

- NIST SP 800-53 Revision 5 :: AC-8 c 3

- NIST SP 800-53A :: AC-8.2 (iii)

<a id="rec-1-5"></a>

### 1.5 RHEL-09-211030 (Automated)

*PDF pages 33-33*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The graphical display manager must not be the default target on RHEL 9 unless approved.

```
GROUP ID: V-257781
RULE ID: SV-257781r991589
```

#### Rationale

Unnecessary service packages must not be installed to decrease the attack surface of the system. Graphical display managers have a long history of security vulnerabilities and must not be used, unless approved and documented.

#### Audit

Verify that RHEL 9 is configured to boot to the command line:

```
$ systemctl get-default

multi-user.target
```

If the system default target is not set to "multi-user.target" and the information system security officer (ISSO) lacks a documented requirement for a graphical user interface, this is a finding.

#### Remediation

Document the requirement for a graphical user interface with the ISSO or set the default target to multi-user with the following command:

```
$ sudo systemctl set-default multi-user.target
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-6"></a>

### 1.6 RHEL-09-211035 (Automated)

*PDF pages 34-35*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must enable the hardware random number generator entropy gatherer service.

```
GROUP ID: V-257782
RULE ID: SV-257782r991589
```

#### Rationale

The most important characteristic of a random number generator is its randomness, namely its ability to deliver random numbers that are impossible to predict. Entropy in computer security is associated with the unpredictability of a source of randomness. The random source with high entropy tends to achieve a uniform distribution of random values. Random number generators are one of the most important building blocks of cryptosystems.

The rngd service feeds random data from hardware device to kernel random device. Quality (nonpredictable) random number generation is important for several security functions (i.e., ciphers).

#### Audit

**Note:** For RHEL 9 systems running with kernel FIPS mode enabled as specified by RHEL-09-671010, this requirement is Not Applicable. Verify that RHEL 9 has enabled the hardware random number generator entropy gatherer service with the following command:

```
$ systemctl is-active rngd

active
```

If the "rngd" service is not active, this is a finding.

#### Remediation

Install the rng-tools package with the following command:

```
$ sudo dnf install rng-tools
```

Then enable the rngd service run the following command:

```
$ sudo systemctl enable --now rngd
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-7"></a>

### 1.7 RHEL-09-211040 (Automated)

*PDF pages 36-36*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 systemd-journald service must be enabled.

```
GROUP ID: V-257783
RULE ID: SV-257783r991562
```

#### Rationale

In the event of a system failure, RHEL 9 must preserve any information necessary to determine cause of failure and any information necessary to return to operations with least disruption to system processes.

#### Audit

Verify that "systemd-journald" is active with the following command:

```
$ systemctl is-active systemd-journald

active
```

If the systemd-journald service is not active, this is a finding.

#### Remediation

To enable the systemd-journald service, run the following command:

```
$ sudo systemctl enable --now systemd-journald
```

#### References

1. CIS Recommendation: "Ensure journald service is enabled and active"

#### Additional Information

CCI-001665 Preserve organization-defined system state information in the event of a system failure.

- NIST SP 800-53 :: SC-24

- NIST SP 800-53 Revision 4 :: SC-24

- NIST SP 800-53 Revision 5 :: SC-24

- NIST SP 800-53A :: SC-24.1 (v)

<a id="rec-1-8"></a>

### 1.8 RHEL-09-211045 (Automated)

*PDF pages 37-37*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The systemd Ctrl-Alt-Delete burst key sequence in RHEL 9 must be disabled.

```
GROUP ID: V-257784
RULE ID: SV-257784r1044832
```

#### Rationale

A locally logged-on user who presses Ctrl-Alt-Delete when at the console can reboot the system. If accidentally pressed, as could happen in the case of a mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot. In a graphical user environment, risk of unintentional reboot from the Ctrl-Alt-Delete sequence is reduced because the user will be prompted before any action is taken.

Satisfies: SRG-OS-000324-GPOS-00125, SRG-OS-000480-GPOS-00227

#### Audit

Verify RHEL 9 is configured to not reboot the system when Ctrl-Alt-Delete is pressed seven times within two seconds with the following command:

```
$ grep -i ctrl /etc/systemd/system.conf

CtrlAltDelBurstAction=none
```

If the "CtrlAltDelBurstAction" is not set to "none", commented out, or is missing, this is a finding.

#### Remediation

Configure the system to disable the CtrlAltDelBurstAction by added or modifying the following line in the "/etc/systemd/system.conf" configuration file:

```
CtrlAltDelBurstAction=none
```

Reload the daemon for this change to take effect.

```
$ sudo systemctl daemon-reload
```

#### Additional Information

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-9"></a>

### 1.9 RHEL-09-211050 (Automated)

*PDF pages 38-38*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The x86 Ctrl-Alt-Delete key sequence must be disabled on RHEL 9.

```
GROUP ID: V-257785
RULE ID: SV-257785r1044833
```

#### Rationale

A locally logged-on user who presses Ctrl-Alt-Delete when at the console can reboot the system. If accidentally pressed, as could happen in the case of a mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot. In a graphical user environment, risk of unintentional reboot from the Ctrl-Alt-Delete sequence is reduced because the user will be prompted before any action is taken.

Satisfies: SRG-OS-000324-GPOS-00125, SRG-OS-000480-GPOS-00227

#### Audit

Verify RHEL 9 is not configured to reboot the system when Ctrl-Alt-Delete is pressed with the following command:

```
$ sudo systemctl status ctrl-alt-del.target

ctrl-alt-del.target
Loaded: masked (Reason: Unit ctrl-alt-del.target is masked.)
Active: inactive (dead)
```

If the "ctrl-alt-del.target" is loaded and not masked, this is a finding.

#### Remediation

Configure RHEL 9 to disable the ctrl-alt-del.target with the following command:

```
$ sudo systemctl disable --now ctrl-alt-del.target
$ sudo systemctl mask --now ctrl-alt-del.target
```

#### Additional Information

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-10"></a>

### 1.10 RHEL-09-211055 (Automated)

*PDF pages 39-39*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 debug-shell systemd service must be disabled.

```
GROUP ID: V-257786
RULE ID: SV-257786r1044834
```

#### Rationale

The debug-shell requires no authentication and provides root privileges to anyone who has physical access to the machine. While this feature is disabled by default, masking it adds an additional layer of assurance that it will not be enabled via a dependency in systemd. This also prevents attackers with physical access from trivially bypassing security on the machine through valid troubleshooting configurations and gaining root access when the system is rebooted.

Satisfies: SRG-OS-000324-GPOS-00125, SRG-OS-000480-GPOS-00227

#### Audit

Verify RHEL 9 is configured to mask the debug-shell systemd service with the following command:

```
$ sudo systemctl status debug-shell.service

debug-shell.service
Loaded: masked (Reason: Unit debug-shell.service is masked.)
Active: inactive (dead)
```

If the "debug-shell.service" is loaded and not masked, this is a finding.

#### Remediation

Configure RHEL 9 to mask the debug-shell systemd service with the following command:

```
$ sudo systemctl disable --now debug-shell.service
$ sudo systemctl mask --now debug-shell.service
```

#### Additional Information

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-11"></a>

### 1.11 RHEL-09-212010 (Automated)

*PDF pages 40-41*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must require a boot loader superuser password.

```
GROUP ID: V-257787
RULE ID: SV-257787r1044836
```

#### Rationale

To mitigate the risk of unauthorized access to sensitive information by entities that have been issued certificates by DOD-approved PKIs, all DOD systems (e.g., web servers and web portals) must be properly configured to incorporate access control methods that do not rely solely on the possession of a certificate for access. Successful authentication must not automatically give an entity access to an asset or security boundary. Authorization procedures and controls must be implemented to ensure each authenticated entity also has a validated and current authorization. Authorization is the process of determining whether an entity, once authenticated, is permitted to access a specific asset. Information systems use access control policies and enforcement mechanisms to implement this requirement.

Password protection on the boot loader configuration ensures users with physical access cannot trivially alter important bootloader settings. These include which kernel to use, and whether to enter single-user mode.

#### Audit

Verify the boot loader superuser password has been set with the following command:

```
$ sudo grep password_pbkdf2 /etc/grub2.cfg

password_pbkdf2  <superusers-accountname>   ${GRUB2_PASSWORD}
```

To verify the boot loader superuser account password has been set and the password encrypted, run the following command:

```
$ sudo cat /boot/grub2/user.cfg

GRUB2_PASSWORD=grub.pbkdf2.sha512.10000.C4E08AC72FBFF7E837FD267BFAD7AEB3D42DDC 2C99F2A94DD5E2E75C2DC331B719FE55D9411745F82D1B6CFD9E927D61925F9BBDD1CFAA0080E0 916F7AB46E0D.1302284FCCC52CD73BA3671C6C12C26FF50BA873293B24EE2A96EE3B57963E6D7
0C83964B473EC8F93B07FE749AA6710269E904A9B08A6BBACB00A2D242AD828
```

If a "GRUB2_PASSWORD" is not set, this is a finding.

#### Remediation

Configure RHEL 9 to require a grub bootloader password for the grub superuser account. Generate an encrypted grub2 password for the grub superuser account with the following command:

```
$ sudo grub2-setpassword
Enter password:
Confirm password:
```

#### References

1. CIS Recommendation: "Ensure bootloader password is set"

#### Additional Information

CCI-000213 Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3

- NIST SP 800-53 Revision 4 :: AC-3

- NIST SP 800-53 Revision 5 :: AC-3

- NIST SP 800-53A :: AC-3.1

<a id="rec-1-12"></a>

### 1.12 RHEL-09-212015 (Automated)

*PDF pages 42-42*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the ability of systemd to spawn an interactive boot process.

```
GROUP ID: V-257788
RULE ID: SV-257788r1044838
```

#### Rationale

Using interactive or recovery boot, the console user could disable auditing, firewalls, or other services, weakening system security.

#### Audit

Verify that GRUB 2 is configured to disable interactive boot. Check that the current GRUB 2 configuration disables the ability of systemd to spawn an interactive boot process with the following command:

```
$ sudo grubby --info=ALL | grep args | grep 'systemd.confirm_spawn'
```

If any output is returned, this is a finding.

#### Remediation

Configure the current GRUB 2 configuration to disable the ability of systemd to spawn an interactive boot process with the following command:

```
$ sudo grubby --update-kernel=ALL --remove-args="systemd.confirm_spawn"
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-13"></a>

### 1.13 RHEL-09-212020 (Manual)

*PDF pages 43-44*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must require a unique superusers name upon booting into single-user and maintenance modes.

```
GROUP ID: V-257789
RULE ID: SV-257789r1069356
```

#### Rationale

Having a nondefault grub superuser username makes password-guessing attacks less effective.

#### Audit

Verify the boot loader superuser account has been set with the following command:

```
$ sudo grep -A1 "superusers" /etc/grub2.cfg

set superusers="<accountname>"
export superusers
password_pbkdf2 <accountname> ${GRUB2_PASSWORD}
```

Verify is not a common name such as root, admin, or administrator. If superusers contains easily guessable usernames, this is a finding.

#### Remediation

Configure RHEL 9 to have a unique username for the grub superuser account. Edit the "/etc/grub.d/01_users" file and add or modify the following lines with a nondefault username for the superuser account:

```
set superusers="<accountname>"
export superusers
```

Once the superuser account has been added, update the grub.cfg file by running: Regenerate the GRUB configuration:

```
$ sudo grub2-mkconfig -o /boot/grub2/grub.cfg
```

Reboot the system:

```
$ sudo reboot
```

#### Additional Information

CCI-000213 Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3

- NIST SP 800-53 Revision 4 :: AC-3

- NIST SP 800-53 Revision 5 :: AC-3

- NIST SP 800-53A :: AC-3.1

<a id="rec-1-14"></a>

### 1.14 RHEL-09-212025 (Automated)

*PDF pages 45-45*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /boot/grub2/grub.cfg file must be group-owned by root.

```
GROUP ID: V-257790
RULE ID: SV-257790r991589
```

#### Rationale

The "root" group is a highly privileged group. Furthermore, the group-owner of this file should not have any access privileges anyway.

#### Audit

Verify the group ownership of the "/boot/grub2/grub.cfg" file with the following command:

```
$ sudo stat -c "%G %n" /boot/grub2/grub.cfg

root /boot/grub2/grub.cfg
```

If "/boot/grub2/grub.cfg" file does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file /boot/grub2/grub.cfg to root by running the following command:

```
$ sudo chgrp root /boot/grub2/grub.cfg
```

#### References

1. CIS Recommendation: "Ensure access to bootloader config is configured"

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-15"></a>

### 1.15 RHEL-09-212030 (Automated)

*PDF pages 46-46*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /boot/grub2/grub.cfg file must be owned by root.

```
GROUP ID: V-257791
RULE ID: SV-257791r991589
```

#### Rationale

The " /boot/grub2/grub.cfg" file stores sensitive system configuration. Protection of this file is critical for system security.

#### Audit

Verify the ownership of the "/boot/grub2/grub.cfg" file with the following command:

```
$ sudo stat -c "%U %n" /boot/grub2/grub.cfg

root /boot/grub2/grub.cfg
```

If "/boot/grub2/grub.cfg" file does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the file /boot/grub2/grub.cfg to root by running the following command:

```
$ sudo chown root /boot/grub2/grub.cfg
```

#### References

1. CIS Recommendation: "Ensure access to bootloader config is configured"

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-16"></a>

### 1.16 RHEL-09-212035 (Automated)

*PDF pages 47-48*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable virtual system calls.

```
GROUP ID: V-257792
RULE ID: SV-257792r1044842
```

#### Rationale

System calls are special routines in the Linux kernel, which userspace applications ask to do privileged tasks. Invoking a system call is an expensive operation because the processor must interrupt the currently executing task and switch context to kernel mode and then back to userspace after the system call completes. Virtual system calls map into user space a page that contains some variables and the implementation of some system calls. This allows the system calls to be executed in userspace to alleviate the context switching expense.

Virtual system calls provide an opportunity of attack for a user who has control of the return instruction pointer. Disabling virtual system calls help to prevent return oriented programming (ROP) attacks via buffer overflows and overruns. If the system intends to run containers based on RHEL 6 components, then virtual system calls will need enabled so the components function properly.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000134-GPOS-00068

#### Audit

Verify the current GRUB 2 configuration disables virtual system calls with the following command:

```
$ sudo grubby --info=ALL | grep args | grep -v 'vsyscall=none'
```

If any output is returned, this is a finding. Check that virtual system calls are disabled by default to persist in kernel updates with the following command:

```
$ sudo grep vsyscall /etc/default/grub

GRUB_CMDLINE_LINUX="vsyscall=none"
```

If "vsyscall" is not set to "none", is missing or commented out, and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Document the use of virtual system calls with the ISSO as an operational requirement or disable them with the following command:

```
$ sudo grubby --update-kernel=ALL --args="vsyscall=none"
```

Add or modify the following line in "/etc/default/grub" to ensure the configuration survives kernel updates:

```
GRUB_CMDLINE_LINUX="vsyscall=none"
```

#### Additional Information

CCI-001084 Isolate security functions from nonsecurity functions.

- NIST SP 800-53 :: SC-3

- NIST SP 800-53 Revision 4 :: SC-3

- NIST SP 800-53 Revision 5 :: SC-3

- NIST SP 800-53A :: SC-3.1 (ii)

<a id="rec-1-17"></a>

### 1.17 RHEL-09-212040 (Automated)

*PDF pages 49-50*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must clear the page allocator to prevent use-after-free attacks.

```
GROUP ID: V-257793
RULE ID: SV-257793r1044843
```

#### Rationale

Poisoning writes an arbitrary value to freed pages, so any modification or reference to that page after being freed or before being initialized will be detected and prevented. This prevents many types of use-after-free vulnerabilities at little performance cost. Also prevents leak of data and detection of corrupted memory.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000134-GPOS-00068

#### Audit

Verify that GRUB 2 is configured to enable page poisoning to mitigate use-after-free vulnerabilities. Check that the current GRUB 2 configuration has page poisoning enabled with the following command:

```
$ sudo grubby --info=ALL | grep args | grep -v 'page_poison=1'
```

If any output is returned, this is a finding. Check that page poisoning is enabled by default to persist in kernel updates with the following command:

```
$ sudo grep page_poison /etc/default/grub

GRUB_CMDLINE_LINUX="page_poison=1"
```

If "page_poison" is not set to "1", is missing or commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enable page poisoning with the following commands:

```
$ sudo grubby --update-kernel=ALL --args="page_poison=1"
```

Add or modify the following line in "/etc/default/grub" to ensure the configuration survives kernel updates:

```
GRUB_CMDLINE_LINUX="page_poison=1"
```

#### Additional Information

CCI-001084 Isolate security functions from nonsecurity functions.

- NIST SP 800-53 :: SC-3

- NIST SP 800-53 Revision 4 :: SC-3

- NIST SP 800-53 Revision 5 :: SC-3

- NIST SP 800-53A :: SC-3.1 (ii)

<a id="rec-1-18"></a>

### 1.18 RHEL-09-212045 (Automated)

*PDF pages 51-52*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must clear memory when it is freed to prevent use-after-free attacks.

```
GROUP ID: V-257794
RULE ID: SV-257794r1069362
```

#### Rationale

Some adversaries launch attacks with the intent of executing code in nonexecutable regions of memory or in memory locations that are prohibited. Security safeguards employed to protect memory include, for example, data execution prevention and address space layout randomization. Data execution prevention safeguards can be either hardware-enforced or software-enforced with hardware providing the greater strength of mechanism.

Poisoning writes an arbitrary value to freed pages, so any modification or reference to that page after being freed or before being initialized will be detected and prevented. This prevents many types of use-after-free vulnerabilities at little performance cost. Also prevents leak of data and detection of corrupted memory.

init_on_free is a Linux kernel boot parameter that enhances security by initializing memory regions when they are freed, preventing data leakage. This process ensures that stale data in freed memory cannot be accessed by malicious programs.

SLUB canaries add a randomized value (canary) at the end of SLUB-allocated objects to detect memory corruption caused by buffer overflows or underflows. Redzoning adds padding (red zones) around SLUB-allocated objects to detect overflows or underflows by triggering a fault when adjacent memory is accessed. SLUB canaries are often more efficient and provide stronger detection against buffer overflows compared to redzoning. SLUB canaries are supported in hardened Linux kernels like the ones provided by Linux-hardened.

SLAB objects are blocks of physically contiguous memory. SLUB is the unqueued SLAB allocator.

Satisfies: SRG-OS-000433-GPOS-00192, SRG-OS-000134-GPOS-00068

#### Audit

Verify that GRUB2 is configured to mitigate use-after-free vulnerabilities by employing memory poisoning. Inspect the "GRUB_CMDLINE_LINUX" entry of /etc/default/grub as follows:

```
$ sudo grep -i grub_cmdline_linux /etc/default/grub

GRUB_CMDLINE_LINUX="... init_on_free=1"
```

If "init_on_free=1" is missing or commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enable init_on_free with the following command:

```
$ sudo grubby --update-kernel=ALL --args="init_on_free=1"
```

Regenerate the GRUB configuration:

```
$ sudo grub2-mkconfig -o /boot/grub2/grub.cfg
```

Reboot the system:

```
$ sudo reboot
```

#### Additional Information

CCI-001084 Isolate security functions from nonsecurity functions.

- NIST SP 800-53 :: SC-3

- NIST SP 800-53 Revision 4 :: SC-3

- NIST SP 800-53 Revision 5 :: SC-3

- NIST SP 800-53A :: SC-3.1 (ii)

CCI-002824 Implement organization-defined controls to protect its memory from unauthorized code execution.

- NIST SP 800-53 Revision 4 :: SI-16

- NIST SP 800-53 Revision 5 :: SI-16

<a id="rec-1-19"></a>

### 1.19 RHEL-09-212050 (Automated)

*PDF pages 53-54*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must enable mitigations against processor-based vulnerabilities.

```
GROUP ID: V-257795
RULE ID: SV-257795r1044845
```

#### Rationale

Kernel page-table isolation is a kernel feature that mitigates the Meltdown security vulnerability and hardens the kernel against attempts to bypass kernel address space layout randomization (KASLR).

Satisfies: SRG-OS-000433-GPOS-00193, SRG-OS-000095-GPOS-00049

#### Audit

Verify RHEL 9 enables kernel page-table isolation with the following command:

```
$ sudo grubby --info=ALL | grep args | grep -v 'pti=on'
```

If any output is returned, this is a finding. Check that kernel page-table isolation is enabled by default to persist in kernel updates:

```
$ grep pti /etc/default/grub

GRUB_CMDLINE_LINUX="pti=on"
```

If "pti" is not set to "on", is missing or commented out, this is a finding.

#### Remediation

Configure RHEL 9 to enable kernel page-table isolation with the following command:

```
$ sudo grubby --update-kernel=ALL --args="pti=on"
```

Add or modify the following line in "/etc/default/grub" to ensure the configuration survives kernel updates:

```
GRUB_CMDLINE_LINUX="pti=on"
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

CCI-002824 Implement organization-defined controls to protect its memory from unauthorized code execution.

- NIST SP 800-53 Revision 4 :: SI-16

- NIST SP 800-53 Revision 5 :: SI-16

<a id="rec-1-20"></a>

### 1.20 RHEL-09-212055 (Automated)

*PDF pages 55-57*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must enable auditing of processes that start prior to the audit daemon.

```
GROUP ID: V-257796
RULE ID: SV-257796r1044847
```

#### Rationale

Without the capability to generate audit records, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

If auditing is enabled late in the startup process, the actions of some startup processes may not be audited. Some audit systems also maintain state information only available if auditing is enabled before a given process is created.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000473-GPOS-00218, SRG-OS-000254-GPOS-00095

#### Audit

Verify that GRUB 2 is configured to enable auditing of processes that start prior to the audit daemon with the following commands: Check that the current GRUB 2 configuration enables auditing:

```
$ sudo grubby --info=ALL | grep args | grep -v 'audit=1'
```

If any output is returned, this is a finding. Check that auditing is enabled by default to persist in kernel updates:

```
$ grep audit /etc/default/grub

GRUB_CMDLINE_LINUX="audit=1"
```

If "audit" is not set to "1", is missing, or is commented out, this is a finding.

#### Remediation

Enable auditing of processes that start prior to the audit daemon with the following command:

```
$ sudo grubby --update-kernel=ALL --args="audit=1"
```

Add or modify the following line in "/etc/default/grub" to ensure the configuration survives kernel updates:

```
GRUB_CMDLINE_LINUX="audit=1"
```

#### References

1. CIS Recommendation: "Ensure auditing for processes that start prior to auditd is enabled"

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

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-21"></a>

### 1.21 RHEL-09-213010 (Automated)

*PDF pages 58-59*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must restrict access to the kernel message buffer.

```
GROUP ID: V-257797
RULE ID: SV-257797r958514
```

#### Rationale

Preventing unauthorized information transfers mitigates the risk of information, including encrypted representations of information, produced by the actions of prior users/roles (or the actions of processes acting on behalf of prior users/roles) from being available to any current users/roles (or current processes) that obtain access to shared system resources (e.g., registers, main memory, hard disks) after those resources have been released back to information systems. The control of information in shared resources is also commonly referred to as object reuse and residual information protection.

This requirement generally applies to the design of an information technology product, but it can also apply to the configuration of particular information system components that are, or use, such products. This can be verified by acceptance/validation processes in DOD or other government agencies.

There may be shared resources with configurable protections (e.g., files in storage) that may be assessed on specific information system components.

Restricting access to the kernel message buffer limits access to only root. This prevents attackers from gaining additional system information as a nonprivileged user.

Satisfies: SRG-OS-000132-GPOS-00067, SRG-OS-000138-GPOS-00069

#### Audit

Verify RHEL 9 is configured to restrict access to the kernel message buffer with the following commands: Check the status of the kernel.dmesg_restrict kernel parameter.

```
$ sudo sysctl kernel.dmesg_restrict

kernel.dmesg_restrict = 1
```

If "kernel.dmesg_restrict" is not set to "1" or is missing, this is a finding. Check that the configuration files are present to enable this kernel parameter. $ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F kernel.dmesg_restrict | tail -1

```
kernel.dmesg_restrict = 1
```

If "kernel.dmesg_restrict" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to restrict access to the kernel message buffer. Add or edit the following line in a system configuration file, in the "/etc/sysctl.d/" directory:

```
kernel.dmesg_restrict = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-001082 Separate user functionality, including user interface services, from system management functionality.

- NIST SP 800-53 :: SC-2

- NIST SP 800-53 Revision 4 :: SC-2

- NIST SP 800-53 Revision 5 :: SC-2

- NIST SP 800-53A :: SC-2.1

CCI-001090 Prevent unauthorized and unintended information transfer via shared system resources.

- NIST SP 800-53 :: SC-4

- NIST SP 800-53 Revision 4 :: SC-4

- NIST SP 800-53 Revision 5 :: SC-4

- NIST SP 800-53A :: SC-4.1

<a id="rec-1-22"></a>

### 1.22 RHEL-09-213015 (Automated)

*PDF pages 60-61*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent kernel profiling by nonprivileged users.

```
GROUP ID: V-257798
RULE ID: SV-257798r1044849
```

#### Rationale

Preventing unauthorized information transfers mitigates the risk of information, including encrypted representations of information, produced by the actions of prior users/roles (or the actions of processes acting on behalf of prior users/roles) from being available to any current users/roles (or current processes) that obtain access to shared system resources (e.g., registers, main memory, hard disks) after those resources have been released back to information systems. The control of information in shared resources is also commonly referred to as object reuse and residual information protection.

This requirement generally applies to the design of an information technology product, but it can also apply to the configuration of particular information system components that are, or use, such products. This can be verified by acceptance/validation processes in DOD or other government agencies.

There may be shared resources with configurable protections (e.g., files in storage) that may be assessed on specific information system components.

Setting the kernel.perf_event_paranoid kernel parameter to "2" prevents attackers from gaining additional system information as a nonprivileged user.

Satisfies: SRG-OS-000132-GPOS-00067, SRG-OS-000138-GPOS-00069

#### Audit

Verify RHEL 9 is configured to prevent kernel profiling by nonprivileged users with the following commands: Check the status of the kernel.perf_event_paranoid kernel parameter.

```
$ sysctl kernel.perf_event_paranoid

kernel.perf_event_paranoid = 2
```

If "kernel.perf_event_paranoid" is not set to "2" or is missing, this is a finding. Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config  | egrep -v '^(#|;)' | grep -F kernel.perf_event_paranoid | tail -1

kernel.perf_event_paranoid = 2
```

If "kernel.perf_event_paranoid" is not set to "2" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to prevent kernel profiling by nonprivileged users. Add or edit the following line in a system configuration file, in the "/etc/sysctl.d/" directory:

```
kernel.perf_event_paranoid = 2
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-001082 Separate user functionality, including user interface services, from system management functionality.

- NIST SP 800-53 :: SC-2

- NIST SP 800-53 Revision 4 :: SC-2

- NIST SP 800-53 Revision 5 :: SC-2

- NIST SP 800-53A :: SC-2.1

CCI-001090 Prevent unauthorized and unintended information transfer via shared system resources.

- NIST SP 800-53 :: SC-4

- NIST SP 800-53 Revision 4 :: SC-4

- NIST SP 800-53 Revision 5 :: SC-4

- NIST SP 800-53A :: SC-4.1

<a id="rec-1-23"></a>

### 1.23 RHEL-09-213020 (Automated)

*PDF pages 62-63*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent the loading of a new kernel for later execution.

```
GROUP ID: V-257799
RULE ID: SV-257799r1044850
```

#### Rationale

Changes to any software components can have significant effects on the overall security of the operating system. This requirement ensures the software has not been tampered with and that it has been provided by a trusted vendor.

Disabling kexec_load prevents an unsigned kernel image (that could be a windows kernel or modified vulnerable kernel) from being loaded. Kexec can be used subvert the entire secureboot process and should be avoided at all costs especially since it can load unsigned kernel images.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000366-GPOS-00153

#### Audit

Verify RHEL 9 is configured to disable kernel image loading. Check the status of the kernel.kexec_load_disabled kernel parameter with the following command:

```
$ sudo sysctl kernel.kexec_load_disabled

kernel.kexec_load_disabled = 1
```

If "kernel.kexec_load_disabled" is not set to "1" or is missing, this is a finding. Check that the configuration files are present to enable this kernel parameter with the following command:

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F kernel.kexec_load_disabled | tail -1

kernel.kexec_load_disabled = 1
```

If "kernel.kexec_load_disabled" is not set to "1" or is missing, this is a finding.

#### Remediation

Add or edit the following line in a system configuration file in the "/etc/sysctl.d/" directory:

```
kernel.kexec_load_disabled = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-003992 Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

CCI-001749 The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 4 :: CM-5 (3)

<a id="rec-1-24"></a>

### 1.24 RHEL-09-213025 (Automated)

*PDF pages 64-65*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must restrict exposed kernel pointer addresses access.

```
GROUP ID: V-257800
RULE ID: SV-257800r1044851
```

#### Rationale

Exposing kernel pointers (through procfs or "seq_printf()") exposes kernel writeable structures, which may contain functions pointers. If a write vulnerability occurs in the kernel, allowing write access to any of this structure, the kernel can be compromised. This option disallows any program without the CAP_SYSLOG capability to get the addresses of kernel pointers by replacing them with "0".

Satisfies: SRG-OS-000132-GPOS-00067, SRG-OS-000433-GPOS-00192, SRG-OS-000480-GPOS-00227

#### Audit

Verify the runtime status of the kernel.kptr_restrict kernel parameter with the following command:

```
$ sudo sysctl kernel.kptr_restrict

kernel.kptr_restrict = 1
```

Verify the configuration of the kernel.kptr_restrict kernel parameter with the following command:

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F kernel.kptr_restrict | tail -1

kernel.kptr_restrict =1
```

If "kernel.kptr_restrict" is not set to "1" or is missing, this is a finding.

#### Remediation

Add or edit the following line in a system configuration file in the "/etc/sysctl.d/" directory:

```
kernel.kptr_restrict = 1
```

Reload settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-001082 Separate user functionality, including user interface services, from system management functionality.

- NIST SP 800-53 :: SC-2

- NIST SP 800-53 Revision 4 :: SC-2

- NIST SP 800-53 Revision 5 :: SC-2

- NIST SP 800-53A :: SC-2.1

CCI-002824 Implement organization-defined controls to protect its memory from unauthorized code execution.

- NIST SP 800-53 Revision 4 :: SI-16

- NIST SP 800-53 Revision 5 :: SI-16

<a id="rec-1-25"></a>

### 1.25 RHEL-09-213030 (Automated)

*PDF pages 66-67*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enable kernel parameters to enforce discretionary access control on hardlinks.

```
GROUP ID: V-257801
RULE ID: SV-257801r958702
```

#### Rationale

By enabling the fs.protected_hardlinks kernel parameter, users can no longer create soft or hard links to files they do not own. Disallowing such hardlinks mitigates vulnerabilities based on insecure file system accessed by privileged programs, avoiding an exploitation vector exploiting unsafe use of open() or creat().

Satisfies: SRG-OS-000312-GPOS-00123, SRG-OS-000324-GPOS-00125

#### Audit

Verify RHEL 9 is configured to enable DAC on hardlinks. Check the status of the fs.protected_hardlinks kernel parameter with the following command:

```
$ sudo sysctl fs.protected_hardlinks

fs.protected_hardlinks = 1
```

If "fs.protected_hardlinks" is not set to "1" or is missing, this is a finding. Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F fs.protected_hardlinks | tail -1

fs.protected_hardlinks = 1
```

If "fs.protected_hardlinks" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to enable DAC on hardlinks with the following: Add or edit the following line in a system configuration file in the "/etc/sysctl.d/" directory:

```
fs.protected_hardlinks = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-002165 Enforce organization-defined discretionary access control policies over defined subjects and objects.

- NIST SP 800-53 Revision 4 :: AC-3 (4)

- NIST SP 800-53 Revision 5 :: AC-3 (4)

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-26"></a>

### 1.26 RHEL-09-213035 (Automated)

*PDF pages 68-69*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enable kernel parameters to enforce discretionary access control on symlinks.

```
GROUP ID: V-257802
RULE ID: SV-257802r958702
```

#### Rationale

By enabling the fs.protected_symlinks kernel parameter, symbolic links are permitted to be followed only when outside a sticky world-writable directory, or when the user identifier (UID) of the link and follower match, or when the directory owner matches the symlink's owner. Disallowing such symlinks helps mitigate vulnerabilities based on insecure file system accessed by privileged programs, avoiding an exploitation vector exploiting unsafe use of open() or creat().

Satisfies: SRG-OS-000312-GPOS-00123, SRG-OS-000324-GPOS-00125

#### Audit

Verify RHEL 9 is configured to enable DAC on symlinks. Check the status of the fs.protected_symlinks kernel parameter with the following command:

```
$ sudo sysctl fs.protected_symlinks

fs.protected_symlinks = 1
```

If "fs.protected_symlinks " is not set to "1" or is missing, this is a finding. Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F fs.protected_symlinks | tail -1

fs.protected_symlinks = 1
```

If "fs.protected_symlinks" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to enable DAC on symlinks with the following: Add or edit the following line in a system configuration file in the "/etc/sysctl.d/" directory:

```
fs.protected_symlinks = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-002165 Enforce organization-defined discretionary access control policies over defined subjects and objects.

- NIST SP 800-53 Revision 4 :: AC-3 (4)

- NIST SP 800-53 Revision 5 :: AC-3 (4)

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-27"></a>

### 1.27 RHEL-09-213040 (Manual)

*PDF pages 70-71*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the kernel.core_pattern.

```
GROUP ID: V-257803
RULE ID: SV-257803r991589
```

#### Rationale

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers trying to debug problems.

#### Audit

Verify RHEL 9 disables storing core dumps with the following commands:

```
$ sudo sysctl kernel.core_pattern

kernel.core_pattern = |/bin/false
```

If the returned line does not have a value of "|/bin/false", or a line is not returned and the need for core dumps is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding. Check that the configuration files are present to disable core dump storage.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F kernel.core_pattern | tail -1

kernel.core_pattern = |/bin/false
```

If "kernel.core_pattern" is not set to "|/bin/false" and is not documented with the ISSO as an operational requirement, or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to disable storing core dumps. Add or edit the following line in a system configuration file, in the "/etc/sysctl.d/" directory:

```
kernel.core_pattern = |/bin/false
```

The system configuration files need to be reloaded for the changes to take effect. To reload the contents of the files, run the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-28"></a>

### 1.28 RHEL-09-213045 (Automated)

*PDF pages 72-72*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to disable the Asynchronous Transfer Mode kernel module.

```
GROUP ID: V-257804
RULE ID: SV-257804r1044853
```

#### Rationale

Disabling Asynchronous Transfer Mode (ATM) protects the system against exploitation of any flaws in its implementation.

#### Audit

Verify that RHEL 9 disables the ability to load the ATM kernel module with the following command:

```
$ grep -r atm /etc/modprobe.conf /etc/modprobe.d/*

install atm /bin/false
blacklist atm
```

If the command does not return any output, or the line is commented out, and use of ATM is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

To configure the system to prevent the atm kernel module from being loaded, add the following line to the file /etc/modprobe.d/atm.conf (or create atm.conf if it does not exist):

```
install atm /bin/false
blacklist atm
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-29"></a>

### 1.29 RHEL-09-213050 (Automated)

*PDF pages 73-73*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to disable the Controller Area Network kernel module.

```
GROUP ID: V-257805
RULE ID: SV-257805r1044856
```

#### Rationale

Disabling Controller Area Network (CAN) protects the system against exploitation of any flaws in its implementation.

#### Audit

Verify that RHEL 9 disables the ability to load the CAN kernel module with the following command:

```
$ grep -r can /etc/modprobe.conf /etc/modprobe.d/*

install can /bin/false
blacklist can
```

If the command does not return any output, or the lines are commented out, and use of CAN is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

To configure the system to prevent the can kernel module from being loaded, add the following lines to the file /etc/modprobe.d/can.conf (or create can.conf if it does not exist):

```
install can /bin/false
blacklist can
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-30"></a>

### 1.30 RHEL-09-213055 (Automated)

*PDF pages 74-74*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to disable the FireWire kernel module.

```
GROUP ID: V-257806
RULE ID: SV-257806r1044859
```

#### Rationale

Disabling firewire protects the system against exploitation of any flaws in its implementation.

#### Audit

Verify that RHEL 9 disables the ability to load the firewire-core kernel module with the following command:

```
$ grep -r firewire-core /etc/modprobe.conf /etc/modprobe.d/*

install firewire-core /bin/false
blacklist firewire-core
```

If the command does not return any output, or the lines are commented out, and use of firewire-core is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

To configure the system to prevent the firewire-core kernel module from being loaded, add the following lines to the file /etc/modprobe.d/firewire-core.conf (or create firewire-core.conf if it does not exist):

```
install firewire-core /bin/false
blacklist firewire-core
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-31"></a>

### 1.31 RHEL-09-213060 (Automated)

*PDF pages 75-76*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the Stream Control Transmission Protocol (SCTP) kernel module.

```
GROUP ID: V-257807
RULE ID: SV-257807r1044862
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Failing to disconnect unused protocols can result in a system compromise.

The Stream Control Transmission Protocol (SCTP) is a transport layer protocol, designed to support the idea of message-oriented communication, with several streams of messages within one connection. Disabling SCTP protects the system against exploitation of any flaws in its implementation.

#### Audit

Verify that RHEL 9 disables the ability to load the sctp kernel module with the following command:

```
$ grep -r sctp /etc/modprobe.conf /etc/modprobe.d/*

install sctp /bin/false
blacklist sctp
```

If the command does not return any output, or the lines are commented out, and use of sctp is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

To configure the system to prevent the sctp kernel module from being loaded, add the following lines to the file /etc/modprobe.d/sctp.conf (or create sctp.conf if it does not exist):

```
install sctp /bin/false
blacklist sctp
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-32"></a>

### 1.32 RHEL-09-213065 (Automated)

*PDF pages 77-78*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the Transparent Inter Process Communication (TIPC) kernel module.

```
GROUP ID: V-257808
RULE ID: SV-257808r1044865
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Failing to disconnect unused protocols can result in a system compromise.

The Transparent Inter Process Communication (TIPC) is a protocol that is specially designed for intra-cluster communication. It can be configured to transmit messages either on UDP or directly across Ethernet. Message delivery is sequence guaranteed, loss free and flow controlled. Disabling TIPC protects the system against exploitation of any flaws in its implementation.

#### Audit

Verify that RHEL 9 disables the ability to load the tipc kernel module with the following command:

```
$ grep -r tipc /etc/modprobe.conf /etc/modprobe.d/*

install tipc /bin/false
blacklist tipc
```

If the command does not return any output, or the lines are commented out, and use of tipc is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

To configure the system to prevent the tipc kernel module from being loaded, add the following lines to the file /etc/modprobe.d/tipc.conf (or create tipc.conf if it does not exist):

```
install tipc /bin/false
blacklist tipc
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-33"></a>

### 1.33 RHEL-09-213070 (Automated)

*PDF pages 79-80*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must implement address space layout randomization (ASLR) to protect its memory from unauthorized code execution.

```
GROUP ID: V-257809
RULE ID: SV-257809r1044866
```

#### Rationale

Address space layout randomization (ASLR) makes it more difficult for an attacker to predict the location of attack code they have introduced into a process' address space during an attempt at exploitation. Additionally, ASLR makes it more difficult for an attacker to know the location of existing code in order to repurpose it using return oriented programming (ROP) techniques.

Satisfies: SRG-OS-000433-GPOS-00193, SRG-OS-000480-GPOS-00227

#### Audit

Verify RHEL 9 is implementing ASLR with the following command:

```
$ sudo sysctl kernel.randomize_va_space

kernel.randomize_va_space = 2
```

Check that the configuration files are present to enable this kernel parameter. Verify the configuration of the kernel.kptr_restrict kernel parameter with the following command:

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F kernel.randomize_va_space | tail -1

kernel.randomize_va_space = 2
```

If "kernel.randomize_va_space" is not set to "2" or is missing, this is a finding.

#### Remediation

Add or edit the following line in a system configuration file in the "/etc/sysctl.d/" directory:

```
kernel.randomize_va_space = 2
```

Reload settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-002824 Implement organization-defined controls to protect its memory from unauthorized code execution.

- NIST SP 800-53 Revision 4 :: SI-16

- NIST SP 800-53 Revision 5 :: SI-16

<a id="rec-1-34"></a>

### 1.34 RHEL-09-213075 (Automated)

*PDF pages 81-82*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable access to network bpf system call from nonprivileged processes.

```
GROUP ID: V-257810
RULE ID: SV-257810r1044869
```

#### Rationale

Loading and accessing the packet filters programs and maps using the bpf() system call has the potential of revealing sensitive information about the kernel state.

Satisfies: SRG-OS-000132-GPOS-00067, SRG-OS-000480-GPOS-00227

#### Audit

Verify that RHEL 9 prevents privilege escalation through the kernel by disabling access to the bpf system call with the following commands:

```
$ sysctl kernel.unprivileged_bpf_disabled

kernel.unprivileged_bpf_disabled = 1
```

If the returned line does not have a value of "1", or a line is not returned, this is a finding. Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F kernel.unprivileged_bpf_disabled | tail -1

kernel.unprivileged_bpf_disabled = 1
```

If the network parameter "kernel.unprivileged_bpf_disabled" is not equal to "1", or nothing is returned, this is a finding.

#### Remediation

Configure the currently loaded kernel parameter to the secure setting:

```
$ sudo sysctl -w kernel.unprivileged_bpf_disabled=1
```

Configure RHEL 9 to prevent privilege escalation through the kernel by disabling access to the bpf syscall by adding the following line to a file in the "/etc/sysctl.d" directory:

```
kernel.unprivileged_bpf_disabled = 1
```

The system configuration files must be reloaded for the changes to take effect. To reload the contents of the files, run the following command:

```
$ sysctl --system
```

#### Additional Information

CCI-001082 Separate user functionality, including user interface services, from system management functionality.

- NIST SP 800-53 :: SC-2

- NIST SP 800-53 Revision 4 :: SC-2

- NIST SP 800-53 Revision 5 :: SC-2

- NIST SP 800-53A :: SC-2.1

<a id="rec-1-35"></a>

### 1.35 RHEL-09-213080 (Automated)

*PDF pages 83-84*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must restrict usage of ptrace to descendant processes.

```
GROUP ID: V-257811
RULE ID: SV-257811r1044872
```

#### Rationale

Unrestricted usage of ptrace allows compromised binaries to run ptrace on other processes of the user. Like this, the attacker can steal sensitive information from the target processes (e.g., SSH sessions, web browser, etc.) without any additional assistance from the user (i.e., without resorting to phishing).

Satisfies: SRG-OS-000132-GPOS-00067, SRG-OS-000480-GPOS-00227

#### Audit

Verify RHEL 9 restricts the usage of ptrace to descendant processes with the following commands:

```
$ sysctl kernel.yama.ptrace_scope

kernel.yama.ptrace_scope = 1
```

If the returned line does not have a value of "1", or a line is not returned, this is a finding. Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F kernel.yama.ptrace_scope| tail -1

kernel.yama.ptrace_scope = 1
```

If the network parameter "kernel.yama.ptrace_scope" is not equal to "1", or nothing is returned, this is a finding.

#### Remediation

Configure the currently loaded kernel parameter to the secure setting:

```
$ sudo sysctl -w kernel.yama.ptrace_scope=1
```

Configure RHEL 9 to restrict usage of ptrace to descendant processes by adding the following line to a file in the "/etc/sysctl.d" directory:

```
kernel.yama.ptrace_scope = 1
```

The system configuration files must be reloaded for the changes to take effect. To reload the contents of the files, run the following command:

```
$ sysctl --system
```

#### Additional Information

CCI-001082 Separate user functionality, including user interface services, from system management functionality.

- NIST SP 800-53 :: SC-2

- NIST SP 800-53 Revision 4 :: SC-2

- NIST SP 800-53 Revision 5 :: SC-2

- NIST SP 800-53A :: SC-2.1

<a id="rec-1-36"></a>

### 1.36 RHEL-09-213085 (Automated)

*PDF pages 85-85*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable core dump backtraces.

```
GROUP ID: V-257812
RULE ID: SV-257812r1051005
```

#### Rationale

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers or system operators trying to debug problems.

Enabling core dumps on production systems is not recommended; however, there may be overriding operational requirements to enable advanced debugging. Permitting temporary enablement of core dumps during such situations must be reviewed through local needs and policy.

#### Audit

Verify RHEL 9 disables core dump backtraces by issuing the following command:

```
$ grep -i ProcessSizeMax /etc/systemd/coredump.conf

ProcessSizeMax=0
```

If the "ProcessSizeMax" item is missing or commented out, or the value is anything other than "0", and the need for core dumps is not documented with the information system security officer (ISSO) as an operational requirement for all domains that have the "core" item assigned, this is a finding.

#### Remediation

Configure the operating system to disable core dump backtraces. Add or modify the following line in /etc/systemd/coredump.conf:

```
ProcessSizeMax=0
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-37"></a>

### 1.37 RHEL-09-213090 (Automated)

*PDF pages 86-86*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable storing core dumps.

```
GROUP ID: V-257813
RULE ID: SV-257813r991589
```

#### Rationale

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers or system operators trying to debug problems. Enabling core dumps on production systems is not recommended; however, there may be overriding operational requirements to enable advanced debugging. Permitting temporary enablement of core dumps during such situations must be reviewed through local needs and policy.

#### Audit

Verify RHEL 9 disables storing core dumps for all users by issuing the following command:

```
$ grep -i storage /etc/systemd/coredump.conf

Storage=none
```

If the "Storage" item is missing, commented out, or the value is anything other than "none" and the need for core dumps is not documented with the information system security officer (ISSO) as an operational requirement for all domains that have the "core" item assigned, this is a finding.

#### Remediation

Configure the operating system to disable storing core dumps for all users. Add or modify the following line in /etc/systemd/coredump.conf:

```
Storage=none
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-38"></a>

### 1.38 RHEL-09-213095 (Automated)

*PDF pages 87-87*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable core dumps for all users.

```
GROUP ID: V-257814
RULE ID: SV-257814r991589
```

#### Rationale

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers trying to debug problems.

#### Audit

Verify RHEL 9 disables core dumps for all users by issuing the following command:

```
$ grep -r -s core /etc/security/limits.conf /etc/security/limits.d/*.conf

/etc/security/limits.conf:* hard core 0
```

This can be set as a global domain (with the * wildcard) but may be set differently for multiple domains. If the "core" item is missing, commented out, or the value is anything other than "0" and the need for core dumps is not documented with the information system security officer (ISSO) as an operational requirement for all domains that have the "core" item assigned, this is a finding.

#### Remediation

Configure the operating system to disable core dumps for all users. Add the following line to the top of the /etc/security/limits.conf or in a single ".conf" file defined in /etc/security/limits.d/:

```
* hard core 0
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-39"></a>

### 1.39 RHEL-09-213100 (Automated)

*PDF pages 88-89*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable acquiring, saving, and processing core dumps.

```
GROUP ID: V-257815
RULE ID: SV-257815r991589
```

#### Rationale

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers trying to debug problems.

#### Audit

Verify RHEL 9 is not configured to acquire, save, or process core dumps with the following command:

```
$ sudo systemctl status systemd-coredump.socket

systemd-coredump.socket
Loaded: masked (Reason: Unit systemd-coredump.socket is masked.)
Active: inactive (dead)
```

If the "systemd-coredump.socket" is loaded and not masked and the need for core dumps is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Configure the system to disable the systemd-coredump.socket with the following command:

```
$ sudo systemctl mask --now systemd-coredump.socket
```

Created symlink /etc/systemd/system/systemd-coredump.socket -> /dev/null Reload the daemon for this change to take effect.

```
$ sudo systemctl daemon-reload
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-40"></a>

### 1.40 RHEL-09-213105 (Automated)

*PDF pages 90-91*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the use of user namespaces.

```
GROUP ID: V-257816
RULE ID: SV-257816r1014825
```

#### Rationale

User namespaces are used primarily for Linux containers. The value "0" disallows the use of user namespaces.

#### Audit

Verify RHEL 9 disables the use of user namespaces with the following commands:

```
$ sudo sysctl user.max_user_namespaces

user.max_user_namespaces = 0
```

If the returned line does not have a value of "0", or a line is not returned, this is a finding. Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F user.max_user_namespaces | tail -1
user.max_user_namespaces = 0
```

If the network parameter "user.max_user_namespaces" is not equal to "0", or nothing is returned, this is a finding. If the use of namespaces is operationally required and documented with the information system security manager (ISSM), this is not a finding.

#### Remediation

Configure RHEL 9 to disable the use of user namespaces by adding the following line to a file, in the "/etc/sysctl.d" directory:

```
user.max_user_namespaces = 0
```

The system configuration files need to be reloaded for the changes to take effect. To reload the contents of the files, run the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-41"></a>

### 1.41 RHEL-09-213110 (Automated)

*PDF pages 92-93*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must implement nonexecutable data to protect its memory from unauthorized code execution.

```
GROUP ID: V-257817
RULE ID: SV-257817r1069383
```

#### Rationale

ExecShield uses the segmentation feature on all x86 systems to prevent execution in memory higher than a certain address. It writes an address as a limit in the code segment descriptor, to control where code can be executed, on a per-process basis. When the kernel places a process's memory regions such as the stack and heap higher than this address, the hardware prevents execution in that address range. This is enabled by default on the latest Red Hat and Fedora systems if supported by the hardware.

Checking dmesg will return a false-positive if the system has generated enough kernel messages that the "(Execute Disable) protection: active" line is no longer present in the output from dmesg(1). A better way to ensure that ExecShield is enabled is to first ensure all processors support the NX feature, and then to check that noexec was not passed to the kernel command line.

#### Audit

Verify ExecShield is enabled on 64-bit RHEL 9 systems. Run the following command:

```
$ grep ^flags /proc/cpuinfo | grep -Ev '([^[:alnum:]])(nx)([^[:alnum:]]|$)'
```

If any output is returned, this is a finding. Next, run the following command:

```
$ sudo grubby --info=ALL | grep args | grep -E '([^[:alnum:]])(noexec)([^[:alnum:]])'
```

If any output is returned, this is a finding.

#### Remediation

If /proc/cpuinfo shows that one or more processors do not enable ExecShield (lack the "nx" feature flag), verify that the NX/XD feature is not disabled in the BIOS or UEFI. If it is disabled, enable it. If the noexec option is present on the kernel command line, update the GRUB 2 bootloader configuration to remove it by running the following command:

```
$ sudo grubby --update-kernel=ALL --remove-args=noexec
```

#### Additional Information

CCI-002824 Implement organization-defined controls to protect its memory from unauthorized code execution.

- NIST SP 800-53 Revision 4 :: SI-16

- NIST SP 800-53 Revision 5 :: SI-16

<a id="rec-1-42"></a>

### 1.42 RHEL-09-213115 (Automated)

*PDF pages 94-95*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The kdump service on RHEL 9 must be disabled.

```
GROUP ID: V-257818
RULE ID: SV-257818r1044876
```

#### Rationale

Kernel core dumps may contain the full contents of system memory at the time of the crash. Kernel core dumps consume a considerable amount of disk space and may result in denial of service by exhausting the available space on the target file system partition. Unless the system is used for kernel development or testing, there is little need to run the kdump service.

#### Audit

Verify that the kdump service is disabled in system boot configuration with the following command:

```
$ sudo systemctl is-enabled  kdump

disabled
```

Verify that the kdump service is not active (i.e., not running) through current runtime configuration with the following command:

```
$ sudo systemctl is-active kdump

masked
```

Verify that the kdump service is masked with the following command:

```
$ sudo systemctl show  kdump  | grep "LoadState\|UnitFileState"

LoadState=masked
UnitFileState=masked
```

If the "kdump" service is loaded or active, and is not masked, this is a finding.

#### Remediation

Disable and mask the kdump service on RHEL 9. To disable the kdump service run the following command:

```
$ sudo systemctl disable --now kdump
```

To mask the kdump service run the following command:

```
$ sudo systemctl mask --now kdump
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-43"></a>

### 1.43 RHEL-09-214010 (Manual)

*PDF pages 96-98*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must ensure cryptographic verification of vendor software packages.

```
GROUP ID: V-257819
RULE ID: SV-257819r1015075
```

#### Rationale



#### Impact

Cryptographic verification of vendor software packages ensures that all software packages are obtained from a valid source and protects against spoofing that could lead to installation of malware on the system. Red Hat cryptographically signs all software packages, which includes updates, with a GPG key to verify that they are valid.

#### Audit

Confirm Red Hat package-signing keys are installed on the system and verify their fingerprints match vendor values. Note: For RHEL 9 software packages, Red Hat uses GPG keys labeled "release key 2" and "auxiliary key 3". The keys are defined in key file "/etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release" by default. List Red Hat GPG keys installed on the system:

```
$ sudo rpm -q --queryformat "%{SUMMARY}\n" gpg-pubkey | grep -i "red hat"

Red Hat, Inc. (release key 2) <security@redhat.com> public key
Red Hat, Inc. (auxiliary key 3) <security@redhat.com> public key
```

If Red Hat GPG keys "release key 2" and "auxiliary key 3" are not installed, this is a finding. List key fingerprints of installed Red Hat GPG keys:

```
$ sudo gpg -q --keyid-format short --with-fingerprint /etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
```

If key file "/etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release" is missing, this is a finding. Example output:

```
pub   rsa4096/FD431D51 2009-10-22 [SC]
      Key fingerprint = 567E 347A D004 4ADE 55BA  8A5F 199E 2F91 FD43 1D51 uid                   Red Hat, Inc. (release key 2) <security@redhat.com>
pub   rsa4096/5A6340B3 2022-03-09 [SC]
      Key fingerprint = 7E46 2425 8C40 6535 D56D  6F13 5054 E4A4 5A63 40B3 uid                   Red Hat, Inc. (auxiliary key 3) <security@redhat.com>
```

Compare key fingerprints of installed Red Hat GPG keys with fingerprints listed for RHEL 9 on Red Hat "Product Signing Keys" webpage at https://access.redhat.com/security/team/key. If key fingerprints do not match, this is a finding.

#### Remediation

Install Red Hat package-signing keys on the system and verify their fingerprints match vendor values. Insert RHEL 9 installation disc or attach RHEL 9 installation image to the system. Mount the disc or image to make the contents accessible inside the system. Assuming the mounted location is "/media/cdrom", use the following command to copy Red Hat GPG key file onto the system:

```
$ sudo cp /media/cdrom/RPM-GPG-KEY-redhat-release /etc/pki/rpm-gpg/
```

Import Red Hat GPG keys from key file into system keyring:

```
$ sudo rpm --import /etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
```

Using the steps listed in the Check Text, confirm the newly imported keys show as installed on the system and verify their fingerprints match vendor values.

#### Additional Information

CCI-003992 Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

CCI-001749 The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 4 :: CM-5 (3)

<a id="rec-1-44"></a>

### 1.44 RHEL-09-214015 (Automated)

*PDF pages 99-100*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must check the GPG signature of software packages originating from external software repositories before installation.

```
GROUP ID: V-257820
RULE ID: SV-257820r1044878
```

#### Rationale

Changes to any software components can have significant effects on the overall security of the operating system. This requirement ensures the software has not been tampered with and that it has been provided by a trusted vendor.

All software packages must be signed with a cryptographic key recognized and approved by the organization.

Verifying the authenticity of software prior to installation validates the integrity of the software package received from a vendor. This verifies the software has not been tampered with and that it has been provided by a trusted vendor.

#### Audit

Verify that dnf always checks the GPG signature of software packages originating from external software repositories before installation:

```
$ grep -w gpgcheck /etc/dnf/dnf.conf

gpgcheck=1
```

If "gpgcheck" is not set to "1", or if the option is missing or commented out, ask the system administrator how the GPG signatures of software packages are being verified. If there is no process to verify GPG signatures that is approved by the organization, this is a finding.

#### Remediation

Configure dnf to always check the GPG signature of software packages originating from external software repositories before installation. Add or update the following line in the [main] section of the /etc/dnf/dnf.conf file:

```
gpgcheck=1
```

#### Additional Information

CCI-003992 Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

CCI-001749 The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 4 :: CM-5 (3)

<a id="rec-1-45"></a>

### 1.45 RHEL-09-214020 (Automated)

*PDF pages 101-102*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must check the GPG signature of locally installed software packages before installation.

```
GROUP ID: V-257821
RULE ID: SV-257821r1015077
```

#### Rationale

Changes to any software components can have significant effects on the overall security of the operating system. This requirement ensures the software has not been tampered with and that it has been provided by a trusted vendor.

All software packages must be signed with a cryptographic key recognized and approved by the organization.

Verifying the authenticity of software prior to installation validates the integrity of the software package received from a vendor. This verifies the software has not been tampered with and that it has been provided by a trusted vendor.

#### Audit

Verify that dnf always checks the GPG signature of locally installed software packages before installation:

```
$ grep localpkg_gpgcheck /etc/dnf/dnf.conf

localpkg_gpgcheck=1
```

If "localpkg_gpgcheck" is not set to "1", or if the option is missing or commented out, ask the system administrator how the GPG signatures of local software packages are being verified. If there is no process to verify GPG signatures that is approved by the organization, this is a finding.

#### Remediation

Configure dnf to always check the GPG signature of local software packages before installation. Add or update the following line in the [main] section of the /etc/dnf/dnf.conf file:

```
localpkg_gpgcheck=1
```

#### Additional Information

CCI-003992 Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

CCI-001749 The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 4 :: CM-5 (3)

<a id="rec-1-46"></a>

### 1.46 RHEL-09-214025 (Automated)

*PDF pages 103-104*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must have GPG signature verification enabled for all software repositories.

```
GROUP ID: V-257822
RULE ID: SV-257822r1044880
```

#### Rationale

Changes to any software components can have significant effects on the overall security of the operating system. This requirement ensures the software has not been tampered with and that it has been provided by a trusted vendor.

All software packages must be signed with a cryptographic key recognized and approved by the organization.

Verifying the authenticity of software prior to installation validates the integrity of the software package received from a vendor. This verifies the software has not been tampered with and that it has been provided by a trusted vendor.

#### Audit

Verify that all software repositories defined in "/etc/yum.repos.d/" have been configured with "gpgcheck" enabled:

```
$ grep -w gpgcheck /etc/yum.repos.d/*.repo | more

gpgcheck = 1
```

If "gpgcheck" is not set to "1" for all returned lines, this is a finding.

#### Remediation

Configure all software repositories defined in "/etc/yum.repos.d/" to have "gpgcheck" enabled:

```
$ sudo sed -i 's/gpgcheck\s*=.*/gpgcheck=1/g' /etc/yum.repos.d/*
```

#### Additional Information

CCI-003992 Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

CCI-001749 The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 4 :: CM-5 (3)

<a id="rec-1-47"></a>

### 1.47 RHEL-09-214030 (Manual)

*PDF pages 105-106*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured so that the cryptographic hashes of system files match vendor values.

```
GROUP ID: V-257823
RULE ID: SV-257823r1051231
```

#### Rationale

The hashes of important files such as system executables should match the information given by the RPM database. Executables with erroneous hashes could be a sign of nefarious activity on the system.

#### Audit

Verify that RHEL 9 is configured so that the cryptographic hashes of system files match vendor values. List files on the system that have file hashes different from what is expected by the RPM database with the following command:

```
$ sudo rpm -Va --noconfig | awk '$1 ~ /..5/ && $2 != "c"'
```

If there is output, this is a finding.

#### Remediation

Configure RHEL 9 so that the cryptographic hashes of system files match vendor values. Given output from the check command, identify the package that provides the output and reinstall it. The following trimmed example output shows a package that has failed verification, been identified, and been reinstalled:

```
$ sudo rpm -Va --noconfig | awk '$1 ~ /..5/ && $2 != "c"'
S.5....T.    /usr/bin/znew
$ sudo dnf provides /usr/bin/znew
[...]
gzip-1.10-8.el9.x86_64 : The GNU data compression program
[...]
$ sudo dnf -y reinstall gzip
[...]
$ sudo rpm -Va --noconfig | awk '$1 ~ /..5/ && $2 != "c"'
[no output]
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-48"></a>

### 1.48 RHEL-09-214035 (Automated)

*PDF pages 107-107*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must remove all software components after updated versions have been installed.

```
GROUP ID: V-257824
RULE ID: SV-257824r1044886
```

#### Rationale

Previous versions of software components that are not removed from the information system after updates have been installed may be exploited by some adversaries.

#### Audit

Verify RHEL 9 removes all software components after updated versions have been installed with the following command:

```
$ grep -i clean_requirements_on_remove /etc/dnf/dnf.conf

clean_requirements_on_remove=True
```

If "clean_requirements_on_remove" is not set to "True", this is a finding.

#### Remediation

Configure RHEL 9 to remove all software components after updated versions have been installed. Edit the file /etc/dnf/dnf.conf by adding or editing the following line:

```
 clean_requirements_on_remove=True
```

#### Additional Information

CCI-002617 Remove previous versions of organization-defined software components after updated versions have been installed.

- NIST SP 800-53 Revision 4 :: SI-2 (6)

- NIST SP 800-53 Revision 5 :: SI-2 (6)

<a id="rec-1-49"></a>

### 1.49 RHEL-09-215010 (Automated)

*PDF pages 108-109*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 subscription-manager package must be installed.

```
GROUP ID: V-257825
RULE ID: SV-257825r1044888
```

#### Rationale

The Red Hat Subscription Manager application manages software subscriptions and software repositories for installed software products on the local system. It communicates with backend servers, such as the Red Hat Customer Portal or an on-premise instance of Subscription Asset Manager, to register the local system and grant access to software resources determined by the subscription entitlement.

#### Audit

Verify that RHEL 9 subscription-manager package is installed with the following command:

```
$ dnf list --installed subscription-manager
```

Example output:

```
subscription-manager.x86_64          1.29.26-3.el9_0
```

If the "subscription-manager" package is not installed, this is a finding.

#### Remediation

The subscription-manager package can be installed with the following command:

```
$ sudo dnf install subscription-manager
```

#### Additional Information

CCI-003992 Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

CCI-001749 The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 4 :: CM-5 (3)

<a id="rec-1-50"></a>

### 1.50 RHEL-09-215015 (Automated)

*PDF pages 110-111*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must not have a File Transfer Protocol (FTP) server package installed.

```
GROUP ID: V-257826
RULE ID: SV-257826r1044890
```

#### Rationale

The FTP service provides an unencrypted remote access that does not provide for the confidentiality and integrity of user passwords or the remote session. If a privileged user were to log on using this service, the privileged user password could be compromised. SSH or other encrypted file transfer methods must be used in place of this service.

Removing the "vsftpd" package decreases the risk of accidental activation.

Satisfies: SRG-OS-000074-GPOS-00042, SRG-OS-000095-GPOS-00049, SRG-OS-000480-GPOS-00227

#### Audit

Verify that RHEL 9 does not have a File Transfer Protocol (FTP) server package installed with the following command:

```
$ rpm -q vsftpd

package vsftpd is not installed
```

If the "ftp" package is installed, this is a finding.

#### Remediation

The ftp package can be removed with the following command (using vsftpd as an example):

```
$ sudo dnf remove vsftpd
```

#### Additional Information

CCI-000197 For password-based authentication, transmit passwords only cryptographically-protected channels.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 5 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-51"></a>

### 1.51 RHEL-09-215020 (Automated)

*PDF pages 112-112*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the sendmail package installed.

```
GROUP ID: V-257827
RULE ID: SV-257827r1044892
```

#### Rationale

The sendmail software was not developed with security in mind, and its design prevents it from being effectively contained by SELinux. Postfix must be used instead.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000095-GPOS-00049

#### Audit

Verify that the sendmail package is not installed with the following command:

```
$ dnf list --installed sendmail

Error: No matching Packages to list
```

If the "sendmail" package is installed, this is a finding.

#### Remediation

Remove the sendmail package with the following command:

```
$ sudo dnf remove sendmail
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-52"></a>

### 1.52 RHEL-09-215025 (Automated)

*PDF pages 113-113*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the nfs-utils package installed.

```
GROUP ID: V-257828
RULE ID: SV-257828r1044894
```

#### Rationale

"nfs-utils" provides a daemon for the kernel NFS server and related tools. This package also contains the "showmount" program. "showmount" queries the mount daemon on a remote host for information about the Network File System (NFS) server on the remote host. For example, "showmount" can display the clients that are mounted on that host.

#### Audit

Verify that the nfs-utils package is not installed with the following command:

```
$ dnf list --installed nfs-utils

Error: No matching Packages to list
```

If the "nfs-utils" package is installed, this is a finding.

#### Remediation

Remove the nfs-utils package with the following command:

```
$ sudo dnf remove nfs-utils
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-53"></a>

### 1.53 RHEL-09-215030 (Automated)

*PDF pages 114-114*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the ypserv package installed.

```
GROUP ID: V-257829
RULE ID: SV-257829r1044896
```

#### Rationale

The NIS service provides an unencrypted authentication service, which does not provide for the confidentiality and integrity of user passwords or the remote session.

Removing the "ypserv" package decreases the risk of the accidental (or intentional) activation of NIS or NIS+ services.

#### Audit

Verify that the ypserv package is not installed with the following command:

```
$ dnf list --installed ypserv

Error: No matching Packages to list
```

If the "ypserv" package is installed, this is a finding.

#### Remediation

Remove the ypserv package with the following command:

```
$ sudo dnf remove ypserv
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-54"></a>

### 1.54 RHEL-09-215035 (Automated)

*PDF pages 115-115*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the rsh-server package installed.

```
GROUP ID: V-257830
RULE ID: SV-257830r958478
```

#### Rationale

The "rsh-server" service provides unencrypted remote access service, which does not provide for the confidentiality and integrity of user passwords or the remote session and has very weak authentication. If a privileged user were to login using this service, the privileged user password could be compromised. The "rsh-server" package provides several obsolete and insecure network services. Removing it decreases the risk of accidental (or intentional) activation of those services.

#### Audit

Verify that the rsh-server package is not installed with the following command:

```
$ sudo dnf list --installed rsh-server
```

Error: No matching Packages to list If the "rsh-server" package is installed, this is a finding.

#### Remediation

Remove the rsh-server package with the following command:

```
$ sudo dnf remove rsh-server
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-55"></a>

### 1.55 RHEL-09-215040 (Automated)

*PDF pages 116-117*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the telnet-server package installed.

```
GROUP ID: V-257831
RULE ID: SV-257831r1044898
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities are often overlooked and therefore, may remain unsecure. They increase the risk to the platform by providing additional attack vectors.

The telnet service provides an unencrypted remote access service, which does not provide for the confidentiality and integrity of user passwords or the remote session. If a privileged user were to login using this service, the privileged user password could be compromised.

Removing the "telnet-server" package decreases the risk of accidental (or intentional) activation of the telnet service.

#### Audit

Verify that the telnet-server package is not installed with the following command:

```
$ dnf list --installed telnet-server

Error: No matching Packages to list
```

If the "telnet-server" package is installed, this is a finding.

#### Remediation

Remove the telnet-server package with the following command:

```
$ sudo dnf remove telnet-server
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-56"></a>

### 1.56 RHEL-09-215045 (Automated)

*PDF pages 118-119*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the gssproxy package installed.

```
GROUP ID: V-257832
RULE ID: SV-257832r1044900
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore, may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services provided by default may not be necessary to support essential organizational operations (e.g., key missions, functions).

The gssproxy package is a proxy for GSS API credential handling and could expose secrets on some networks. It is not needed for normal function of the OS.

Satisfies: SRG-OS-000095-GPOS-00049, SRG-OS-000480-GPOS-00227

#### Audit

Verify that the gssproxy package is not installed with the following command:

```
$ dnf list --installed gssproxy

Error: No matching Packages to list
```

If the "gssproxy" package is installed and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Remove the gssproxy package with the following command:

```
$ sudo dnf remove gssproxy
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-57"></a>

### 1.57 RHEL-09-215050 (Automated)

*PDF pages 120-121*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the iprutils package installed.

```
GROUP ID: V-257833
RULE ID: SV-257833r1044902
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

The iprutils package provides a suite of utilities to manage and configure SCSI devices supported by the ipr SCSI storage device driver.

Satisfies: SRG-OS-000095-GPOS-00049, SRG-OS-000480-GPOS-00227

#### Audit

Verify that the iprutils package is not installed with the following command:

```
$ dnf list --installed iprutils

Error: No matching Packages to list
```

If the "iprutils" package is installed and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Remove the iprutils package with the following command:

```
$ sudo dnf remove iprutils
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-58"></a>

### 1.58 RHEL-09-215055 (Automated)

*PDF pages 122-123*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the tuned package installed.

```
GROUP ID: V-257834
RULE ID: SV-257834r1044904
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

The tuned package contains a daemon that tunes the system settings dynamically. It does so by monitoring the usage of several system components periodically. Based on that information, components will then be put into lower or higher power savings modes to adapt to the current usage. The tuned package is not needed for normal OS operations.

Satisfies: SRG-OS-000095-GPOS-00049, SRG-OS-000480-GPOS-00227

#### Audit

Verify that the tuned package is not installed with the following command:

```
$ dnf list --installed tuned

Error: No matching Packages to list
```

If the "tuned" package is installed and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Remove the tuned package with the following command:

```
$ sudo dnf remove tuned
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-59"></a>

### 1.59 RHEL-09-215060 (Automated)

*PDF pages 124-124*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must not have a Trivial File Transfer Protocol (TFTP) server package installed.

```
GROUP ID: V-257835
RULE ID: SV-257835r1069368
```

#### Rationale

Removing the "tftp-server" package decreases the risk of the accidental (or intentional) activation of tftp services.

If TFTP is required for operational support (such as transmission of router configurations), its use must be documented with the information systems security manager (ISSM), restricted to only authorized personnel, and have access control rules established.

#### Audit

Verify that RHEL 9 does not have a "tftp-server" package installed with the following command:

```
$ dnf list --installed tftp-server

Error: No matching Packages to list
```

If the "tftp-server" package is installed, this is a finding.

#### Remediation

The "tftp-server" package can be removed with the following command:

```
$ sudo dnf remove tftp-server
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-60"></a>

### 1.60 RHEL-09-215065 (Automated)

*PDF pages 125-125*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have the quagga package installed.

```
GROUP ID: V-257836
RULE ID: SV-257836r1044908
```

#### Rationale

Quagga is a network routing software suite providing implementations of Open Shortest Path First (OSPF), Routing Information Protocol (RIP), Border Gateway Protocol (BGP) for Unix and Linux platforms.

If there is no need to make the router software available, removing it provides a safeguard against its activation.

#### Audit

Verify that the quagga package is not installed with the following command:

```
$ dnf list --installed quagga

Error: No matching Packages to list
```

If the "quagga" package is installed and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Remove the quagga package with the following command:

```
$ sudo dnf remove quagga
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-61"></a>

### 1.61 RHEL-09-215070 (Automated)

*PDF pages 126-127*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

A graphical display manager must not be installed on RHEL 9 unless approved.

```
GROUP ID: V-257837
RULE ID: SV-257837r1044910
```

#### Rationale

Unnecessary service packages must not be installed to decrease the attack surface of the system. Graphical display managers have a long history of security vulnerabilities and must not be used, unless approved and documented.

#### Audit

Verify that a graphical user interface is not installed with the following command:

```
$ dnf list --installed "xorg-x11-server-common"
Error: No matching Packages to list
```

If the "xorg-x11-server-common" package is installed, and the use of a graphical user interface has not been documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Document the requirement for a graphical user interface with the ISSO or remove all xorg packages with the following command: Warning: If you are accessing the system through the graphical user interface, change to the multi-user.target with the following command:

```
$ sudo systemctl isolate multi-user.target
```

Warning: Removal of the graphical user interface will immediately render it useless. The following commands must not be run from a virtual terminal emulator in the graphical interface.

```
$ sudo dnf remove "xorg*"
$ sudo systemctl set-default multi-user.target
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-62"></a>

### 1.62 RHEL-09-215075 (Automated)

*PDF pages 128-129*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the openssl-pkcs11 package installed.

```
GROUP ID: V-257838
RULE ID: SV-257838r1044912
```

#### Rationale

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased. Multifactor authentication requires using two or more factors to achieve authentication. A privileged account is defined as an information system account with authorizations of a privileged user. The DOD common access card (CAC) with DOD-approved PKI is an example of multifactor authentication.

Satisfies: SRG-OS-000105-GPOS-00052, SRG-OS-000375-GPOS-00160, SRG-OS-000376-GPOS-00161, SRG-OS-000377-GPOS-00162

#### Audit

Note: If the system administrator demonstrates the use of an approved alternate multifactor authentication method, this requirement is Not Applicable. Verify that RHEL 9 has the openssl-pkcs11 package installed with the following command:

```
$ dnf list --installed openssl-pkcs11
```

Example output:

```
openssl-pkcs.i686          0.4.11-7.el9
openssl-pkcs.x86_64          0.4.11-7.el9
```

If the "openssl-pkcs11" package is not installed, this is a finding.

#### Remediation

The openssl-pkcs11 package can be installed with the following command:

```
$ sudo dnf install openssl-pkcs11
```

#### Additional Information

CCI-000765 Implement multifactor authentication for network access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)

- NIST SP 800-53 Revision 4 :: IA-2 (1)

- NIST SP 800-53 Revision 5 :: IA-2 (1)

- NIST SP 800-53A :: IA-2 (1).1

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-001953 Accepts Personal Identity Verification-compliant credentials.

- NIST SP 800-53 Revision 4 :: IA-2 (12)

- NIST SP 800-53 Revision 5 :: IA-2 (12)

CCI-001954 Electronically verifies Personal Identity Verification-compliant credentials.

- NIST SP 800-53 Revision 4 :: IA-2 (12)

- NIST SP 800-53 Revision 5 :: IA-2 (12)

CCI-001948 The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 4 :: IA-2 (11)

<a id="rec-1-63"></a>

### 1.63 RHEL-09-215080 (Automated)

*PDF pages 130-130*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the gnutls-utils package installed.

```
GROUP ID: V-257839
RULE ID: SV-257839r991589
```

#### Rationale

GnuTLS is a secure communications library implementing the SSL, TLS and DTLS protocols and technologies around them. It provides a simple C language application programming interface (API) to access the secure communications protocols as well as APIs to parse and write X.509, PKCS #12, OpenPGP and other required structures. This package contains command line TLS client and server and certificate manipulation tools.

#### Audit

Verify that RHEL 9 has the gnutls-utils package installed with the following command:

```
$ dnf list --installed gnutls-utils
```

Example output:

```
gnutls-utils.x86_64          3.7.3-9.el9
```

If the "gnutls-utils" package is not installed, this is a finding.

#### Remediation

The gnutls-utils package can be installed with the following command:

```
$ sudo dnf install gnutls-utils
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-64"></a>

### 1.64 RHEL-09-215085 (Automated)

*PDF pages 131-131*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the nss-tools package installed.

```
GROUP ID: V-257840
RULE ID: SV-257840r991589
```

#### Rationale

Network Security Services (NSS) is a set of libraries designed to support cross-platform development of security-enabled client and server applications. Install the "nss-tools" package to install command-line tools to manipulate the NSS certificate and key database.

#### Audit

Verify that RHEL 9 has the nss-tools package installed with the following command:

```
$ dnf list --installed nss-tools
```

Example output:

```
nss-tools.x86_64          3.71.0-7.el9
```

If the "nss-tools" package is not installed, this is a finding.

#### Remediation

The nss-tools package can be installed with the following command:

```
$ sudo dnf install nss-tools
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-65"></a>

### 1.65 RHEL-09-215090 (Automated)

*PDF pages 132-132*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the rng-tools package installed.

```
GROUP ID: V-257841
RULE ID: SV-257841r1044914
```

#### Rationale

"rng-tools" provides hardware random number generator tools, such as those used in the formation of x509/PKI certificates.

#### Audit

Verify that RHEL 9 has the rng-tools package installed with the following command:

```
$ dnf list --installed rng-tools
```

Example output:

```
rng-tools.x86_64          6.14-2.git.b2b7934e.el9
```

If the "rng-tools" package is not installed, this is a finding.

#### Remediation

The rng-tools package can be installed with the following command:

```
$ sudo dnf install rng-tools
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-66"></a>

### 1.66 RHEL-09-215095 (Automated)

*PDF pages 133-133*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the s-nail package installed.

```
GROUP ID: V-257842
RULE ID: SV-257842r1044916
```

#### Rationale

The "s-nail" package provides the mail command required to allow sending email notifications of unauthorized configuration changes to designated personnel.

#### Audit

Verify that RHEL 9 is configured to allow sending email notifications. Note: The "s-nail" package provides the "mail" command that is used to send email messages. Verify that the "s-nail" package is installed on the system:

```
$ dnf list --installed s-nail

s-nail.x86_64          14.9.22-6.el9
```

If "s-nail" package is not installed, this is a finding.

#### Remediation

The s-nail package can be installed with the following command:

```
$ sudo dnf install s-nail
```

#### Additional Information

CCI-001744 Implement organization-defined security responses automatically if baseline configurations are changed in an unauthorized manner.

- NIST SP 800-53 Revision 4 :: CM-3 (5)

- NIST SP 800-53 Revision 5 :: CM-3 (5)

<a id="rec-1-67"></a>

### 1.67 RHEL-09-215100 (Automated)

*PDF pages 134-135*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the crypto-policies package installed.

```
GROUP ID: V-258234
RULE ID: SV-258234r1051250
```

#### Rationale

Centralized cryptographic policies simplify applying secure ciphers across an operating system and the applications that run on that operating system. Use of weak or untested encryption algorithms undermines the purposes of using encryption to protect data.

Satisfies: SRG-OS-000396-GPOS-00176, SRG-OS-000393-GPOS-00173, SRG-OS-000394-GPOS-00174

#### Audit

Verify that the RHEL 9 crypto-policies package is installed with the following command:

```
$ dnf list --installed crypto-policies
```

Example output:

```
crypto-policies.noarch          20240828-2.git626aa59.el9_5
```

If the crypto-policies package is not installed, this is a finding.

#### Remediation

Install the crypto-policies package (if the package is not already installed) with the following command:

```
$ sudo dnf -y install crypto-policies
```

#### Additional Information

CCI-002450 Implement organization-defined types of cryptography for each specified cryptography use.

- NIST SP 800-53 Revision 4 :: SC-13

- NIST SP 800-53 Revision 5 :: SC-13 b

CCI-002890 Implement organization-defined cryptographic mechanisms to protect the integrity of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

CCI-003123 Implement organization-defined cryptographic mechanisms to protect the confidentiality of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

<a id="rec-1-68"></a>

### 1.68 RHEL-09-215101 (Automated)

*PDF pages 136-136*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the Postfix package installed.

```
GROUP ID: V-272488
RULE ID: SV-272488r1082178
```

#### Rationale

Postfix is a free, open-source mail transfer agent (MTA) that sends and receives emails. It is a server-side application that can be used to set up a local mail server, create a null-client mail relay, use a Postfix server as a destination for multiple domains, or choose an LDAP directory instead of files for lookups. Postfix supports protocols such as LDAP, SMTP AUTH (SASL), and TLS. It uses the Simple Mail Transfer Protocol (SMTP) to transfer emails between servers.

Satisfies: SRG-OS-000304-GPOS-00121, SRG-OS-000343-GPOS-00134, SRG-OS-000363-GPOS-00150, SRG-OS-000447-GPOS-00201

#### Audit

Verify that RHEL 9 has the Postfix package installed with the following command:

```
$ sudo dnf list --installed postfix
```

Example output:

```
postfix.x86_64                             2:3.5.25-1.el9
```

If the "postfix" package is not installed, this is a finding.

#### Remediation

Install the Postfix package with the following command:

```
$ sudo dnf install postfix
```

#### Additional Information

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1

<a id="rec-1-69"></a>

### 1.69 RHEL-09-215105 (Manual)

*PDF pages 137-140*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must implement a FIPS 140-3 compliant systemwide cryptographic policy.

```
GROUP ID: V-258241
RULE ID: SV-258241r1051259
```

#### Rationale

Centralized cryptographic policies simplify applying secure ciphers across an operating system and the applications that run on that operating system. Use of weak or untested encryption algorithms undermines the purposes of using encryption to protect data.

Satisfies: SRG-OS-000396-GPOS-00176, SRG-OS-000393-GPOS-00173, SRG-OS-000394-GPOS-00174

#### Audit

Verify that RHEL 9 is set to use a FIPS 140-3 compliant systemwide cryptographic policy.

```
$ update-crypto-policies --show

FIPS
```

If the systemwide crypto policy is not set to "FIPS", this is a finding. Inspect the contents of the REQUIRE.pmod file (if it exists) to ensure that only authorized modifications to the current policy are included with the following command:

```
$ cat /etc/crypto-policies/policies/modules/REQUIRE.pmod
```

Note: If subpolicies have been configured, they could be listed in a colon-separated list starting with FIPS as follows FIPS:<SUBPOLICY-NAME>:<SUBPOLICY-NAME>. This is not a finding. If the AD-SUPPORT subpolicy module is included (e.g., "FIPS:AD-SUPPORT"), and Active Directory support is not documented as an operational requirement with the information system security officer (ISSO), this is a finding. If the NO-ENFORCE-EMS subpolicy module is included (e.g., "FIPS:NO-ENFORCE-EMS"), and not enforcing EMS is not documented as an operational requirement with the ISSO, this is a finding. Verify the current minimum crypto-policy configuration with the following commands:

```
$ grep -E 'rsa_size|hash' /etc/crypto-policies/state/CURRENT.pol
hash = SHA2-256 SHA2-384 SHA2-512 SHA2-224 SHA3-256 SHA3-384 SHA3-512 SHAKE-256
min_rsa_size = 2048
```

If the "hash" values do not include at least the following FIPS 140-3 compliant algorithms "SHA2-256 SHA2-384 SHA2-512 SHA2-224 SHA3-256 SHA3-384 SHA3-512 SHAKE-256", this is a finding. If there are algorithms that include "SHA1" or a hash value less than "256" this is a finding. If the "min_rsa_size" is not set to a value of at least 2048, this is a finding. If these commands do not return any output, this is a finding.

#### Remediation

Configure RHEL 9 to use a FIPS 140-3 compliant systemwide cryptographic policy. Create subpolicies for enhancements to the systemwide crypto-policy with the following commands: Create or edit the SCOPES-AND-WILDCARDS policy module in a text editor and insert options that modify the systemwide cryptographic policy as follows:

```
$ sudo vi /etc/crypto-policies/policies/modules/SCOPES-AND-WILDCARDS.pmod
```

Add the following lines to the policy:

```
# Disable CHACHA20-POLY1305 for the TLS protocol (OpenSSL, GnuTLS, NSS, and OpenJDK)
cipher@TLS = -CHACHA20-POLY1305

# Disable all CBC mode ciphers for the SSH protocol (libssh and OpenSSH) cipher@SSH = -*-CBC
```

Create or edit the OPENSSH-SUBPOLICY module in a text editor and insert options that modify the systemwide crypto-policy as follows:

```
$ sudo vi /etc/crypto-policies/policies/modules/OPENSSH-SUBPOLICY.pmod
```

Add the following lines to the policy:

```
# Define ciphers for OpenSSH
cipher@SSH=AES-256-GCM AES-128-GCM AES-256-CTR AES-128-CTR

# Define MACs for OpenSSH
mac@SSH=HMAC-SHA2-512 HMAC-SHA2-256
```

Create or edit the REQUIRE.pmod file and add the following lines to include the subpolicies in the FIPS configuration with the following command:

```
$ sudo vi /etc/crypto-policies/policies/modules/REQUIRE.pmod
```

Add the following lines to REQUIRE.pmod:

```
@OPENSSH-SUBPOLICY
@SCOPES-AND-WILDCARDS
```

Apply the policy enhancements to the FIPS systemwide cryptographic policy level with the following command:

```
$ sudo update-crypto-policies --set FIPS
```

Note: If additional subpolicies are being employed, they should be added to the REQUIRE.pmod as well. REQUIRE.pmod is included in the systemwide crypto-policy when it is set. To make the cryptographic settings effective for already running services and applications, restart the system:

```
$ sudo reboot
```

#### Additional Information

CCI-002450 Implement organization-defined types of cryptography for each specified cryptography use.

- NIST SP 800-53 Revision 4 :: SC-13

- NIST SP 800-53 Revision 5 :: SC-13 b

CCI-002890 Implement organization-defined cryptographic mechanisms to protect the integrity of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

CCI-003123 Implement organization-defined cryptographic mechanisms to protect the confidentiality of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

<a id="rec-1-70"></a>

### 1.70 RHEL-09-231010 (Automated)

*PDF pages 141-141*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

A separate RHEL 9 file system must be used for user home directories (such as /home or an equivalent).

```
GROUP ID: V-257843
RULE ID: SV-257843r991589
```

#### Rationale

Ensuring that "/home" is mounted on its own partition enables the setting of more restrictive mount options, and also helps ensure that users cannot trivially fill partitions used for log or audit data storage.

#### Audit

Verify that a separate file system/partition has been created for "/home" with the following command:

```
$ mount | grep /home

UUID=fba5000f-2ffa-4417-90eb-8c54ae74a32f on /home type ext4 (rw,nodev,nosuid,noexec,seclabel)
```

If a separate entry for "/home" is not in use, this is a finding.

#### Remediation

Migrate the "/home" directory onto a separate file system/partition.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-71"></a>

### 1.71 RHEL-09-231015 (Automated)

*PDF pages 142-142*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use a separate file system for /tmp.

```
GROUP ID: V-257844
RULE ID: SV-257844r1044918
```

#### Rationale

The "/tmp" partition is used as temporary storage by many programs. Placing "/tmp" in its own partition enables the setting of more restrictive mount options, which can help protect programs that use it.

#### Audit

Verify that a separate file system/partition has been created for "/tmp" with the following command:

```
$ mount | grep /tmp

/dev/mapper/rhel-tmp on /tmp type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If a separate entry for "/tmp" is not in use, this is a finding.

#### Remediation

Migrate the "/tmp" path onto a separate file system.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-72"></a>

### 1.72 RHEL-09-231020 (Automated)

*PDF pages 143-143*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must use a separate file system for /var.

```
GROUP ID: V-257845
RULE ID: SV-257845r1044920
```

#### Rationale

Ensuring that "/var" is mounted on its own partition enables the setting of more restrictive mount options. This helps protect system services such as daemons or other programs which use it. It is not uncommon for the "/var" directory to contain world-writable directories installed by other software packages.

#### Audit

Verify that a separate file system/partition has been created for "/var" with the following command:

```
$ mount | grep /var

/dev/mapper/rootvg-varlv on /var type xfs (rw,relatime,seclabel,attr2,inode64,logbufs=8,logbsize=32k,noquota)
```

Note: Options displayed for mount may differ. If a separate entry for "/var" is not in use, this is a finding.

#### Remediation

Migrate the "/var" path onto a separate file system.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-73"></a>

### 1.73 RHEL-09-231025 (Automated)

*PDF pages 144-144*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must use a separate file system for /var/log.

```
GROUP ID: V-257846
RULE ID: SV-257846r1044922
```

#### Rationale

Placing "/var/log" in its own partition enables better separation between log files and other files in "/var/".

#### Audit

Verify that a separate file system/partition has been created for "/var/log" with the following command:

```
$ mount | grep /var/log

/dev/mapper/rhel-var_log on /var/log type xfs (rw,nosuid,nodev,noexec,relatime,seclabel,attr2,inode64,logbufs=8,logbsize=32k)
```

Note: Options displayed for mount may differ. If a separate entry for "/var/log" is not in use, this is a finding.

#### Remediation

Migrate the "/var/log" path onto a separate file system.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-74"></a>

### 1.74 RHEL-09-231030 (Automated)

*PDF pages 145-145*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must use a separate file system for the system audit data path.

#### Rationale

Placing "/var/log/audit" in its own partition enables better separation between audit files and other system files, and helps ensure that auditing cannot be halted due to the partition running out of space.

Satisfies: SRG-OS-000341-GPOS-00132, SRG-OS-000480-GPOS-00227

#### Audit

Verify that a separate file system/partition has been created for the system audit data path with the following command: Note: /var/log/audit is used as the example as it is a common location.

```
$ mount | grep /var/log/audit

/dev/mapper/rootvg-varlogaudit on /var/log/audit type xfs (rw,relatime,seclabel,attr2,inode64,logbufs=8,logbsize=32k,noquota)
```

Note: Options displayed for mount may differ. If no line is returned, this is a finding.

#### Remediation

Migrate the system audit data path onto a separate file system.

#### Additional Information

CCI-001849 Allocate audit log storage capacity to accommodate organization-defined audit record retention requirements.

- NIST SP 800-53 Revision 4 :: AU-4

- NIST SP 800-53 Revision 5 :: AU-4

<a id="rec-1-75"></a>

### 1.75 RHEL-09-231035 (Automated)

*PDF pages 146-146*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use a separate file system for /var/tmp.

```
GROUP ID: V-257848
RULE ID: SV-257848r1044926
```

#### Rationale

The "/var/tmp" partition is used as temporary storage by many programs. Placing "/var/tmp" in its own partition enables the setting of more restrictive mount options, which can help protect programs that use it.

#### Audit

Verify that a separate file system/partition has been created for "/var/tmp" with the following command:

```
$ mount | grep /var/tmp

/dev/mapper/rhel-tmp on /var/tmp type xfs (rw,nosuid,nodev,noexec,relatime,seclabel,attr2,inode64,logbufs=8,logbsize=32k)
```

Note: Options displayed for mount may differ. If a separate entry for "/var/tmp" is not in use, this is a finding.

#### Remediation

Migrate the "/var/tmp" path onto a separate file system.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-76"></a>

### 1.76 RHEL-09-231040 (Automated)

*PDF pages 147-148*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 file system automount function must be disabled unless required.

```
GROUP ID: V-257849
RULE ID: SV-257849r1044928
```

#### Rationale

An authentication process resists replay attacks if it is impractical to achieve a successful authentication by recording and replaying a previous authentication message.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Audit

Note: If the autofs service is not installed, this requirement is Not Applicable. Verify that the RHEL 9 file system automount function has been disabled with the following command:

```
$ systemctl is-enabled  autofs

masked
```

If the returned value is not "masked", "disabled", or "Failed to get unit file state for autofs.service for autofs" and is not documented as an operational requirement with the information system security officer (ISSO), this is a finding.

#### Remediation

Configure RHEL 9 to disable the ability to automount devices. The autofs service can be disabled with the following command:

```
$ sudo systemctl mask --now autofs.service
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

<a id="rec-1-77"></a>

### 1.77 RHEL-09-231045 (Automated)

*PDF pages 149-149*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent device files from being interpreted on file systems that contain user home directories.

```
GROUP ID: V-257850
RULE ID: SV-257850r1044930
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify "/home" is mounted with the "nodev" option with the following command: Note: If a separate file system has not been created for the user home directories (user home directories are mounted under "/"), this is automatically a finding, as the "nodev" option cannot be used on the "/" system.

```
$ mount | grep /home

tmpfs on /home type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/home" file system is mounted without the "nodev" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/home" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-78"></a>

### 1.78 RHEL-09-231050 (Automated)

*PDF pages 150-150*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent files with the setuid and setgid bit set from being executed on file systems that contain user home directories.

```
GROUP ID: V-257851
RULE ID: SV-257851r1044932
```

#### Rationale

The "nosuid" mount option causes the system to not execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000480-GPOS-00227

#### Audit

Verify "/home" is mounted with the "nosuid" option with the following command: Note: If a separate file system has not been created for the user home directories (user home directories are mounted under "/"), this is automatically a finding, as the "nosuid" option cannot be used on the "/" system.

```
$ mount | grep /home

tmpfs on /home type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/home" file system is mounted without the "nosuid" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/home" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-79"></a>

### 1.79 RHEL-09-231055 (Automated)

*PDF pages 151-151*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent code from being executed on file systems that contain user home directories.

```
GROUP ID: V-257852
RULE ID: SV-257852r991589
```

#### Rationale

The "noexec" mount option causes the system to not execute binary files. This option must be used for mounting any file system not containing approved binary files, as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/home" is mounted with the "noexec" option with the following command: Note: If a separate file system has not been created for the user home directories (user home directories are mounted under "/"), this is automatically a finding, as the "noexec" option cannot be used on the "/" system.

```
$ mount | grep /home

tmpfs on /home type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/home" file system is mounted without the "noexec" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "noexec" option on the "/home" directory.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-80"></a>

### 1.80 RHEL-09-231065 (Manual)

*PDF pages 152-152*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent special devices on file systems that are imported via Network File System (NFS).

```
GROUP ID: V-257854
RULE ID: SV-257854r1044934
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Note: If no NFS mounts are configured, this requirement is Not Applicable. Verify RHEL 9 has the "nodev" option configured for all NFS mounts with the following command:

```
$ grep nfs /etc/fstab

192.168.22.2:/mnt/export /data nfs4 rw,nosuid,nodev,noexec,sync,soft,sec=krb5:krb5i:krb5p
```

If the system is mounting file systems via NFS and the "nodev" option is missing, this is a finding.

#### Remediation

Update each NFS mounted file system to use the "nodev" option on file systems that are being imported via NFS.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-81"></a>

### 1.81 RHEL-09-231070 (Manual)

*PDF pages 153-153*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent code from being executed on file systems that are imported via Network File System (NFS).

```
GROUP ID: V-257855
RULE ID: SV-257855r1044936
```

#### Rationale

The "noexec" mount option causes the system not to execute binary files. This option must be used for mounting any file system not containing approved binary as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Note: If no NFS mounts are configured, this requirement is Not Applicable. Verify RHEL 9 has the "noexec" option configured for all NFS mounts with the following command:

```
$ grep nfs /etc/fstab

192.168.22.2:/mnt/export /data nfs4 rw,nosuid,nodev,noexec,sync,soft,sec=krb5:krb5i:krb5p
```

If the system is mounting file systems via NFS and the "noexec" option is missing, this is a finding.

#### Remediation

Update each NFS mounted file system to use the "noexec" option on file systems that are being imported via NFS.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-82"></a>

### 1.82 RHEL-09-231075 (Manual)

*PDF pages 154-154*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent files with the setuid and setgid bit set from being executed on file systems that are imported via Network File System (NFS).

```
GROUP ID: V-257856
RULE ID: SV-257856r1044938
```

#### Rationale

The "nosuid" mount option causes the system not to execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Note: If no NFS mounts are configured, this requirement is Not Applicable. Verify RHEL 9 has the "nosuid" option configured for all NFS mounts with the following command:

```
$ grep nfs /etc/fstab

192.168.22.2:/mnt/export /data nfs4 rw,nosuid,nodev,noexec,sync,soft,sec=krb5:krb5i:krb5p
```

If the system is mounting file systems via NFS and the "nosuid" option is missing, this is a finding.

#### Remediation

Update each NFS mounted file system to use the "nosuid" option on file systems that are being imported via NFS.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-83"></a>

### 1.83 RHEL-09-231080 (Manual)

*PDF pages 155-155*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent code from being executed on file systems that are used with removable media.

```
GROUP ID: V-257857
RULE ID: SV-257857r991589
```

#### Rationale

The "noexec" mount option causes the system not to execute binary files. This option must be used for mounting any file system not containing approved binary files, as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify file systems that are used for removable media are mounted with the "noexec" option with the following command:

```
$ more /etc/fstab

UUID=2bc871e4-e2a3-4f29-9ece-3be60c835222 /mnt/usbflash vfat noauto,owner,ro,nosuid,nodev,noexec 0 0
```

If a file system found in "/etc/fstab" refers to removable media and it does not have the "noexec" option set, this is a finding.

#### Remediation

Configure the "/etc/fstab" to use the "noexec" option on file systems that are associated with removable media.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-84"></a>

### 1.84 RHEL-09-231085 (Manual)

*PDF pages 156-156*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent special devices on file systems that are used with removable media.

```
GROUP ID: V-257858
RULE ID: SV-257858r991589
```

#### Rationale

The "nodev" mount option causes the system not to interpret character or block special devices. Executing character or blocking special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify file systems that are used for removable media are mounted with the "nodev" option with the following command:

```
$ more /etc/fstab

UUID=2bc871e4-e2a3-4f29-9ece-3be60c835222 /mnt/usbflash vfat noauto,owner,ro,nosuid,nodev,noexec 0 0
```

If a file system found in "/etc/fstab" refers to removable media and it does not have the "nodev" option set, this is a finding.

#### Remediation

Configure the "/etc/fstab" to use the "nodev" option on file systems that are associated with removable media.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-85"></a>

### 1.85 RHEL-09-231090 (Manual)

*PDF pages 157-157*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent files with the setuid and setgid bit set from being executed on file systems that are used with removable media.

```
GROUP ID: V-257859
RULE ID: SV-257859r991589
```

#### Rationale

The "nosuid" mount option causes the system not to execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify file systems that are used for removable media are mounted with the "nosuid" option with the following command:

```
$ more /etc/fstab

UUID=2bc871e4-e2a3-4f29-9ece-3be60c835222 /mnt/usbflash vfat noauto,owner,ro,nosuid,nodev,noexec 0 0
```

If a file system found in "/etc/fstab" refers to removable media and it does not have the "nosuid" option set, this is a finding.

#### Remediation

Configure the "/etc/fstab" to use the "nosuid" option on file systems that are associated with removable media.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-86"></a>

### 1.86 RHEL-09-231095 (Automated)

*PDF pages 158-158*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /boot with the nodev option.

```
GROUP ID: V-257860
RULE ID: SV-257860r1044940
```

#### Rationale

The only legitimate location for device files is the "/dev" directory located on the root partition. The only exception to this is chroot jails.

#### Audit

Verify that the "/boot" mount point has the "nodev" option with the following command:

```
$ mount | grep '\s/boot\s'

/dev/sda1 on /boot type xfs (rw,nodev,relatime,seclabel,attr2)
```

If the "/boot" file system does not have the "nodev" option set, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/boot" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-87"></a>

### 1.87 RHEL-09-231100 (Automated)

*PDF pages 159-159*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent files with the setuid and setgid bit set from being executed on the /boot directory.

```
GROUP ID: V-257861
RULE ID: SV-257861r1044941
```

#### Rationale

The "nosuid" mount option causes the system not to execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000480-GPOS-00227

#### Audit

Verify the /boot directory is mounted with the "nosuid" option with the following command:

```
$ mount | grep '\s/boot\s'

/dev/sda1 on /boot type xfs (rw,nosuid,relatime,seclabe,attr2,inode64,noquota)
```

If the /boot file system does not have the "nosuid" option set, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/boot" directory.

#### Additional Information

Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-88"></a>

### 1.88 RHEL-09-231105 (Automated)

*PDF pages 160-160*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent files with the setuid and setgid bit set from being executed on the /boot/efi directory.

```
GROUP ID: V-257862
RULE ID: SV-257862r1051265
```

#### Rationale

The "nosuid" mount option causes the system not to execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000480-GPOS-00227

#### Audit

Note: For systems that use BIOS, this requirement is Not Applicable. Verify the /boot/efi directory is mounted with the "nosuid" option with the following command:

```
$ mount | grep '\s/boot/efi\s'

/dev/sda1 on /boot/efi type vfat (rw,nosuid,relatime,fmask=0077,dmask=0077,codepage=437,iocharset=ascii,shortname=winnt,errors=remount-ro)
```

If the /boot/efi file system does not have the "nosuid" option set, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/boot/efi" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-89"></a>

### 1.89 RHEL-09-231110 (Automated)

*PDF pages 161-161*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /dev/shm with the nodev option.

```
GROUP ID: V-257863
RULE ID: SV-257863r958804
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify "/dev/shm" is mounted with the "nodev" option with the following command:

```
$ mount | grep /dev/shm

tmpfs on /dev/shm type tmpfs (rw,nodev,nosuid,noexec,seclabel)
```

If the /dev/shm file system is mounted without the "nodev" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/dev/shm" file system.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-90"></a>

### 1.90 RHEL-09-231115 (Automated)

*PDF pages 162-162*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /dev/shm with the noexec option.

```
GROUP ID: V-257864
RULE ID: SV-257864r958804
```

#### Rationale

The "noexec" mount option causes the system to not execute binary files. This option must be used for mounting any file system not containing approved binary files, as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/dev/shm" is mounted with the "noexec" option with the following command:

```
$ mount | grep /dev/shm

tmpfs on /dev/shm type tmpfs (rw,nodev,nosuid,noexec,seclabel)
```

If the /dev/shm file system is mounted without the "noexec" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "noexec" option on the "/dev/shm" file system.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-91"></a>

### 1.91 RHEL-09-231120 (Automated)

*PDF pages 163-163*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /dev/shm with the nosuid option.

```
GROUP ID: V-257865
RULE ID: SV-257865r1044946
```

#### Rationale

The "nosuid" mount option causes the system to not execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/dev/shm" is mounted with the "nosuid" option with the following command:

```
$ mount | grep /dev/shm

tmpfs on /dev/shm type tmpfs (rw,nodev,nosuid,noexec,seclabel)
```

If the /dev/shm file system is mounted without the "nosuid" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/dev/shm" file system.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-92"></a>

### 1.92 RHEL-09-231125 (Automated)

*PDF pages 164-164*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /tmp with the nodev option.

```
GROUP ID: V-257866
RULE ID: SV-257866r958804
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify "/tmp" is mounted with the "nodev" option:

```
$ mount | grep /tmp

/dev/mapper/rhel-tmp on /tmp type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/tmp" file system is mounted without the "nodev" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/tmp" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-93"></a>

### 1.93 RHEL-09-231130 (Automated)

*PDF pages 165-165*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /tmp with the noexec option.

```
GROUP ID: V-257867
RULE ID: SV-257867r958804
```

#### Rationale

The "noexec" mount option causes the system to not execute binary files. This option must be used for mounting any file system not containing approved binary files, as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/tmp" is mounted with the "noexec" option:

```
$ mount | grep /tmp

/dev/mapper/rhel-tmp on /tmp type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/tmp" file system is mounted without the "noexec" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "noexec" option on the "/tmp" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-94"></a>

### 1.94 RHEL-09-231135 (Automated)

*PDF pages 166-166*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /tmp with the nosuid option.

```
GROUP ID: V-257868
RULE ID: SV-257868r958804
```

#### Rationale

The "nosuid" mount option causes the system to not execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/tmp" is mounted with the "nosuid" option:

```
$ mount | grep /tmp

/dev/mapper/rhel-tmp on /tmp type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/tmp" file system is mounted without the "nosuid" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/tmp" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-95"></a>

### 1.95 RHEL-09-231140 (Automated)

*PDF pages 167-167*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var with the nodev option.

```
GROUP ID: V-257869
RULE ID: SV-257869r958804
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify "/var" is mounted with the "nodev" option:

```
$ mount | grep /var

/dev/mapper/rhel-var on /var type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var" file system is mounted without the "nodev" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/var" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-96"></a>

### 1.96 RHEL-09-231145 (Automated)

*PDF pages 168-168*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/log with the nodev option.

```
GROUP ID: V-257870
RULE ID: SV-257870r958804
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify "/var/log" is mounted with the "nodev" option:

```
$ mount | grep /var/log

/dev/mapper/rhel-var-log on /var/log type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/log" file system is mounted without the "nodev" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/var/log" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-97"></a>

### 1.97 RHEL-09-231150 (Automated)

*PDF pages 169-169*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/log with the noexec option.

```
GROUP ID: V-257871
RULE ID: SV-257871r958804
```

#### Rationale

The "noexec" mount option causes the system to not execute binary files. This option must be used for mounting any file system not containing approved binary files, as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/var/log" is mounted with the "noexec" option:

```
$ mount | grep /var/log

/dev/mapper/rhel-var-log on /var/log type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/log" file system is mounted without the "noexec" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "noexec" option on the "/var/log" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-98"></a>

### 1.98 RHEL-09-231155 (Automated)

*PDF pages 170-170*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/log with the nosuid option.

```
GROUP ID: V-257872
RULE ID: SV-257872r958804
```

#### Rationale

The "nosuid" mount option causes the system to not execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/var/log" is mounted with the "nosuid" option:

```
$ mount | grep /var/log

/dev/mapper/rhel-var-log on /var/log type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/log" file system is mounted without the "nosuid" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/var/log" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-99"></a>

### 1.99 RHEL-09-231160 (Automated)

*PDF pages 171-171*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/log/audit with the nodev option.

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify "/var/log/audit" is mounted with the "nodev" option:

```
$ mount | grep /var/log/audit

/dev/mapper/rhel-var-log-audit on /var/log/audit type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/log/audit" file system is mounted without the "nodev" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/var/log/audit" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-100"></a>

### 1.100 RHEL-09-231165 (Automated)

*PDF pages 172-172*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/log/audit with the noexec option.

```
GROUP ID: V-257874
RULE ID: SV-257874r958804
```

#### Rationale

The "noexec" mount option causes the system to not execute binary files. This option must be used for mounting any file system not containing approved binary files, as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/var/log/audit" is mounted with the "noexec" option:

```
$ mount | grep /var/log/audit

/dev/mapper/rhel-var-log-audit on /var/log/audit type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/log/audit" file system is mounted without the "noexec" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "noexec" option on the "/var/log/audit" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-101"></a>

### 1.101 RHEL-09-231170 (Automated)

*PDF pages 173-173*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/log/audit with the nosuid option.

```
GROUP ID: V-257875
RULE ID: SV-257875r958804
```

#### Rationale

The "nosuid" mount option causes the system to not execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/var/log/audit" is mounted with the "nosuid" option:

```
$ mount | grep /var/log/audit

/dev/mapper/rhel-var-log-audit on /var/log/audit type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/log/audit" file system is mounted without the "nosuid" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/var/log/audit" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-102"></a>

### 1.102 RHEL-09-231175 (Automated)

*PDF pages 174-174*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/tmp with the nodev option.

```
GROUP ID: V-257876
RULE ID: SV-257876r958804
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify "/var/tmp" is mounted with the "nodev" option:

```
$ mount | grep /var/tmp

/dev/mapper/rhel-var-tmp on /var/tmp type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/tmp" file system is mounted without the "nodev" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nodev" option on the "/var/tmp" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-103"></a>

### 1.103 RHEL-09-231180 (Automated)

*PDF pages 175-175*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/tmp with the noexec option.

```
GROUP ID: V-257877
RULE ID: SV-257877r958804
```

#### Rationale

The "noexec" mount option causes the system to not execute binary files. This option must be used for mounting any file system not containing approved binary files, as they may be incompatible. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/var/tmp" is mounted with the "noexec" option:

```
$ mount | grep /var/tmp

/dev/mapper/rhel-var-tmp on /var/tmp type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/tmp" file system is mounted without the "noexec" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "noexec" option on the "/var/tmp" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-104"></a>

### 1.104 RHEL-09-231185 (Automated)

*PDF pages 176-176*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must mount /var/tmp with the nosuid option.

```
GROUP ID: V-257878
RULE ID: SV-257878r958804
```

#### Rationale

The "nosuid" mount option causes the system to not execute "setuid" and "setgid" files with owner privileges. This option must be used for mounting any file system not containing approved "setuid" and "setguid" files. Executing files from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

#### Audit

Verify "/var/tmp" is mounted with the "nosuid" option:

```
$ mount | grep /var/tmp

/dev/mapper/rhel-var-tmp on /var/tmp type xfs (rw,nodev,nosuid,noexec,seclabel)
```

If the "/var/tmp" file system is mounted without the "nosuid" option, this is a finding.

#### Remediation

Modify "/etc/fstab" to use the "nosuid" option on the "/var/tmp" directory.

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

<a id="rec-1-105"></a>

### 1.105 RHEL-09-231190 (Manual)

*PDF pages 177-179*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 local disk partitions must implement cryptographic mechanisms to prevent unauthorized disclosure or modification of all information that requires at rest protection.

```
GROUP ID: V-257879
RULE ID: SV-257879r1045454
```

#### Rationale

RHEL 9 systems handling data requiring "data at rest" protections must employ cryptographic mechanisms to prevent unauthorized disclosure and modification of the information at rest.

Selection of a cryptographic mechanism is based on the need to protect the integrity of organizational information. The strength of the mechanism is commensurate with the security category and/or classification of the information. Organizations have the flexibility to either encrypt all information on storage devices (i.e., full disk encryption) or encrypt specific data structures (e.g., files, records, or fields).

Satisfies: SRG-OS-000405-GPOS-00184, SRG-OS-000185-GPOS-00079, SRG-OS-000404-GPOS-00183

#### Audit

Note: If there is a documented and approved reason for not having data-at-rest encryption at the operating system level, such as encryption provided by a hypervisor or a disk storage array in a virtualized environment, this requirement is Not Applicable. Verify RHEL 9 prevents unauthorized disclosure or modification of all information requiring at-rest protection by using disk encryption. Note: If there is a documented and approved reason for not having data-at-rest encryption, this requirement is Not Applicable. List all block devices in tree-like format:

```
$ sudo lsblk --tree

NAME                       MAJ:MIN  RM   SIZE     RO    TYPE    MOUNTPOINTS zram0                      252:0    0    8G       0     disk    [SWAP] nvme0n1                    259:0    0    476.9G   0     disk
|-nvme0n1p1                259:1    0    1G       0     part    /boot/efi |-nvme0n1p2                259:2    0    1G       0     part    /boot |-nvme0n1p3                259:3    0    474.9G   0     part
  |-luks-<encrypted_id>    253:0    0    474.9G   0     crypt
    |-rhel-root            253:1    0    16G      0     lvm     /
    |-rhel-varcache        253:2    0    8G       0     lvm     /var/cache
    |-rhel-vartmp          253:3    0    4G       0     lvm     /var/tmp
    |-rhel-varlog          253:4    0    4G       0     lvm     /var/log
    |-rhel-home            253:5    0    64G      0     lvm     /home
    |-rhel-varlogaudit     253:6    0    4G       0     lvm /var/log/audit
```

Verify that the block device tree for each persistent filesystem, excluding the /boot and /boot/efi filesystems, has at least one parent block device of type "crypt", and that the encryption type is LUKS:

```
$ sudo cryptsetup status luks-b74f6910-2547-4399-86b2-8b0252d926d7 /dev/mapper/luks-b74f6910-2547-4399-86b2-8b0252d926d7 is active and is in use.
  type:    LUKS2
  cipher:  aes-xts-plain64
  keysize: 512 bits
  key location: keyring
  device:  /dev/nvme0n1p3
  sector size:  512
  offset:  32768 sectors
  size:    995986063 sectors
  mode:    read/write
```

If there are persistent filesystems (other than /boot or /boot/efi) whose block device trees do not have a crypt block device of type LUKS, ask the administrator to indicate how persistent filesystems are encrypted. If there is no evidence that persistent filesystems are encrypted, this is a finding.

#### Remediation

Configure RHEL 9 to prevent unauthorized modification of all information at rest by using disk encryption. Encrypting a partition in an already installed system is more difficult, because existing partitions will need to be resized and changed. To encrypt an entire partition, dedicate a partition for encryption in the partition layout.

#### Additional Information

CCI-001199 Protects the confidentiality and/or integrity of organization-defined information at rest.

- NIST SP 800-53 :: SC-28

- NIST SP 800-53 Revision 4 :: SC-28

- NIST SP 800-53 Revision 5 :: SC-28

- NIST SP 800-53A :: SC-28.1

CCI-002475 Implement cryptographic mechanisms to prevent unauthorized modification of organization-defined information when at rest on organization-defined system components.

- NIST SP 800-53 Revision 4 :: SC-28 (1)

- NIST SP 800-53 Revision 5 :: SC-28 (1)

CCI-002476 Implement cryptographic mechanisms to prevent unauthorized disclosure of organization-defined information at rest on organization-defined system components.

- NIST SP 800-53 Revision 4 :: SC-28 (1)

- NIST SP 800-53 Revision 5 :: SC-28 (1)

<a id="rec-1-106"></a>

### 1.106 RHEL-09-231195 (Automated)

*PDF pages 180-181*

#### Profile Applicability

- SEVERITY: CAT III

#### Description

RHEL 9 must disable mounting of cramfs.

```
GROUP ID: V-257880
RULE ID: SV-257880r1044951
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Removing support for unneeded filesystem types reduces the local attack surface of the server.

Compressed ROM/RAM file system (or cramfs) is a read-only file system designed for simplicity and space-efficiency. It is mainly used in embedded and small-footprint systems.

#### Audit

Verify that RHEL 9 disables the ability to load the cramfs kernel module with the following command:

```
$ grep -r cramfs /etc/modprobe.conf /etc/modprobe.d/*

install cramfs /bin/false
blacklist cramfs
```

If the command does not return any output or the lines are commented out, and use of cramfs is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

To configure the system to prevent the cramfs kernel module from being loaded, add the following lines to the file /etc/modprobe.d/blacklist.conf (or create blacklist.conf if it does not exist):

```
install cramfs /bin/false
blacklist cramfs
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-107"></a>

### 1.107 RHEL-09-231200 (Manual)

*PDF pages 182-182*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent special devices on non-root local partitions.

```
GROUP ID: V-257881
RULE ID: SV-257881r991589
```

#### Rationale

The "nodev" mount option causes the system to not interpret character or block special devices. Executing character or block special devices from untrusted file systems increases the opportunity for nonprivileged users to attain unauthorized administrative access.

The only legitimate location for device files is the "/dev" directory located on the root partition, with the exception of chroot jails if implemented.

#### Audit

Verify all non-root local partitions are mounted with the "nodev" option with the following command:

```
$ sudo mount | grep '^/dev\S* on /\S' | grep --invert-match 'nodev'
```

If any output is produced, this is a finding.

#### Remediation

Configure the "/etc/fstab" to use the "nodev" option on all non-root local partitions.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-108"></a>

### 1.108 RHEL-09-232010 (Automated)

*PDF pages 183-183*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 system commands must have mode 755 or less permissive.

```
GROUP ID: V-257882
RULE ID: SV-257882r991560
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the system commands contained in the following directories have mode "755" or less permissive with the following command:

```
$ sudo find -L /bin /sbin /usr/bin /usr/sbin /usr/libexec /usr/local/bin /usr/local/sbin -perm /022 -exec ls -l {} \;
```

If any system commands are found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the system commands to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command with a mode more permissive than "755".

```
$ sudo chmod 755 [FILE]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-109"></a>

### 1.109 RHEL-09-232015 (Automated)

*PDF pages 184-184*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 library directories must have mode 755 or less permissive.

```
GROUP ID: V-257883
RULE ID: SV-257883r991560
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the system-wide shared library directories have mode "755" or less permissive with the following command:

```
$ sudo find -L /lib /lib64 /usr/lib /usr/lib64 -perm /022 -type d -exec ls -l
{} \;
```

If any system-wide shared library file is found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the system-wide shared library directories (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[DIRECTORY]" with any library directory with a mode more permissive than 755.

```
$ sudo chmod 755 [DIRECTORY]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-110"></a>

### 1.110 RHEL-09-232020 (Automated)

*PDF pages 185-185*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 library files must have mode 755 or less permissive.

```
GROUP ID: V-257884
RULE ID: SV-257884r991560
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the system-wide shared library files contained in the following directories have mode "755" or less permissive with the following command:

```
$ sudo find -L /lib /lib64 /usr/lib /usr/lib64 -perm /022 -type f -exec ls -l
{} \;
```

If any system-wide shared library file is found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the library files to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any library file with a mode more permissive than 755.

```
$ sudo chmod 755 [FILE]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-111"></a>

### 1.111 RHEL-09-232025 (Automated)

*PDF pages 186-186*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /var/log directory must have mode 0755 or less permissive.

```
GROUP ID: V-257885
RULE ID: SV-257885r1044953
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the RHEL 9 system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify that the "/var/log" directory has a mode of "0755" or less permissive with the following command:

```
$ stat -c '%a %n' /var/log

755 /var/log
```

If "/var/log" does not have a mode of "0755" or less permissive, this is a finding.

#### Remediation

Configure the "/var/log" directory to a mode of "0755" by running the following command:

```
$ sudo chmod 0755 /var/log
```

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-112"></a>

### 1.112 RHEL-09-232030 (Automated)

*PDF pages 187-188*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /var/log/messages file must have mode 0640 or less permissive.

```
GROUP ID: V-257886
RULE ID: SV-257886r1044955
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the RHEL 9 system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the "/var/log/messages" file has a mode of "0640" or less permissive with the following command:

```
$ stat -c '%a %n' /var/log/messages

600 /var/log/messages
```

If "/var/log/messages" does not have a mode of "0640" or less permissive, this is a finding.

#### Remediation

Configure the "/var/log/messages" file to have a mode of "0640" by running the following command:

```
$ sudo chmod 0640 /var/log/messages
```

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-113"></a>

### 1.113 RHEL-09-232035 (Automated)

*PDF pages 189-190*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit tools must have a mode of 0755 or less permissive.

```
GROUP ID: V-257887
RULE ID: SV-257887r991557
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

RHEL 9 systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools, and the corresponding rights the user enjoys, to make access decisions regarding the access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Audit

Verify the audit tools have a mode of "0755" or less with the following command:

```
$ stat -c "%a %n" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/rsyslogd /sbin/augenrules

755 /sbin/auditctl
755 /sbin/aureport
755 /sbin/ausearch
750 /sbin/autrace
755 /sbin/auditd
755 /sbin/rsyslogd
755 /sbin/augenrules
```

If any of the audit tool files have a mode more permissive than "0755", this is a finding.

#### Remediation

Configure the audit tools to have a mode of "0755" by running the following command:

```
$ sudo chmod 0755 [audit_tool]
```

Replace "[audit_tool]" with each audit tool that has a more permissive mode than 0755.

#### Additional Information

CCI-001493 Protect audit tools from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-114"></a>

### 1.114 RHEL-09-232040 (Manual)

*PDF pages 191-191*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 permissions of cron configuration files and directories must not be modified from the operating system defaults.

```
GROUP ID: V-257888
RULE ID: SV-257888r1069378
```

#### Rationale

If the permissions of cron configuration files or directories are modified from the operating system defaults, it may be possible for individuals to insert unauthorized cron jobs that perform unauthorized actions, including potentially escalating privileges.

#### Audit

Run the following command to verify that the owner, group, and mode of cron configuration files and directories match the operating system defaults:

```
$ rpm --verify cronie crontabs | awk '! ($2 == "c" && $1 ~ /^.\..\.\.\.\..\./) {print $0}'
```

If the command returns any output, this is a finding.

#### Remediation

Run the following commands to restore the permissions of cron configuration files and directories to the operating system defaults:

```
$ sudo dnf reinstall cronie crontabs
$ rpm --setugids cronie crontabs
$ rpm --setperms cronie crontabs
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-115"></a>

### 1.115 RHEL-09-232045 (Manual)

*PDF pages 192-192*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local initialization files must have mode 0740 or less permissive.

```
GROUP ID: V-257889
RULE ID: SV-257889r1044959
```

#### Rationale

Local initialization files are used to configure the user's shell environment upon logon. Malicious modification of these files could compromise accounts upon logon.

#### Audit

Verify that all local initialization files have a mode of "0740" or less permissive with the following command: Note: The example will be for the "bingwa" user, who has a home directory of "/home/bingwa".

```
$ find /home/bingwa/.[^.]* -maxdepth 0 -perm -740 -exec stat -c "%a %n" {} \; | more

755 /home/bingwa/.somepermissivefile
```

If any local initialization files are returned, this indicates a mode more permissive than "0740", and this is a finding.

#### Remediation

Set the mode of the local initialization files to "0740" with the following command: Note: The example will be for the wadea user, who has a home directory of "/home/wadea".

```
$ sudo chmod 0740 /home/wadea/.<INIT_FILE>
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-116"></a>

### 1.116 RHEL-09-232050 (Manual)

*PDF pages 193-193*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local interactive user home directories must have mode 0750 or less permissive.

```
GROUP ID: V-257890
RULE ID: SV-257890r1044961
```

#### Rationale

Excessive permissions on local interactive user home directories may allow unauthorized access to user files by other users.

#### Audit

Verify the assigned home directory of all local interactive users has a mode of "0750" or less permissive with the following command: Note: This may miss interactive users that have been assigned a privileged user identifier (UID). Evidence of interactive use may be obtained from a number of log files containing system logon information.

```
$ stat -L -c '%a %n' $(awk -F: '($3>=1000)&&($7 !~ /nologin/){print $6}' /etc/passwd) 2>/dev/null

700 /home/bingwa
```

If home directories referenced in "/etc/passwd" do not have a mode of "0750" or less permissive, this is a finding.

#### Remediation

Change the mode of interactive user's home directories to "0750". To change the mode of a local interactive user's home directory, use the following command: Note: The example will be for the user "wadea".

```
$ sudo chmod 0750 /home/wadea
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-117"></a>

### 1.117 RHEL-09-232055 (Automated)

*PDF pages 194-194*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/group file must have mode 0644 or less permissive to prevent unauthorized access.

```
GROUP ID: V-257891
RULE ID: SV-257891r991589
```

#### Rationale



#### Impact

The "/etc/group" file contains information regarding groups that are configured on the system. Protection of this file is important for system security.

#### Audit

Verify that the "/etc/group" file has mode "0644" or less permissive with the following command:

```
$ sudo stat -c "%a %n" /etc/group

644 /etc/group
```

If a value of "0644" or less permissive is not returned, this is a finding.

#### Remediation

Change the mode of the file "/etc/group" to "0644" by running the following command:

```
$ sudo chmod 0644 /etc/group
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-118"></a>

### 1.118 RHEL-09-232060 (Automated)

*PDF pages 195-195*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/group- file must have mode 0644 or less permissive to prevent unauthorized access.

```
GROUP ID: V-257892
RULE ID: SV-257892r991589
```

#### Rationale

The "/etc/group-" file is a backup file of "/etc/group", and as such, contains information regarding groups that are configured on the system. Protection of this file is important for system security.

#### Audit

Verify that the "/etc/group-" file has mode "0644" or less permissive with the following command:

```
$ sudo stat -c "%a %n" /etc/group-

644 /etc/group-
```

If a value of "0644" or less permissive is not returned, this is a finding.

#### Remediation

Change the mode of the file "/etc/group-" to "0644" by running the following command:

```
$ sudo chmod 0644 /etc/group-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-119"></a>

### 1.119 RHEL-09-232065 (Automated)

*PDF pages 196-196*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/gshadow file must have mode 0000 or less permissive to prevent unauthorized access.

```
GROUP ID: V-257893
RULE ID: SV-257893r991589
```

#### Rationale

The "/etc/gshadow" file contains group password hashes. Protection of this file is critical for system security.

#### Audit

Verify that the "/etc/gshadow" file has mode "0000" with the following command:

```
$ sudo stat -c "%a %n" /etc/gshadow

0 /etc/gshadow
```

If a value of "0" is not returned, this is a finding.

#### Remediation

Change the mode of the file "/etc/gshadow" to "0000" by running the following command:

```
$ sudo chmod 0000 /etc/gshadow
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-120"></a>

### 1.120 RHEL-09-232070 (Automated)

*PDF pages 197-197*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/gshadow- file must have mode 0000 or less permissive to prevent unauthorized access.

```
GROUP ID: V-257894
RULE ID: SV-257894r991589
```

#### Rationale

The "/etc/gshadow-" file is a backup of "/etc/gshadow", and as such, contains group password hashes. Protection of this file is critical for system security.

#### Audit

Verify that the "/etc/gshadow-" file has mode "0000" with the following command:

```
$ sudo stat -c "%a %n" /etc/gshadow-

0 /etc/gshadow-
```

If a value of "0" is not returned, this is a finding.

#### Remediation



#### Default Value

Change the mode of the file "/etc/gshadow-" to "0000" by running the following command:

```
$ sudo chmod 0000 /etc/gshadow-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-121"></a>

### 1.121 RHEL-09-232075 (Automated)

*PDF pages 198-198*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/passwd file must have mode 0644 or less permissive to prevent unauthorized access.

```
GROUP ID: V-257895
RULE ID: SV-257895r991589
```

#### Rationale



#### Impact

If the "/etc/passwd" file is writable by a group-owner or the world the risk of its compromise is increased. The file contains the list of accounts on the system and associated information, and protection of this file is critical for system security.

#### Audit

Verify that the "/etc/passwd" file has mode "0644" or less permissive with the following command:

```
$ sudo stat -c "%a %n" /etc/passwd

644 /etc/passwd
```

If a value of "0644" or less permissive is not returned, this is a finding.

#### Remediation

Change the mode of the file "/etc/passwd" to "0644" by running the following command:

```
$ sudo chmod 0644 /etc/passwd
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-122"></a>

### 1.122 RHEL-09-232080 (Automated)

*PDF pages 199-199*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/passwd- file must have mode 0644 or less permissive to prevent unauthorized access.

```
GROUP ID: V-257896
RULE ID: SV-257896r991589
```

#### Rationale

The "/etc/passwd-" file is a backup file of "/etc/passwd", and as such, contains information about the users that are configured on the system. Protection of this file is critical for system security.

#### Audit

Verify that the "/etc/passwd-" file has mode "0644" or less permissive with the following command:

```
$ sudo stat -c "%a %n" /etc/passwd-

644 /etc/passwd-
```

If a value of "0644" or less permissive is not returned, this is a finding.

#### Remediation

Change the mode of the file "/etc/passwd-" to "0644" by running the following command:

```
$ sudo chmod 0644 /etc/passwd-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-123"></a>

### 1.123 RHEL-09-232085 (Automated)

*PDF pages 200-200*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/shadow- file must have mode 0000 or less permissive to prevent unauthorized access.

```
GROUP ID: V-257897
RULE ID: SV-257897r991589
```

#### Rationale

The "/etc/shadow-" file is a backup file of "/etc/shadow", and as such, contains the list of local system accounts and password hashes. Protection of this file is critical for system security.

#### Audit

Verify that the "/etc/shadow-" file has mode "0000" with the following command:

```
$ sudo stat -c "%a %n" /etc/shadow-

0 /etc/shadow-
```

If a value of "0" is not returned, this is a finding.

#### Remediation

Change the mode of the file "/etc/shadow-" to "0000" by running the following command:

```
$ sudo chmod 0000 /etc/shadow-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-124"></a>

### 1.124 RHEL-09-232090 (Automated)

*PDF pages 201-201*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/group file must be owned by root.

```
GROUP ID: V-257898
RULE ID: SV-257898r991589
```

#### Rationale

The "/etc/group" file contains information regarding groups that are configured on the system. Protection of this file is important for system security.

#### Audit

Verify the ownership of the "/etc/group" file with the following command:

```
$ sudo stat -c "%U %n" /etc/group

root /etc/group
```

If "/etc/group" file does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the file /etc/group to root by running the following command:

```
$ sudo chown root /etc/group
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-125"></a>

### 1.125 RHEL-09-232095 (Automated)

*PDF pages 202-202*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/group file must be group-owned by root.

```
GROUP ID: V-257899
RULE ID: SV-257899r991589
```

#### Rationale

The "/etc/group" file contains information regarding groups that are configured on the system. Protection of this file is important for system security.

#### Audit

Verify the group ownership of the "/etc/group" file with the following command:

```
$ sudo stat -c "%G %n" /etc/group

root /etc/group
```

If "/etc/group" file does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file /etc/group to root by running the following command:

```
$ sudo chgrp root /etc/group
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-126"></a>

### 1.126 RHEL-09-232100 (Automated)

*PDF pages 203-203*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/group- file must be owned by root.

```
GROUP ID: V-257900
RULE ID: SV-257900r991589
```

#### Rationale

The "/etc/group-" file is a backup file of "/etc/group", and as such, contains information regarding groups that are configured on the system. Protection of this file is important for system security.

#### Audit

Verify the ownership of the "/etc/group-" file with the following command:

```
$ sudo stat -c "%U %n" /etc/group-

root /etc/group-
```

If "/etc/group-" file does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the file /etc/group- to root by running the following command:

```
$ sudo chown root /etc/group-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-127"></a>

### 1.127 RHEL-09-232103 (Automated)

*PDF pages 204-204*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 "/etc/audit/" must be owned by root.

```
GROUP ID: V-270175
RULE ID: SV-270175r1044964
```

#### Rationale

The "/etc/audit/" directory contains files that ensure the proper auditing of command execution, privilege escalation, file manipulation, and more. Protection of this directory is critical for system security.

#### Audit

Verify the ownership of the "/etc/audit/" directory with the following command:

```
$ sudo stat -c "%U %n" /etc/audit/

root /etc/audit/
```

If the "/etc/audit/" directory does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the file "/etc/audit/" to "root" by running the following command:

```
$ sudo chown root /etc/audit/
```

#### Additional Information

CCI-000162 Protect audit information from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-128"></a>

### 1.128 RHEL-09-232104 (Automated)

*PDF pages 205-205*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 "/etc/audit/" must be group-owned by root.

```
GROUP ID: V-270176
RULE ID: SV-270176r1044967
```

#### Rationale

The "/etc/audit/" directory contains files that ensure the proper auditing of command execution, privilege escalation, file manipulation, and more. Protection of this directory is critical for system security.

#### Audit

Verify the group ownership of the "/etc/audit/" directory with the following command:

```
$ sudo stat -c "%G %n" /etc/audit/

root /etc/audit/
```

If "/etc/audit/" does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file "/etc/audit/" to "root" by running the following command:

```
$ sudo chgrp root /etc/audit/
```

#### Additional Information

CCI-000162 Protect audit information from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-129"></a>

### 1.129 RHEL-09-232105 (Automated)

*PDF pages 206-206*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/group- file must be group-owned by root.

```
GROUP ID: V-257901
RULE ID: SV-257901r991589
```

#### Rationale

The "/etc/group-" file is a backup file of "/etc/group", and as such, contains information regarding groups that are configured on the system. Protection of this file is important for system security.

#### Audit

Verify the group ownership of the "/etc/group-" file with the following command:

```
$ sudo stat -c "%G %n" /etc/group-

root /etc/group-
```

If "/etc/group-" file does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file /etc/group- to root by running the following command:

```
$ sudo chgrp root /etc/group-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-130"></a>

### 1.130 RHEL-09-232110 (Automated)

*PDF pages 207-207*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/gshadow file must be owned by root.

```
GROUP ID: V-257902
RULE ID: SV-257902r991589
```

#### Rationale

The "/etc/gshadow" file contains group password hashes. Protection of this file is critical for system security.

#### Audit

Verify the ownership of the "/etc/gshadow" file with the following command:

```
$ sudo stat -c "%U %n" /etc/gshadow

root /etc/gshadow
```

If "/etc/gshadow" file does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the file /etc/gshadow to root by running the following command:

```
$ sudo chown root /etc/gshadow
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-131"></a>

### 1.131 RHEL-09-232115 (Automated)

*PDF pages 208-208*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/gshadow file must be group-owned by root.

```
GROUP ID: V-257903
RULE ID: SV-257903r991589
```

#### Rationale

The "/etc/gshadow" file contains group password hashes. Protection of this file is critical for system security.

#### Audit

Verify the group ownership of the "/etc/gshadow" file with the following command:

```
$ sudo stat -c "%G %n" /etc/gshadow

root /etc/gshadow
```

If "/etc/gshadow" file does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file /etc/gshadow to root by running the following command:

```
$ sudo chgrp root /etc/gshadow
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-132"></a>

### 1.132 RHEL-09-232120 (Automated)

*PDF pages 209-209*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/gshadow- file must be owned by root.

```
GROUP ID: V-257904
RULE ID: SV-257904r991589
```

#### Rationale

The "/etc/gshadow-" file is a backup of "/etc/gshadow", and as such, contains group password hashes. Protection of this file is critical for system security.

#### Audit

Verify the ownership of the "/etc/gshadow-" file with the following command:

```
$ sudo stat -c "%U %n" /etc/gshadow-

root /etc/gshadow-
```

If "/etc/gshadow-" file does not have an owner of "root", this is a finding.

#### Remediation



#### Default Value

Change the owner of the file /etc/gshadow- to root by running the following command:

```
$ sudo chown root /etc/gshadow-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-133"></a>

### 1.133 RHEL-09-232125 (Automated)

*PDF pages 210-210*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/gshadow- file must be group-owned by root.

```
GROUP ID: V-257905
RULE ID: SV-257905r991589
```

#### Rationale

The "/etc/gshadow-" file is a backup of "/etc/gshadow", and as such, contains group password hashes. Protection of this file is critical for system security.

#### Audit

Verify the group ownership of the "/etc/gshadow-" file with the following command:

```
$ sudo stat -c "%G %n" /etc/gshadow-

root /etc/gshadow-
```

If "/etc/gshadow-" file does not have a group owner of "root", this is a finding.

#### Remediation



#### Default Value

Change the group of the file /etc/gshadow- to root by running the following command:

```
$ sudo chgrp root /etc/gshadow-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-134"></a>

### 1.134 RHEL-09-232130 (Automated)

*PDF pages 211-211*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/passwd file must be owned by root.

```
GROUP ID: V-257906
RULE ID: SV-257906r991589
```

#### Rationale

The "/etc/passwd" file contains information about the users that are configured on the system. Protection of this file is critical for system security.

#### Audit

Verify the ownership of the "/etc/passwd" file with the following command:

```
$ sudo stat -c "%U %n" /etc/passwd

root /etc/passwd
```

If "/etc/passwd" file does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the file /etc/passwd to root by running the following command:

```
$ sudo chown root /etc/passwd
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-135"></a>

### 1.135 RHEL-09-232135 (Automated)

*PDF pages 212-212*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/passwd file must be group-owned by root.

```
GROUP ID:V-257907
RULE ID: SV-257907r991589
```

#### Rationale

The "/etc/passwd" file contains information about the users that are configured on the system. Protection of this file is critical for system security.

#### Audit

Verify the group ownership of the "/etc/passwd" file with the following command:

```
$ sudo stat -c "%G %n" /etc/passwd

root /etc/passwd
```

If "/etc/passwd" file does not have a group owner of "root", this is a finding.

#### Remediation



#### Default Value

Change the group of the file /etc/passwd to root by running the following command:

```
$ sudo chgrp root /etc/passwd
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-136"></a>

### 1.136 RHEL-09-232140 (Automated)

*PDF pages 213-213*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/passwd- file must be owned by root.

```
GROUP ID: V-257908
RULE ID: SV-257908r991589
```

#### Rationale

The "/etc/passwd-" file is a backup file of "/etc/passwd", and as such, contains information about the users that are configured on the system. Protection of this file is critical for system security.

#### Audit

Verify the ownership of the "/etc/passwd-" file with the following command:

```
$ sudo stat -c "%U %n" /etc/passwd-

root /etc/passwd-
```

If "/etc/passwd-" file does not have an owner of "root", this is a finding.

#### Remediation



#### Default Value

Change the owner of the file /etc/passwd- to root by running the following command:

```
$ sudo chown root /etc/passwd-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-137"></a>

### 1.137 RHEL-09-232145 (Automated)

*PDF pages 214-214*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/passwd- file must be group-owned by root.

```
GROUP ID: V-257909
RULE ID: SV-257909r991589
```

#### Rationale

The "/etc/passwd-" file is a backup file of "/etc/passwd", and as such, contains information about the users that are configured on the system. Protection of this file is critical for system security.

#### Audit

Verify the group ownership of the "/etc/passwd-" file with the following command:

```
$ sudo stat -c "%G %n" /etc/passwd-

root /etc/passwd-
```

If "/etc/passwd-" file does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file /etc/passwd- to root by running the following command:

```
$ sudo chgrp root /etc/passwd-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-138"></a>

### 1.138 RHEL-09-232150 (Automated)

*PDF pages 215-215*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/shadow file must be owned by root.

```
GROUP ID: V-257910
RULE ID: SV-257910r991589
```

#### Rationale



#### Impact

The "/etc/shadow" file contains the list of local system accounts and stores password hashes. Protection of this file is critical for system security. Failure to give ownership of this file to root provides the designated owner with access to sensitive information, which could weaken the system security posture.

#### Audit

Verify the ownership of the "/etc/shadow" file with the following command:

```
$ sudo stat -c "%U %n" /etc/shadow

root /etc/shadow
```

If "/etc/shadow" file does not have an owner of "root", this is a finding.

#### Remediation



#### Default Value

Change the owner of the file /etc/shadow to root by running the following command:

```
$ sudo chown root /etc/shadow
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-139"></a>

### 1.139 RHEL-09-232155 (Automated)

*PDF pages 216-216*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/shadow file must be group-owned by root.

```
GROUP ID: V-257911
RULE ID: SV-257911r991589
```

#### Rationale

The "/etc/shadow" file stores password hashes. Protection of this file is critical for system security.

#### Audit

Verify the group ownership of the "/etc/shadow" file with the following command:

```
$ sudo stat -c "%G %n" /etc/shadow

root /etc/shadow
```

If "/etc/shadow" file does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file /etc/shadow to root by running the following command:

```
$ sudo chgrp root /etc/shadow
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-140"></a>

### 1.140 RHEL-09-232160 (Automated)

*PDF pages 217-217*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/shadow- file must be owned by root.

```
GROUP ID: V-257912
RULE ID: SV-257912r991589
```

#### Rationale

The "/etc/shadow-" file is a backup file of "/etc/shadow", and as such, contains the list of local system accounts and password hashes. Protection of this file is critical for system security.

#### Audit

Verify the ownership of the "/etc/shadow-" file with the following command:

```
$ sudo stat -c "%U %n" /etc/shadow-

root /etc/shadow-
```

If "/etc/shadow-" file does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the file /etc/shadow- to root by running the following command:

```
$ sudo chown root /etc/shadow-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-141"></a>

### 1.141 RHEL-09-232165 (Automated)

*PDF pages 218-218*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/shadow- file must be group-owned by root.

```
GROUP ID: V-257913
RULE ID: SV-257913r991589
```

#### Rationale

The "/etc/shadow-" file is a backup file of "/etc/shadow", and as such, contains the list of local system accounts and password hashes. Protection of this file is critical for system security.

#### Audit

Verify the group ownership of the "/etc/shadow-" file with the following command:

```
$ sudo stat -c "%G %n" /etc/shadow-

root /etc/shadow-
```

If "/etc/shadow-" file does not have a group owner of "root", this is a finding.

#### Remediation

Change the group of the file /etc/shadow- to root by running the following command:

```
$ sudo chgrp root /etc/shadow-
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-142"></a>

### 1.142 RHEL-09-232170 (Automated)

*PDF pages 219-219*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /var/log directory must be owned by root.

```
GROUP ID: V-257914
RULE ID: SV-257914r1044969
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the RHEL 9 system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the "/var/log" directory is owned by root with the following command:

```
$ stat -c "%U %n" /var/log

root /var/log
```

If "/var/log" does not have an owner of "root", this is a finding.

#### Remediation

Configure the owner of the directory "/var/log" to "root" by running the following command:

```
$ sudo chown root /var/log
```

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-143"></a>

### 1.143 RHEL-09-232175 (Automated)

*PDF pages 220-220*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /var/log directory must be group-owned by root.

GROUP ID: V-257915 RULE ID: SV-257915r1044971

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the RHEL 9 system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the "/var/log" directory is group-owned by root with the following command:

```
$ stat -c "%G %n" /var/log

root /var/log
```

If "/var/log" does not have a group owner of "root", this is a finding.

#### Remediation

Configure the group owner of the directory "/var/log" to "root" by running the following command:

```
$ sudo chgrp root /var/log
```

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-144"></a>

### 1.144 RHEL-09-232180 (Automated)

*PDF pages 221-221*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /var/log/messages file must be owned by root.

```
GROUP ID: V-257916
RULE ID: SV-257916r1044973
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the RHEL 9 system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the "/var/log/messages" file is owned by root with the following command:

```
$ stat -c "%U %n" /var/log/messages


root /var/log
```

If "/var/log/messages" does not have an owner of "root", this is a finding.

#### Remediation

Change the owner of the "/var/log/messages" file to "root" by running the following command:

```
$ sudo chown root /var/log/messages
```

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-145"></a>

### 1.145 RHEL-09-232185 (Automated)

*PDF pages 222-222*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /var/log/messages file must be group-owned by root.

```
GROUP ID: V-257917
RULE ID: SV-257917r1044975
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the RHEL 9 system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the "/var/log/messages" file is group-owned by root with the following command:

```
$ stat -c "%G %n" /var/log/messages

root /var/log
```

If "/var/log/messages" does not have a group owner of "root", this is a finding.

#### Remediation

Change the group owner of the "/var/log/messages" file to "root" by running the following command:

```
$ sudo chgrp root /var/log/messages
```

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-146"></a>

### 1.146 RHEL-09-232190 (Automated)

*PDF pages 223-223*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 system commands must be owned by root.

```
GROUP ID: V-257918
RULE ID: SV-257918r1044977
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the system commands contained in the following directories are owned by "root" with the following command:

```
$ sudo find -L /bin /sbin /usr/bin /usr/sbin /usr/libexec /usr/local/bin /usr/local/sbin ! -user root -exec stat -L -c "%U %n" {} \;
```

If any system commands are found to not be owned by root, this is a finding.

#### Remediation

Configure the system commands to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command file not owned by "root".

```
$ sudo chown root [FILE]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-147"></a>

### 1.147 RHEL-09-232195 (Automated)

*PDF pages 224-224*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 system commands must be group-owned by root or a system account.

```
GROUP ID: V-257919
RULE ID: SV-257919r1044979
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the system commands contained in the following directories are group-owned by "root", or a required system account, with the following command:

```
$ sudo find -L /bin /sbin /usr/bin /usr/sbin /usr/libexec /usr/local/bin /usr/local/sbin ! -group root -exec stat -L -c "%G %n" {} \;
```

If any system commands are returned and are not group-owned by a required system account, this is a finding.

#### Remediation

Configure the system commands to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command file not group-owned by "root" or a required system account.

```
$ sudo chgrp root [FILE]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-148"></a>

### 1.148 RHEL-09-232200 (Automated)

*PDF pages 225-225*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 library files must be owned by root.

```
GROUP ID: V-257920
RULE ID: SV-257920r1069385
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the systemwide shared library files are owned by "root" with the following command:

```
$ sudo find -L /lib /lib64 /usr/lib /usr/lib64 ! -user root ! -type d -exec stat -L -c "%U %n" {} \;
```

If any systemwide shared library file is not owned by root, this is a finding.

#### Remediation

Configure the systemwide shared library files (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any library file not owned by "root".

```
$ sudo chown root [FILE]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-149"></a>

### 1.149 RHEL-09-232205 (Automated)

*PDF pages 226-226*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 library files must be group-owned by root or a system account.

```
GROUP ID: V-257921
RULE ID: SV-257921r1069387
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the systemwide shared library files are group-owned by "root" with the following command:

```
$ sudo find -L /lib /lib64 /usr/lib /usr/lib64 ! -group root ! -type d -exec stat -L -c "%G %n" {} \;
```

If any systemwide shared library file is returned and is not group-owned by a required system account, this is a finding.

#### Remediation

Configure the systemwide shared library files (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any library file not group-owned by "root".

```
$ sudo chgrp root [FILE]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-150"></a>

### 1.150 RHEL-09-232210 (Automated)

*PDF pages 227-227*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 library directories must be owned by root.

```
GROUP ID: V-257922
RULE ID: SV-257922r1044988
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the systemwide shared library directories are owned by "root" with the following command:

```
$ sudo find /lib /lib64 /usr/lib /usr/lib64 ! -user root -type d -exec stat -c "%U %n" {} \;
```

If any systemwide shared library directory is not owned by "root", this is a finding.

#### Remediation

Configure the systemwide shared library directories within (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[DIRECTORY]" with any library directory not owned by "root".

```
$ sudo chown root [DIRECTORY]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-151"></a>

### 1.151 RHEL-09-232215 (Automated)

*PDF pages 228-228*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 library directories must be group-owned by root or a system account.

```
GROUP ID: V-257923
RULE ID: SV-257923r1044991
```

#### Rationale

If RHEL 9 allowed any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to RHEL 9 with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges.

#### Audit

Verify the systemwide shared library directories are group-owned by "root" with the following command:

```
$ sudo find /lib /lib64 /usr/lib /usr/lib64 ! -group root -type d -exec stat -c "%G %n" {} \;
```

If any systemwide shared library directory is returned and is not group-owned by a required system account, this is a finding.

#### Remediation

Configure the systemwide shared library directories (/lib, /lib64, /usr/lib and /usr/lib64) to be protected from unauthorized access. Run the following command, replacing "[DIRECTORY]" with any library directory not group-owned by "root".

```
$ sudo chgrp root [DIRECTORY]
```

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-152"></a>

### 1.152 RHEL-09-232220 (Automated)

*PDF pages 229-230*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit tools must be owned by root.

```
GROUP ID: V-257924
RULE ID: SV-257924r99155
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

RHEL 9 systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools, and the corresponding rights the user enjoys, to make access decisions regarding the access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Audit

Verify the audit tools are owned by "root" with the following command:

```
$ sudo stat -c "%U %n" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/rsyslogd /sbin/augenrules

root /sbin/auditctl
root /sbin/aureport
root /sbin/ausearch
root /sbin/autrace
root /sbin/auditd
root /sbin/rsyslogd
root /sbin/augenrules
```

If any audit tools do not have an owner of "root", this is a finding.

#### Remediation

Configure the audit tools to be owned by "root" by running the following command:

```
$ sudo chown root [audit_tool]
```

Replace "[audit_tool]" with each audit tool not owned by "root".

#### Additional Information

CCI-001493 Protect audit tools from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-153"></a>

### 1.153 RHEL-09-232225 (Automated)

*PDF pages 231-232*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit tools must be group-owned by root.

```
GROUP ID: V-257925
RULE ID: SV-257925r991557
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data; therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

RHEL 9 systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools, and the corresponding rights the user enjoys, to make access decisions regarding the access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Audit

Verify the audit tools are group owned by "root" with the following command:

```
$ sudo stat -c "%G %n" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/rsyslogd /sbin/augenrules

root /sbin/auditctl
root /sbin/aureport
root /sbin/ausearch
root /sbin/autrace
root /sbin/auditd
root /sbin/rsyslogd
root /sbin/augenrules
```

If any audit tools do not have a group owner of "root", this is a finding.

#### Remediation

Configure the audit tools to be group-owned by "root" by running the following command:

```
$ sudo chgrp root [audit_tool]
```

Replace "[audit_tool]" with each audit tool not group-owned by "root".

#### Additional Information

CCI-001493 Protect audit tools from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-154"></a>

### 1.154 RHEL-09-232230 (Automated)

*PDF pages 233-233*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 cron configuration files directory must be owned by root.

```
GROUP ID: V-257926
RULE ID: SV-257926r991589
```

#### Rationale

Service configuration files enable or disable features of their respective services that if configured incorrectly can lead to insecure and vulnerable configurations; therefore, service configuration files must be owned by the correct group to prevent unauthorized changes.

#### Audit

Verify the ownership of all cron configuration files with the command:

```
$ stat -c "%U %n" /etc/cron*

root /etc/cron.d
root /etc/cron.daily
root /etc/cron.deny
root /etc/cron.hourly
root /etc/cron.monthly
root /etc/crontab
root /etc/cron.weekly
```

If any crontab is not owned by root, this is a finding.

#### Remediation

Configure any cron configuration not owned by root with the following command:

```
$ sudo chown root [cron config file]
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-155"></a>

### 1.155 RHEL-09-232235 (Automated)

*PDF pages 234-234*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 cron configuration files directory must be group-owned by root.

```
GROUP ID: V-257927
RULE ID: SV-257927r991589
```

#### Rationale

Service configuration files enable or disable features of their respective services that if configured incorrectly can lead to insecure and vulnerable configurations; therefore, service configuration files should be owned by the correct group to prevent unauthorized changes.

#### Audit

Verify the group ownership of all cron configuration files with the following command:

```
$ stat -c "%G %n" /etc/cron*

root /etc/cron.d
root /etc/cron.daily
root /etc/cron.deny
root /etc/cron.hourly
root /etc/cron.monthly
root /etc/crontab
root /etc/cron.weekly
```

If any crontab is not group owned by root, this is a finding.

#### Remediation

Configure any cron configuration not group-owned by root with the following command:

```
$ sudo chgrp root [cron config file]
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-156"></a>

### 1.156 RHEL-09-232240 (Manual)

*PDF pages 235-236*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 world-writable directories must be owned by root, sys, bin, or an application user.

```
GROUP ID: V-257928
RULE ID: SV-257928r1044992
```

#### Rationale

If a world-writable directory is not owned by root, sys, bin, or an application user identifier (UID), unauthorized users may be able to modify files created by others.

The only authorized public directories are those temporary directories supplied with the system or those designed to be temporary file repositories. The setting is normally reserved for directories used by the system and by users for temporary file storage, (e.g., /tmp), and for directories requiring global read/write access.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000138-GPOS-00069

#### Audit

Verify that world writable directories are owned by root, a system account, or an application account with the following command. It will discover and print world-writable directories that are not owned by root. Run it once for each local partition [PART]:

```
$ sudo find  PART  -xdev -type d -perm -0002 -uid +0 -print
```

If there is output, this is a finding.

#### Remediation

Configure all public directories to be owned by root or a system account to prevent unauthorized and unintended information transferred via shared system resources. Set the owner of all public directories as root or a system account using the command, replace "[Public Directory]" with any directory path not owned by root or a system account:

```
$ sudo chown root [Public Directory]
```

#### Additional Information

CCI-001090 Prevent unauthorized and unintended information transfer via shared system resources.

- NIST SP 800-53 :: SC-4

- NIST SP 800-53 Revision 4 :: SC-4

- NIST SP 800-53 Revision 5 :: SC-4

- NIST SP 800-53A :: SC-4.1

<a id="rec-1-157"></a>

### 1.157 RHEL-09-232245 (Automated)

*PDF pages 237-238*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

A sticky bit must be set on all RHEL 9 public directories.

```
GROUP ID: V-257929
RULE ID: SV-257929r958524
```

#### Rationale

Preventing unauthorized information transfers mitigates the risk of information, including encrypted representations of information, produced by the actions of prior users/roles (or the actions of processes acting on behalf of prior users/roles) from being available to any current users/roles (or current processes) that obtain access to shared system resources (e.g., registers, main memory, hard disks) after those resources have been released back to information systems. The control of information in shared resources is also commonly referred to as object reuse and residual information protection.

This requirement generally applies to the design of an information technology product, but it can also apply to the configuration of particular information system components that are, or use, such products. This can be verified by acceptance/validation processes in DOD or other government agencies.

#### Audit

Verify that all world-writable directories have the sticky bit set. Determine if all world-writable directories have the sticky bit set by running the following command:

```
$ sudo find / -type d \( -perm -0002 -a ! -perm -1000 \) -print 2>/dev/null

drwxrwxrwt 7 root root 4096 Jul 26 11:19 /tmp
```

If any of the returned directories are world-writable and do not have the sticky bit set, this is a finding.

#### Remediation

Configure all world-writable directories to have the sticky bit set to prevent unauthorized and unintended information transferred via shared system resources. Set the sticky bit on all world-writable directories using the command, replace "[World-Writable Directory]" with any directory path missing the sticky bit:

```
$ chmod a+t [World-Writable Directory]
```

#### Additional Information

CCI-001090 Prevent unauthorized and unintended information transfer via shared system resources.

- NIST SP 800-53 :: SC-4

- NIST SP 800-53 Revision 4 :: SC-4

- NIST SP 800-53 Revision 5 :: SC-4

- NIST SP 800-53A :: SC-4.1

<a id="rec-1-158"></a>

### 1.158 RHEL-09-232250 (Automated)

*PDF pages 239-239*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local files and directories must have a valid group owner.

```
GROUP ID: V-257930
RULE ID: SV-257930r991589
```

#### Rationale

Files without a valid group owner may be unintentionally inherited if a group is assigned the same Group Identifier (GID) as the GID of the files without a valid group owner.

#### Audit

Verify all local files and directories on RHEL 9 have a valid group with the following command:

```
$ df --local -P | awk {'if (NR!=1) print $6'} | sudo xargs -I '{}' find '{}' -xdev -nogroup
```

If any files on the system do not have an assigned group, this is a finding.

#### Remediation

Either remove all files and directories from RHEL 9 that do not have a valid group, or assign a valid group to all files and directories on the system with the "chgrp" command:

```
$ sudo chgrp <group> <file>
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-159"></a>

### 1.159 RHEL-09-232255 (Automated)

*PDF pages 240-240*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 local files and directories must have a valid owner.

```
GROUP ID: V-257931
RULE ID: SV-257931r991589
```

#### Rationale

Unowned files and directories may be unintentionally inherited if a user is assigned the same user identifier "UID" as the UID of the unowned files.

#### Audit

Verify all local files and directories on RHEL 9 have a valid owner with the following command:

```
$ df --local -P | awk {'if (NR!=1) print $6'} | sudo xargs -I '{}' find '{}' -xdev -nouser
```

If any files on the system do not have an assigned owner, this is a finding.

#### Remediation

Either remove all files and directories from the system that do not have a valid user, or assign a valid user to all unowned files and directories on RHEL 9 with the "chown" command:

```
$ sudo chown <user> <file>
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-160"></a>

### 1.160 RHEL-09-232260 (Manual)

*PDF pages 241-242*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured so that all system device files are correctly labeled to prevent unauthorized modification.

```
GROUP ID: V-257932
RULE ID: SV-257932r1014838
```

#### Rationale

If an unauthorized or modified device is allowed to exist on the system, there is the possibility the system may perform unintended or unauthorized operations.

#### Audit

Verify that all system device files are correctly labeled to prevent unauthorized modification. List all device files on the system that are incorrectly labeled with the following commands: Note: Device files are normally found under "/dev", but applications may place device files in other directories and may necessitate a search of the entire system.

```
# find /dev -context *:device_t:* \( -type c -o -type b \) -printf "%p %Z\n"

# find /dev -context *:unlabeled_t:* \( -type c -o -type b \) -printf "%p %Z\n"
```

Note: There are device files, such as "/dev/vmci", that are used when the operating system is a host virtual machine. They will not be owned by a user on the system and require the "device_t" label to operate. These device files are not a finding. If there is output from either of these commands, other than already noted, this is a finding.

#### Remediation

Restore the SELinux policy for the affected device file from the system policy database using the following command:

```
$ sudo restorecon -v <device_path>
```

Substitute "<device_path>" with the path to the affected device file (from the output of the previous commands). An example device file path would be "/dev/ttyUSB0". If the output of the above command does not indicate that the device was relabeled to a more specific SELinux type label, then the SELinux policy of the system must be updated with more specific policy for the device class specified. If a package was used to install support for a device class, that package could be reinstalled using the following command:

```
$ sudo dnf reinstall <package_name>
```

If a package was not used to install the SELinux policy for a given device class, then it must be generated manually and provide specific type labels.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-161"></a>

### 1.161 RHEL-09-232270 (Automated)

*PDF pages 243-243*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 /etc/shadow file must have mode 0000 to prevent unauthorized access.

```
GROUP ID: V-257934
RULE ID: SV-257934r991589
```

#### Rationale

The "/etc/shadow" file contains the list of local system accounts and stores password hashes. Protection of this file is critical for system security. Failure to give ownership of this file to root provides the designated owner with access to sensitive information, which could weaken the system security posture.

#### Audit

Verify that the "/etc/shadow" file has mode "0000" with the following command:

```
$ sudo stat -c "%a %n" /etc/shadow

0 /etc/shadow
```

If a value of "0" is not returned, this is a finding.

#### Remediation

Change the mode of the file "/etc/shadow" to "0000" by running the following command:

```
$ sudo chmod 0000 /etc/shadow
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-162"></a>

### 1.162 RHEL-09-251010 (Automated)

*PDF pages 244-245*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the firewalld package installed.

```
GROUP ID: V-257935
RULE ID: SV-257935r1044994
```

#### Rationale

"Firewalld" provides an easy and effective way to block/limit remote access to the system via ports, services, and protocols.

Remote access services, such as those providing remote access to network devices and information systems, which lack automated control capabilities, increase risk and make remote user access management difficult at best.

Remote access is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

RHEL 9 functionality (e.g., SSH) must be capable of taking enforcement action if the audit reveals unauthorized activity. Automated control of remote access sessions allows organizations to ensure ongoing compliance with remote access policies by enforcing connection rules of remote access applications on a variety of information system components (e.g., servers, workstations, notebook computers, smartphones, and tablets).

Satisfies: SRG-OS-000096-GPOS-00050, SRG-OS-000297-GPOS-00115, SRG-OS-000298-GPOS-00116, SRG-OS-000480-GPOS-00227, SRG-OS-000480-GPOS-00232

#### Audit

Run the following command to determine if the firewalld package is installed with the following command:

```
$ dnf list --installed firewalld
```

Example output:

```
firewalld.noarch          1.0.0-4.el9
```

If the "firewall" package is not installed, this is a finding.

#### Remediation

To install the "firewalld" package run the following command:

```
$ sudo dnf install firewalld
```

#### Additional Information

CCI-000382 Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 b

- NIST SP 800-53 Revision 5 :: CM-7 b

- NIST SP 800-53A :: CM-7.1 (iii)

CCI-002314 Employ automated mechanisms to control remote access methods.

- NIST SP 800-53 Revision 4 :: AC-17 (1)

- NIST SP 800-53 Revision 5 :: AC-17 (1)

CCI-002322 Provide the capability to disconnect or disable remote access to the system within the organization-defined time period.

- NIST SP 800-53 Revision 4 :: AC-17 (9)

- NIST SP 800-53 Revision 5 :: AC-17 (9)

<a id="rec-1-163"></a>

### 1.163 RHEL-09-251015 (Automated)

*PDF pages 246-247*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The firewalld service on RHEL 9 must be active.

```
GROUP ID: V-257936
RULE ID: SV-257936r1044995
```

#### Rationale

"Firewalld" provides an easy and effective way to block/limit remote access to the system via ports, services, and protocols.

Remote access services, such as those providing remote access to network devices and information systems, which lack automated control capabilities, increase risk and make remote user access management difficult at best.

Remote access is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

RHEL 9 functionality (e.g., RDP) must be capable of taking enforcement action if the audit reveals unauthorized activity. Automated control of remote access sessions allows organizations to ensure ongoing compliance with remote access policies by enforcing connection rules of remote access applications on a variety of information system components (e.g., servers, workstations, notebook computers, smartphones, and tablets).

Satisfies: SRG-OS-000096-GPOS-00050, SRG-OS-000297-GPOS-00115, SRG-OS-000480-GPOS-00227, SRG-OS-000480-GPOS-00232

#### Audit

Verify that "firewalld" is active with the following command:

```
$ systemctl is-active firewalld

active
```

If the firewalld service is not active, this is a finding.

#### Remediation

To enable the firewalld service run the following command:

```
$ sudo systemctl enable --now firewalld
```

#### Additional Information

CCI-000382 Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 b

- NIST SP 800-53 Revision 5 :: CM-7 b

- NIST SP 800-53A :: CM-7.1 (iii)

CCI-002314 Employ automated mechanisms to control remote access methods.

- NIST SP 800-53 Revision 4 :: AC-17 (1)

- NIST SP 800-53 Revision 5 :: AC-17 (1)

<a id="rec-1-164"></a>

### 1.164 RHEL-09-251020 (Manual)

*PDF pages 248-249*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

A RHEL 9 firewall must employ a deny-all, allow-by-exception policy for allowing connections to other systems.

```
GROUP ID: V-257937
RULE ID: SV-257937r991589
```

#### Rationale

Failure to restrict network connectivity only to authorized systems permits inbound connections from malicious systems. It also permits outbound connections that may facilitate exfiltration of DOD data.

RHEL 9 incorporates the "firewalld" daemon, which allows for many different configurations. One of these configurations is zones. Zones can be utilized to a deny-all, allow-by-exception approach. The default "drop" zone will drop all incoming network packets unless it is explicitly allowed by the configuration file or is related to an outgoing network connection.

#### Audit

Verify the RHEL 9 "firewalld" is configured to employ a deny-all, allow-by-exception policy for allowing connections to other systems with the following commands:

```
$ sudo  firewall-cmd --state


running

$ sudo firewall-cmd --get-active-zones

public
   interfaces: ens33

$ sudo firewall-cmd --info-zone=public | grep target

   target: DROP

$ sudo firewall-cmd --permanent --info-zone=public | grep target

   target: DROP
```

If no zones are active on the RHEL 9 interfaces or if runtime and permanent targets are set to a different option other than "DROP", this is a finding.

#### Remediation

Configure the "firewalld" daemon to employ a deny-all, allow-by-exception with the following commands: Start by adding the exceptions that are required for mission functionality to the "drop" zone. If SSH access on port 22 is needed, for example, run the following:

```
$ sudo firewall-cmd --permanent --add-service=ssh --zone=drop
```

Reload the firewall rules to update the runtime configuration from the "--permanent" changes made above:

```
$ sudo firewall-cmd --reload
```

Set the default zone to the drop zone:

```
$ sudo firewall-cmd --set-default-zone=drop
```

Note: This is a runtime and permanent change. Add any interfaces to the newly modified "drop" zone:

```
$ sudo firewall-cmd --permanent --zone=drop --change-interface=ens33
```

Reload the firewall rules for changes to take effect:

```
$ sudo firewall-cmd --reload
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-165"></a>

### 1.165 RHEL-09-251030 (Automated)

*PDF pages 250-251*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must protect against or limit the effects of denial-of-service (DoS) attacks by ensuring rate-limiting measures on impacted network interfaces are implemented.

```
GROUP ID: V-257939
RULE ID: SV-257939r1044997
```

#### Rationale

DoS is a condition when a resource is not available for legitimate users. When this occurs, the organization either cannot accomplish its mission or must operate at degraded capacity.

This requirement addresses the configuration of RHEL 9 to mitigate the impact of DoS attacks that have occurred or are ongoing on system availability. For each system, known and potential DoS attacks must be identified and solutions for each type implemented. A variety of technologies exists to limit or, in some cases, eliminate the effects of DoS attacks (e.g., limiting processes or establishing memory partitions). Employing increased capacity and bandwidth, combined with service redundancy, may reduce the susceptibility to some DoS attacks.

#### Audit

Verify "nftables" is configured to allow rate limits on any connection to the system with the following command:

```
$ sudo grep -i firewallbackend /etc/firewalld/firewalld.conf

# FirewallBackend
FirewallBackend=nftables
```

If the "nftables" is not set as the "FirewallBackend" default, this is a finding.

#### Remediation

Configure "nftables" to be the default "firewallbackend" for "firewalld" by adding or editing the following line in "/etc/firewalld/firewalld.conf":

```
FirewallBackend=nftables
```

Establish rate-limiting rules based on organization-defined types of DoS attacks on impacted network interfaces.

#### Additional Information

CCI-002385 Protect against or limit the effects of organization-defined types of denial of service events.

- NIST SP 800-53 Revision 4 :: SC-5

- NIST SP 800-53 Revision 5 :: SC-5 a

<a id="rec-1-166"></a>

### 1.166 RHEL-09-251035 (Manual)

*PDF pages 252-253*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to prohibit or restrict the use of functions, ports, protocols, and/or services, as defined in the Ports, Protocols, and Services Management (PPSM) Category Assignments List (CAL) and vulnerability assessments.

```
GROUP ID: V-257940
RULE ID: SV-257940r958480
```

#### Rationale

To prevent unauthorized connection of devices, unauthorized transfer of information, or unauthorized tunneling (i.e., embedding of data types within data types), organizations must disable or restrict unused or unnecessary ports, protocols, and services on information systems.

#### Audit

Inspect the firewall configuration and running services to verify it is configured to prohibit or restrict the use of functions, ports, protocols, and/or services that are unnecessary or prohibited. Check which services are currently active with the following command:

```
$ sudo firewall-cmd --list-all-zones

custom (active)
target: DROP
icmp-block-inversion: no
interfaces: ens33
sources:
services: dhcpv6-client dns http https ldaps rpc-bind ssh
ports:
masquerade: no
forward-ports:
icmp-blocks:
rich rules:
```

Ask the system administrator for the site or program Ports, Protocols, and Services Management Component Local Service Assessment (PPSM CLSA). Verify the services allowed by the firewall match the PPSM CLSA. If there are additional ports, protocols, or services that are not in the PPSM CLSA, or there are ports, protocols, or services that are prohibited by the PPSM Category Assurance List (CAL), this is a finding.

#### Remediation

Update the host's firewall settings and/or running services to comply with the PPSM CLSA for the site or program and the PPSM CAL. Then run the following command to load the newly created rule(s):

```
$ sudo firewall-cmd --reload
```

#### Additional Information

CCI-000382 Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 b

- NIST SP 800-53 Revision 5 :: CM-7 b

- NIST SP 800-53A :: CM-7.1 (iii)

<a id="rec-1-167"></a>

### 1.167 RHEL-09-251040 (Manual)

*PDF pages 254-254*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 network interfaces must not be in promiscuous mode.

```
GROUP ID: V-257941
RULE ID: SV-257941r991589
```

#### Rationale

Network interfaces in promiscuous mode allow for the capture of all network traffic visible to the system. If unauthorized individuals can access these applications, it may allow them to collect information such as logon IDs, passwords, and key exchanges between systems.

If the system is being used to perform a network troubleshooting function, the use of these tools must be documented with the information systems security officer (ISSO) and restricted to only authorized personnel.

#### Audit

Verify network interfaces are not in promiscuous mode with the following command:

```
$ ip link | grep -i promisc
```

If network interfaces are found on the system in promiscuous mode and their use has not been approved by the ISSO and documented, this is a finding.

#### Remediation

Configure network interfaces to turn off promiscuous mode unless approved by the ISSO and documented. Set the promiscuous mode of an interface to off with the following command:

```
$ sudo ip link set dev <devicename> multicast off promisc off
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-168"></a>

### 1.168 RHEL-09-251045 (Automated)

*PDF pages 255-256*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must enable hardening for the Berkeley Packet Filter just-in-time compiler.

```
GROUP ID: V-257942
RULE ID: SV-257942r1044999
```

#### Rationale

When hardened, the extended Berkeley Packet Filter (BPF) just-in-time (JIT) compiler will randomize any kernel addresses in the BPF programs and maps, and will not expose the JIT addresses in "/proc/kallsyms".

#### Audit

Verify RHEL 9 enables hardening for the BPF JIT with the following commands:

```
$ sudo sysctl net.core.bpf_jit_harden

net.core.bpf_jit_harden = 2
```

If the returned line does not have a value of "2", or a line is not returned, this is a finding. Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.core.bpf_jit_harden | tail -1

net.core.bpf_jit_harden = 2
```

If the network parameter "net.core.bpf_jit_harden" is not equal to "2" or nothing is returned, this is a finding.

#### Remediation

Configure RHEL 9 to enable hardening for the BPF JIT compiler by adding the following line to a file, in the "/etc/sysctl.d" directory:

```
net.core.bpf_jit_harden = 2
```

The system configuration files need to be reloaded for the changes to take effect. To reload the contents of the files, run the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-169"></a>

### 1.169 RHEL-09-252010 (Automated)

*PDF pages 257-257*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the chrony package installed.

```
GROUP ID: V-257943
RULE ID: SV-257943r1045001
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

#### Audit

Verify that RHEL 9 has the chrony package installed with the following command:

```
$ dnf list --installed chrony
```

Example output:

```
chrony.x86_64          4.1-3.el9
```

If the "chrony" package is not installed, this is a finding.

#### Remediation

The chrony package can be installed with the following command:

```
$ sudo dnf install chrony
```

#### Additional Information

CCI-004923 Compare the internal system clocks on an organization-defined frequency with organization-defined authoritative time source.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (a)

CCI-001891 The information system compares internal information system clocks on an organization-defined frequency with an organization-defined authoritative time source.

- NIST SP 800-53 Revision 4 :: AU-8 (1) (a)

<a id="rec-1-170"></a>

### 1.170 RHEL-09-252015 (Automated)

*PDF pages 258-258*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 chronyd service must be enabled.

```
GROUP ID: V-257944
RULE ID: SV-257944r1038944
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Synchronizing internal information system clocks provides uniformity of time stamps for information systems with multiple system clocks and systems connected over a network.

#### Audit

Verify the chronyd service is active with the following command:

```
$ systemctl is-active chronyd

active
```

If the chronyd service is not active, this is a finding.

#### Remediation

To enable the chronyd service run the following command:

```
$ sudo systemctl enable --now chronyd
```

#### Additional Information

CCI-004923 Compare the internal system clocks on an organization-defined frequency with organization-defined authoritative time source.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (a)

CCI-001891 The information system compares internal information system clocks on an organization-defined frequency with an organization-defined authoritative time source.

- NIST SP 800-53 Revision 4 :: AU-8 (1) (a)

<a id="rec-1-171"></a>

### 1.171 RHEL-09-252020 (Automated)

*PDF pages 259-260*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must securely compare internal information system clocks at least every 24 hours.

```
GROUP ID: V-257945
RULE ID: SV-257945r1038944
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Synchronizing internal information system clocks provides uniformity of time stamps for information systems with multiple system clocks and systems connected over a network.

Depending on the infrastructure being used the "pool" directive may not be supported.

Authoritative time sources include the United States Naval Observatory (USNO) time servers, a time server designated for the appropriate DOD network (NIPRNet/SIPRNet), and/or the Global Positioning System (GPS).

Satisfies: SRG-OS-000355-GPOS-00143, SRG-OS-000356-GPOS-00144, SRG-OS-000359-GPOS-00146

#### Audit

Verify RHEL 9 is securely comparing internal information system clocks at least every 24 hours with an NTP server with the following commands:

```
$ sudo grep maxpoll /etc/chrony.conf

server 0.us.pool.ntp.mil iburst maxpoll 16
```

If the "maxpoll" option is set to a number greater than 16 or the line is commented out, this is a finding. Verify the "chrony.conf" file is configured to an authoritative DOD time source by running the following command:

```
$ sudo grep -i server /etc/chrony.conf
server 0.us.pool.ntp.mil
```

If the parameter "server" is not set or is not set to an authoritative DOD time source, this is a finding.

#### Remediation

Configure RHEL 9 to securely compare internal information system clocks at least every 24 hours with an NTP server by adding/modifying the following line in the /etc/chrony.conf file.

```
server [ntp.server.name] iburst maxpoll 16
```

#### Additional Information

CCI-001890 Record time stamps for audit records that use Coordinated Universal Time, have a fixed local time offset from Coordinated Universal Time, or that include the local time offset as part of the time stamp.

- NIST SP 800-53 Revision 4 :: AU-8 b

- NIST SP 800-53 Revision 5 :: AU-8 b

CCI-004923 Compare the internal system clocks on an organization-defined frequency with organization-defined authoritative time source.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (a)

CCI-004926 Synchronize the internal system clocks to the authoritative time source when the time difference is greater than organization-defined time period.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (b)

CCI-001891 The information system compares internal information system clocks on an organization-defined frequency with an organization-defined authoritative time source.

- NIST SP 800-53 Revision 4 :: AU-8 (1) (a)

CCI-002046 The information system synchronizes the internal system clocks to the authoritative time source when the time difference is greater than the organization-defined time period.

- NIST SP 800-53 Revision 4 :: AU-8 (1) (b)

<a id="rec-1-172"></a>

### 1.172 RHEL-09-252025 (Automated)

*PDF pages 261-262*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable the chrony daemon from acting as a server.

```
GROUP ID: V-257946
RULE ID: SV-257946r958480
```

#### Rationale

Minimizing the exposure of the server functionality of the chrony daemon diminishes the attack surface.

Satisfies: SRG-OS-000096-GPOS-00050, SRG-OS-000095-GPOS-00049

#### Audit

Verify RHEL 9 disables the chrony daemon from acting as a server with the following command:

```
$ grep -w port /etc/chrony.conf

port 0
```

If the "port" option is not set to "0", is commented out, or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to disable the chrony daemon from acting as a server by adding/modifying the following line in the /etc/chrony.conf file:

```
port 0
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

CCI-000382 Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 b

- NIST SP 800-53 Revision 5 :: CM-7 b

- NIST SP 800-53A :: CM-7.1 (iii)

<a id="rec-1-173"></a>

### 1.173 RHEL-09-252030 (Automated)

*PDF pages 263-264*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must disable network management of the chrony daemon.

```
GROUP ID: V-257947
RULE ID: SV-257947r958480
```

#### Rationale

Not exposing the management interface of the chrony daemon on the network diminishes the attack space.

Satisfies: SRG-OS-000096-GPOS-00050, SRG-OS-000095-GPOS-00049

#### Audit

Verify RHEL 9 disables network management of the chrony daemon with the following command:

```
$ grep -w cmdport /etc/chrony.conf

cmdport 0
```

If the "cmdport" option is not set to "0", is commented out, or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to disable network management of the chrony daemon by adding/modifying the following line in the /etc/chrony.conf file:

```
cmdport 0
```

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

CCI-000382 Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 b

- NIST SP 800-53 Revision 5 :: CM-7 b

- NIST SP 800-53A :: CM-7.1 (iii)

<a id="rec-1-174"></a>

### 1.174 RHEL-09-252035 (Manual)

*PDF pages 265-266*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 systems using Domain Name Servers (DNS) resolution must have at least two name servers configured.

```
GROUP ID: V-257948
RULE ID: SV-257948r1045004
```

#### Rationale

To provide availability for name resolution services, multiple redundant name servers are mandated. A failure in name resolution could lead to the failure of security functions requiring name resolution, which may include time synchronization, centralized authentication, and remote system logging.

#### Audit

Note: If the system is running in a cloud platform and the cloud provider gives a single, highly available IP address for DNS configuration, this control is Not Applicable. Verify the name servers used by the system with the following command:

```
$ grep nameserver /etc/resolv.conf

nameserver 192.168.1.2
nameserver 192.168.1.3
```

If fewer than two lines are returned that are not commented out, this is a finding.

#### Remediation

Configure the operating system to use two or more name servers for DNS resolution based on the DNS mode of the system. If the NetworkManager DNS mode is set to "none", add the following lines to "/etc/resolv.conf":

```
nameserver [name server 1]
nameserver [name server 2]
```

Replace [name server 1] and [name server 2] with the IPs of two different DNS resolvers. If the NetworkManager DNS mode is set to "default", add two DNS servers to a NetworkManager connection using the following command:

```
$ nmcli connection modify [connection name] ipv4.dns [name server 1],[name server 2]
```

Replace [name server 1] and [name server 2] with the IPs of two different DNS resolvers. Replace [connection name] with a valid NetworkManager connection name on the system. Replace ipv4 with ipv6 if IPv6 DNS servers are used.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-175"></a>

### 1.175 RHEL-09-252040 (Manual)

*PDF pages 267-267*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must configure a DNS processing mode in Network Manager.

```
GROUP ID: V-257949
RULE ID: SV-257949r1014841
```

#### Rationale

In order to ensure that DNS resolver settings are respected, a DNS mode in Network Manager must be configured.

#### Audit

Verify that RHEL 9 has a DNS mode configured in Network Manager.

```
$ NetworkManager --print-config
[main]
dns=none
```

If the dns key under main does not exist or is not set to "none" or "default", this is a finding. Note: If RHEL 9 is configured to use a DNS resolver other than Network Manager, the configuration must be documented and approved by the information system security officer (ISSO).

#### Remediation

Configure NetworkManager in RHEL 9 to use a DNS mode. In "/etc/NetworkManager/NetworkManager.conf" add the following line in the "[main]" section:

```
dns = none
```

NetworkManager must be reloaded for the change to take effect.

```
$ sudo systemctl reload NetworkManager
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-176"></a>

### 1.176 RHEL-09-252045 (Automated)

*PDF pages 268-268*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not have unauthorized IP tunnels configured.

```
GROUP ID: V-257950
RULE ID: SV-257950r1045006
```

#### Rationale

IP tunneling mechanisms can be used to bypass network filtering. If tunneling is required, it must be documented with the information system security officer (ISSO).

#### Audit

Verify that RHEL 9 does not have unauthorized IP tunnels configured. Determine if the "IPsec" service is active with the following command:

```
$ systemctl is-active ipsec

Inactive
```

If the "IPsec" service is active, check for configured IPsec connections ("conn"), with the following command:

```
$ sudo grep -rni conn /etc/ipsec.conf /etc/ipsec.d/
```

Verify any returned results are documented with the ISSO. If the IPsec tunnels are active and not approved, this is a finding.

#### Remediation

Remove all unapproved tunnels from the system, or document them with the ISSO.

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-177"></a>

### 1.177 RHEL-09-252050 (Automated)

*PDF pages 269-269*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to prevent unrestricted mail relaying.

```
GROUP ID: V-257951
RULE ID: SV-257951r1014843
```

#### Rationale

If unrestricted mail relaying is permitted, unauthorized senders could use this host as a mail relay for the purpose of sending spam or other unauthorized activity.

#### Audit

If postfix is not installed, this is Not Applicable. Verify RHEL 9 is configured to prevent unrestricted mail relaying with the following command:

```
$ postconf -n smtpd_client_restrictions


smtpd_client_restrictions = permit_mynetworks,reject
```

If the "smtpd_client_restrictions" parameter contains any entries other than "permit_mynetworks" and "reject", and the additional entries have not been documented with the information system security officer (ISSO), this is a finding.

#### Remediation

Modify the postfix configuration file to restrict client connections to the local network with the following command:

```
$ sudo postconf -e 'smtpd_client_restrictions = permit_mynetworks,reject'
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-178"></a>

### 1.178 RHEL-09-252060 (Automated)

*PDF pages 270-271*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must forward mail from postmaster to the root account using a postfix alias.

```
GROUP ID: V-257953
RULE ID: SV-257953r958424
```

#### Rationale

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without this notification, the security personnel may be unaware of an impending failure of the audit capability, and system operation may be adversely affected.

Audit processing failures include software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded.

#### Audit

Verify that the administrators are notified in the event of an audit processing failure. Check that the "/etc/aliases" file has a defined value for "root".

```
$ sudo grep "postmaster:\s*root$" /etc/aliases
```

If the command does not return a line, or the line is commented out, ask the system administrator to indicate how they and the information systems security officer (ISSO) are notified of an audit process failure. If there is no evidence of the proper personnel being notified of an audit processing failure, this is a finding.

#### Remediation

Configure a valid email address as an alias for the root account. Append the following line to "/etc/aliases":

```
postmaster: root
```

Then, run the following command:

```
$ sudo newaliases
```

#### Additional Information

CCI-000139 Alert organization-defined personnel or roles within an organization-defined time period in the event of an audit logging process failure.

- NIST SP 800-53 :: AU-5 a

- NIST SP 800-53 Revision 4 :: AU-5 a

- NIST SP 800-53 Revision 5 :: AU-5 a

- NIST SP 800-53A :: AU-5.1 (ii)

<a id="rec-1-179"></a>

### 1.179 RHEL-09-252065 (Automated)

*PDF pages 272-272*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 libreswan package must be installed.

```
GROUP ID: V-257954
RULE ID: SV-257954r1045008
```

#### Rationale

Providing the ability for remote users or systems to initiate a secure VPN connection protects information when it is transmitted over a wide area network.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000120-GPOS-00061

#### Audit

Verify that RHEL 9 libreswan service package is installed. Check that the libreswan service package is installed with the following command:

```
$ dnf list --installed libreswan
```

Example output:

```
libreswan.x86_64          4.6-3.el9
```

If the "libreswan" package is not installed, this is a finding.

#### Remediation

Install the libreswan service (if it is not already installed) with the following command:

```
$ sudo dnf install libreswan
```

#### Additional Information

CCI-000803 Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7

- NIST SP 800-53 Revision 4 :: IA-7

- NIST SP 800-53 Revision 5 :: IA-7

- NIST SP 800-53A :: IA-7.1

<a id="rec-1-180"></a>

### 1.180 RHEL-09-252070 (Manual)

*PDF pages 273-273*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

There must be no shosts.equiv files on RHEL 9.

```
GROUP ID: V-257955
RULE ID: SV-257955r991589
```

#### Rationale

The shosts.equiv files are used to configure host-based authentication for the system via SSH. Host-based authentication is not sufficient for preventing unauthorized access to the system, as it does not require interactive identification and authentication of a connection request, or for the use of two-factor authentication.

#### Audit

Verify there are no "shosts.equiv" files on RHEL 9 with the following command:

```
$ sudo find / -name shosts.equiv
```

If a "shosts.equiv" file is found, this is a finding.

#### Remediation

Remove any found "shosts.equiv" files from the system.

```
$ sudo rm /[path]/[to]/[file]/shosts.equiv
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-181"></a>

### 1.181 RHEL-09-252075 (Manual)

*PDF pages 274-274*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

There must be no .shosts files on RHEL 9.

```
GROUP ID: V-257956
RULE ID: SV-257956r991589
```

#### Rationale

The .shosts files are used to configure host-based authentication for individual users or the system via SSH. Host-based authentication is not sufficient for preventing unauthorized access to the system, as it does not require interactive identification and authentication of a connection request, or for the use of two-factor authentication.

#### Audit

Verify there are no ".shosts" files on RHEL 9 with the following command:

```
$ sudo find / -name .shosts
```

If a ".shosts" file is found, this is a finding.

#### Remediation

Remove any found ".shosts" files from the system.

```
$ sudo rm /[path]/[to]/[file]/.shosts
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-182"></a>

### 1.182 RHEL-09-253010 (Automated)

*PDF pages 275-276*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured to use TCP syncookies.

```
GROUP ID: V-257957
RULE ID: SV-257957r1045009
```

#### Rationale

Denial of service (DoS) is a condition when a resource is not available for legitimate users. When this occurs, the organization either cannot accomplish its mission or must operate at degraded capacity.

Managing excess capacity ensures that sufficient capacity is available to counter flooding attacks. Employing increased capacity and service redundancy may reduce the susceptibility to some DoS attacks. Managing excess capacity may include, for example, establishing selected usage priorities, quotas, or partitioning.

Satisfies: SRG-OS-000480-GPOS-00227, SRG-OS-000420-GPOS-00186, SRG-OS-000142-GPOS-00071

#### Audit

Verify RHEL 9 is configured to use IPv4 TCP syncookies. Determine if syncookies are used with the following command: Check the status of the kernel.perf_event_paranoid kernel parameter.

```
$ sudo sysctl net.ipv4.tcp_syncookies

net.ipv4.tcp_syncookies = 1
```

Check that the configuration files are present to enable this kernel parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.tcp_syncookies | tail -1

net.ipv4.tcp_syncookies = 1
```

If the network parameter "ipv4.tcp_syncookies" is not equal to "1" or nothing is returned, this is a finding.

#### Remediation

Configure RHEL 9 to use TCP syncookies. Add or edit the following line in a system configuration file in the "/etc/sysctl.d/" directory:

```
net.ipv4.tcp_syncookies = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-001095 Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial of service attacks.

- NIST SP 800-53 :: SC-5 (2)

- NIST SP 800-53 Revision 4 :: SC-5 (2)

- NIST SP 800-53 Revision 5 :: SC-5 (2)

- NIST SP 800-53A :: SC-5 (2).1

CCI-002385 Protect against or limit the effects of organization-defined types of denial of service events.

- NIST SP 800-53 Revision 4 :: SC-5

- NIST SP 800-53 Revision 5 :: SC-5 a

<a id="rec-1-183"></a>

### 1.183 RHEL-09-253015 (Automated)

*PDF pages 277-278*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must ignore Internet Protocol version 4 (IPv4) Internet Control Message Protocol (ICMP) redirect messages.

```
GROUP ID: V-257958
RULE ID: SV-257958r991589
```

#### Rationale

ICMP redirect messages are used by routers to inform hosts that a more direct route exists for a particular destination. These messages modify the host's route table and are unauthenticated. An illicit ICMP redirect message could result in a man-in-the-middle attack.

This feature of the IPv4 protocol has few legitimate uses. It should be disabled unless absolutely required.

#### Audit

Verify RHEL 9 will not accept IPv4 ICMP redirect messages. Check the value of the all "accept_redirects" variables with the following command:

```
$ sudo sysctl net.ipv4.conf.all.accept_redirects

net.ipv4.conf.all.accept_redirects = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.all.accept_redirects | tail -1

net.ipv4.conf.all.accept_redirects = 0
```

If "net.ipv4.conf.all.accept_redirects" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to ignore IPv4 ICMP redirect messages. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.all.accept_redirects = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-184"></a>

### 1.184 RHEL-09-253020 (Automated)

*PDF pages 279-280*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not forward Internet Protocol version 4 (IPv4) source-routed packets.

```
GROUP ID: V-257959
RULE ID: SV-257959r991589
```

#### Rationale

Source-routed packets allow the source of the packet to suggest routers forward the packet along a different path than configured on the router, which can be used to bypass network security measures. This requirement applies only to the forwarding of source-routerd traffic, such as when IPv4 forwarding is enabled and the system is functioning as a router.

Accepting source-routed packets in the IPv4 protocol has few legitimate uses. It must be disabled unless it is absolutely required.

#### Audit

Verify RHEL 9 will not accept IPv4 source-routed packets. Check the value of the all "accept_source_route" variables with the following command:

```
$ sudo sysctl net.ipv4.conf.all.accept_source_route

net.ipv4.conf.all.accept_source_route = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.all.accept_source_route | tail -1

net.ipv4.conf.all.accept_source_route = 0
```

If "net.ipv4.conf.all.accept_source_route" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to ignore IPv4 source-routed packets. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.all.accept_source_route = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-185"></a>

### 1.185 RHEL-09-253025 (Automated)

*PDF pages 281-282*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must log IPv4 packets with impossible addresses.

```
GROUP ID: V-257960
RULE ID: SV-257960r991589
```

#### Rationale

The presence of "martian" packets (which have impossible addresses) as well as spoofed packets, source-routed packets, and redirects could be a sign of nefarious network activity. Logging these packets enables this activity to be detected.

#### Audit

Verify RHEL 9 logs IPv4 martian packets. Check the value of the accept source route variable with the following command:

```
$ sudo sysctl net.ipv4.conf.all.log_martians

net.ipv4.conf.all.log_martians = 1
```

If the returned line does not have a value of "1", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.all.log_martians | tail -1

net.ipv4.conf.all.log_martians = 1
```

If "net.ipv4.conf.all.log_martians" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to log martian packets on IPv4 interfaces. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.all.log_martians=1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-186"></a>

### 1.186 RHEL-09-253030 (Automated)

*PDF pages 283-284*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must log IPv4 packets with impossible addresses by default.

GROUP ID: V-257961 RULE ID: SV-257961r991589

#### Rationale

The presence of "martian" packets (which have impossible addresses) as well as spoofed packets, source-routed packets, and redirects could be a sign of nefarious network activity. Logging these packets enables this activity to be detected.

#### Audit

Verify RHEL 9 logs IPv4 martian packets by default. Check the value of the accept source route variable with the following command:

```
$ sudo sysctl net.ipv4.conf.default.log_martians

net.ipv4.conf.default.log_martians = 1
```

If the returned line does not have a value of "1", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.default.log_martians | tail -1

net.ipv4.conf.default.log_martians = 1
```

If "net.ipv4.conf.default.log_martians" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to log martian packets on IPv4 interfaces by default. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.default.log_martians=1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-187"></a>

### 1.187 RHEL-09-253035 (Automated)

*PDF pages 285-286*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use reverse path filtering on all IPv4 interfaces.

```
GROUP ID: V-257962
RULE ID: SV-257962r991589
```

#### Rationale

Enabling reverse path filtering drops packets with source addresses that should not have been able to be received on the interface on which they were received. It must not be used on systems that are routers for complicated networks, but is helpful for end hosts and routers serving small networks.

#### Audit

Verify RHEL 9 uses reverse path filtering on all IPv4 interfaces with the following commands:

```
$ sudo sysctl net.ipv4.conf.all.rp_filter

net.ipv4.conf.all.rp_filter = 1
```

If the returned line does not have a value of "1", or a line is not returned, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.all.rp_filter | tail -1

net.ipv4.conf.all.rp_filter = 1
```

If "net.ipv4.conf.all.rp_filter" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to use reverse path filtering on all IPv4 interfaces. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.all.rp_filter = 1
```

The system configuration files need to be reloaded for the changes to take effect. To reload the contents of the files, run the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-188"></a>

### 1.188 RHEL-09-253040 (Automated)

*PDF pages 287-288*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent IPv4 Internet Control Message Protocol (ICMP) redirect messages from being accepted.

```
GROUP ID: V-257963
RULE ID: SV-257963r991589
```

#### Rationale

ICMP redirect messages are used by routers to inform hosts that a more direct route exists for a particular destination. These messages modify the host's route table and are unauthenticated. An illicit ICMP redirect message could result in a man-in-the-middle attack.

This feature of the IPv4 protocol has few legitimate uses. It must be disabled unless absolutely required.

#### Audit

Verify RHEL 9 will not accept IPv4 ICMP redirect messages. Check the value of the default "accept_redirects" variables with the following command:

```
$ sudo sysctl net.ipv4.conf.default.accept_redirects

net.ipv4.conf.default.accept_redirects = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.default.accept_redirects | tail -1

net.ipv4.conf.default.accept_redirects = 0
```

If "net.ipv4.conf.default.accept_redirects" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to prevent IPv4 ICMP redirect messages from being accepted. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.default.accept_redirects = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-189"></a>

### 1.189 RHEL-09-253045 (Automated)

*PDF pages 289-290*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not forward IPv4 source-routed packets by default.

```
GROUP ID: V-257964
RULE ID: SV-257964r991589
```

#### Rationale

Source-routed packets allow the source of the packet to suggest routers forward the packet along a different path than configured on the router, which can be used to bypass network security measures.

Accepting source-routed packets in the IPv4 protocol has few legitimate uses. It must be disabled unless it is absolutely required, such as when IPv4 forwarding is enabled and the system is legitimately functioning as a router.

#### Audit

Verify RHEL 9 does not accept IPv4 source-routed packets by default. Check the value of the accept source route variable with the following command:

```
$ sudo sysctl net.ipv4.conf.default.accept_source_route

net.ipv4.conf.default.accept_source_route = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.default.accept_source_route | tail -1

net.ipv4.conf.default.accept_source_route = 0
```

If "net.ipv4.conf.default.accept_source_route" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not forward IPv4 source-routed packets by default. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.default.accept_source_route = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-190"></a>

### 1.190 RHEL-09-253050 (Automated)

*PDF pages 291-292*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use a reverse-path filter for IPv4 network traffic when possible by default.

```
GROUP ID: V-257965
RULE ID: SV-257965r991589
```

#### Rationale

Enabling reverse path filtering drops packets with source addresses that should not have been able to be received on the interface on which they were received. It must not be used on systems that are routers for complicated networks, but is helpful for end hosts and routers serving small networks.

#### Audit

Verify RHEL 9 uses reverse path filtering on IPv4 interfaces with the following commands:

```
$ sudo sysctl net.ipv4.conf.default.rp_filter

net.ipv4.conf.default.rp_filter = 1
```

If the returned line does not have a value of "1", or a line is not returned, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.default.rp_filter | tail -1

net.ipv4.conf.default.rp_filter = 1
```

If "net.ipv4.conf.default.rp_filter" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to use reverse path filtering on IPv4 interfaces by default. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.default.rp_filter = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-191"></a>

### 1.191 RHEL-09-253055 (Automated)

*PDF pages 293-294*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not respond to Internet Control Message Protocol (ICMP) echoes sent to a broadcast address.

```
GROUP ID: V-257966
RULE ID: SV-257966r991589
```

#### Rationale

Responding to broadcast (ICMP) echoes facilitates network mapping and provides a vector for amplification attacks.

Ignoring ICMP echo requests (pings) sent to broadcast or multicast addresses makes the system slightly more difficult to enumerate on the network.

#### Audit

Verify RHEL 9 does not respond to ICMP echoes sent to a broadcast address. Check the value of the "icmp_echo_ignore_broadcasts" variable with the following command:

```
$ sudo sysctl net.ipv4.icmp_echo_ignore_broadcasts

net.ipv4.icmp_echo_ignore_broadcasts = 1
```

If the returned line does not have a value of "1", a line is not returned, or the retuned line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|$)' | grep -F net.ipv4.icmp_echo_ignore_broadcasts | tail -1

net.ipv4.icmp_echo_ignore_broadcasts = 1
```

If "net.ipv4.icmp_echo_ignore_broadcasts" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not respond to IPv4 ICMP echoes sent to a broadcast address. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.icmp_echo_ignore_broadcasts = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-192"></a>

### 1.192 RHEL-09-253060 (Automated)

*PDF pages 295-296*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must limit the number of bogus Internet Control Message Protocol (ICMP) response errors logs.

```
GROUP ID: V-257967
RULE ID: SV-257967r991589
```

#### Rationale

Some routers will send responses to broadcast frames that violate RFC-1122, which fills up a log file system with many useless error messages. An attacker may take advantage of this and attempt to flood the logs with bogus error logs. Ignoring bogus ICMP error responses reduces log size, although some activity would not be logged.

#### Audit

The runtime status of the net.ipv4.icmp_ignore_bogus_error_responses kernel parameter can be queried by running the following command:

```
$ sudo sysctl net.ipv4.icmp_ignore_bogus_error_responses

net.ipv4.icmp_ignore_bogus_error_responses = 1
```

If "net.ipv4.icmp_ignore_bogus_error_responses" is not set to "1", this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.icmp_ignore_bogus_error_response | tail -1

net.ipv4.icmp_ignore_bogus_error_response = 1
```

If "net.ipv4.icmp_ignore_bogus_error_response" is not set to "1" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not log bogus ICMP errors: Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.icmp_ignore_bogus_error_responses = 1
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-193"></a>

### 1.193 RHEL-09-253065 (Automated)

*PDF pages 297-298*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not send Internet Control Message Protocol (ICMP) redirects.

```
GROUP ID: V-257968
RULE ID: SV-257968r991589
```

#### Rationale

ICMP redirect messages are used by routers to inform hosts that a more direct route exists for a particular destination. These messages contain information from the system's route table possibly revealing portions of the network topology.

The ability to send ICMP redirects is only appropriate for systems acting as routers.

#### Audit

Verify RHEL 9 does not IPv4 ICMP redirect messages. Check the value of the "all send_redirects" variables with the following command:

```
$ sudo sysctl net.ipv4.conf.all.send_redirects

net.ipv4.conf.all.send_redirects = 0
```

If the returned line does not have a value of "0", or a line is not returned, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.all.send_redirects | tail -1

net.ipv4.conf.all.send_redirects = 0
```

If "net.ipv4.conf.all.send_redirects" is not set to "0" and is not documented with the information system security officer (ISSO) as an operational requirement or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not allow interfaces to perform IPv4 ICMP redirects. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.all.send_redirects = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-194"></a>

### 1.194 RHEL-09-253070 (Automated)

*PDF pages 299-300*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not allow interfaces to perform Internet Control Message Protocol (ICMP) redirects by default.

```
GROUP ID: V-257969
RULE ID: SV-257969r991589
```

#### Rationale

ICMP redirect messages are used by routers to inform hosts that a more direct route exists for a particular destination. These messages contain information from the system's route table possibly revealing portions of the network topology.

The ability to send ICMP redirects is only appropriate for systems acting as routers.

#### Audit

Verify RHEL 9 does not allow interfaces to perform Internet Protocol version 4 (IPv4) ICMP redirects by default. Check the value of the "default send_redirects" variables with the following command:

```
$ sudo sysctl net.ipv4.conf.default.send_redirects

net.ipv4.conf.default.send_redirects=0
```

If the returned line does not have a value of "0", or a line is not returned, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv4.conf.default.send_redirects | tail -1

net.ipv4.conf.default.send_redirects = 0
```

If "net.ipv4.conf.default.send_redirects" is not set to "0" and is not documented with the information system security officer (ISSO) as an operational requirement or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not allow interfaces to perform Internet Protocol version 4 (IPv4) ICMP redirects by default. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.default.send_redirects = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-195"></a>

### 1.195 RHEL-09-253075 (Automated)

*PDF pages 301-302*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not enable IPv4 packet forwarding unless the system is a router.

```
GROUP ID: V-257970
RULE ID: SV-257970r1045011
```

#### Rationale

Routing protocol daemons are typically used on routers to exchange network topology information with other routers. If this capability is used when not required, system network information may be unnecessarily transmitted across the network.

#### Audit

Verify RHEL 9 is not performing IPv4 packet forwarding unless the system is a router. Check that IPv4 forwarding is disabled using the following command:

```
$ sudo sysctl net.ipv4.conf.all.forwarding

net.ipv4.conf.all.forwarding = 0
```

If the IPv4 forwarding value is not "0" and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|$)' | grep -F net.ipv4.conf.all.forwarding | tail -1

net.ipv4.conf.all.forwarding = 0
```

If "net.ipv4.conf.all.forwarding" is not set to "0" and is not documented with the ISSO as an operational requirement or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not allow IPv4 packet forwarding, unless the system is a router. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv4.conf.all.forwarding = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-196"></a>

### 1.196 RHEL-09-254010 (Automated)

*PDF pages 303-304*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not accept router advertisements on all IPv6 interfaces.

```
GROUP ID: V-257971
RULE ID: SV-257971r991589
```

#### Rationale

An illicit router advertisement message could result in a man-in-the-middle attack.

#### Audit

Verify RHEL 9 does not accept router advertisements on all IPv6 interfaces, unless the system is a router. Note: If IPv6 is disabled on the system, this requirement is Not Applicable. Determine if router advertisements are not accepted by using the following command:

```
$ sudo sysctl net.ipv6.conf.all.accept_ra

net.ipv6.conf.all.accept_ra = 0
```

If the "accept_ra" value is not "0" and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv6.conf.all.accept_ra | tail -1

net.ipv6.conf.all.accept_ra = 0
```

If "net.ipv6.conf.all.accept_ra" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not accept router advertisements on all IPv6 interfaces unless the system is a router. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv6.conf.all.accept_ra = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-197"></a>

### 1.197 RHEL-09-254015 (Automated)

*PDF pages 305-306*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must ignore IPv6 Internet Control Message Protocol (ICMP) redirect messages.

```
GROUP ID: V-257972
RULE ID: SV-257972r991589
```

#### Rationale

An illicit ICMP redirect message could result in a man-in-the-middle attack.

#### Audit

Verify RHEL 9 ignores IPv6 ICMP redirect messages. Note: If IPv6 is disabled on the system, this requirement is Not Applicable. Check the value of the "accept_redirects" variables with the following command:

```
$ sysctl net.ipv6.conf.all.accept_redirects

net.ipv6.conf.all.accept_redirects = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv6.conf.all.accept_redirects | tail -1

net.ipv6.conf.all.accept_redirects = 0
```

If "net.ipv6.conf.all.accept_redirects" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to ignore IPv6 ICMP redirect messages. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv6.conf.all.accept_redirects = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-198"></a>

### 1.198 RHEL-09-254020 (Automated)

*PDF pages 307-308*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not forward IPv6 source-routed packets.

```
GROUP ID: V-257973
RULE ID: SV-257973r991589
```

#### Rationale

Source-routed packets allow the source of the packet to suggest that routers forward the packet along a different path than configured on the router, which can be used to bypass network security measures. This requirement applies only to the forwarding of source-routed traffic, such as when forwarding is enabled and the system is functioning as a router.

#### Audit

Verify RHEL 9 does not accept IPv6 source-routed packets. Note: If IPv6 is disabled on the system, this requirement is Not Applicable. Check the value of the accept source route variable with the following command:

```
$ sudo sysctl net.ipv6.conf.all.accept_source_route

net.ipv6.conf.all.accept_source_route = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv6.conf.all.accept_source_route | tail -1

net.ipv6.conf.all.accept_source_route = 0
```

If "net.ipv6.conf.all.accept_source_route" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not forward IPv6 source-routed packets. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv6.conf.all.accept_source_route = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-199"></a>

### 1.199 RHEL-09-254025 (Automated)

*PDF pages 309-310*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not enable IPv6 packet forwarding unless the system is a router.

```
GROUP ID: V-257974
RULE ID: SV-257974r991589
```

#### Rationale

IP forwarding permits the kernel to forward packets from one network interface to another. The ability to forward packets between two networks is only appropriate for systems acting as routers.

#### Audit

Verify RHEL 9 is not performing IPv6 packet forwarding, unless the system is a router. Note: If IPv6 is disabled on the system, this requirement is Not Applicable. Check that IPv6 forwarding is disabled using the following commands:

```
$ sudo sysctl net.ipv6.conf.all.forwarding

net.ipv6.conf.all.forwarding = 0
```

If the IPv6 forwarding value is not "0" and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv6.conf.all.forwarding | tail -1

net.ipv6.conf.all.forwarding = 0
```

If "net.ipv6.conf.all.forwarding" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not allow IPv6 packet forwarding, unless the system is a router. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv6.conf.all.forwarding = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-200"></a>

### 1.200 RHEL-09-254030 (Automated)

*PDF pages 311-312*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not accept router advertisements on all IPv6 interfaces by default.

```
GROUP ID: V-257975
RULE ID: SV-257975r991589
```

#### Rationale

An illicit router advertisement message could result in a man-in-the-middle attack.

#### Audit

Verify RHEL 9 does not accept router advertisements on all IPv6 interfaces by default, unless the system is a router. Note: If IPv6 is disabled on the system, this requirement is Not Applicable. Determine if router advertisements are not accepted by default by using the following command:

```
$ sudo sysctl net.ipv6.conf.default.accept_ra

net.ipv6.conf.default.accept_ra = 0
```

If the "accept_ra" value is not "0" and is not documented with the information system security officer (ISSO) as an operational requirement, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv6.conf.default.accept_ra | tail -1

net.ipv6.conf.default.accept_ra = 0
```

If "net.ipv6.conf.default.accept_ra" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not accept router advertisements on all IPv6 interfaces by default unless the system is a router. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv6.conf.default.accept_ra = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-201"></a>

### 1.201 RHEL-09-254035 (Automated)

*PDF pages 313-314*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must prevent IPv6 Internet Control Message Protocol (ICMP) redirect messages from being accepted.

```
GROUP ID: V-257976
RULE ID: SV-257976r991589
```

#### Rationale

ICMP redirect messages are used by routers to inform hosts that a more direct route exists for a particular destination. These messages modify the host's route table and are unauthenticated. An illicit ICMP redirect message could result in a man-in-the-middle attack.

#### Audit

Verify RHEL 9 will not accept IPv6 ICMP redirect messages. Note: If IPv6 is disabled on the system, this requirement is Not Applicable. Check the value of the default "accept_redirects" variables with the following command:

```
$ sudo sysctl net.ipv6.conf.default.accept_redirects

net.ipv6.conf.default.accept_redirects = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv6.conf.default.accept_redirects | tail -1

net.ipv6.conf.default.accept_redirects = 0
```

If "net.ipv6.conf.default.accept_redirects" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to prevent IPv6 ICMP redirect messages from being accepted. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv6.conf.default.accept_redirects = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-202"></a>

### 1.202 RHEL-09-254040 (Automated)

*PDF pages 315-316*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not forward IPv6 source-routed packets by default.

```
GROUP ID: V-257977
RULE ID: SV-257977r991589
```

#### Rationale

Source-routed packets allow the source of the packet to suggest that routers forward the packet along a different path than configured on the router, which can be used to bypass network security measures. This requirement applies only to the forwarding of source-routed traffic, such as when forwarding is enabled and the system is functioning as a router.

Accepting source-routed packets in the IPv6 protocol has few legitimate uses. It must be disabled unless it is absolutely required.

#### Audit

Verify RHEL 9 does not accept IPv6 source-routed packets by default. Note: If IPv6 is disabled on the system, this requirement is Not Applicable. Check the value of the accept source route variable with the following command:

```
$ sudo sysctl net.ipv6.conf.default.accept_source_route

net.ipv6.conf.default.accept_source_route = 0
```

If the returned line does not have a value of "0", a line is not returned, or the line is commented out, this is a finding. Check that the configuration files are present to enable this network parameter.

```
$ sudo /usr/lib/systemd/systemd-sysctl --cat-config | egrep -v '^(#|;)' | grep -F net.ipv6.conf.default.accept_source_route | tail -1

net.ipv6.conf.default.accept_source_route = 0
```

If "net.ipv6.conf.default.accept_source_route" is not set to "0" or is missing, this is a finding.

#### Remediation

Configure RHEL 9 to not forward IPv6 source-routed packets by default. Add or edit the following line in a single system configuration file, in the "/etc/sysctl.d/" directory:

```
net.ipv6.conf.default.accept_source_route = 0
```

Load settings from all system configuration files with the following command:

```
$ sudo sysctl --system
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-203"></a>

### 1.203 RHEL-09-255010 (Automated)

*PDF pages 317-318*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 networked systems must have SSH installed.

```
GROUP ID: V-257978
RULE ID: SV-257978r1045013
```

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000424-GPOS-00188, SRG-OS-000425-GPOS-00189, SRG-OS-000426-GPOS-00190

#### Audit

Verify that RHEL 9 has the openssh-server package installed with the following command:

```
$ dnf list --installed openssh-server
```

Example output:

```
openssh-server.x86_64          8.7p1-8.el9
```

If the "openssh-server" package is not installed, this is a finding.

#### Remediation

The openssh-server package can be installed with the following command:

```
$ sudo dnf install openssh-server
```

#### Additional Information

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002420 Maintain the confidentiality and/or integrity of information during preparation for transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

CCI-002421 Implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (1)

- NIST SP 800-53 Revision 5 :: SC-8 (1)

CCI-002422 Maintain the confidentiality and/or integrity of information during reception.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

<a id="rec-1-204"></a>

### 1.204 RHEL-09-255015 (Automated)

*PDF pages 319-320*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

All RHEL 9 networked systems must have and implement SSH to protect the confidentiality and integrity of transmitted and received information, as well as information during preparation for transmission.

```
GROUP ID: V-257979
RULE ID: SV-257979r958908
```

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000424-GPOS-00188, SRG-OS-000425-GPOS-00189, SRG-OS-000426-GPOS-00190

#### Audit

Verify that "sshd" is active with the following command:

```
$ systemctl is-active sshd

active
```

If the "sshd" service is not active, this is a finding.

#### Remediation

To enable the sshd service run the following command:

```
$ systemctl enable --now sshd
```

#### Additional Information

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002420 Maintain the confidentiality and/or integrity of information during preparation for transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

CCI-002421 Implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (1)

- NIST SP 800-53 Revision 5 :: SC-8 (1)

CCI-002422 Maintain the confidentiality and/or integrity of information during reception.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

<a id="rec-1-205"></a>

### 1.205 RHEL-09-255020 (Automated)

*PDF pages 321-321*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must have the openssh-clients package installed.

```
GROUP ID: V-257980
RULE ID: SV-257980r1045016
```

#### Rationale

This package includes utilities to make encrypted connections and transfer files securely to SSH servers.

#### Audit

Verify that RHEL 9 has the openssh-clients package installed with the following command:

```
$ dnf list --installed openssh-clients
```

Example output:

```
openssh-clients.x86_64          8.7p1-8.el9
```

If the "openssh-clients" package is not installed, this is a finding.

#### Remediation

The openssh-clients package can be installed with the following command:

```
$ sudo dnf install openssh-clients
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-206"></a>

### 1.206 RHEL-09-255025 (Automated)

*PDF pages 322-324*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must display the Standard Mandatory DOD Notice and Consent Banner before granting local or remote access to the system via a SSH logon.

```
GROUP ID: V-257981
RULE ID: SV-257981r1045019
```

#### Rationale

The warning message reinforces policy awareness during the logon process and facilitates possible legal action against attackers. Alternatively, systems whose ownership should not be obvious should ensure usage of a banner that does not provide easy attribution.

Satisfies: SRG-OS-000023-GPOS-00006, SRG-OS-000228-GPOS-00088

#### Audit

Verify that any SSH connection to the operating system displays the Standard Mandatory DOD Notice and Consent Banner before granting access to the system. Check for the location of the banner file currently being used with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*banner'

banner /etc/issue
```

If the line is commented out or if the file is missing, this is a finding.

#### Remediation

Configure RHEL 9 to display the Standard Mandatory DOD Notice and Consent Banner before granting access to the system via ssh. Edit the "etc/ssh/sshd_config" file or a file in "/etc/ssh/sshd_config.d" to uncomment the banner keyword and configure it to point to a file that will contain the logon banner (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor). An example configuration line is:

```
Banner /etc/issue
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

<a id="rec-1-207"></a>

### 1.207 RHEL-09-255030 (Automated)

*PDF pages 325-326*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must log SSH connection attempts and failures to the server.

```
GROUP ID: V-257982
RULE ID: SV-257982r1045021
```

#### Rationale

SSH provides several logging levels with varying amounts of verbosity. "DEBUG" is specifically not recommended other than strictly for debugging SSH communications since it provides so much data that it is difficult to identify important security information. "INFO" or "VERBOSE" level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field.

#### Audit

Verify that RHEL 9 logs SSH connection attempts and failures to the server. Check what the SSH daemon's "LogLevel" option is set to with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*loglevel'

LogLevel VERBOSE
```

If a value of "VERBOSE" is not returned or the line is commented out or missing, this is a finding.

#### Remediation

Configure RHEL 9 to log connection attempts add or modify the following line in "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d".

```
LogLevel VERBOSE
```

Restart the SSH daemon for the settings to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000067 Employ automated mechanisms to monitor remote access methods.

- NIST SP 800-53 :: AC-17 (1)

- NIST SP 800-53 Revision 4 :: AC-17 (1)

- NIST SP 800-53 Revision 5 :: AC-17 (1)

- NIST SP 800-53A :: AC-17 (1).1

<a id="rec-1-208"></a>

### 1.208 RHEL-09-255035 (Automated)

*PDF pages 327-328*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSHD must accept public key authentication.

```
GROUP ID: V-257983
RULE ID: SV-257983r1045024
```

#### Rationale

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased. Multifactor authentication requires using two or more factors to achieve authentication. A privileged account is defined as an information system account with authorizations of a privileged user. A DOD common access card (CAC) with DOD-approved PKI is an example of multifactor authentication.

Satisfies: SRG-OS-000105-GPOS-00052, SRG-OS-000106-GPOS-00053, SRG-OS-000107-GPOS-00054, SRG-OS-000108-GPOS-00055

#### Audit

Note: If the system administrator demonstrates the use of an approved alternate multifactor authentication method, this requirement is Not Applicable. Verify that RHEL 9 SSH daemon accepts public key encryption with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*pubkeyauthentication'

PubkeyAuthentication yes
```

If "PubkeyAuthentication" is set to no, the line is commented out, or the line is missing, this is a finding.

#### Remediation

To configure the system, add or modify the following line in "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d".

```
PubkeyAuthentication yes
```

Restart the SSH daemon for the settings to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000765 Implement multifactor authentication for network access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)

- NIST SP 800-53 Revision 4 :: IA-2 (1)

- NIST SP 800-53 Revision 5 :: IA-2 (1)

- NIST SP 800-53A :: IA-2 (1).1

CCI-000766 Implement multifactor authentication for network access to non-privileged accounts.

- NIST SP 800-53 :: IA-2 (2)

- NIST SP 800-53 Revision 4 :: IA-2 (2)

- NIST SP 800-53 Revision 5 :: IA-2 (2)

- NIST SP 800-53A :: IA-2 (2).1

CCI-000767 The information system implements multifactor authentication for local access to privileged accounts.

- NIST SP 800-53 :: IA-2 (3)

- NIST SP 800-53 Revision 4 :: IA-2 (3)

- NIST SP 800-53A :: IA-2 (3).1

CCI-000768 The information system implements multifactor authentication for local access to non-privileged accounts.

- NIST SP 800-53 :: IA-2 (4)

- NIST SP 800-53 Revision 4 :: IA-2 (4)

- NIST SP 800-53A :: IA-2 (4).1

<a id="rec-1-209"></a>

### 1.209 RHEL-09-255040 (Automated)

*PDF pages 329-330*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 SSHD must not allow blank passwords.

```
GROUP ID: V-257984
RULE ID: SV-257984r1045026
```

#### Rationale

If an account has an empty password, anyone could log on and run commands with the privileges of that account. Accounts with empty passwords should never be used in operational environments.

Satisfies: SRG-OS-000106-GPOS-00053, SRG-OS-000480-GPOS-00229, SRG-OS-000480-GPOS-00227

#### Audit

Verify that RHEL 9 remote access using SSH prevents logging on with a blank password with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*permitemptypasswords'

PermitEmptyPasswords no
```

If the "PermitEmptyPasswords" keyword is set to "yes", is missing, or is commented out, this is a finding.

#### Remediation

To configure the system to prevent SSH users from logging on with blank passwords edit the following line in "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d":

```
PermitEmptyPasswords no
```

Restart the SSH daemon for the settings to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000766 Implement multifactor authentication for network access to non-privileged accounts.

- NIST SP 800-53 :: IA-2 (2)

- NIST SP 800-53 Revision 4 :: IA-2 (2)

- NIST SP 800-53 Revision 5 :: IA-2 (2)

- NIST SP 800-53A :: IA-2 (2).1

<a id="rec-1-210"></a>

### 1.210 RHEL-09-255045 (Automated)

*PDF pages 331-332*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not permit direct logons to the root account using remote access via SSH.

```
GROUP ID: V-257985
RULE ID: SV-257985r1069364
```

#### Rationale

Even though the communications channel may be encrypted, an additional layer of security is gained by extending the policy of not logging directly on as root. In addition, logging in with a user-specific account provides individual accountability of actions performed on the system and also helps to minimize direct attack attempts on root's password.

Satisfies: SRG-OS-000109-GPOS-00056, SRG-OS-000480-GPOS-00227

#### Audit

Verify RHEL 9 remote access using SSH prevents users from logging on directly as "root" with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*permitrootlogin'

PermitRootLogin no
```

If the "PermitRootLogin" keyword is set to any value other than "no", is missing, or is commented out, this is a finding.

#### Remediation

To configure the system to prevent SSH users from logging on directly as root add or modify the following line in "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d".

```
PermitRootLogin no
```

Restart the SSH daemon for the settings to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-004045 Require users to be individually authenticated before granting access to the shared accounts or resources.

- NIST SP 800-53 Revision 5 :: IA-2 (5)

CCI-000770 The organization requires individuals to be authenticated with an individual authenticator when a group authenticator is employed.

- NIST SP 800-53 :: IA-2 (5) (b)

- NIST SP 800-53 Revision 4 :: IA-2 (5)

- NIST SP 800-53A :: IA-2 (5).2 (ii)

<a id="rec-1-211"></a>

### 1.211 RHEL-09-255050 (Automated)

*PDF pages 333-333*

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must enable the Pluggable Authentication Module (PAM) interface for SSHD.

```
GROUP ID: V-257986
RULE ID: SV-257986r1045030
```

#### Rationale

When UsePAM is set to "yes", PAM runs through account and session types properly. This is important when restricted access to services based off of IP, time, or other factors of the account is needed. Additionally, this ensures users can inherit certain environment variables on login or disallow access to the server.

#### Audit

Verify the RHEL 9 SSHD is configured to allow for the UsePAM interface with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*usepam'

UsePAM yes
```

If the "UsePAM" keyword is set to "no", is missing, or is commented out, this is a finding.

#### Remediation

Configure the RHEL 9 SSHD to use the UsePAM interface by adding or modifying the following line in "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d".

```
UsePAM yes
```

Restart the SSH daemon for the settings to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000877 Employ strong authentication in the establishment of nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 :: MA-4 c

- NIST SP 800-53 Revision 4 :: MA-4 c

- NIST SP 800-53 Revision 5 :: MA-4 c

- NIST SP 800-53A :: MA-4.1 (iv)

<a id="rec-1-212"></a>

### 1.212 RHEL-09-255055 (Automated)

*PDF pages 334-335*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must be configured to use system-wide crypto policies

```
GROUP ID: V-257987
RULE ID: SV-257987r1014852
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

#### Audit

Verify that systemwide crypto policies are in effect with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*include'

/etc/ssh/sshd_config:Include /etc/ssh/sshd_config.d/*.conf /etc/ssh/sshd_config.d/50-redhat.conf:Include /etc/crypto-policies/back-ends/opensshserver.config
```

If "Include /etc/ssh/sshd_config.d/*.conf" or "Include /etc/crypto-policies/back-ends/opensshserver.config" are not included in the system sshd config this is a finding. Additionally, if the file /etc/ssh/sshd_config.d/50-redhat.conf is missing, this is a finding.

#### Remediation

Configure the RHEL 9 SSH daemon to use system-wide crypto policies by running the following commands:

```
$ sudo dnf reinstall openssh-server
```

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-213"></a>

### 1.213 RHEL-09-255060 (Automated)

*PDF pages 336-337*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must implement DOD-approved encryption ciphers to protect the confidentiality of SSH connections.

```
GROUP ID: V-257988
RULE ID: SV-257988r1051234
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 9 incorporates systemwide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the /etc/sysconfig/sshd file. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/opensshserver.config file.

#### Audit

Verify that RHEL 9 implements DOD-approved encryption ciphers for SSH connections. Verify that the SSH configuration files include the path to the systemwide policy with the following command:

```
$ sudo grep -R Include /etc/ssh/sshd_config  /etc/ssh/sshd_config.d/

/etc/ssh/sshd_config:Include /etc/ssh/sshd_config.d/*.conf /etc/ssh/sshd_config.d/50-redhat.conf:Include /etc/crypto-policies/back-ends/opensshserver.config
```

If "Include /etc/ssh/sshd_config.d/*.conf" or "Include /etc/crypto-policies/back-ends/opensshserver.config" are not included in the system sshd config or if the file "/etc/ssh/sshd_config.d/50-redhat.conf" is missing, this is a finding.

#### Remediation

Configure the RHEL 9 SSH daemon to use systemwide crypto policies. Reinstall OpenSSH client package contents with the following command:

```
$ sudo dnf -y reinstall openssh
```

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-214"></a>

### 1.214 RHEL-09-255064 (Manual)

*PDF pages 338-339*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The RHEL 9 SSH client must be configured to use only DOD-approved encryption ciphers employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH client connections.

```
GROUP ID: V-270177
RULE ID: SV-270177r1051237
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography, enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 9 incorporates systemwide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the /etc/sysconfig/sshd file. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/openssh.config file.

#### Audit

Verify the SSH client is configured to use only ciphers employing FIPS 140-3 approved algorithms. To verify the ciphers in the systemwide SSH configuration file, use the following command:

```
$ grep -i Ciphers /etc/crypto-policies/back-ends/openssh.config

Ciphers aes256-gcm@openssh.com,aes256-ctr,aes128-gcm@openssh.com,aes128-ctr
```

If the cipher entries in the "openssh.config" file have any ciphers other than "aes256-gcm@openssh.com,aes256-ctr,aes128-gcm@openssh.com,aes128-ctr", or they are missing or commented out, this is a finding.

#### Remediation

Configure the SSH client to use only ciphers employing FIPS 140-3 approved algorithms. Reinstall crypto-policies with the following command:

```
$ sudo dnf -y reinstall crypto-policies
```

Set the crypto-policy to FIPS with the following command:

```
$ sudo update-crypto-policies --set FIPS

Setting system policy to FIPS
```

Note: Systemwide crypto policies are applied on application startup. It is recommended to restart the system for the change of policies to fully take place.

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-215"></a>

### 1.215 RHEL-09-255065 (Manual)

*PDF pages 340-341*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The RHEL 9 SSH server must be configured to use only DOD-approved encryption ciphers employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH server connections.

```
GROUP ID: V-257989
RULE ID: SV-257989r1051240
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 9 incorporates systemwide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the /etc/sysconfig/sshd file. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/opensshserver.config file.

#### Audit

Verify the SSH server is configured to use only ciphers employing FIPS 140-3 approved algorithms. To verify the ciphers in the systemwide SSH configuration file, use the following command:

```
$ sudo grep -i Ciphers /etc/crypto-policies/back-ends/opensshserver.config Ciphers aes256-gcm@openssh.com,aes256-ctr,aes128-gcm@openssh.com,aes128-ctr
```

If the cipher entries in the "opensshserver.config" file have any ciphers other than "aes256-gcm@openssh.com,aes256-ctr,aes128-gcm@openssh.com,aes128-ctr", or they are missing or commented out, this is a finding.

#### Remediation

Configure the RHEL 9 SSH server to use only ciphers employing FIPS 140-3 approved algorithms. Reinstall crypto-policies with the following command:

```
$ sudo dnf -y reinstall crypto-policies
```

Set the crypto-policy to FIPS with the following command:

```
$ sudo update-crypto-policies --set FIPS

Setting system policy to FIPS
```

Note: Systemwide crypto policies are applied on application startup. It is recommended to restart the system for the change of policies to fully take place.

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-216"></a>

### 1.216 RHEL-09-255070 (Manual)

*PDF pages 342-343*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The RHEL 9 SSH client must be configured to use only DOD-approved Message Authentication Codes (MACs) employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH client connections.

```
GROUP ID: V-270178
RULE ID: SV-270178r1051243
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography, enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 9 incorporates systemwide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the /etc/sysconfig/sshd file. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/openssh.config file.

#### Audit

Verify the SSH client is configured to use only MACs employing FIPS 140-3 approved algorithms. To verify the MACs in the systemwide SSH configuration file, use the following command:

```
$ grep -i MACs /etc/crypto-policies/back-ends/openssh.config

MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512
```

If the MACs entries in the "openssh.config" file have any hashes other than "hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512", or they are missing or commented out, this is a finding.

#### Remediation

Configure the SSH client to use only MACs employing FIPS 140-3 approved algorithms. Reinstall crypto-policies with the following command:

```
$ sudo dnf -y reinstall crypto-policies
```

Set the crypto-policy to FIPS with the following command:

```
$ sudo update-crypto-policies --set FIPS

Setting system policy to FIPS
```

Note: Systemwide crypto policies are applied on application startup. It is recommended to restart the system for the change of policies to fully take place.

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-217"></a>

### 1.217 RHEL-09-255075 (Manual)

*PDF pages 344-345*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The RHEL 9 SSH server must be configured to use only Message Authentication Codes (MACs) employing FIPS 140-3 validated cryptographic hash algorithms to protect the confidentiality of SSH server connections.

```
GROUP ID: V-257991
RULE ID: SV-257991r1051246
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 9 incorporates systemwide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the /etc/sysconfig/sshd file. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/opensshserver.config file.

#### Audit

Verify the SSH server is configured to use only MACs employing FIPS 140-3 approved algorithms. To verify the MACs in the systemwide SSH configuration file, use the following command:

```
$ sudo grep -i MACs /etc/crypto-policies/back-ends/opensshserver.config

MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512
```

If the MACs entries in the "opensshserver.config" file have any hashes other than "hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512", or they are missing or commented out, this is a finding.

#### Remediation

Configure the RHEL 9 SSH server to use only MACs employing FIPS 140-3 approved algorithms. Reinstall crypto-policies with the following command:

```
$ sudo dnf -y reinstall crypto-policies
```

Set the crypto-policy to FIPS with the following command:

```
$ sudo update-crypto-policies --set FIPS

Setting system policy to FIPS
```

Note: Systemwide crypto policies are applied on application startup. It is recommended to restart the system for the change of policies to fully take place.

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-218"></a>

### 1.218 RHEL-09-255080 (Automated)

*PDF pages 346-346*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not allow a noncertificate trusted host SSH logon to the system.

```
GROUP ID: V-257992
RULE ID: SV-257992r1045047
```

#### Rationale

SSH trust relationships mean a compromise on one host can allow an attacker to move trivially to other hosts.

#### Audit

Verify the operating system does not allow a noncertificate trusted host SSH logon to the system with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*hostbasedauthentication'

HostbasedAuthentication no
```

If the "HostbasedAuthentication" keyword is not set to "no", is missing, or is commented out, this is a finding. If the required value is not set, this is a finding.

#### Remediation

To configure RHEL 9 to not allow a noncertificate trusted host SSH logon to the system, add or modify the following line in "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d".

```
HostbasedAuthentication no
```

Restart the SSH daemon for the settings to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-219"></a>

### 1.219 RHEL-09-255085 (Automated)

*PDF pages 347-347*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must not allow users to override SSH environment variables.

```
GROUP ID: V-257993
RULE ID: SV-257993r1045049
```

#### Rationale

SSH environment options potentially allow users to bypass access restriction in some configurations.

#### Audit

Verify that unattended or automatic logon via SSH is disabled with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*permituserenvironment'

PermitUserEnvironment no
```

If "PermitUserEnvironment" is set to "yes", is missing completely, or is commented out, this is a finding. If the required value is not set, this is a finding.

#### Remediation

Configure the RHEL 9 SSH daemon to not allow unattended or automatic logon to the system by editing the following line in the "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d":

```
PermitUserEnvironment no
```

Restart the SSH daemon for the setting to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-220"></a>

### 1.220 RHEL-09-255090 (Automated)

*PDF pages 348-349*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must force a frequent session key renegotiation for SSH connections to the server.

```
GROUP ID: V-257994
RULE ID: SV-257994r1045051
```

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Session key regeneration limits the chances of a session key becoming compromised.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000033-GPOS-00014, SRG-OS-000424-GPOS-00188

#### Audit

Verify the SSH server is configured to force frequent session key renegotiation with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*rekeylimit'

RekeyLimit 1G 1h
```

If "RekeyLimit" does not have a maximum data amount and maximum time defined, is missing, or is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to force a frequent session key renegotiation for SSH connections to the server by adding or modifying the following line in the "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d":

```
RekeyLimit 1G 1h
```

Restart the SSH daemon for the settings to take effect.

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000068 Implement cryptographic mechanisms to protect the confidentiality of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002421 Implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (1)

- NIST SP 800-53 Revision 5 :: SC-8 (1)

<a id="rec-1-221"></a>

### 1.221 RHEL-09-255095 (Automated)

*PDF pages 350-351*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured so that all network connections associated with SSH traffic terminate after becoming unresponsive.

```
GROUP ID: V-257995
RULE ID: SV-257995r1045053
```

#### Rationale

Terminating an unresponsive SSH session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle SSH session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, deallocating associated TCP/IP address/port pairs at the operating system level and deallocating networking assignments at the application level if multiple application sessions are using a single operating system-level network connection. This does not mean the operating system terminates all sessions or network access; it only ends the unresponsive session and releases the resources associated with that session.

RHEL 9 utilizes /etc/ssh/sshd_config for configurations of OpenSSH. Within the sshd_config, the product of the values of "ClientAliveInterval" and "ClientAliveCountMax" are used to establish the inactivity threshold. The "ClientAliveInterval" is a timeout interval in seconds, after which if no data has been received from the client, sshd will send a message through the encrypted channel to request a response from the client. The "ClientAliveCountMax" is the number of client alive messages that may be sent without sshd receiving any messages back from the client. If this threshold is met, sshd will disconnect the client. For more information on these settings and others, refer to the sshd_config man pages.

Satisfies: SRG-OS-000163-GPOS-00072, SRG-OS-000279-GPOS-00109

#### Audit

Verify the "ClientAliveCountMax" is set to "1" by performing the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*clientalivecountmax'

ClientAliveCountMax 1
```

If "ClientAliveCountMax" does not exist, is not set to a value of "1" in "/etc/ssh/sshd_config", or is commented out, this is a finding.

#### Remediation

Note: This setting must be applied in conjunction with RHEL-09-255100 to function correctly. Configure the SSH server to terminate a user session automatically after the SSH client has become unresponsive. Modify or append the following lines in the "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d":

```
ClientAliveCountMax 1
```

For the changes to take effect, the SSH daemon must be restarted.

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-001133 Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10

- NIST SP 800-53 Revision 4 :: SC-10

- NIST SP 800-53 Revision 5 :: SC-10

- NIST SP 800-53A :: SC-10.1 (ii)

CCI-002361 Automatically terminate a user session after organization-defined conditions or trigger events requiring session disconnect.

- NIST SP 800-53 Revision 4 :: AC-12

- NIST SP 800-53 Revision 5 :: AC-12

<a id="rec-1-222"></a>

### 1.222 RHEL-09-255100 (Automated)

*PDF pages 352-353*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must be configured so that all network connections associated with SSH traffic are terminated after 10 minutes of becoming unresponsive.

```
GROUP ID: V-257996
RULE ID: SV-257996r1045055
```

#### Rationale

Terminating an unresponsive SSH session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle SSH session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, deallocating associated TCP/IP address/port pairs at the operating system level and deallocating networking assignments at the application level if multiple application sessions are using a single operating system-level network connection. This does not mean the operating system terminates all sessions or network access; it only ends the unresponsive session and releases the resources associated with that session.

RHEL 9 utilizes /etc/ssh/sshd_config for configurations of OpenSSH. Within the sshd_config, the product of the values of "ClientAliveInterval" and "ClientAliveCountMax" are used to establish the inactivity threshold. The "ClientAliveInterval" is a timeout interval in seconds, after which if no data has been received from the client, sshd will send a message through the encrypted channel to request a response from the client. The "ClientAliveCountMax" is the number of client alive messages that may be sent without sshd receiving any messages back from the client. If this threshold is met, sshd will disconnect the client. For more information on these settings and others, refer to the sshd_config man pages.

Satisfies: SRG-OS-000126-GPOS-00066, SRG-OS-000163-GPOS-00072, SRG-OS-000279-GPOS-00109, SRG-OS-000395-GPOS-00175

#### Audit

Verify the "ClientAliveInterval" variable is set to a value of "600" or less by performing the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*clientaliveinterval'

ClientAliveInterval 600
```

If "ClientAliveInterval" does not exist, does not have a value of "600" or less in "/etc/ssh/sshd_config", or is commented out, this is a finding.

#### Remediation

Note: This setting must be applied in conjunction with RHEL-09-255095 to function correctly. Configure the SSH server to terminate a user session automatically after the SSH client has been unresponsive for 10 minutes. Modify or append the following lines in the "/etc/ssh/sshd_config" or in a file in "/etc/ssh/sshd_config.d":

```
ClientAliveInterval 600
```

For the changes to take effect, the SSH daemon must be restarted.

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-001133 Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10

- NIST SP 800-53 Revision 4 :: SC-10

- NIST SP 800-53 Revision 5 :: SC-10

- NIST SP 800-53A :: SC-10.1 (ii)

CCI-002361 Automatically terminate a user session after organization-defined conditions or trigger events requiring session disconnect.

- NIST SP 800-53 Revision 4 :: AC-12

- NIST SP 800-53 Revision 5 :: AC-12

CCI-002891 Verify session and network connection termination after the completion of nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (7)

- NIST SP 800-53 Revision 5 :: MA-4 (7)

<a id="rec-1-223"></a>

### 1.223 RHEL-09-255105 (Automated)

*PDF pages 354-354*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH server configuration file must be group-owned by root.

```
GROUP ID: V-257997
RULE ID: SV-257997r1069370
```

#### Rationale

Service configuration files enable or disable features of their respective services, which if configured incorrectly, can lead to insecure and vulnerable configurations. Therefore, service configuration files must be owned by the correct group to prevent unauthorized changes.

#### Audit

Verify the group ownership of the "/etc/ssh/sshd_config" file and the contents of "/etc/ssh/sshd_config.d" with the following command:

```
$ sudo find /etc/ssh/sshd_config /etc/ssh/sshd_config.d -exec stat -c "%G %n"
{} \;

root /etc/ssh/sshd_config
root /etc/ssh/sshd_config.d
root /etc/ssh/sshd_config.d/50-cloud-init.conf
root /etc/ssh/sshd_config.d/50-redhat.conf
```

If the "/etc/ssh/sshd_config" file or "/etc/ssh/sshd_config.d" or any files in the sshd_config.d directory do not have a group owner of "root", this is a finding.

#### Remediation

Configure the "/etc/ssh/sshd_config" file and the contents of "/etc/ssh/sshd_config.d" to be group-owned by root with the following command:

```
$ sudo chgrp root /etc/ssh/sshd_config /etc/ssh/sshd_config.d
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-224"></a>

### 1.224 RHEL-09-255110 (Automated)

*PDF pages 355-355*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH server configuration file must be owned by root.

```
GROUP ID: V-257998
RULE ID: SV-257998r1082181
```

#### Rationale

Service configuration files enable or disable features of their respective services, which if configured incorrectly, can lead to insecure and vulnerable configurations. Therefore, service configuration files must be owned by the correct group to prevent unauthorized changes.

#### Audit

Verify the ownership of the "/etc/ssh/sshd_config" file and the contents of "/etc/ssh/sshd_config.d" with the following command:

```
$ sudo find /etc/ssh/sshd_config /etc/ssh/sshd_config.d -exec stat -c "%U %n"
{} \;

root /etc/ssh/sshd_config
root /etc/ssh/sshd_config.d
root /etc/ssh/sshd_config.d/50-cloud-init.conf
root /etc/ssh/sshd_config.d/50-redhat.conf
```

If the "/etc/ssh/sshd_config" file or "/etc/ssh/sshd_config.d" or any files in the "sshd_config.d" directory do not have an owner of "root", this is a finding.

#### Remediation

Configure the "/etc/ssh/sshd_config" file and the contents of "/etc/ssh/sshd_config.d" to be owned by root with the following command:

```
$ sudo chown -R root /etc/ssh/sshd_config /etc/ssh/sshd_config.d
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-225"></a>

### 1.225 RHEL-09-255115 (Manual)

*PDF pages 356-356*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH server configuration files' permissions must not be modified.

```
GROUP ID: V-257999
RULE ID: SV-257999r1082182
```

#### Rationale

Service configuration files enable or disable features of their respective services, that if configured incorrectly, can lead to insecure and vulnerable configurations. Therefore, service configuration files must have correct permissions (owner, group owner, mode) to prevent unauthorized changes.

#### Audit

Verify the permissions of the "/etc/ssh/sshd_config" file with the following command:

```
$ sudo rpm --verify openssh-server
```

If the command returns any output, this is a finding.

#### Remediation

Run the following commands to restore the correct permissions of OpenSSH server configuration files:

```
$ sudo dnf reinstall -y openssh-server
$ rpm --setugids openssh-server
$ rpm --setperms openssh-server
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-226"></a>

### 1.226 RHEL-09-255120 (Automated)

*PDF pages 357-357*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH private host key files must have mode 0640 or less permissive.

```
GROUP ID: V-258000
RULE ID: SV-258000r1045063
```

#### Rationale

If an unauthorized user obtains the private SSH host key file, the host could be impersonated.

#### Audit

Verify the SSH private host key files have a mode of "0640" or less permissive with the following command:

```
$ stat -c "%a %n" /etc/ssh/*_key

640 /etc/ssh/ssh_host_dsa_key
640 /etc/ssh/ssh_host_ecdsa_key
640 /etc/ssh/ssh_host_ed25519_key
640 /etc/ssh/ssh_host_rsa_key
```

If any private host key file has a mode more permissive than "0640", this is a finding.

#### Remediation

Configure the mode of SSH private host key files under "/etc/ssh" to "0640" with the following command:

```
$ sudo chmod 0640 /etc/ssh/ssh_host*key
```

Restart the SSH daemon for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-227"></a>

### 1.227 RHEL-09-255125 (Automated)

*PDF pages 358-358*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH public host key files must have mode 0644 or less permissive.

```
GROUP ID: V-258001
RULE ID: SV-258001r991589
```

#### Rationale

If a public host key file is modified by an unauthorized user, the SSH service may be compromised.

#### Audit

Verify the SSH public host key files have a mode of "0644" or less permissive with the following command: Note: SSH public key files may be found in other directories on the system depending on the installation.

```
$ sudo stat -c "%a %n" /etc/ssh/*.pub

644 /etc/ssh/ssh_host_dsa_key.pub
644 /etc/ssh/ssh_host_ecdsa_key.pub
644 /etc/ssh/ssh_host_ed25519_key.pub
644 /etc/ssh/ssh_host_rsa_key.pub
```

If any key.pub file has a mode more permissive than "0644", this is a finding.

#### Remediation

Change the mode of public host key files under "/etc/ssh" to "0644" with the following command:

```
$ sudo chmod 0644 /etc/ssh/*key.pub
```

Restart the SSH daemon for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-228"></a>

### 1.228 RHEL-09-255130 (Automated)

*PDF pages 359-359*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 SSH daemon must not allow compression or must only allow compression after successful authentication.

```
GROUP ID: V-258002
RULE ID: SV-258002r991589
```

#### Rationale

If compression is allowed in an SSH connection prior to authentication, vulnerabilities in the compression software could result in compromise of the system from an unauthenticated connection, potentially with root privileges.

#### Audit

Verify the SSH daemon performs compression after a user successfully authenticates with the following command:

```
$ sudo /usr/sbin/sshd -dd 2>&1 | awk '/filename/ {print $4}' | tr -d '\r' | tr '\n' ' ' | xargs sudo grep -iH '^\s*compression'

Compression delayed
```

If the "Compression" keyword is set to "yes", is missing, or the returned line is commented out, this is a finding.

#### Remediation

Configure the SSH daemon to not allow compression. Uncomment the "Compression" keyword in "/etc/ssh/sshd_config" on the system and set the value to "delayed" or "no":

```
Compression no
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

