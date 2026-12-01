# CIS Ubuntu Linux 24.04 LTS STIG Benchmark v1.0.0

[Back to index](../README.md)

## 1 STIG RULES

Canonical Ubuntu 24.04 LTS

Secure Technical Implementation Guide (STIG)

Version: 1 Release: 1 Benchmark

Date: 28 Jan 2025

CLASSIFICATION unclassified

**Note:** References to CIS Recommendations are from the CIS Ubuntu Linux 24.04 LTS Benchmark v1.0.0

<a id="rec-1-1"></a>

### 1.1 UBTU-24-90890 (Automated)

*PDF pages 19-20*

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must use cryptographic mechanisms to protect the integrity of audit tools.

```
GROUP ID: V-270831
RULE ID: SV-270831r1066982
```

#### Rationale

Protecting the integrity of the tools used for auditing purposes is a critical step toward ensuring the integrity of audit information. Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

It is not uncommon for attackers to replace the audit tools or inject code into the existing tools with the purpose of providing the capability to hide or erase system activity from the audit logs.

To address this risk, audit tools must be cryptographically signed in order to provide the capability to identify when the audit tools have been modified, manipulated, or replaced. An example is a checksum hash of the file or files.

#### Audit

Verify that Advanced Intrusion Detection Environment (AIDE) is properly configured to use cryptographic mechanisms to protect the integrity of audit tools by using the following command:

```
$ egrep '(\/sbin\/(audit|au))' /etc/aide/aide.conf

/sbin/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/autrace p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

If any of the lines do not appear as shown, are commented out, or are missing, this is a finding.

#### Remediation

Configure AIDE to protect the integrity of audit tools: Add or modify the following lines in the "/etc/aide/aide.conf" file:

```
# Audit Tools
/sbin/auditctl p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/auditd p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/ausearch p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/aureport p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/autrace p+i+n+u+g+s+b+acl+xattrs+sha512
/sbin/augenrules p+i+n+u+g+s+b+acl+xattrs+sha512
```

#### References

1. CIS Recommendation "Ensure cryptographic mechanisms are used to protect the integrity of audit tools"

#### Additional Information

CCI-001496 Implement cryptographic mechanisms to protect the integrity of audit tools.

- NIST SP 800-53 :: AU-9 (3)

- NIST SP 800-53 Revision 4 :: AU-9 (3)

- NIST SP 800-53 Revision 5 :: AU-9 (3)

- NIST SP 800-53A :: AU-9 (3).1

<a id="rec-1-2"></a>

### 1.2 UBTU-24-100010 (Automated)

*PDF pages 21-22*

> **Derived for automation** (not CIS text): packages remove: systemd-timesyncd; STIG UBTU-24-100010

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must not have the "systemd-timesyncd" package installed.

```
GROUP ID: V-270645
RULE ID: SV-270645r1068357
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Organizations must consider endpoints that may not have regular access to the authoritative time server (e.g., mobile, teleworking, and tactical endpoints).

#### Audit

Verify that the "systemd-timesyncd" package is not installed by using the following command:

```
$ dpkg -l | grep systemd-timesyncd
```

If the "systemd-timesyncd" package is installed, this is a finding.

#### Remediation

The "systemd-timesyncd" package will be uninstalled as part of the "chrony" package install. The remaining configuration files for "systemd-timesyncd" must be purged from the operating system:

```
$ sudo apt-get purge systemd-timesyncd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-3"></a>

### 1.3 UBTU-24-100020 (Automated)

*PDF pages 23-24*

> **Derived for automation** (not CIS text): packages remove: ntp; STIG UBTU-24-100020

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must not have the "ntp" package installed.

```
GROUP ID: V-270646
RULE ID: SV-270646r1068358
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Organizations must consider endpoints that may not have regular access to the authoritative time server (e.g., mobile, teleworking, and tactical endpoints).

#### Audit

Verify that the "ntp" package is not installed by using the following command:

```
$ dpkg -l | grep ntp
```

If the "ntp" package is installed, this is a finding.

#### Remediation

Uninstall the "ntp" package by using the following command:

```
$ sudo apt-get purge ntp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-4"></a>

### 1.4 UBTU-24-100030 (Automated)

*PDF pages 25-26*

> **Derived for automation** (not CIS text): packages remove: telnetd; STIG UBTU-24-100030

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must not have the "telnet" package installed.

```
GROUP ID: V-270647
RULE ID: SV-270647r1066430
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities are often overlooked and therefore, may remain unsecure. They increase the risk to the platform by providing additional attack vectors.

Telnet is a client/server application protocol that provides an unencrypted remote access service, which does not provide for the confidentiality and integrity of user passwords or the remote session. If users were allowed to login to a system using Telnet, the privileged user passwords and communications could be compromised.

Removing the "telnetd" package decreases the risk of accidental or intentional activation of the Telnet service.

#### Audit

Verify that the "telnetd" package is not installed on the operating system by using the following command:

```
$ dpkg -l | grep telnetd
```

If the "telnetd" package is installed, this is a finding.

#### Remediation

Remove the "telnetd" package by using the following command:

```
$ sudo apt-get remove telnetd
```

#### References

1. CIS Recommendation "Ensure telnetd is not installed"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

CCI-000197 For password-based authentication, transmit passwords only cryptographically-protected channels.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 5 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-5"></a>

### 1.5 UBTU-24-100040 (Automated)

*PDF pages 27-28*

> **Derived for automation** (not CIS text): packages remove: rsh-server; STIG UBTU-24-100040

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must not have the "rsh-server" package installed.

```
GROUP ID: V-270648
RULE ID: SV-270648r1066433
```

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Remote Shell (RSH) is a client/server application protocol that provides an unencrypted remote access service, which does not provide for the confidentiality and integrity of user passwords or the remote session. If users were allowed to login to a system using RSH, the privileged user passwords and communications could be compromised.

Removing the "rsh-server" package decreases the risk of accidental or intentional activation of the RSH service.

#### Audit

Verify the "rsh-server" package is not installed by using the following command:

```
$ dpkg -l | grep rsh-server
```

If the "rsh-server" package is installed, this is a finding.

#### Remediation

Remove the "rsh-server" package by using the following command:

```
$ sudo apt-get remove rsh-server
```

#### References

1. CIS Recommendation "Ensure rsh-server is not installed"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

CCI-000381 Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 a

- NIST SP 800-53 Revision 5 :: CM-7 a

- NIST SP 800-53A :: CM-7.1 (ii)

<a id="rec-1-6"></a>

### 1.6 UBTU-24-100100 (Automated)

*PDF pages 29-30*

> **Derived for automation** (not CIS text): packages install: aide; STIG UBTU-24-100100

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must use a file integrity tool to verify correct operation of all security functions.

```
GROUP ID: V-270649
RULE ID: SV-270649r1067136
```

#### Rationale

Without verification of the security functions, security functions may not operate correctly and the failure may go unnoticed. Security function is defined as the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Security functionality includes, but is not limited to, establishing system accounts, configuring access authorizations (i.e., permissions, privileges), setting events to be audited, and setting intrusion detection parameters.

This requirement applies to the operating system performing security function verification/testing and/or systems and environments that require this functionality.

#### Audit

Verify that Advanced Intrusion Detection Environment (AIDE) is installed by using the following command:

```
$ dpkg -l | grep aide

ii     aide     0.18.6-2build2   amd64     Advanced Intrusion Detection Environment - dynamic binary
```

If AIDE is not installed, ask the system administrator how file integrity checks are performed on the system. If there is no application installed to perform integrity checks, this is a finding.

#### Remediation

Install the "aide" package:

```
$ sudo apt install aide
```

#### References

1. CIS Recommendation "Ensure AIDE is installed"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

CCI-002696 Verify correct operation of organization-defined security functions.

- NIST SP 800-53 Revision 4 :: SI-6 a

- NIST SP 800-53 Revision 5 :: SI-6 a

<a id="rec-1-7"></a>

### 1.7 UBTU-24-100110 (Manual)

*PDF pages 31-32*

> **Derived for automation** (not CIS text): STIG UBTU-24-100110

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure AIDE to perform file integrity checking on the file system.

```
GROUP ID: V-270650
RULE ID: SV-270650r1066439
```

#### Rationale

Without verification of the security functions, security functions may not operate correctly and the failure may go unnoticed. Security function is defined as the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Security functionality includes, but is not limited to, establishing system accounts, configuring access authorizations (i.e., permissions, privileges), setting events to be audited, and setting intrusion detection parameters.

This requirement applies to the operating system performing security function verification/testing and/or systems and environments that require this functionality.

#### Audit

Verify that Advanced Intrusion Detection Environment (AIDE) is configured and operating correctly by using the following command (this will take a few minutes): Note: If AIDE is not installed, this requirement is not applicable.

```
$ sudo aide -c /etc/aide/aide.conf --check
```

Example output:

```
Start timestamp: 2024-04-01 04:20:00 +1300 (AIDE 0.17.4)
AIDE found differences between database and filesystem!!
Ignored e2fs attributes: EIh
...
```

If AIDE is being used to perform file integrity checks but the command fails, this is a finding.

#### Remediation

Initialize AIDE (this will take a few minutes):

```
$ sudo aideinit

Running aide --init..
```

The new database will need to be renamed to be read by AIDE:

```
$ sudo cp -p /var/lib/aide/aide.db.new /var/lib/aide/aide.db
```

Perform a manual check:

```
$ sudo aide -c /etc/aide/aide.conf --check
```

Example output:

```
...
Start timestamp: 2024-10-30 14:22:38 -0400 (AIDE 0.18.6)
AIDE found differences between database and filesystem!!
...

Done.
```

#### References

1. CIS Recommendation "Ensure AIDE is installed"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

CCI-002696 Verify correct operation of organization-defined security functions.

- NIST SP 800-53 Revision 4 :: SI-6 a

- NIST SP 800-53 Revision 5 :: SI-6 a

<a id="rec-1-8"></a>

### 1.8 UBTU-24-100120 (Manual)

*PDF pages 33-35*

> **Derived for automation** (not CIS text): STIG UBTU-24-100120

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that the script that runs each 30 days or less to check file integrity is the default.

```
GROUP ID: V-270651
RULE ID: SV-270651r1068395
```

#### Rationale

Without verification of the security functions, security functions may not operate correctly and the failure may go unnoticed. Security function is defined as the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Security functionality includes, but is not limited to, establishing system accounts, configuring access authorizations (i.e., permissions, privileges), setting events to be audited, and setting intrusion detection parameters.

Notifications provided by information systems include, for example, electronic alerts to system administrators, messages to local computer consoles, and/or hardware indications, such as lights.

This requirement applies to the operating system performing security function verification/testing and/or systems and environments that require this functionality.

#### Audit

Note: If AIDE is not installed, this finding is not applicable.

Check the AIDE configuration file integrity installed on the system (the default configuration file is located at /etc/aide/aide.conf or in /etc/aide/aide.conf.d/) with the following command:

```
$ sudo sha256sum /etc/aide/aide.conf

f3bbea2552f2c5b475627850d8a5fba1659df6466986d5a18948d9821ecbe491 /etc/aide/aide.conf
```

Download the original aide-common package in the /tmp directory:

```
$ cd /tmp; apt download aide-common
```

Generate the checksum from the aide.conf file in the downloaded .deb package:

```
$ sudo dpkg-deb --fsys-tarfile /tmp/aide-common_0.18.6-2build2_all.deb | tar -xO ./usr/share/aide/config/aide/aide.conf | sha256sum

f3bbea2552f2c5b475627850d8a5fba1659df6466986d5a18948d9821ecbe491  -
```

If the checksums of the system file (/etc/aide/aide.conf) and the extracted file do not match, this is a finding.

To verify the frequency of the file integrity checks, inspect the contents of the scheduled jobs as follows:

Checking scheduled cron jobs:

```
$ grep -r aide /etc/cron* /etc/crontab

/etc/cron.daily/dailyaidecheck:SCRIPT="/usr/share/aide/bin/dailyaidecheck"
```

Checking the systemd timer (this will show when the next scheduled run occurs and the last time the AIDE check was triggered):

```
$ sudo systemctl list-timers | grep aide

Thu 2024-10-31 02:01:58 EDT           10h Wed 2024-10-30 13:47:41 EDT - dailyaidecheck.timer           dailyaidecheck.service
```

The contents of these files can be inspected with the following commands:

```
$ sudo systemctl cat dailyaidecheck.timer
$ sudo systemctl cat dailyaidecheck.service
```

If there is no AIDE script file in the cron directories or in the systemd timer, this is a finding.

#### Remediation

The cron file for AIDE is fairly complex as it creates the report. This file is installed with the "aide-common" package, and the default can be restored by copying it from the package: Download the original package to the /tmp dir:

```
$ cd /tmp; apt download aide-common
```

Extract the aide script to its original place:

```
$ dpkg-deb --fsys-tarfile /tmp/aide-common_*.deb | sudo tar -x --wildcards ./usr/share/aide/config/cron.daily/dailyaidecheck* -C /
```

Copy it to the cron.daily directory:

```
$  sudo cp -f /usr/share/aide/config/cron.daily/aide /etc/cron.daily/dailyaidecheck*
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-002699 Perform verification of the correct operation of organization-defined security functions: when the system is in an organization-defined transitional state; upon command by a user with appropriate privileges; and/or on an organization-defined frequency.

- NIST SP 800-53 Revision 4 :: SI-6 b

- NIST SP 800-53 Revision 5 :: SI-6 b

<a id="rec-1-9"></a>

### 1.9 UBTU-24-100130 (Automated)

*PDF pages 36-37*

> **Derived for automation** (not CIS text): STIG UBTU-24-100130

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must notify designated personnel if baseline configurations are changed in an unauthorized manner. The file integrity tool must notify the system administrator when changes to the baseline configuration or anomalies in the operation of any security functions are discovered.

```
GROUP ID: V-270652
RULE ID: SV-270652r1067138
```

#### Rationale

Unauthorized changes to the baseline configuration could make the system vulnerable to various attacks or allow unauthorized access to the operating system. Changes to operating system configurations can have unintended side effects, some of which may be relevant to security.

Detecting such changes and providing an automated response can help avoid unintended, negative consequences that could ultimately affect the security state of the operating system. The operating system's IMO/ISSO and SAs must be notified via email and/or monitoring system trap when there is an unauthorized modification of a configuration item.

Satisfies: SRG-OS-000363-GPOS-00150, SRG-OS-000447-GPOS-00201

#### Audit

Verify that Advanced Intrusion Detection Environment (AIDE) notifies the system administrator when anomalies in the operation of any security functions are discovered by using the following command:

```
$ grep SILENTREPORTS /etc/default/aide

SILENTREPORTS=no
```

If "SILENTREPORTS" is set to "yes", is commented out, or is missing, this is a finding.

#### Remediation

Configure AIDE to notify designated personnel if baseline configurations are changed in an unauthorized manner. Add or modify the following line in the "/etc/default/aide" file:

```
SILENTREPORTS=no
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.14 Log Sensitive Data Access<br>Log sensitive data access, including modification and disposal. |  |  | ● |
| v7 | 14.9 Enforce Detail Logging for Access or Changes to Sensitive Data<br>Enforce detailed audit logging for access to sensitive data or changes to sensitive data (utilizing tools such as File Integrity Monitoring or Security Information and Event Monitoring). |  |  | ● |

#### Additional Information

CCI-001744 Implement organization-defined security responses automatically if baseline configurations are changed in an unauthorized manner.

1. NIST SP 800-53 Revision 4 :: CM-3 (5)

2. NIST SP 800-53 Revision 5 :: CM-3 (5)

CCI-002702 Shut the system down, restart the system, and/or initiate organization-defined alternative action(s) when anomalies in the operation of the organization-defined security functions are discovered.

- NIST SP 800-53 Revision 4 :: SI-6 d

- NIST SP 800-53 Revision 5 :: SI-6 d

<a id="rec-1-10"></a>

### 1.10 UBTU-24-100200 (Automated)

*PDF pages 38-39*

> **Derived for automation** (not CIS text): packages install: rsyslog; systemctl is-enabled: rsyslog.service; systemctl is-active: rsyslog.service; systemctl enable: rsyslog.service; STIG UBTU-24-100200

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured to preserve log records from failure events.

```
GROUP ID: V-270653
RULE ID: SV-270653r1067141
```

#### Rationale

Failure to a known state can address safety or security in accordance with the mission/business needs of the organization. Failure to a known secure state helps prevent a loss of confidentiality, integrity, or availability in the event of a failure of the information system or a component of the system.

Preserving operating system state information helps to facilitate operating system restart and return to the operational mode of the organization with least disruption to mission/business processes.

#### Audit

Verify the log service is installed properly by using the following command:

```
$ dpkg -l | grep rsyslog

ii     rsyslog     8.2312.0-3ubuntu9     amd64     reliable system and kernel logging daemon
```

If the "rsyslog" package is not installed, this is a finding. Check that the log service is enabled and active by using the following commands:

```
$ systemctl is-enabled rsyslog.service

enabled
$ systemctl is-active rsyslog.service

active
```

If "rsyslog.service" is not enabled and active, this is a finding.

#### Remediation

Install the log service by using the following command:

```
$ sudo apt-get install rsyslog
```

Enable and activate the log service by using the following command:

```
$ sudo systemctl enable rsyslog.service --now
```

#### References

1. CIS Recommendations "Ensure rsyslog is installed" & "Ensure rsyslog service is enabled and active"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

CCI-001665 Preserve organization-defined system state information in the event of a system failure.

- NIST SP 800-53 :: SC-24

- NIST SP 800-53 Revision 4 :: SC-24

- NIST SP 800-53 Revision 5 :: SC-24

- NIST SP 800-53A :: SC-24.1 (v)

<a id="rec-1-11"></a>

### 1.11 UBTU-24-100300 (Automated)

*PDF pages 40-41*

> **Derived for automation** (not CIS text): packages install: ufw; STIG UBTU-24-100300

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have an application firewall installed in order to control remote access methods.

```
GROUP ID: V-270654
RULE ID: SV-270654r1067143
```

#### Rationale

Remote access services, such as those providing remote access to network devices and information systems, which lack automated control capabilities, increase risk and make remote user access management difficult at best.

Remote access is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

The operating system functionality (e.g., RDP) must be capable of taking enforcement action if the audit reveals unauthorized activity. Automated control of remote access sessions allows organizations to ensure ongoing compliance with remote access policies by enforcing connection rules of remote access applications on a variety of information system components (e.g., servers, workstations, notebook computers, smartphones, and tablets).

#### Audit

Verify that the Uncomplicated Firewall is installed by using the following command:

```
$ dpkg -l | grep ufw

ii     ufw     0.36.2-6     all     program for managing a Netfilter firewall
```

If the "ufw" package is not installed, ask the system administrator if another application firewall is installed. If no application firewall is installed, this is a finding.

#### Remediation

Install the Uncomplicated Firewall by using the following command:

```
$ sudo apt install -y ufw
```

#### References

1. CIS Recommendation "Ensure ufw is installed"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

CCI-002314 Employ automated mechanisms to control remote access methods.

- NIST SP 800-53 Revision 4 :: AC-17 (1)

- NIST SP 800-53 Revision 5 :: AC-17 (1)v

<a id="rec-1-12"></a>

### 1.12 UBTU-24-100310 (Automated)

*PDF pages 42-43*

> **Derived for automation** (not CIS text): STIG UBTU-24-100310

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enable and run the Uncomplicated Firewall (ufw).

```
GROUP ID: V-270655
RULE ID: SV-270655r1067145
```

#### Rationale

Remote access services, such as those providing remote access to network devices and information systems, which lack automated control capabilities, increase risk and make remote user access management difficult at best.

Remote access is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

The operating system functionality (e.g., RDP) must be capable of taking enforcement action if the audit reveals unauthorized activity. Automated control of remote access sessions allows organizations to ensure ongoing compliance with remote access policies by enforcing connection rules of remote access applications on a variety of information system components (e.g., servers, workstations, notebook computers, smartphones, and tablets).

#### Audit

Verify the ufw is enabled on the system with the following command:

```
$ sudo ufw status

Status: active
```

If the above command returns the status as "inactive" or any type of error, this is a finding.

#### Remediation

Enable the ufw by using the following command:

```
$ sudo ufw enable
```

#### References

1. CIS Recommendation "Ensure ufw service is enabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

CCI-002314 Employ automated mechanisms to control remote access methods.

- NIST SP 800-53 Revision 4 :: AC-17 (1)

- NIST SP 800-53 Revision 5 :: AC-17 (1)

<a id="rec-1-13"></a>

### 1.13 UBTU-24-100400 (Automated)

*PDF pages 44-49*

> **Derived for automation** (not CIS text): packages install: auditd; STIG UBTU-24-100400

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have the "auditd" package installed.

```
GROUP ID: V-270656
RULE ID: SV-270656r1067148
```

#### Rationale

Without establishing the when, where, type, source, and outcome of events that occurred, it would be difficult to establish, correlate, and investigate the events leading up to an outage or attack.

Without the capability to generate audit records, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit record content that may be necessary to satisfy this requirement includes, for example, time stamps, source and destination addresses, user/process identifiers, event descriptions, success/fail indications, filenames involved, and access control or flow control rules invoked.

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

Successful incident response and auditing relies on timely, accurate system information and analysis in order to allow the organization to identify and respond to potential incidents in a proficient manner. If the operating system does not provide the ability to centrally review the operating system logs, forensic analysis is negatively impacted.

Associating event types with detected events in the operating system audit logs provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured operating system.

Satisfies: SRG-OS-000365-GPOS-00152, SRG-OS-000337-GPOS-00129, SRG-OS-000062-GPOS-00031, SRG-OS-000475-GPOS-00220, SRG-OS-000042-GPOS-00020, SRG-OS-000042-GPOS-00021, SRG-OS-000037-GPOS-00015, SRG-OS-000038-GPOS-00016, SRG-OS-000039-GPOS-00017, SRG-OS-000040-GPOS-00018, SRG-OS-000041-GPOS-00019, SRG-OS-000051-GPOS-00024, SRG-OS-000054-GPOS-00025, SRG-OS-000122-GPOS-00063, SRG-OS-000348-GPOS-00136, SRG-OS-000349-GPOS-00137, SRG-OS-000350-GPOS-00138, SRG-OS-000351-GPOS-00139, SRG-OS-000352-GPOS-00140, SRG-OS-000353-GPOS-00141, SRG-OS-000354-GPOS-00142

#### Audit

Verify the "auditd" package is installed by using the following command:

```
$ dpkg -l | grep auditd

ii     libauditd     1:3.0.7-1build1     amd64     User space tools for security auditing
```

If the "auditd" package is not installed, this is a finding.

#### Remediation

Install the "auditd" package by using the following command:

```
$ sudo apt-get install auditd
```

#### References

1. CIS Recommendation "Ensure auditd packages are installed"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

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

- NIST SP 800-53A :: AU-3.1 CCI-000133 Ensure that audit records containing information that establishes the source of the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 d

- NIST SP 800-53A :: AU-3.1

- 

CCI-000134 Ensure that audit records containing information that establishes the outcome of the event.

- NIST SP 800-53 :: AU-3

- NIST SP 800-53 Revision 4 :: AU-3

- NIST SP 800-53 Revision 5 :: AU-3 e

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

- 

CCI-000154 Provide the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 :: AU-6 (4)

- NIST SP 800-53 Revision 4 :: AU-6 (4)

- NIST SP 800-53 Revision 5 :: AU-6 (4)

- NIST SP 800-53A :: AU-6 (4).1

- 

CCI-000158 Provide the capability to process, sort, and search audit records for events of interest based on organization-defined audit fields within audit records.

- NIST SP 800-53 :: AU-7 (1)

- NIST SP 800-53 Revision 4 :: AU-7 (1)

- NIST SP 800-53 Revision 5 :: AU-7 (1)

- NIST SP 800-53A :: AU-7 (1).1 CCI-000169 Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a. on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a

- NIST SP 800-53 Revision 4 :: AU-12 a

- NIST SP 800-53 Revision 5 :: AU-12 a

- NIST SP 800-53A :: AU-12.1 (ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

- 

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

CCI-001914 Provide the capability for organization-defined individuals or roles to change the logging to be performed on organization-defined system components based on organization-defined selectable event criteria within organization-defined time thresholds.

- NIST SP 800-53 Revision 4 :: AU-12 (3)

- NIST SP 800-53 Revision 5 :: AU-12 (3)

CCI-001814 The Information system supports auditing of the enforcement actions.

- NIST SP 800-53 Revision 4 :: CM-5 (1)

<a id="rec-1-14"></a>

### 1.14 UBTU-24-100410 (Automated)

*PDF pages 50-55*

> **Derived for automation** (not CIS text): systemctl is-enabled: auditd.service; systemctl is-active: auditd.service; systemctl enable: auditd.service; STIG UBTU-24-100410

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must produce audit records and reports containing information to establish when, where, what type, the source, and the outcome for all DOD-defined auditable events and actions in near real time.

```
GROUP ID: V-270657
RULE ID: SV-270657r1066460
```

#### Rationale

Without establishing the when, where, type, source, and outcome of events that occurred, it would be difficult to establish, correlate, and investigate the events leading up to an outage or attack.

Without the capability to generate audit records, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit record content that may be necessary to satisfy this requirement includes, for example, time stamps, source and destination addresses, user/process identifiers, event descriptions, success/fail indications, filenames involved, and access control or flow control rules invoked.

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

Successful incident response and auditing relies on timely, accurate system information and analysis to allow the organization to identify and respond to potential incidents in a proficient manner. If the operating system does not provide the ability to centrally review the operating system logs, forensic analysis is negatively impacted.

Associating event types with detected events in the operating system audit logs provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured operating system.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000038-GPOS-00016, SRG-OS-000039-GPOS-00017, SRG-OS-000040-GPOS-00018, SRG-OS-000041-GPOS-00019, SRG-OS-000042-GPOS-00020, SRG-OS-000042-GPOS-00021, SRG-OS-000051-GPOS-00024, SRG-OS-000054-GPOS-00025, SRG-OS-000062-GPOS-00031, SRG-OS-000122-GPOS-00063, SRG-OS-000337-GPOS-00129, SRG-OS-000348-GPOS-00136, SRG-OS-000349-GPOS-00137, SRG-OS-000350-GPOS-00138, SRG-OS-000351-GPOS-00139, SRG-OS-000352-GPOS-00140, SRG-OS-000353-GPOS-00141, SRG-OS-000354-GPOS-00142, SRG-OS-000365-GPOS-00152, SRG-OS-000475-GPOS-00220

#### Audit

Verify the "auditd.service" is enabled and active by using the following commands:

```
$ systemctl is-enabled auditd.service

enabled
$ systemctl is-active auditd.service

active
```

If the "auditd.service" is not enabled and active, this is a finding.

#### Remediation

Verify the "auditd.service" is enabled and active by using the following commands:

```
$ systemctl is-enabled auditd.service

enabled
$ systemctl is-active auditd.service

active
```

If the "auditd.service" is not enabled and active, this is a finding. Enable and start the "auditd.service" by using the following command:

```
$ sudo systemctl enable auditd.service --now
```

#### References

1. CIS Recommendation "Ensure auditd service is enabled and active"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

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

- NIST SP 800-53A :: AU-3.1 CCI-000132 Ensure that audit records containing information that establishes where the event occurred.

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

- NIST SP 800-53A :: AU-3.1

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)

- NIST SP 800-53 Revision 4 :: AU-3 (1)

- NIST SP 800-53 Revision 5 :: AU-3 (1)

- NIST SP 800-53A :: AU-3 (1).1 (ii)

- 

CCI-000154 Provide the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 :: AU-6 (4)

- NIST SP 800-53 Revision 4 :: AU-6 (4)

- NIST SP 800-53 Revision 5 :: AU-6 (4)

- NIST SP 800-53A :: AU-6 (4).1 CCI-000158 Provide the capability to process, sort, and search audit records for events of interest based on organization-defined audit fields within audit records.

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

- NIST SP 800-53A :: AU-12.1 (iv)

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

CCI-001914 Provide the capability for organization-defined individuals or roles to change the logging to be performed on organization-defined system components based on organization-defined selectable event criteria within organization-defined time thresholds.

- NIST SP 800-53 Revision 4 :: AU-12 (3)

- NIST SP 800-53 Revision 5 :: AU-12 (3)

CCI-001814 The Information system supports auditing of the enforcement actions.

- NIST SP 800-53 Revision 4 :: CM-5 (1)

<a id="rec-1-15"></a>

### 1.15 UBTU-24-100450 (Automated)

*PDF pages 56-57*

> **Derived for automation** (not CIS text): packages install: audispd-plugins; systemctl restart: auditd.service; STIG UBTU-24-100450

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system audit event multiplexor must be configured to offload audit logs onto a different system from the system being audited.

```
GROUP ID: V-270658
RULE ID: SV-270658r1067151
```

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Offloading is a common process in information systems with limited audit storage capacity.

The auditd service does not include the ability to send audit records to a centralized server for management directly. However, it can use a plug-in for audit event multiplexor to pass audit records to a remote server.

Satisfies: SRG-OS-000342-GPOS-00133, SRG-OS-000479-GPOS-00224

#### Audit

Verify the audit event multiplexor is configured to offload audit records to a different system from the system being audited. Check if the "audispd-plugins" package is installed:

```
$ dpkg -l | grep audispd-plugins

ii     audispd-plugins     1:3.1.2-2.1build1.1     amd64     Plugins for the audit event dispatcher
```

If the "audispd-plugins" package is not installed, this is a finding. Check that the records are being offloaded to a remote server by using the following command:

```
$ sudo grep -i active /etc/audit/plugins.d/au-remote.conf

active = yes
```

If "active" is not set to "yes", or the line is commented out, or is missing, this is a finding. Check that audisp-remote plugin is configured to send audit logs to a different system:

```
$ sudo grep -i ^remote_server /etc/audit/audisp-remote.conf
```

```
remote_server = 192.168.122.126
```

If the "remote_server" parameter is not set, is set with a local IP address, or is set with an invalid IP address, this is a finding.

#### Remediation

Configure the audit event multiplexor to offload audit records to a different system from the system being audited. Install the "audisp-plugins" package by using the following command:

```
$ sudo apt-get install audispd-plugins
```

Set the audisp-remote plugin as active by editing the "/etc/audit/plugins.d/au-remote.conf" file:

```
$ sudo sed -i -E 's/active\s*=\s*no/active = yes/' /etc/audit/plugins.d/au-remote.conf
```

Set the IP address of the remote system by editing the "/etc/audit/audisp-remote.conf" file:

```
$ sudo sed -i -E 's/(remote_server\s*=).*/\1 <remote_server_ip_address>/' /etc/audit/audisp-remote.conf
```

Restart the "auditd.service" for the changes to take effect:

```
$ sudo systemctl restart auditd.service
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-16"></a>

### 1.16 UBTU-24-100500 (Automated)

*PDF pages 58-59*

> **Derived for automation** (not CIS text): packages install: apparmor; STIG UBTU-24-100500

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have the "apparmor" package installed.

```
GROUP ID: V-270659
RULE ID: SV-270659r1066466
```

#### Rationale

Control of program execution is a mechanism used to prevent execution of unauthorized programs. Some operating systems may provide a capability that runs counter to the mission or provides users with functionality that exceeds mission requirements. This includes functions and services installed at the operating system level.

Some of the programs, installed by default, may be harmful or may not be necessary to support essential organizational operations (e.g., key missions, functions). Removal of executable programs is not always possible; therefore, establishing a method of preventing program execution is critical to maintaining a secure system baseline.

Methods for complying with this requirement include restricting execution of programs in certain environments, while preventing execution in other environments; or limiting execution of certain program functionality based on organization-defined criteria (e.g., privileges, subnets, sandboxed environments, or roles).

Satisfies: SRG-OS-000312-GPOS-00124, SRG-OS-000368-GPOS-00154, SRG-OS-000370-GPOS-00155

#### Audit

Verify the operating system has the "apparmor" package installed by using the following command:

```
$ dpkg -l | grep apparmor

ii  apparmor                                4.0.1really4.0.1-0ubuntu0.24.04.3 amd64        user-space parser utility for AppArmor
ii  libapparmor1:amd64                      4.0.1really4.0.1-0ubuntu0.24.04.3 amd64        changehat AppArmor library
```

If the "apparmor" package is not installed, this is a finding.

#### Remediation

Install the "appArmor" package by using the following command:

```
$ sudo apt-get install apparmor
```

#### References

1. CIS Recommendation "Ensure AppArmor is installed"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

CCI-001774 Employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs on the system.

- NIST SP 800-53 Revision 4 :: CM-7 (5) (b)

- NIST SP 800-53 Revision 5 :: CM-7 (5) (b)

CCI-002165 Enforce organization-defined discretionary access control policies over defined subjects and objects.

- NIST SP 800-53 Revision 4 :: AC-3 (4)

- NIST SP 800-53 Revision 5 :: AC-3 (4)

<a id="rec-1-17"></a>

### 1.17 UBTU-24-100510 (Automated)

*PDF pages 60-62*

> **Derived for automation** (not CIS text): systemctl is-enabled: apparmor.service; systemctl is-active: apparmor.service; systemctl enable: apparmor.service; STIG UBTU-24-100510

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured to use AppArmor.

```
GROUP ID: V-270660
RULE ID: SV-270660r1066469
```

#### Rationale

Control of program execution is a mechanism used to prevent execution of unauthorized programs. Some operating systems may provide a capability that runs counter to the mission or provides users with functionality that exceeds mission requirements. This includes functions and services installed at the operating system level.

Some of the programs, installed by default, may be harmful or may not be necessary to support essential organizational operations (e.g., key missions, functions). Removal of executable programs is not always possible; therefore, establishing a method of preventing program execution is critical to maintaining a secure system baseline.

Methods for complying with this requirement include restricting execution of programs in certain environments, while preventing execution in other environments; or limiting execution of certain program functionality based on organization-defined criteria (e.g., privileges, subnets, sandboxed environments, or roles).

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000370-GPOS-00155, SRG-OS-000324-GPOS-00125

#### Audit

Verify the operating system AppArmor is active by using the following commands:

```
$ systemctl is-enabled apparmor.service

enabled

$ systemctl is-active apparmor.service

active
```

If "apparmor.service" is not enabled and active, this is a finding.

#### Remediation

Enable and start "apparmor.service" by using the following command:

```
$ sudo systemctl enable apparmor.service --now
```

Note: AppArmor must have properly configured profiles for applications and home directories. All configurations will be based on the actual system setup and organization and normally are on a per role basis. See the AppArmor documentation for more information on configuring profiles.

#### References

1. CIS Recommendations "Ensure AppArmor is installed, enabled, and active" & "Ensure all AppArmor Profiles are enforcing"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.8 Define and Maintain Role-Based Access Control<br>Define and maintain role-based access control, through determining and documenting the access rights necessary for each role within the enterprise to successfully carry out its assigned duties. Perform access control reviews of enterprise assets to validate that all privileges are authorized, on a recurring schedule at a minimum annually, or more frequently. |  |  | ● |
| v7 | 14.7 Enforce Access Control to Data through Automated Tools<br>Use an automated tool, such as host-based Data Loss Prevention, to enforce access controls to data even when data is copied off a system. |  |  | ● |

#### Additional Information

CCI-001764 Prevent program execution in accordance with organization-defined policies, rules of behavior, and/or access agreements regarding software program usage and restrictions; rules authorizing the terms and conditions of software program usage.

- NIST SP 800-53 Revision 4 :: CM-7 (2)

- NIST SP 800-53 Revision 5 :: CM-7 (2)

CCI-001774 Employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs on the system.

- NIST SP 800-53 Revision 4 :: CM-7 (5) (b)

- NIST SP 800-53 Revision 5 :: CM-7 (5) (b)

CCI-002235 Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)

- NIST SP 800-53 Revision 5 :: AC-6 (10)

<a id="rec-1-18"></a>

### 1.18 UBTU-24-100600 (Automated)

*PDF pages 63-63*

> **Derived for automation** (not CIS text): packages install: libpam-pwquality; STIG UBTU-24-100600

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have the "libpam-pwquality" package installed.

```
GROUP ID: V-270661
RULE ID: SV-270661r1067175
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. "pwquality" enforces complex password construction configuration and has the ability to limit brute-force attacks on the system.

#### Audit

Verify the operating system has the "libpam-pwquality" package installed with the following command:

```
$ dpkg -l | grep libpam-pwquality

ii     libpam-pwquality:amd64     1.4.5-3build1     amd64     PAM module to check password strength
```

If "libpam-pwquality" is not installed, this is a finding.

#### Remediation

Install the "pam_pwquality" package by using the following command:

```
$ sudo apt install -y libpam-pwquality
```

#### References

1. CIS Recommendation "Ensure libpam-pwquality is installed"

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-19"></a>

### 1.19 UBTU-24-100650 (Automated)

*PDF pages 64-66*

> **Derived for automation** (not CIS text): packages install: sssd libpam-sss libnss-sss; STIG UBTU-24-100650

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have the "SSSD" package installed.

```
GROUP ID: V-270662
RULE ID: SV-270662r1067156
```

#### Rationale

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased.

Multifactor authentication requires using two or more factors to achieve authentication.

Factors include:

1. Something a user knows (e.g., password/PIN);

2. Something a user has (e.g., cryptographic identification device, token); and

3. Something a user is (e.g., biometric).

A privileged account is defined as an information system account with authorizations of a privileged user.

Network access is defined as access to an information system by a user (or a process acting on behalf of a user) communicating through a network (e.g., local area network, wide area network, or the internet).

The DOD common access card (CAC) with DOD-approved PKI is an example of multifactor authentication.

Satisfies: SRG-OS-000705-GPOS-00150, SRG-OS-000105-GPOS-00052, SRG-OS-000106-GPOS-00053, SRG-OS-000107-GPOS-00054, SRG-OS-000108-GPOS-00055, SRG-OS-000375-GPOS-00160

#### Audit

Verify the operating system has the packages required for multifactor authentication installed with the following command:

```
$ dpkg -l | grep sssd

ii  sssd     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- metapackage
ii  sssd-ad     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- Active Directory back end
ii  sssd-ad-common     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- PAC responder
ii  sssd-common     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- common files
ii  sssd-ipa     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- IPA back end
ii  sssd-krb5     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- Kerberos back end
ii  sssd-krb5-common     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- Kerberos helpers
ii  sssd-ldap     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- LDAP back end
ii  sssd-proxy     2.9.4-1.1ubuntu6.1     amd64     System Security Services Daemon -- proxy back end
```

If the "sssd" package is not installed, this is a finding. The additional sssd components listed by the command may differ from configuration to configuration. Ensure that "libpam-sss" (the PAM integration module for SSSD) is installed with the following command:

```
$ dpkg -l | grep libpam-sss
i  libpam-sss:amd64     2.9.4-1.1ubuntu6.1     amd64     Pam module for the System Security Services Daemon
```

Ensure that "libnss-sss" (the NSS module for retrieving user and group information) is installed with the following command:

```
$ dpkg -l | grep libnss-sss
ii  libnss-sss:amd64     2.9.4-1.1ubuntu6.1      amd64     Nss library for the System Security Services Daemon
```

#### Remediation

Install the sssd.service and the required pam packages with the following commands:

```
$ sudo apt install -y sssd
$ sudo apt install -y libpam-sss
$ sudo apt install -y libnss-sss
```

#### Additional Information

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-004047 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that the device meets organization-defined strength of mechanism requirements.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (b)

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

<a id="rec-1-20"></a>

### 1.20 UBTU-24-100660 (Automated)

*PDF pages 67-68*

> **Derived for automation** (not CIS text): systemctl is-enabled: sssd; systemctl is-active: sssd; systemctl enable: sssd.service; systemctl start: sssd.service; STIG UBTU-24-100660

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must use the "SSSD" package for multifactor authentication services.

```
GROUP ID: V-270663
RULE ID: SV-270663r1066478
```

#### Rationale

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased.

Multifactor authentication requires using two or more factors to achieve authentication.

Factors include:

1. Something a user knows (e.g., password/PIN);

2. Something a user has (e.g., cryptographic identification device, token); and

3. Something a user is (e.g., biometric).

A privileged account is defined as an information system account with authorizations of a privileged user.

Network access is defined as access to an information system by a user (or a process acting on behalf of a user) communicating through a network (e.g., local area network, wide area network, or the internet).

The DOD common access card (CAC) with DOD-approved PKI is an example of multifactor authentication.

Satisfies: SRG-OS-000705-GPOS-00150, SRG-OS-000105-GPOS-00052, SRG-OS-000106-GPOS-00053, SRG-OS-000107-GPOS-00054, SRG-OS-000108-GPOS-00055, SRG-OS-000375-GPOS-00160

#### Audit

Verify the "sssd.service" is enabled and active with the following commands:

```
$ sudo systemctl is-enabled sssd

enabled
$ sudo systemctl is-active sssd
```

```
active
```

If "sssd.service" is not active or enabled, this is a finding.

#### Remediation

Enable the "sssd.service to start automatically on reboot with the following command:

```
$ sudo systemctl enable sssd.service
```

ensure the "sssd" service is running

```
$ sudo systemctl start sssd.service
```

#### Additional Information

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-004047 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that the device meets organization-defined strength of mechanism requirements.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (b)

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

<a id="rec-1-21"></a>

### 1.21 UBTU-24-100700 (Automated)

*PDF pages 69-70*

> **Derived for automation** (not CIS text): packages install: chrony; STIG UBTU-24-100700

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must have the "chrony" package installed.

```
GROUP ID: V-270664
RULE ID: SV-270664r1068359
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Organizations must consider endpoints that may not have regular access to the authoritative time server (e.g., mobile, teleworking, and tactical endpoints).

#### Audit

Verify the "chrony" package is installed using the following command:

```
$ dpkg -l | grep chrony

ii     chrony     4.5-1ubuntu4.1     amd64     Versatile implementation of the Network Time Protocol
```

If the "chrony" package is not installed, this is a finding.

#### Remediation

Install the "chrony" network time protocol package using the following command:

```
$ sudo apt install -y chrony
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-22"></a>

### 1.22 UBTU-24-100800 (Automated)

*PDF pages 71-72*

> **Derived for automation** (not CIS text): packages install: ssh; STIG UBTU-24-100800

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must have SSH installed.

```
GROUP ID: V-270665
RULE ID: SV-270665r1067133
```

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000425-GPOS-00189, SRG-OS-000426-GPOS-00190

#### Audit

Verify the SSH package is installed by using the following command:

```
$ sudo dpkg -l | grep openssh

ii     openssh-client     1:9.6p1-3ubuntu13.5     amd64     secure shell (SSH) client, for secure access to remote machines

ii  openssh-server     1:9.6p1-3ubuntu13.5     amd64     secure shell (SSH) server, for secure access from remote machines

ii  openssh-sftp-server     1:9.6p1-3ubuntu13.5     amd64     secure shell (SSH) sftp server module, for SFTP access from remote machines
```

If the "openssh" server package is not installed, this is a finding.

#### Remediation

Install the "ssh" meta-package by using the following command:

```
$ sudo apt install ssh
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002420 Maintain the confidentiality and/or integrity of information during preparation for transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

CCI-002422 Maintain the confidentiality and/or integrity of information during reception.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

<a id="rec-1-23"></a>

### 1.23 UBTU-24-100810 (Automated)

*PDF pages 73-74*

> **Derived for automation** (not CIS text): systemctl is-enabled: ssh; systemctl is-active: ssh; systemctl enable: ssh.service; systemctl start: ssh.service; STIG UBTU-24-100810

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must use SSH to protect the confidentiality and integrity of transmitted information.

```
GROUP ID: V-270666
RULE ID: SV-270666r1066487
```

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000425-GPOS-00189, SRG-OS-000426-GPOS-00190

#### Audit

Verify the "ssh.service" is enabled and active by using the following commands:

```
$ sudo systemctl is-enabled ssh

enabled
$ sudo systemctl is-active ssh

active
```

If "ssh.service" is not enabled and active, this is a finding.

#### Remediation

Enable and start the "ssh.service" by using the following command:

```
$ sudo systemctl enable ssh.service --now
```

ensure the "ssh" service is running

```
$ sudo systemctl start ssh.service
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002420 Maintain the confidentiality and/or integrity of information during preparation for transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

CCI-002422 Maintain the confidentiality and/or integrity of information during reception.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)

<a id="rec-1-24"></a>

### 1.24 UBTU-24-100820 (Automated)

*PDF pages 75-77*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-100820

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the SSH daemon to use FIPS 140-3-approved ciphers to prevent the unauthorized disclosure of information and/or detect changes to information during transmission.

```
GROUP ID: V-270667
RULE ID: SV-270667r1067107
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the internet) or an internal network.

Local maintenance and diagnostic activities are those activities carried out by individuals physically present at the information system or information system component and not communicating across a network connection.

Encrypting information for transmission protects information from unauthorized disclosure and modification. Cryptographic mechanisms implemented to protect information integrity include, for example, cryptographic hash functions which have common application in digital signatures, checksums, and message authentication codes.

By specifying a cipher list with the order of ciphers being in a "strongest to weakest" orientation, the system will automatically attempt to use the strongest cipher for securing SSH connections.

Satisfies: SRG-OS-000033-GPOS-00014, SRG-OS-000394-GPOS-00174, SRG-OS-000424-GPOS-00188

#### Audit

Verify the SSH server is configured to only implement FIPS-approved ciphers with the following command:

```
$ sudo grep -r 'Ciphers' /etc/ssh/sshd_config*

Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr
```

If any ciphers other than "Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr" are listed, the "Ciphers" keyword is missing, or the returned line is commented out, or if multiple conflicting ciphers are returned, this is a finding.

#### Remediation

Configure the SSH server to only implement FIPS-approved ciphers. Add or modify the following line in the "/etc/ssh/sshd_config" file:

```
Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr
```

Restart the SSH server for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### References

1. CIS Recommendation "Ensure sshd Ciphers are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

CCI-000068 Implement cryptographic mechanisms to protect the confidentiality of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

CCI-002421 Implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (1)

- NIST SP 800-53 Revision 5 :: SC-8 (1)

CCI-003123 Implement organization-defined cryptographic mechanisms to protect the confidentiality of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

<a id="rec-1-25"></a>

### 1.25 UBTU-24-100830 (Automated)

*PDF pages 78-80*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; STIG UBTU-24-100830

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the SSH daemon to use Message Authentication Codes (MACs) employing FIPS 140-3-approved cryptographic hashes to prevent the unauthorized disclosure of information and/or detect changes to information during transmission.

```
GROUP ID: V-270668
RULE ID: SV-270668r1067110
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless. Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the internet) or an internal network.

Local maintenance and diagnostic activities are those activities carried out by individuals physically present at the information system or information system component and not communicating across a network connection.

Encrypting information for transmission protects information from unauthorized disclosure and modification. Cryptographic mechanisms implemented to protect information integrity include, for example, cryptographic hash functions, which have common application in digital signatures, checksums, and message authentication codes.

Satisfies: SRG-OS-000250-GPOS-00093, SRG-OS-000393-GPOS-00173, SRG-OS-000424-GPOS-00188

#### Audit

Verify the SSH server is configured to only use MACs that employ FIPS 140-3 approved ciphers by using the following command:

```
$ grep -irs macs /etc/ssh/sshd_config*

MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256
```

If any algorithms other than "hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256" are listed, the returned line is commented out, or if conflicting results are returned, this is a finding.

#### Remediation

Configure the SSH server to only use MACs that employ FIPS 140-3 approved hashes. Add or modify the following line in the "/etc/ssh/sshd_config" file:

```
MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256
```

Restart the SSH server for the changes to take effect:

```
$ sudo systemctl reload sshd.service
```

#### References

1. CIS Recommendation "Ensure sshd MACs are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

CCI-002421 Implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission.

- NIST SP 800-53 Revision 4 :: SC-8 (1)

- NIST SP 800-53 Revision 5 :: SC-8 (1)

CCI-002890 Implement organization-defined cryptographic mechanisms to protect the integrity of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

<a id="rec-1-26"></a>

### 1.26 UBTU-24-100840 (Automated)

*PDF pages 81-82*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-100840

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system SSH server must be configured to use only FIPS-validated key exchange algorithms.

```
GROUP ID: V-270669
RULE ID: SV-270669r1067112
```

#### Rationale

Without cryptographic integrity protections provided by FIPS-validated cryptographic algorithms, information can be viewed and altered by unauthorized users without detection.

The system will attempt to use the first algorithm presented by the client that matches the server list. Listing the values "strongest to weakest" is a method to ensure the use of the strongest algorithm available to secure the SSH connection.

#### Audit

Verify that the SSH server is configured to use only FIPS-validated key exchange algorithms by using the following command:

```
$ sudo grep -ir kexalgorithms /etc/ssh/sshd_config*

KexAlgorithms ecdh-sha2-nistp521,ecdh-sha2-nistp384,ecdh-sha2-nistp256,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group14-sha256
```

If "KexAlgorithms" does not contain only the algorithms "ecdh-sha2-nistp521,ecdh-sha2-nistp384,ecdh-sha2-nistp256,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group14-sha256,diffie-hellman-group-exchange-sha256", is commented out, or is missing, this is a finding.

#### Remediation

Configure the SSH server to use only FIPS-validated key exchange algorithms. Add or modify the following line in the "/etc/ssh/sshd_config" file:

```
KexAlgorithms ecdh-sha2-nistp521,ecdh-sha2-nistp384,ecdh-sha2-nistp256,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group14-sha256
```

Restart the SSH server for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### References

1. CIS Recommendation "Ensure sshd KexAlgorithms is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

CCI-000068 Implement cryptographic mechanisms to protect the confidentiality of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-27"></a>

### 1.27 UBTU-24-100850 (Automated)

*PDF pages 83-84*

> **Derived for automation** (not CIS text): systemctl restart: ssh; STIG UBTU-24-100850

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the SSH client to use FIPS 140-3 approved ciphers to prevent the unauthorized disclosure of information and/or detect changes to information during transmission.

```
GROUP ID: V-270670
RULE ID: SV-270670r106711
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the internet) or an internal network.

Local maintenance and diagnostic activities are those activities carried out by individuals physically present at the information system or information system component and not communicating across a network connection.

Encrypting information for transmission protects information from unauthorized disclosure and modification. Cryptographic mechanisms implemented to protect information integrity include, for example, cryptographic hash functions that have common application in digital signatures, checksums, and message authentication codes.

By specifying a cipher list with the order of ciphers being in a "strongest to weakest" orientation, the system will automatically attempt to use the strongest cipher for securing SSH connections.

#### Audit

Verify the SSH client is configured to use only ciphers employing FIPS 140-3 approved algorithms with the following command:

```
$ sudo grep -r 'Ciphers' /etc/ssh/ssh_config*

Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr
```

If any ciphers other than "Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr" are listed, the "Ciphers" keyword is missing, or the returned line is commented out, or if multiple conflicting ciphers are returned, this is a finding.

#### Remediation

Configure the operating system SSH client to use only ciphers employing FIPS 140-3 approved algorithms by updating the "/etc/ssh/ssh_config" file with the following line:

```
Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr
```

Restart the "ssh" service for changes to take effect:

```
$ sudo systemctl restart ssh
```

#### References

1. CIS Recommendation "Ensure sshd Ciphers are configured"

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-28"></a>

### 1.28 UBTU-24-100860 (Automated)

*PDF pages 85-86*

> **Derived for automation** (not CIS text): systemctl restart: ssh; STIG UBTU-24-100860

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system's SSH client must be configured to use only Message Authentication Codes (MACs) employing FIPS 140-3 validated cryptographic hash algorithms.

```
GROUP ID: V-270671
RULE ID: SV-270671r1067118
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless. Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the internet) or an internal network.

Local maintenance and diagnostic activities are those activities carried out by individuals physically present at the information system or information system component and not communicating across a network connection.

Encrypting information for transmission protects information from unauthorized disclosure and modification. Cryptographic mechanisms implemented to protect information integrity include, for example, cryptographic hash functions that have common application in digital signatures, checksums, and message authentication codes.

#### Audit

Verify the SSH client is configured to use only ciphers employing FIPS 140-3 approved algorithms with the following command:

```
$ sudo grep -ir macs /etc/ssh/ssh_config*

MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256
```

If any ciphers other than "hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256" are listed, or the returned line is commented out, this is a finding.

#### Remediation

Configure the operating system's SSH client to use only MACs employing FIPS 140-3 approved algorithms by updating the "/etc/ssh/ssh_config" file with the following line:

```
MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256
```

Restart the "ssh" service for changes to take effect:

```
$ sudo systemctl restart ssh
```

#### References

1. CIS Recommendation "Ensure sshd MACs are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

CCI-001453 Implement cryptographic mechanisms to protect the integrity of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-29"></a>

### 1.29 UBTU-24-100900 (Automated)

*PDF pages 87-88*

> **Derived for automation** (not CIS text): packages install: opensc-pkcs11; STIG UBTU-24-100900

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must accept personal identity verification (PIV) credentials.

```
GROUP ID: V-270672
RULE ID: SV-270672r1067161
```

#### Rationale

The use of PIV credentials facilitates standardization and reduces the risk of unauthorized access.

DOD has mandated the use of the common access card (CAC) to support identity management and personal authentication for systems covered under Homeland Security Presidential Directive (HSPD) 12, as well as making the CAC a primary component of layered protection for national security systems.

#### Audit

Verify the "opensc-pcks11" package is installed on the system by using the following command:

```
$ dpkg -l | grep opensc-pkcs11

ii     opensc-pkcs11:amd64     0.25.0~rc1-1build2     amd64     Smart card utilities with support for PKCS#15 compatible cards
```

If the "opensc-pcks11" package is not installed, this is a finding.

#### Remediation

Install the "opensc-pkcs11" package by using the following command:

```
$ sudo apt-get install opensc-pkcs11
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.4 Require MFA for Remote Network Access<br>Require MFA for remote network access. | ● | ● | ● |
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

CCI-001953 Accepts Personal Identity Verification-compliant credentials.

- NIST SP 800-53 Revision 4 :: IA-2 (12)

- NIST SP 800-53 Revision 5 :: IA-2 (12)

<a id="rec-1-30"></a>

### 1.30 UBTU-24-100910 (Automated)

*PDF pages 89-91*

> **Derived for automation** (not CIS text): packages install: libpam-pkcs11; STIG UBTU-24-100910

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must accept Personal Identity Verification (PIV) credentials managed through the Privileged Access Management (PAM) framework.

```
GROUP ID: V-270673
RULE ID: SV-270673r1067164
```

#### Rationale

The use of PIV credentials facilitates standardization and reduces the risk of unauthorized access.

DOD has mandated the use of the common access card (CAC) to support identity management and personal authentication for systems covered under Homeland Security Presidential Directive (HSPD) 12, as well as making the CAC a primary component of layered protection for national security systems.

#### Audit

Verify the operating system has the packages required for multifactor authentication installed by using the following command:

```
$ dpkg -l | grep libpam-pkcs11

ii     libpam-pkcs11     0.6.12-2build3     amd64     Fully featured PAM module for using PKCS#11 smart cards
```

If the "libpam-pkcs11" package is not installed, this is a finding.

#### Remediation

Install the "libpam-pkcs11" package by using the following command:

```
$ sudo apt-get install libpam-pkcs11
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.4 Require MFA for Remote Network Access<br>Require MFA for remote network access. | ● | ● | ● |
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

CCI-000765 Implement multifactor authentication for network access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)

- NIST SP 800-53 Revision 4 :: IA-2 (1)

- NIST SP 800-53 Revision 5 :: IA-2 (1)

- NIST SP 800-53A :: IA-2 (1).1 CCI-000766 Implement multifactor authentication for network access to non-privileged accounts.

- NIST SP 800-53 :: IA-2 (2)

- NIST SP 800-53 Revision 4 :: IA-2 (2)

- NIST SP 800-53 Revision 5 :: IA-2 (2)

- NIST SP 800-53A :: IA-2 (2).1

CCI-004046 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

CCI-004047 Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that the device meets organization-defined strength of mechanism requirements.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (b)

CCI-000767 The information system implements multifactor authentication for local access to privileged accounts.

- NIST SP 800-53 :: IA-2 (3)

- NIST SP 800-53 Revision 4 :: IA-2 (3)

- NIST SP 800-53A :: IA-2 (3).1

CCI-000768 The information system implements multifactor authentication for local access to non-privileged accounts.

- NIST SP 800-53 :: IA-2 (4)

- NIST SP 800-53 Revision 4 :: IA-2 (4)

- NIST SP 800-53A :: IA-2 (4).1

CCI-001948 The information system implements multifactor authentication for remote access to privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 4 :: IA-2 (11)

<a id="rec-1-31"></a>

### 1.31 UBTU-24-101000 (Automated)

*PDF pages 92-93*

> **Derived for automation** (not CIS text): packages install: vlock; STIG UBTU-24-101000

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must allow users to directly initiate a session lock for all connection types.

```
GROUP ID: V-270674
RULE ID: SV-270674r1067167
```

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined. Rather than be forced to wait for a period of time to expire before the user session can be locked, the operating system need to provide users with the ability to manually invoke a session lock so users may secure their session if they need to temporarily vacate the immediate physical vicinity.

Satisfies: SRG-OS-000030-GPOS-00011, SRG-OS-000031-GPOS-00012

#### Audit

Verify the operating system has the "vlock" package installed by using the following command:

```
$ dpkg -l | grep vlock

ii     vlock     2.2.2-10     amd64     Virtual Console locking program
```

If "vlock" is not installed, this is a finding.

#### Remediation

Install the "vlock" package by using the following command:

```
$ sudo apt-get install vlock
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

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

CCI-000058 The information system provides the capability for users to directly initiate session lock mechanisms.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53A :: AC-11

<a id="rec-1-32"></a>

### 1.32 UBTU-24-102000 (Automated)

*PDF pages 94-96*

> **Derived for automation** (not CIS text): STIG UBTU-24-102000

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system, when booted, must require authentication upon booting into single-user and maintenance modes.

```
GROUP ID: V-270675
RULE ID: SV-270675r1066514
```

#### Rationale

To mitigate the risk of unauthorized access to sensitive information by entities that have been issued certificates by DOD-approved PKIs, all DOD systems (e.g., web servers and web portals) must be properly configured to incorporate access control methods that do not rely solely on the possession of a certificate for access.

Successful authentication must not automatically give an entity access to an asset or security boundary. Authorization procedures and controls must be implemented to ensure each authenticated entity also has a validated and current authorization. Authorization is the process of determining whether an entity, once authenticated, is permitted to access a specific asset. Information systems use access control policies and enforcement mechanisms to implement this requirement.

Access control policies include identity-based policies, role-based policies, and attribute-based policies. Access enforcement mechanisms include access control lists, access control matrices, and cryptography. These policies and mechanisms must be employed by the application to control access between users (or processes acting on behalf of users) and objects (e.g., devices, files, records, processes, programs, and domains) in the information system.

#### Audit

Verify the operating system requires a password for authentication upon booting into single-user and maintenance modes by using the following command:

```
$ sudo grep -i password /boot/grub/grub.cfg

password_pbkdf2 root grub.pbkdf2.sha512.10000.03255F190F0E2F7B4F0D1C3216012309162F022A7A636771
```

If the root password entry does not begin with "password_pbkdf2", this is a finding.

#### Remediation

Configure the operating system to require a password for authentication upon booting into single-user and maintenance modes. Generate an encrypted (grub) password for root by using the following command:

```
$ grub-mkpasswd-pbkdf2

Enter Password:
Reenter Password:
PBKDF2 hash of your password is grub.pbkdf2.sha512.10000.03255F190F0E2F7B4F0D1C3216012309162F022A7A636771
```

Using the hash from the output, modify the "/etc/grub.d/40_custom" file by using the following command to add a boot password:

```
$ sudo sed -i '$i set superusers=\"root\"\npassword_pbkdf2 root <hash>' /etc/grub.d/40_custom
```

where is the hash generated by grub-mkpasswd-pbkdf2 command. Generate an updated "grub.conf" file with the new password by using the following command:

```
$ sudo update-grub
```

#### References

1. CIS Recommendation "Ensure bootloader password is set"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-000213 Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3

- NIST SP 800-53 Revision 4 :: AC-3

- NIST SP 800-53 Revision 5 :: AC-3

- NIST SP 800-53A :: AC-3.1

<a id="rec-1-33"></a>

### 1.33 UBTU-24-102010 (Automated)

*PDF pages 97-98*

> **Derived for automation** (not CIS text): STIG UBTU-24-102010

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must initiate session audits at system startup.

```
GROUP ID: V-270676
RULE ID: SV-270676r1068360
```

#### Rationale

If auditing is enabled late in the startup process, the actions of some startup processes may not be audited. Some audit systems also maintain state information only available if auditing is enabled before a given process is created.

#### Audit

Verify that the operating system enables auditing at system startup in grub by using the following command:

```
$ grep "^\s*linux" /boot/grub/grub.cfg

linux   /vmlinuz-5.15.0-89-generic root=/dev/mapper/ubuntu--vg-ubuntu--lv ro audit=1
linux   /vmlinuz-5.15.0-89-generic root=/dev/mapper/ubuntu--vg-ubuntu--lv ro audit=1
linux   /vmlinuz-5.15.0-89-generic root=/dev/mapper/ubuntu--vg-ubuntu--lv ro single nomodeset dis_ucode_ldr audit=1
linux   /vmlinuz-5.15.0-83-generic root=/dev/mapper/ubuntu--vg-ubuntu--lv ro audit=1
linux   /vmlinuz-5.15.0-83-generic root=/dev/mapper/ubuntu--vg-ubuntu--lv ro single nomodeset dis_ucode_ldr audit=1
```

If any linux lines do not contain "audit=1", this is a finding. Note: Output may vary by system.

#### Remediation

Configure the operating system to produce audit records at system startup. Edit the "/etc/default/grub" file and add "audit=1" to the "GRUB_CMDLINE_LINUX" option.

```
GRUB_CMDLINE_LINUX="audit=1"
```

To update the grub config file, run:

```
$ sudo update-grub
```

#### References

1. CIS Recommendation "Ensure auditing for processes that start prior to auditd is enabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.2 Establish an Access Revoking Process<br>Establish and follow a process, preferably automated, for revoking access to enterprise assets, through disabling accounts immediately upon termination, rights revocation, or role change of a user. Disabling accounts, instead of deleting accounts, may be necessary to preserve audit trails. | ● | ● | ● |
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |

#### Additional Information

CCI-001464 Initiates session audits automatically at system start-up.

- NIST SP 800-53 :: AU-14 (1)

- NIST SP 800-53 Revision 4 :: AU-14 (1)

- NIST SP 800-53 Revision 5 :: AU-14 (1)

- NIST SP 800-53A :: AU-14 (1).1

<a id="rec-1-34"></a>

### 1.34 UBTU-24-200000 (Automated)

*PDF pages 99-100*

> **Derived for automation** (not CIS text): STIG UBTU-24-200000

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must limit the number of concurrent sessions to ten for all accounts and/or account types.

```
GROUP ID: V-270677
RULE ID: SV-270677r1066520
```

#### Rationale

The operating system management includes the ability to control the number of users and user sessions that utilize an operating system. Limiting the number of allowed users and sessions per user is helpful in reducing the risks related to denial-of-service (DoS) attacks.

This requirement addresses concurrent sessions for information system accounts and does not address concurrent sessions by single users via multiple system accounts. The maximum number of concurrent sessions should be defined based upon mission needs and the operational environment for each system.

#### Audit

Verify the operating system limits the number of concurrent sessions to 10 for all accounts and/or account types by using the following command:

```
$ grep maxlogins /etc/security/limits.conf | grep -v '^* hard maxlogins'

* hard maxlogins 10
```

If "maxlogins" does not have a value of "10" or less, is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to limit the number of concurrent sessions to 10 for all accounts and/or account types. Add or modify the following line at the top of the "/etc/security/limits.conf" file or in a ".conf" file defined in /etc/security/limits.d/:

```
* hard maxlogins 10
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000054 Limit the number of concurrent sessions for each organization-defined account and/or account type to an organization-defined number.

- NIST SP 800-53 :: AC-10

- NIST SP 800-53 Revision 4 :: AC-10

- NIST SP 800-53 Revision 5 :: AC-10

- NIST SP 800-53A :: AC-10.1 (ii)

<a id="rec-1-35"></a>

### 1.35 UBTU-24-200020 (Automated)

*PDF pages 101-102*

> **Derived for automation** (not CIS text): STIG UBTU-24-200020

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must initiate a graphical session lock after 15 minutes of inactivity.

```
GROUP ID: V-270678
RULE ID: SV-270678r1066523
```

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined.

Regardless of where the session lock is determined and implemented, once invoked, a session lock of the operating system must remain in place until the user reauthenticates. No other activity aside from reauthentication must unlock the system.

#### Audit

Verify the operating system has a graphical user interface session lock configured to activate after 15 minutes of inactivity by using the following commands: Note: If no graphical user interface is installed, this requirement is not applicable. Get the following settings to verify the graphical user interface session is configured to lock the graphical user session after 15 minutes of inactivity:

```
$ gsettings get org.gnome.desktop.screensaver lock-enabled

true
$ gsettings get org.gnome.desktop.screensaver lock-delay

uint32 0
$ gsettings get org.gnome.desktop.session idle-delay

int32 600
```

If "lock-enabled" is not set to "true", is commented out, or is missing, this is a finding. If "lock-delay" is set to a value greater than "0", or if "idle-delay" is set to a value greater than "600", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to lock the current graphical user interface session after 10 minutes of inactivity. Set the following settings to allow graphical user interface session lock to initiate after 10 minutes of inactivity:

```
$ gsettings set org.gnome.desktop.screensaver lock-enabled true
$ gsettings set org.gnome.desktop.screensaver lock-delay 0
$ gsettings set org.gnome.desktop.session idle-delay 600
```

#### References

1. CIS Recommendation "Ensure GDM screen locks when the user is idle"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000057 The information system initiates a session lock after the organization-defined time period of inactivity.

- NIST SP 800-53 :: AC-11 a

- NIST SP 800-53 Revision 4 :: AC-11 a

- NIST SP 800-53 Revision 5 :: AC-11 a

- NIST SP 800-53A :: AC-11.1 (ii)

<a id="rec-1-36"></a>

### 1.36 UBTU-24-200040 (Automated)

*PDF pages 103-104*

> **Derived for automation** (not CIS text): STIG UBTU-24-200040

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must retain a user's session lock until that user reestablishes access using established identification and authentication procedures.

```
GROUP ID: V-270679
RULE ID: SV-270679r1066526
```

#### Rationale

A session lock is a temporary action taken when a user stops work and moves away from the immediate physical vicinity of the information system but does not want to log out because of the temporary nature of the absence.

The session lock is implemented at the point where session activity can be determined.

Regardless of where the session lock is determined and implemented, once invoked, a session lock of the operating system must remain in place until the user reauthenticates. No other activity aside from reauthentication must unlock the system.

#### Audit

Verify the operating system has a graphical user interface session lock enabled by using the following command: Note: If no graphical user interface is installed, this requirement is not applicable.

```
$ sudo gsettings get org.gnome.desktop.screensaver lock-enabled

true
```

If "lock-enabled" is not set to "true", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to allow a user to lock the current graphical user interface session. Set the "lock-enabled" setting to allow graphical user interface session locks with the following command:

```
$ gsettings set org.gnome.desktop.screensaver lock-enabled true
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v8 | 5.1 Establish and Maintain an Inventory of Accounts<br>Establish and maintain an inventory of all accounts managed in the enterprise. The inventory must include both user and administrator accounts. The inventory, at a minimum, should contain the person’s name, username, start/stop dates, and department. Validate that all active accounts are authorized, on a recurring schedule at a minimum quarterly, or more frequently. | ● | ● | ● |

#### Additional Information

CCI-000056 Retain the device lock until the user reestablishes access using established identification and authentication procedures.

- NIST SP 800-53 :: AC-11 b

- NIST SP 800-53 Revision 4 :: AC-11 b

- NIST SP 800-53 Revision 5 :: AC-11 b

- NIST SP 800-53A :: AC-11.1 (iii)

<a id="rec-1-37"></a>

### 1.37 UBTU-24-200060 (Automated)

*PDF pages 105-106*

> **Derived for automation** (not CIS text): STIG UBTU-24-200060

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must automatically terminate a user session after inactivity timeouts have expired.

```
GROUP ID: V-270680
RULE ID: SV-270680r1066529
```

#### Rationale

Automatic session termination addresses the termination of user-initiated logical sessions in contrast to the termination of network connections associated with communications sessions (i.e., network disconnect). A logical session (for local, network, and remote access) is initiated whenever a user (or process acting on behalf of a user) accesses an organizational information system. Such user sessions can be terminated (and thus terminate user access) without terminating network sessions.

Session termination terminates all processes associated with a user's logical session except those processes specifically created by the user (i.e., session owner) to continue after the session is terminated.

Conditions or trigger events requiring automatic session termination can include, for example, organization-defined periods of user inactivity, targeted responses to certain types of incidents, and time-of-day restrictions on information system use.

This capability is typically reserved for specific operating system functionality where the system owner, data owner, or organization requires additional assurance.

#### Audit

Verify the operating system is configured to automatically terminates a user session after inactivity timeouts have expired with the following command:

```
$ sudo grep -E "\bTMOUT=[0-9]+" /etc/bash.bashrc /etc/profile.d/*

/etc/profile.d/99-terminal_tmout.sh:TMOUT=600
```

If "TMOUT" is not set, or if the value is "0" or is commented out, this is a finding.

#### Remediation

Configure the operating system to automatically terminate a user session after inactivity timeouts have expired or at shutdown.

Create the file "/etc/profile.d/99-terminal_tmout.sh" file if it does not exist. Modify or append the following line in the "/etc/profile.d/99-terminal_tmout.sh " file:

```
TMOUT=600
```

This will set a timeout value of 10 minutes for all future sessions.

To set the timeout for the current sessions, execute the following command over the terminal session:

```
$ export TMOUT=600
```

#### References

1. CIS Recommendation "Ensure default user shell timeout is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

CCI-002361 Automatically terminate a user session after organization-defined conditions or trigger events requiring session disconnect.

- NIST SP 800-53 Revision 4 :: AC-12

- NIST SP 800-53 Revision 5 :: AC-12

<a id="rec-1-38"></a>

### 1.38 UBTU-24-200090 (Automated)

*PDF pages 107-108*

> **Derived for automation** (not CIS text): systemctl restart: rsyslog.service; STIG UBTU-24-200090

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must monitor remote access methods.

```
GROUP ID: V-270681
RULE ID: SV-270681r1066532
```

#### Rationale

Remote access services, such as those providing remote access to network devices and information systems, which lack automated monitoring capabilities, increase risk and make remote user access management difficult at best.

Remote access is access to DOD nonpublic information systems by an authorized user (or an information system) communicating through an external, nonorganization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Automated monitoring of remote access sessions allows organizations to detect cyberattacks and also ensure ongoing compliance with remote access policies by auditing connection activities of remote access capabilities, such as Remote Desktop Protocol (RDP), on a variety of information system components (e.g., servers, workstations, notebook computers, smartphones, and tablets).

#### Audit

Verify that the operating system monitors all remote access methods by using the following command:

```
$  grep -Er '^(auth\.\*,authpriv\.\*|daemon\.\*)' /etc/rsyslog.*

/etc/rsyslog.d/50-default.conf:auth.*,authpriv.* /var/log/secure /etc/rsyslog.d/50-default.conf:daemon.* /var/log/messages
```

If "auth.", "authpriv.", or "daemon.*" are not configured to be logged in at least one of the config files, this is a finding.

#### Remediation

Configure the operating system to monitor all remote access methods. Add or modify the following line in the "/etc/rsyslog.d/50-default.conf" file:

```
auth.*,authpriv.* /var/log/secure
daemon.* /var/log/messages
```

Restart "rsyslog.service" for the changes to take effect by using the following command:

```
$ sudo systemctl restart rsyslog.service
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000067 Employ automated mechanisms to monitor remote access methods.

- NIST SP 800-53 :: AC-17 (1)

- NIST SP 800-53 Revision 4 :: AC-17 (1)

- NIST SP 800-53 Revision 5 :: AC-17 (1)

- NIST SP 800-53A :: AC-17 (1).1

<a id="rec-1-39"></a>

### 1.39 UBTU-24-200250 (Manual)

*PDF pages 109-110*

> **Derived for automation** (not CIS text): STIG UBTU-24-200250

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must automatically expire temporary accounts within 72 hours.

```
GROUP ID: V-270682
RULE ID: SV-270682r1066535
```

#### Rationale

Temporary accounts are privileged or nonprivileged accounts established during pressing circumstances, such as new software or hardware configuration or an incident response, where the need for prompt account activation requires bypassing normal account authorization procedures. If any inactive temporary accounts are left enabled on the system and are not either manually removed or automatically expired within 72 hours, the security posture of the system will be degraded and exposed to exploitation by unauthorized users or insider threat actors.

Temporary accounts are different from emergency accounts. Emergency accounts, also known as "last resort" or "break glass" accounts, are local logon accounts enabled on the system for emergency use by authorized system administrators to manage a system when standard logon methods are failing or not available. Emergency accounts are not subject to manual removal or scheduled expiration requirements.

The automatic expiration of temporary accounts may be extended as needed by the circumstances, but it must not be extended indefinitely. A documented permanent account should be established for privileged users who need long-term maintenance accounts.

Satisfies: SRG-OS-000002-GPOS-00002, SRG-OS-000123-GPOS-00064

#### Audit

Verify temporary accounts have been provisioned with an expiration date of 72 hours by using the following command:

```
$ sudo chage -l <temporary_account_name> | grep -E '(Password|Account) expires'

Password expires     : Apr 1, 2024
Account expires        : Apr 1, 2024
```

Verify each of these accounts has an expiration date set within 72 hours. If any temporary accounts have no expiration date set or do not expire within 72 hours, this is a finding.

#### Remediation

Configure the operating system to expire temporary accounts after 72 hours by using the following command:

```
$ sudo chage -E $(date -d +3days +%Y-%m-%d) <temporary_account_name>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.10 Ensure All Accounts Have An Expiration Date<br>Ensure that all accounts have an expiration date that is monitored and enforced. |  | ● | ● |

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

<a id="rec-1-40"></a>

### 1.40 UBTU-24-200260 (Automated)

*PDF pages 111-112*

> **Derived for automation** (not CIS text): STIG UBTU-24-200260

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must disable account identifiers (individuals, groups, roles, and devices) after 35 days of inactivity.

```
GROUP ID: V-270683
RULE ID: SV-270683r1066538
```

#### Rationale

Inactive identifiers pose a risk to systems and applications because attackers may exploit an inactive identifier and potentially obtain undetected access to the system. Owners of inactive accounts will not notice if unauthorized access to their user account has been obtained.

Operating systems need to track periods of inactivity and disable application identifiers after 35 days of inactivity.

#### Audit

Verify the account identifiers (individuals, groups, roles, and devices) are disabled after 35 days of inactivity by using the following command: Check the account inactivity value by performing the following command:

```
$ grep INACTIVE /etc/default/useradd

INACTIVE=35
```

If "INACTIVE" is set to "-1" or is not set to "35", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to disable account identifiers after 35 days of inactivity after the password expiration. Run the following command to change the configuration for adduser:

```
$ sudo useradd -D -f 35
```

Note: DOD recommendation is 35 days, but a lower value is acceptable. The value "0" will disable the account immediately after the password expires.

#### References

1. CIS Recommendation "Ensure inactive password lock is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-003627 Disable accounts when the accounts have expired.

- NIST SP 800-53 Revision 5 :: AC-2 (3) (a)

CCI-003628 Disable accounts when the accounts are no longer associated to a user.

- NIST SP 800-53 Revision 5 :: AC-2 (3) (b)

CCI-000795 The organization manages information system identifiers by disabling the identifier after an organization-defined time period of inactivity.

- NIST SP 800-53 :: IA-4 e

- NIST SP 800-53 Revision 4 :: IA-4 e

- NIST SP 800-53A :: IA-4.1 (iii)

<a id="rec-1-41"></a>

### 1.41 UBTU-24-200280 (Automated)

*PDF pages 113-115*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-200280

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/passwd.

```
GROUP ID: V-270684
RULE ID: SV-270684r1066541
```

#### Rationale

Once an attacker establishes access to a system, the attacker often attempts to create a persistent method of reestablishing access. One way to accomplish this is for the attacker to create an account. Auditing account creation actions provides logging that can be used for forensic purposes.

To address access requirements, many operating systems may be integrated with enterprise level authentication/access/auditing mechanisms that meet or exceed access control policy requirements.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000458-GPOS-00203, SRG-OS-000463-GPOS-00207, SRG-OS-000476-GPOS-00221

#### Audit

Verify the audit system generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/passwd" by using the following command:

```
$ sudo auditctl -l | grep passwd

-w /etc/passwd -p wa -k usergroup_modification
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/passwd". Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /etc/passwd -p wa -k usergroup_modification
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-001403 Automatically audit account modification actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001404 Automatically audit account disabling actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii) CCI-001405 Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-002130 Automatically audit account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

<a id="rec-1-42"></a>

### 1.42 UBTU-24-200290 (Automated)

*PDF pages 116-118*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-200290

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/group.

```
GROUP ID: V-270685
RULE ID: SV-270685r1066544
```

#### Rationale

Once an attacker establishes access to a system, the attacker often attempts to create a persistent method of reestablishing access. One way to accomplish this is for the attacker to create an account. Auditing account creation actions provides logging that can be used for forensic purposes.

To address access requirements, many operating systems may be integrated with enterprise level authentication/access/auditing mechanisms that meet or exceed access control policy requirements.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000458-GPOS-00203, SRG-OS-000463-GPOS-00207, SRG-OS-000476-GPOS-00221

#### Audit

Verify the audit system generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/group" by using the following command:

```
$ sudo auditctl -l | grep group

-w /etc/group -p wa -k usergroup_modification
```

If the command does not return a line that matches the example or the line is commented out, this is a finding.

Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the operating system to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/group". Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /etc/group -p wa -k usergroup_modification
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-001403 Automatically audit account modification actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001404 Automatically audit account disabling actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii) CCI-001405 Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-002130 Automatically audit account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

<a id="rec-1-43"></a>

### 1.43 UBTU-24-200300 (Automated)

*PDF pages 119-121*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-200300

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/shadow.

```
GROUP ID: V-270686
RULE ID: SV-270686r1066547
```

#### Rationale

Once an attacker establishes access to a system, the attacker often attempts to create a persistent method of reestablishing access. One way to accomplish this is for the attacker to create an account. Auditing account creation actions provides logging that can be used for forensic purposes.

To address access requirements, many operating systems may be integrated with enterprise level authentication/access/auditing mechanisms that meet or exceed access control policy requirements.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000458-GPOS-00203, SRG-OS-000463-GPOS-00207, SRG-OS-000476-GPOS-00221

#### Audit

Verify the audit system generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/shadow" by using the following command:

```
$ sudo auditctl -l | grep passwd

-w /etc/shadow -p wa -k usergroup_modification
```

If the command does not return a line that matches the example or the line is commented out, this is a finding.

Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/shadow".

Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /etc/shadow -p wa -k usergroup_modification
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-001403 Automatically audit account modification actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001404 Automatically audit account disabling actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii) CCI-001405 Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-002130 Automatically audit account enabling actions.

1. NIST SP 800-53 Revision 4 :: AC-2 (4)

2. NIST SP 800-53 Revision 5 :: AC-2 (4)

<a id="rec-1-44"></a>

### 1.44 UBTU-24-200310 (Automated)

*PDF pages 122-124*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-200310

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/gshadow.

```
GROUP ID: V-270687
RULE ID: SV-270687r1066550
```

#### Rationale

Once an attacker establishes access to a system, the attacker often attempts to create a persistent method of reestablishing access. One way to accomplish this is for the attacker to create an account. Auditing account creation actions provides logging that can be used for forensic purposes.

To address access requirements, many operating systems may be integrated with enterprise level authentication/access/auditing mechanisms that meet or exceed access control policy requirements.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000458-GPOS-00203, SRG-OS-000463-GPOS-00207, SRG-OS-000476-GPOS-00221

#### Audit

Verify the audit system generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/gshadow" by using the following command:

```
$ sudo auditctl -l | grep gshadow

-w /etc/gshadow -p wa -k usergroup_modification
```

If the command does not return a line that matches the example or the line is commented out, this is a finding.

Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/gshadow". Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /etc/gshadow -p wa -k usergroup_modification
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-001403 Automatically audit account modification actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001404 Automatically audit account disabling actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii) CCI-001405 Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-002130 Automatically audit account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

<a id="rec-1-45"></a>

### 1.45 UBTU-24-200320 (Automated)

*PDF pages 125-127*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-200320

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/opasswd.

```
GROUP ID: V-270688
RULE ID: SV-270688r1066553
```

#### Rationale

Once an attacker establishes access to a system, the attacker often attempts to create a persistent method of reestablishing access. One way to accomplish this is for the attacker to create an account. Auditing account creation actions provides logging that can be used for forensic purposes.

To address access requirements, many operating systems may be integrated with enterprise level authentication/access/auditing mechanisms that meet or exceed access control policy requirements.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000458-GPOS-00203, SRG-OS-000463-GPOS-00207, SRG-OS-000476-GPOS-00221

#### Audit

Verify the audit system generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/security/opasswd" by using the following command:

```
$ sudo auditctl -l | grep opasswd

-w /etc/security/opasswd -p wa -k usergroup_modification
```

If the command does not return a line that matches the example or the line is commented out, this is a finding.

Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/security/opasswd". Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /etc/security/opasswd -p wa -k usergroup_modification
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-001403 Automatically audit account modification actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001404 Automatically audit account disabling actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii) CCI-001405 Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-002130 Automatically audit account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

<a id="rec-1-46"></a>

### 1.46 UBTU-24-200580 (Automated)

*PDF pages 128-129*

> **Derived for automation** (not CIS text): 5 audit rules; STIG UBTU-24-200580

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must prevent all software from executing at higher privilege levels than users executing the software and the audit system must be configured to audit the execution of privileged functions.

```
GROUP ID: V-270689
RULE ID: SV-270689r1066556
```

#### Rationale

In certain situations, software applications/programs need to execute with elevated privileges to perform required functions. However, if the privileges required for execution are at a higher level than the privileges assigned to organizational users invoking such applications/programs, those users are indirectly provided with greater privileges than assigned by the organizations.

Some programs and processes are required to operate at a higher privilege level and therefore should be excluded from the organization-defined software list after review.

Satisfies: SRG-OS-000326-GPOS-00126, SRG-OS-000327-GPOS-00127

#### Audit

Verify the audit system audits the execution of privilege functions by auditing the "execve" system call by using the following command:

```
$ sudo auditctl -l | grep execve

-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -F key=execpriv -a always,exit -F arch=b64 -S execve -C gid!=egid -F egid=0 -F key=execpriv -a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -F key=execpriv -a always,exit -F arch=b32 -S execve -C gid!=egid -F egid=0 -F key=execpriv
```

If the command does not return lines that match the example or the lines are commented out, this is a finding.

Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to audit the execution of all privileged functions. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -k execpriv
-a always,exit -F arch=b64 -S execve -C gid!=egid -F egid=0 -k execpriv
-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -k execpriv
-a always,exit -F arch=b32 -S execve -C gid!=egid -F egid=0 -k execpriv
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure actions as another user are always logged"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-002233 Prevent the organization-defined software from executing at higher privilege levels than users executing the software.

- NIST SP 800-53 Revision 4 :: AC-6 (8)

- NIST SP 800-53 Revision 5 :: AC-6 (8)

CCI-002234 Log the execution of privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (9)

- NIST SP 800-53 Revision 5 :: AC-6 (9)

<a id="rec-1-47"></a>

### 1.47 UBTU-24-200610 (Automated)

*PDF pages 130-132*

> **Derived for automation** (not CIS text): STIG UBTU-24-200610

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must automatically lock an account until the locked account is released by an administrator when three unsuccessful logon attempts have been made.

```
GROUP ID: V-270690
RULE ID: SV-270690r1067126
```

#### Rationale

By limiting the number of failed logon attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute-forcing, is reduced. Limits are imposed by locking the account.

Satisfies: SRG-OS-000021-GPOS-00005, SRG-OS-000329-GPOS-00128

#### Audit

Verify that the operating system utilizes the "pam_faillock" module by using the following command:

```
$ grep faillock /etc/pam.d/common-auth

auth     [default=die]  pam_faillock.so authfail
auth     sufficient     pam_faillock.so authsucc
```

If the "pam_faillock.so" module is not present in the "/etc/pam.d/common-auth" file, this is a finding. Verify the "pam_faillock" module is configured to use the following options:

```
$ sudo grep -Ew 'silent|audit|deny|fail_interval|unlock_time' /etc/security/faillock.conf

audit
silent
deny = 3
fail_interval = 900
unlock_time = 0
```

If "audit" is commented out, or is missing, this is a finding. If "silent" is commented out, or is missing, this is a finding. If "deny" is set to a value greater than "3", is commented out, or is missing, this is a finding. If "fail_interval" is set to a value greater than "900", is commented out, or is missing, this is a finding. If "unlock_time" is not set to "0", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to utilize the "pam_faillock" module. Add or modify the following lines in the "/etc/pam.d/common-auth" file, below the "auth" definition for "pam_unix.so":

```
auth     [default=die]  pam_faillock.so authfail
auth     sufficient          pam_faillock.so authsucc
```

Configure the "pam_faillock" module to use the following options. Add or modify the following lines in the "/etc/security/faillock.conf" file:

```
audit
silent
deny = 3
fail_interval = 900
unlock_time = 0
```

#### References

1. CIS Recommendation "Ensure lockout for failed password attempts is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.2 Establish an Access Revoking Process<br>Establish and follow a process, preferably automated, for revoking access to enterprise assets, through disabling accounts immediately upon termination, rights revocation, or role change of a user. Disabling accounts, instead of deleting accounts, may be necessary to preserve audit trails. | ● | ● | ● |
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  | ● | ● |

#### Additional Information

CCI-000044 Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a

- NIST SP 800-53 Revision 4 :: AC-7 a

- NIST SP 800-53 Revision 5 :: AC-7 a

- NIST SP 800-53A :: AC-7.1 (ii)

CCI-002238 Automatically lock the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next logon prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful logon attempts is exceeded.

- NIST SP 800-53 Revision 4 :: AC-7 b

- NIST SP 800-53 Revision 5 :: AC-7 b

<a id="rec-1-48"></a>

### 1.48 UBTU-24-200640 (Manual)

*PDF pages 133-137*

> **Derived for automation** (not CIS text): STIG UBTU-24-200640

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must display the Standard Mandatory DOD Notice and Consent Banner before granting local access to the system via a graphical user logon.

```
GROUP ID: V-270691
RULE ID: SV-270691r1066562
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

Use the following verbiage for operating systems that have severe limitations on the number of characters that can be displayed in the banner:

"I've read (literal ampersand) consent to terms in IS user agreem't."

#### Audit

Verify the operating system displays the Standard Mandatory DOD Notice and Consent Banner before granting access to the operating system via a graphical user logon with the command:

```
$ sudo grep -ir banner /etc/ssh/sshd_config*

/etc/ssh/sshd_config:Banner /etc/issue.net
```

The command will return the banner option along with the name of the file that contains the SSH banner. If the line is commented out, missing, or conflicting results are returned, this is a finding. Verify the specified banner file matches the Standard Mandatory DOD Notice and Consent Banner exactly:

```
$ cat /etc/issue.net

"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

If the banner text does not match the Standard Mandatory DOD Notice and Consent Banner exactly, this is a finding.

#### Remediation

Configure the operating system to display the Standard Mandatory DOD Notice and Consent Banner before granting access via an SSH logon. Set the parameter Banner in "/etc/ssh/sshd_config" to point to the "/etc/issue.net" file:

```
$ sudo sed -i '/^Banner/d' /etc/ssh/sshd_config
$ sudo sed -i '$aBanner /etc/issue.net' /etc/ssh/sshd_config
```

Either create the file containing the banner or replace the text in the file with the Standard Mandatory DOD Notice and Consent Banner. The DOD required text is:

```
"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

Restart the SSH daemon for the changes to take effect and then signal the SSH server to reload the configuration file:

```
$ sudo systemctl -s SIGHUP kill sshd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000048 Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a

- NIST SP 800-53 Revision 4 :: AC-8 a

- NIST SP 800-53 Revision 5 :: AC-8 a

- NIST SP 800-53A :: AC-8.1 (ii)

<a id="rec-1-49"></a>

### 1.49 UBTU-24-200650 (Automated)

*PDF pages 138-140*

> **Derived for automation** (not CIS text): systemctl restart: gdm3; STIG UBTU-24-200650

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enable the graphical user logon banner to display the Standard Mandatory DOD Notice and Consent Banner before granting local access to the system via a graphical user logon.

```
GROUP ID: V-270692
RULE ID: SV-270692r1066565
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

Use the following verbiage for operating systems that have severe limitations on the number of characters that can be displayed in the banner:

"I've read (literal ampersand) consent to terms in IS user agreem't."

#### Audit

Verify the operating system is configured to display the Standard Mandatory DOD Notice and Consent Banner before granting access to the operating system via a graphical user logon by using the following command: Note: If no graphical user interface is installed, this requirement is not applicable.

```
$ grep ^banner-message-enable /etc/gdm3/greeter.dconf-defaults

banner-message-enable=true
```

If the value for "banner-message-enable" is set to "false", the line is commented out, or no value is returned, this is a finding.

#### Remediation

Configure the operating system to display the Standard Mandatory DOD Notice and Consent Banner before granting access to the operating system via a graphical user logon. Add or modify the following line in the "/etc/gdm3/greeter.dconf-defaults" file:

```
[org/gnome/login-screen]
banner-message-enable=true
```

Update GDM with the new configuration by using the following commands:

```
$ sudo dconf update
$ sudo systemctl restart gdm3
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000048 Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a

- NIST SP 800-53 Revision 4 :: AC-8 a

- NIST SP 800-53 Revision 5 :: AC-8 a

- NIST SP 800-53A :: AC-8.1 (ii)

<a id="rec-1-50"></a>

### 1.50 UBTU-24-200660 (Manual)

*PDF pages 141-143*

> **Derived for automation** (not CIS text): systemctl restart: gdm3; STIG UBTU-24-200660

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must display the Standard Mandatory DOD Notice and Consent Banner before granting local access to the system via a graphical user logon.

```
GROUP ID: V-270693
RULE ID: SV-270693r1066568
```

#### Rationale

Display of a standardized and approved use notification before granting access to Ubuntu 24.04 LTS ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users and are not required when such human interfaces do not exist.

The banner must be formatted in accordance with applicable DOD policy. Use the following verbiage for operating systems that can accommodate banners of 1300 characters:

"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."

Use the following verbiage for operating systems that have severe limitations on the number of characters that can be displayed in the banner:

"I've read (literal ampersand) consent to terms in IS user agreem't."

#### Audit

Note: If the system does not have a graphical user interface installed, this requirement is not applicable. Verify the operating system displays the Standard Mandatory DOD Notice and Consent Banner before granting access to Ubuntu 24.04 LTS via a graphical user logon with the command:

```
$ grep ^banner-message-text /etc/gdm3/greeter.dconf-defaults

banner-message-text="You are accessing a U.S. Government \(USG\) Information System \(IS\) that is provided for USG-authorized use only.\s+By using this IS \(which includes any device attached to this IS\), you consent to the following conditions:\s+-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct \(PM\), law enforcement \(LE\), and counterintelligence \(CI\) investigations.\s+-At any time, the USG may inspect and seize data stored on this IS.\s+-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.\s+-This IS includes security measures \(e.g., authentication and access controls\) to protect USG interests--not for your personal benefit or privacy.\s+-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

If the banner-message-text is missing, commented out, or does not match the Standard Mandatory DOD Notice and Consent Banner exactly, this is a finding.

#### Remediation

Configure the operating system to display the Standard Mandatory DOD Notice and Consent Banner before granting access to the operating system via a graphical user logon. Edit the "/etc/gdm3/greeter.dconf-defaults" file. Set the "banner-message-text" line to contain the appropriate banner message text as shown below:

```
banner-message-text='You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.\n\nBy using this IS (which includes any device attached to this IS), you consent to the following conditions:\n\n-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.\n\n-At any time, the USG may inspect and seize data stored on this IS.\n\n-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.\n\n-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.\n\n-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details.'
```

Update the GDM with the new configuration:

```
$ sudo dconf update
$ sudo systemctl restart gdm3
```

#### Additional Information

CCI-000048 Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a

- NIST SP 800-53 Revision 4 :: AC-8 a

- NIST SP 800-53 Revision 5 :: AC-8 a

- NIST SP 800-53A :: AC-8.1 (ii)

<a id="rec-1-51"></a>

### 1.51 UBTU-24-200680 (Manual)

*PDF pages 144-147*

> **Derived for automation** (not CIS text): STIG UBTU-24-200680

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Ubuntu 24.04 LTS must be configured to enforce the acknowledgement of the Standard Mandatory DOD Notice and Consent Banner for all SSH connections.

```
GROUP ID: V-270694
RULE ID: SV-270694r1066571
```

#### Rationale

The banner must be acknowledged by the user prior to allowing the user access to Ubuntu 24.04 LTS. This provides assurance that the user has seen the message and accepted the conditions for access. If the consent banner is not acknowledged by the user, DOD will not be in compliance with system use notifications required by law.

Ubuntu 24.04 LTS must prevent further activity until the user executes a positive action to manifest agreement.

#### Audit

Verify Ubuntu 24.04 LTS is configured to prompt a user to acknowledge the Standard Mandatory DOD Notice and Consent Banner before granting access with the following command:

```
$ less /etc/profile.d/ssh_confirm.sh
```

```
#!/bin/bash

if [ -n "$SSH_CLIENT" ] || [ -n "$SSH_TTY" ]; then
        while true; do
                read -p "


You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details.

Do you agree? [y/N] " yn
                case $yn in
                        [Yy]* ) break ;;
                        [Nn]* ) exit 1 ;;
                esac
        done
fi
```

If the output does not match the text above, this is a finding.

#### Remediation

Configure Ubuntu 24.04 LTS to prompt a user to acknowledge the Standard Mandatory DOD Notice and Consent Banner before granting access:

```
$ sudo vi /etc/profile.d/ssh_confirm.sh
```

```
#!/bin/bash

if [ -n "$SSH_CLIENT" ] || [ -n "$SSH_TTY" ]; then
        while true; do
                read -p "

You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details.

Do you agree? [y/N] " yn
                case $yn in
                        [Yy]* ) break ;;
                        [Nn]* ) exit 1 ;;
                esac
        done
fi
```

Note: The "ssh_confirm.sh" script is provided as a supplemental file to this document.

#### Additional Information

CCI-000050 Retain the notification message or banner on the screen until users acknowledge the usage conditions and take explicit actions to log on to or further access the system.

- NIST SP 800-53 :: AC-8 b

- NIST SP 800-53 Revision 4 :: AC-8 b

- NIST SP 800-53 Revision 5 :: AC-8 b

- NIST SP 800-53A :: AC-8.1 (iii)

<a id="rec-1-52"></a>

### 1.52 UBTU-24-300001 (Automated)

*PDF pages 148-149*

> **Derived for automation** (not CIS text): STIG UBTU-24-300001

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must be configured so that the Advance Package Tool (APT) prevents the installation of patches, service packs, device drivers, or operating system components without verification they have been digitally signed using a certificate that is recognized and approved by the organization.

```
GROUP ID: V-270695
RULE ID: SV-270695r1066574
```

#### Rationale

Changes to any software components can have significant effects on the overall security of the operating system. This requirement ensures the software has not been tampered with and that it has been provided by a trusted vendor.

Accordingly, patches, service packs, device drivers, or operating system components must be signed with a certificate recognized and approved by the organization.

Verifying the authenticity of the software prior to installation validates the integrity of the patch or upgrade received from a vendor. This ensures the software has not been tampered with and that it has been provided by a trusted vendor. Self-signed certificates are disallowed by this requirement. The operating system should not have to verify the software again. This requirement does not mandate DOD certificates for this purpose; however, the certificate used to verify the software must be from an approved certificate authority (CA).

#### Audit

Verify that APT is configured to prevent the installation of patches, service packs, device drivers, or Ubuntu operating system components without verification they have been digitally signed using a certificate that is recognized and approved by the organization by using the following command:

```
$ grep AllowUnauthenticated /etc/apt/apt.conf.d/*
```

If any files are returned from the command with "AllowUnauthenticated" are set to "true", this is a finding.

#### Remediation

Configure APT to prevent the installation of patches, service packs, device drivers, or Ubuntu 24.04 LTS components without verification they have been digitally signed using a certificate recognized and approved by the organization. Remove/update any APT configuration files that contain the variable "AllowUnauthenticated" to "false" or remove "AllowUnauthenticated" entirely from each file. Below is an example of setting the "AllowUnauthenticated" variable to "false":

```
APT::Get::AllowUnauthenticated "false";
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

CCI-003992 Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

CCI-001749 The information system prevents the installation of organization-defined software components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 4 :: CM-5 (3)

<a id="rec-1-53"></a>

### 1.53 UBTU-24-300006 (Automated)

*PDF pages 150-151*

> **Derived for automation** (not CIS text): STIG UBTU-24-300006

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system library files must have mode "755" or less permissive.

```
GROUP ID: V-270696
RULE ID: SV-270696r1066577
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the systemwide shared library files contained in the directories "/lib", "/lib64", and "/usr/lib" have mode "755" or less permissive by using the following command:

```
$ sudo find /lib /lib64 /usr/lib -perm /022 -type f -exec stat -c "%n %a" '{}' \;
```

If any files are found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the library files to be protected from unauthorized access. Run the following command:

```
$ sudo find /lib /lib64 /usr/lib -perm /022 -type f -exec chmod 755 '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-54"></a>

### 1.54 UBTU-24-300007 (Automated)

*PDF pages 152-153*

> **Derived for automation** (not CIS text): STIG UBTU-24-300007

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system library files must be owned by "root".

```
GROUP ID: V-270697
RULE ID: SV-270697r1066580
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the systemwide shared library files contained in the directories "/lib", "/lib64", and "/usr/lib" are owned by "root" by using the following command:

```
$ sudo find /lib /usr/lib /lib64 ! -user root -type f -exec stat -c "%n %U" '{}' \;
```

If any systemwide library file is returned, this is a finding.

#### Remediation

Configure the operating system library files to be protected from unauthorized access. Run the following command:

```
$ sudo find /lib /usr/lib /lib64 ! -user root -type f -exec chown root '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-55"></a>

### 1.55 UBTU-24-300008 (Automated)

*PDF pages 154-155*

> **Derived for automation** (not CIS text): STIG UBTU-24-300008

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system library directories must be owned by "root".

```
GROUP ID: V-270698
RULE ID: SV-270698r1066583
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the systemwide shared library directories "/lib", "/lib64", and "/usr/lib" are owned by "root" by using the following command:

```
$ sudo find /lib /usr/lib /lib64 ! -user root -type d -exec stat -c "%n %U" '{}' \;
```

If any systemwide library directory is returned, this is a finding.

#### Remediation

Configure the library files and their respective parent directories to be protected from unauthorized access. Run the following command:

```
$ sudo find /lib /usr/lib /lib64 ! -user root -type d -exec chown root '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-56"></a>

### 1.56 UBTU-24-300009 (Automated)

*PDF pages 156-157*

> **Derived for automation** (not CIS text): STIG UBTU-24-300009

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system library files must be group-owned by "root".

```
GROUP ID: V-270699
RULE ID: SV-270699r1066586
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the systemwide library files contained in the directories "/lib", "/lib64", and "/usr/lib" are group-owned by "root", or a required system account, by using the following command:

```
$ sudo find /lib /lib64 /usr/lib /usr/lib64 ! -group root -type f -exec stat -c "%n %G" '{}' \;
```

If any systemwide shared library file is returned and is not group-owned by a required system account, this is a finding.

#### Remediation

Configure the operating system library files to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command file not group-owned by "root" or a required system account:

```
$ sudo chgrp root [FILE]
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-57"></a>

### 1.57 UBTU-24-300010 (Automated)

*PDF pages 158-159*

> **Derived for automation** (not CIS text): STIG UBTU-24-300010

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system library directories must be group-owned by "root".

```
GROUP ID: V-270700
RULE ID: SV-270700r1066589
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to operating systems with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the systemwide library directories "/lib", "/lib64", and "/usr/lib" are group-owned by "root" by using the following command:

```
$ sudo find /lib /usr/lib /lib64 ! -group root -type d -exec stat -c "%n %G" '{}' \;
```

If any systemwide shared library directory is returned, this is a finding.

#### Remediation

Configure the operating system library directories to be protected from unauthorized access. Run the following command:

```
$ sudo find /lib /usr/lib /lib64 ! -group root -type d -exec chgrp root '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-58"></a>

### 1.58 UBTU-24-300011 (Automated)

*PDF pages 160-161*

> **Derived for automation** (not CIS text): STIG UBTU-24-300011

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have system commands set to a mode of "755" or less permissive.

```
GROUP ID: V-270701
RULE ID: SV-270701r1066592
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to the operating system with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system commands contained in the following directories have mode "755" or less permissive by using the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin -perm /022 -type f -exec stat -c "%n %a" '{}' \;
```

If any files are found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the operating system commands to be protected from unauthorized access. Run the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin -perm /022 -type f -exec chmod 755 '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-59"></a>

### 1.59 UBTU-24-300012 (Automated)

*PDF pages 162-163*

> **Derived for automation** (not CIS text): STIG UBTU-24-300012

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have system commands owned by "root" or a system account.

```
GROUP ID: V-270702
RULE ID: SV-270702r1066595
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to the operating system with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system commands contained in the following directories are owned by "root", or a required system account, by using the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin ! -user root -type f -exec stat -c "%n %U" '{}' \;
```

If any system commands are returned and are not owned by a required system account, this is a finding.

#### Remediation

Configure the system commands and their respective parent directories to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command file not owned by "root" or a required system account:

```
$ sudo chown root [FILE]
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-60"></a>

### 1.60 UBTU-24-300013 (Automated)

*PDF pages 164-165*

> **Derived for automation** (not CIS text): STIG UBTU-24-300013

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have system commands group-owned by "root" or a system account.

```
GROUP ID: V-270703
RULE ID: SV-270703r1066598
```

#### Rationale

If the operating system were to allow any user to make changes to software libraries, then those changes might be implemented without undergoing the appropriate testing and approvals that are part of a robust change management process.

This requirement applies to the operating system with software libraries that are accessible and configurable, as in the case of interpreted languages. Software libraries also include privileged programs that execute with escalated privileges. Only qualified and authorized individuals must be allowed to obtain access to information system components for purposes of initiating changes, including upgrades and modifications.

#### Audit

Verify the system commands contained in the following directories are group-owned by "root" or a required system account by using the following command:

```
$ find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin \-type f -perm -u=x -exec stat --format="%n %G" {} + |  \awk '$2 != "root" && $2 != "daemon" && $2 != "adm" && $2 != "shadow" && $2 != "mail" && $2 != "crontab" && $2 != "_ssh"'
```

Note: The above command uses awk to filter out common system accounts. If your system uses other required system accounts, add them to the awk condition to filter them out of the results. If any system commands are returned that are not group-owned by a required system account, this is a finding.

#### Remediation

Configure the operating system commands to be protected from unauthorized access. Run the following command, replacing "[FILE]" with any system command file not group-owned by "root" or a required system account:

```
$ sudo chgrp root [SYSTEMACCOUNT] [FILE]
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001499 Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)

- NIST SP 800-53 Revision 4 :: CM-5 (6)

- NIST SP 800-53 Revision 5 :: CM-5 (6)

- NIST SP 800-53A :: CM-5 (6).1

<a id="rec-1-61"></a>

### 1.61 UBTU-24-300014 (Automated)

*PDF pages 166-167*

> **Derived for automation** (not CIS text): STIG UBTU-24-300014

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must prevent the use of dictionary words for passwords.

```
GROUP ID: V-270704
RULE ID: SV-270704r1066601
```

#### Rationale

If the operating system allows the user to select passwords based on dictionary words, then this increases the chances of password compromise by increasing the opportunity for successful guesses and brute-force attacks.

#### Audit

Verify the operating system uses the "cracklib" library to prevent the use of dictionary words with the following command:

```
$ grep dictcheck /etc/security/pwquality.conf

dictcheck = 1
```

If "dictcheck" is not set to "1", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to prevent the use of dictionary words for passwords. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
dictcheck = 1
```

#### References

1. CIS Recommendation "Ensure preventing the use of dictionary words for passwords is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-62"></a>

### 1.62 UBTU-24-300016 (Automated)

*PDF pages 168-169*

> **Derived for automation** (not CIS text): STIG UBTU-24-300016

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that when passwords are changed or new passwords are established, pwquality must be used.

```
GROUP ID: V-270705
SV-270705r1066604
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. "pwquality" enforces complex password construction configuration and has the ability to limit brute-force attacks on the system.

#### Audit

Verify the operating system uses "pwquality" to enforce the password complexity rules. Verify the "pwquality" module is being enforced with the following command:

```
$ grep -i enforcing /etc/security/pwquality.conf

enforcing = 1
```

If "enforcing" is not "1", is commented out, or is missing, this is a finding. Check for the use of "pwquality" by using the following command:

```
$ cat /etc/pam.d/common-password | grep requisite | grep pam_pwquality

password     requisite     pam_pwquality.so retry=3
```

If "retry" is set to "0" or is greater than "3", or is missing, this is a finding.

#### Remediation

Configure the operating system to use "pwquality" to enforce password complexity rules. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
enforcing = 1
```

Add or modify the following line in the "/etc/pam.d/common-password" file:

```
password requisite pam_pwquality.so retry=3
```

Note: The value of "retry" should be between "1" and "3".

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-63"></a>

### 1.63 UBTU-24-300017 (Automated)

*PDF pages 170-171*

> **Derived for automation** (not CIS text): STIG UBTU-24-300017

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must enforce a delay of at least four seconds between logon prompts following a failed logon attempt.

```
GROUP ID: V-270706
RULE ID: SV-270706r1068361
```

#### Rationale

Limiting the number of logon attempts over a certain time interval reduces the chances that an unauthorized user may gain access to an account.

#### Audit

Verify the operating system enforces a delay of at least four seconds between logon prompts following a failed logon attempt by using the following command:

```
$ grep pam_faildelay /etc/pam.d/common-auth

auth     required     pam_faildelay.so     delay=4000000
```

If "delay" is not set to "4000000" or greater, the line is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce a delay of at least four seconds between logon prompts following a failed logon attempt. Add or modify the following line in the "/etc/pam.d/common-auth" file:

```
auth     required     pam_faildelay.so     delay=4000000
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-64"></a>

### 1.64 UBTU-24-300021 (Automated)

*PDF pages 172-173*

> **Derived for automation** (not CIS text): STIG UBTU-24-300021

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must require users to reauthenticate for privilege escalation or when changing roles.

```
GROUP ID: V-270707
RULE ID: SV-270707r1066610
```

#### Rationale

Without reauthentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user reauthenticate.

Satisfies: SRG-OS-000373-GPOS-00156, SRG-OS-000373-GPOS-00157

#### Audit

Verify the "/etc/sudoers" file has no occurrences of "NOPASSWD" or "!authenticate" by using the following command:

```
$ sudo grep -Ei '(nopasswd|!authenticate)' /etc/sudoers /etc/sudoers.d/*
```

If any occurrences of "NOPASSWD" or "!authenticate" return from the command, this is a finding.

#### Remediation

Remove any occurrence of "NOPASSWD" or "!authenticate" found in "/etc/sudoers" file or files in the "/etc/sudoers.d" directory.

#### References

1. CIS Recommendations "Ensure re-authentication for privilege escalation is not disabled globally" & "Ensure users must provide password for privilege escalation"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

CCI-004895 Permit users to invoke the trusted communications path for communications between the user and the organization-defined security functions, including at a minimum, authentication and re-authentication.

- NIST SP 800-53 Revision 5 :: SC-11 b CCI-002038 The organization requires users to reauthenticate upon organization-defined circumstances or situations requiring reauthentication.

- NIST SP 800-53 Revision 4 :: IA-11

<a id="rec-1-65"></a>

### 1.65 UBTU-24-300022 (Automated)

*PDF pages 174-175*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-300022

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must be configured so that remote X connections are disabled, unless to fulfill documented and validated mission requirements.

```
GROUP ID: V-270708
RULE ID: SV-270708r1066613
```

#### Rationale

The security risk of using X11 forwarding is that the client's X11 display server may be exposed to attack when the SSH client requests forwarding. A system administrator may have a stance in which they want to protect clients that may expose themselves to attack by unwittingly requesting X11 forwarding, which can warrant a ''no'' setting.

X11 forwarding should be enabled with caution. Users with the ability to bypass file permissions on the remote host (for the user's X11 authorization database) can access the local X11 display through the forwarded connection. An attacker may then be able to perform activities such as keystroke monitoring if the ForwardX11Trusted option is also enabled.

If X11 services are not required for the system's intended function, they should be disabled or restricted as appropriate to the system's needs.

#### Audit

Verify that X11 forwarding is disabled by using the following command:

```
$ sudo grep -ir x11forwarding /etc/ssh/sshd_config* | grep -v "^#"

X11Forwarding no
```

If "X11Forwarding" is set to "yes" and is not documented with the information system security officer (ISSO) as an operational requirement, is commented out, is missing, or conflicting results are returned, this is a finding.

#### Remediation

Configure the SSH server to disable X11 forwarding. Add or modify the following line in the "/etc/ssh/sshd_config" file:

```
X11Forwarding no
```

Restart the SSH daemon for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### References

1. CIS Recommendation "Ensure sshd DisableForwarding is enabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-66"></a>

### 1.66 UBTU-24-300023 (Automated)

*PDF pages 176-177*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-300023

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system SSH daemon must prevent remote hosts from connecting to the proxy display.

```
GROUP ID: V-270709
RULE ID: SV-270709r1066616
```

#### Rationale

When X11 forwarding is enabled, there may be additional exposure to the server and client displays if the sshd proxy display is configured to listen on the wildcard address. By default, sshd binds the forwarding server to the loopback address and sets the hostname part of the DISPLAY environment variable to localhost. This prevents remote hosts from connecting to the proxy display.

#### Audit

Verify the SSH server prevents remote hosts from connecting to the proxy display by using the following command:

```
$ sudo grep -ir x11uselocalhost /etc/ssh/sshd_config*

X11UseLocalhost yes
```

If "X11UseLocalhost" is set to "no", is commented out, is missing, or conflicting results are returned, this is a finding.

#### Remediation

Configure the SSH server to prevent remote hosts from connecting to the proxy display. Add or modify the following line in the "/etc/ssh/sshd_config" file:

```
X11UseLocalhost yes
```

Restart the SSH daemon for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-67"></a>

### 1.67 UBTU-24-300024 (Automated)

*PDF pages 178-178*

> **Derived for automation** (not CIS text): STIG UBTU-24-300024

#### Profile Applicability

- SEVERITY: CAT III

#### Description

Ubuntu 24.04 LTS must display the date and time of the last successful account logon upon logon.

```
GROUP ID: V-270710
RULE ID: SV-270710r1066619
```

#### Rationale

Configuration settings are the set of parameters that can be changed in hardware, software, or firmware components of the system that affect the security posture and/or functionality of the system. Security-related parameters are those parameters impacting the security state of the system, including the parameters required to satisfy other security control requirements. Security-related parameters include, for example, registry settings; account, file, directory permission settings; and settings for functions, ports, protocols, services, and remote connections.

#### Audit

Verify users are provided with feedback on when account accesses last occurred with the following command:

```
$ grep pam_lastlog /etc/pam.d/login

session     required      pam_lastlog.so showfailed
```

If the line containing "pam_lastlog" is not set to "required", or the "silent" option is present, or the line is commented out, or the line is missing , this is a finding.

#### Remediation

Configure Ubuntu 24.04 LTS to provide users with feedback on when account accesses last occurred by setting the required configuration options in "/etc/pam.d/login". Add the following line to the top of "/etc/pam.d/login":

```
session     required      pam_lastlog.so showfailed
```

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-68"></a>

### 1.68 UBTU-24-300025 (Automated)

*PDF pages 179-180*

> **Derived for automation** (not CIS text): STIG UBTU-24-300025

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must disable the x86 Ctrl-Alt-Delete key sequence if a graphical user interface is installed.

```
GROUP ID: V-270711
RULE ID: SV-270711r1066622
```

#### Rationale

A locally logged-on user who presses Ctrl-Alt-Delete, when at the console, can reboot the system. If accidentally pressed, as could happen in the case of a mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot. In the graphical environment, risk of unintentional reboot from the Ctrl-Alt-Delete sequence is reduced because the user will be prompted before any action is taken.

#### Audit

Verify the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed when using a graphical user interface by using the following command: Note: If no graphical user interface is installed, this requirement is not applicable.

```
$ gsettings get org.gnome.settings-daemon.plugins.media-keys logout

@as []
```

If the "logout" key is bound to an action, is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to disable the Ctrl-Alt-Delete sequence when using a graphical user interface:

```
$ gsettings set org.gnome.settings-daemon.plugins.media-keys logout []
```

Update the dconf settings:

```
$ sudo dconf update
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-69"></a>

### 1.69 UBTU-24-300026 (Automated)

*PDF pages 181-182*

> **Derived for automation** (not CIS text): systemctl status: ctrl-alt-del.target; systemctl disable: ctrl-alt-del.target; systemctl mask: ctrl-alt-del.target; STIG UBTU-24-300026

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must disable the x86 Ctrl-Alt-Delete key sequence.

```
GROUP ID: V-270712
RULE ID: SV-270712r1068363
```

#### Rationale

A locally logged-on user who presses Ctrl-Alt-Delete, when at the console, can reboot the system. If accidentally pressed, as could happen in the case of a mixed OS environment, this can create the risk of short-term loss of availability of systems due to unintentional reboot.

#### Audit

Verify the operating system is not configured to reboot the system when Ctrl-Alt-Delete is pressed by using the following command:

```
$ systemctl status ctrl-alt-del.target

      ctrl-alt-del.target
          Loaded: masked (Reason: Unit ctrl-alt-del.target is masked.)
          Active: inactive (dead)
```

If the "ctrl-alt-del.target" is not masked, this is a finding.

#### Remediation

Configure the system to disable the Ctrl-Alt-Delete sequence for the command line with the following commands:

```
$ sudo systemctl disable ctrl-alt-del.target
[...]

$ sudo systemctl mask ctrl-alt-del.target
Created symlink /etc/systemd/system/ctrl-alt-del.target ? /dev/null.
```

Reload the daemon to take effect:

```
$ sudo systemctl daemon-reload
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-70"></a>

### 1.70 UBTU-24-300027 (Automated)

*PDF pages 183-184*

> **Derived for automation** (not CIS text): STIG UBTU-24-300027

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must not have accounts configured with blank or null passwords.

```
GROUP ID: V-270713
RULE ID: SV-270713r1066628
```

#### Rationale

If an account has an empty password, anyone could log on and run commands with the privileges of that account. Accounts with empty passwords must never be used in operational environments.

#### Audit

Verify all accounts on the system to have a password by using the following command:

```
$ sudo awk -F: '!$2 {print $1}' /etc/shadow
```

If the command returns any results, this is a finding.

#### Remediation

Configure all accounts on the system to have a password or lock the account by using the following commands: Set the account password:

```
$ sudo passwd <username>
```

Or lock the account:

```
$ sudo passwd -l <username>
```

#### References

1. CIS Recommendation "Ensure /etc/shadow password fields are not empty"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-71"></a>

### 1.71 UBTU-24-300028 (Automated)

*PDF pages 185-186*

> **Derived for automation** (not CIS text): STIG UBTU-24-300028

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must not allow accounts configured in Pluggable Authentication Modules (PAM) with blank or null passwords.

```
GROUP ID: V-270714
RULE ID: SV-270714r1067119
```

#### Rationale

If an account has an empty password, anyone could log on and run commands with the privileges of that account. Accounts with empty passwords must never be used in operational environments.

#### Audit

To verify that null passwords cannot be used, run the following command:

```
$ grep nullok /etc/pam.d/common-auth /etc/pam.d/common-password
```

If this produces any output, this is a finding.

#### Remediation

If an account is configured for password authentication but does not have an assigned password, it is possible to log on to the account without authenticating. Remove any instances of the "nullok" option in "/etc/pam.d/common-password" to prevent logons with empty passwords.

#### References

1. CIS Recommendation "Ensure pam_unix does not include nullok"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-72"></a>

### 1.72 UBTU-24-300029 (Automated)

*PDF pages 187-188*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-300029

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all events that affect the systemd journal files.

```
GROUP ID: V-270715
RULE ID: SV-270715r1066634
```

#### Rationale

Once an attacker establishes access to a system, the attacker often attempts to create a persistent method of reestablishing access. One way to accomplish this is for the attacker to modify system level binaries and their operation. Auditing the systemd journal files provides logging that can be used for forensic purposes.

To address access requirements, many operating systems may be integrated with enterprise level authentication/access/auditing mechanisms that meet or exceed access control policy requirements.

#### Audit

Verify the audit system generates audit records for all events that affect "/var/log/journal" by using the following command:

```
$ sudo auditctl -l | grep journal

-w /var/log/journal -p wa -k systemd_journal
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for events that affect "/var/log/journal". Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /var/log/journal -p wa -k systemd_journal
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-73"></a>

### 1.73 UBTU-24-300030 (Automated)

*PDF pages 189-190*

> **Derived for automation** (not CIS text): STIG UBTU-24-300030

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system default filesystem permissions must be defined in such a way that all authenticated users can read and modify only their own files.

```
GROUP ID: V-270716
RULE ID: SV-270716r1066637
```

#### Rationale

Setting the most restrictive default permissions ensures newly created accounts do not have unnecessary access.

#### Audit

Verify the operating system defines default permissions for all authenticated users in such a way that the user can read and modify only their own files by using the following command:

```
$ grep -i '^\s*umask' /etc/login.defs

UMASK 077
```

If the "UMASK" variable is set to "000", this is a finding with the severity raised to a CAT I. If "UMASK" is not set to "077", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to define the default permissions for all authenticated users in such a way that the user can read and modify only their own files. Add or modify the following line in the "/etc/login.defs" file:

```
UMASK 077
```

#### References

1. CIS Recommendation "Ensure default user umask is 077 or more restrictive"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-74"></a>

### 1.74 UBTU-24-300031 (Automated)

*PDF pages 191-192*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-300031

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must not allow unattended or automatic login via SSH.

```
GROUP ID: V-270717
RULE ID: SV-270717r1067177
```

#### Rationale

Failure to restrict system access to authenticated users negatively impacts the operating system security.

#### Audit

Verify that unattended or automatic login via SSH is disabled by using the following command:

```
$ egrep -r '(Permit(.*?)(Passwords|Environment))' /etc/ssh/sshd_config

PermitEmptyPasswords no
PermitUserEnvironment no
```

If "PermitEmptyPasswords" and "PermitUserEnvironment" are not set to "no", are commented out, are missing, or conflicting results are returned, this is a finding.

#### Remediation

Configure the SSH server to not allow unattended or automatic login to the system. Add or modify the following lines in the "/etc/ssh/sshd_config" file:

```
PermitEmptyPasswords no
PermitUserEnvironment no
```

Restart the SSH daemon for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### References

1. CIS Recommendations "Ensure sshd PermitEmptyPasswords is disabled and Ensure sshd PermitUserEnvironment is disabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-000366 Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b

- NIST SP 800-53 Revision 4 :: CM-6 b

- NIST SP 800-53 Revision 5 :: CM-6 b

- NIST SP 800-53A :: CM-6.1 (iv)

<a id="rec-1-75"></a>

### 1.75 UBTU-24-300039 (Automated)

*PDF pages 193-194*

> **Derived for automation** (not CIS text): STIG UBTU-24-300039

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must disable automatic mounting of Universal Serial Bus (USB) mass storage driver.

```
GROUP ID: V-270718
RULE ID: SV-270718r1067128
```

#### Rationale

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

Peripherals include, but are not limited to, such devices as flash drives, external storage, and printers.

#### Audit

Verify the operating system disables ability to load the USB storage kernel module by using the following command:

```
$ sudo grep usb-storage /etc/modprobe.d/* | grep "/bin/true"

/etc/modprobe.d/DISASTIG.conf:install usb-storage /bin/true
```

If the command does not return any output, or the line is commented out, this is a finding. Verify the operating system disables the ability to use USB mass storage device.

```
$ sudo grep usb-storage /etc/modprobe.d/* | grep -i "blacklist"

/etc/modprobe.d/DISASTIG.conf:blacklist usb-storage
```

If the command does not return any output, or the line is commented out, this is a finding.

#### Remediation

Configure the operating system to disable using the USB storage kernel module. Create and/or append a custom file under "/etc/modprobe.d/" to contain the following:

```
$ sudo su -c "echo install usb-storage /bin/true >> /etc/modprobe.d/DISASTIG.conf"
```

Configure the operating system to disable the ability to use USB mass storage devices.

```
$ sudo su -c "echo blacklist usb-storage >> /etc/modprobe.d/DISASTIG.conf"
```

#### References

1. CIS Recommendation "Ensure usb-storage kernel module is not available"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 13.7 Manage USB Devices<br>If USB storage devices are required, enterprise software should be used that can configure systems to allow the use of specific devices. An inventory of such devices should be maintained. |  | ● | ● |

#### Additional Information

CCI-001958 Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3

- NIST SP 800-53 Revision 5 :: IA-3

CCI-003959 Prohibit the use or connection of unauthorized hardware components.

- NIST SP 800-53 Revision 5 :: CM-7 (9) (b)

<a id="rec-1-76"></a>

### 1.76 UBTU-24-300041 (Manual)

*PDF pages 195-197*

> **Derived for automation** (not CIS text): STIG UBTU-24-300041

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured to prohibit or restrict the use of functions, ports, protocols, and/or services, as defined in the PPSM CAL and vulnerability assessments.

```
GROUP ID: V-270719
RULE ID: SV-270719r1067172
```

#### Rationale

To prevent unauthorized connection of devices, unauthorized transfer of information, or unauthorized tunneling (i.e., embedding of data types within data types), organizations must disable or restrict unused or unnecessary physical and logical ports/protocols on information systems.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services provided by default may not be necessary to support essential organizational operations. Additionally, it is sometimes convenient to provide multiple services from a single component (e.g., VPN and IPS); however, doing so increases risk over limiting the services provided by any one component.

To support the requirements and principles of least functionality, the operating system must support the organizational requirements, providing only essential capabilities and limiting the use of ports, protocols, and/or services to only those required, authorized, and approved to conduct official business or to address authorized quality of life issues.

#### Audit

Check the firewall configuration for any unnecessary or prohibited functions, ports, protocols, and/or services by using the following command:

```
$ sudo ufw show raw

Chain INPUT (policy ACCEPT 0 packets, 0 bytes)
pkts      bytes target     prot opt in     out     source destination

Chain FORWARD (policy ACCEPT 0 packets, 0 bytes)
pkts      bytes target     prot opt in     out     source destination

Chain OUTPUT (policy ACCEPT 0 packets, 0 bytes)
pkts      bytes target     prot opt in     out     source destination
```

Ask the system administrator for the site or program PPSM CLSA. Verify the services allowed by the firewall match the PPSM CLSA. If there are any additional ports, protocols, or services that are not included in the PPSM CLSA, this is a finding. If there are any ports, protocols, or services that are prohibited by the PPSM CAL, this is a finding.

#### Remediation

Add all ports, protocols, or services allowed by the PPSM CLSA by using the following command:

```
$ sudo ufw allow <direction> <port/protocol/service>
```

Where the direction is "in" or "out" and the port is the one corresponding to the protocol or service allowed. To deny access to ports, protocols, or services, use:

```
$ sudo ufw deny <direction> <port/protocol/service>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

CCI-000382 Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7

- NIST SP 800-53 Revision 4 :: CM-7 b

- NIST SP 800-53 Revision 5 :: CM-7 b

- NIST SP 800-53A :: CM-7.1 (iii)

<a id="rec-1-77"></a>

### 1.77 UBTU-24-400000 (Automated)

*PDF pages 198-199*

> **Derived for automation** (not CIS text): STIG UBTU-24-400000

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must uniquely identify interactive users.

```
GROUP ID: V-270720
RULE ID: SV-270720r1066649
```

#### Rationale

To ensure accountability and prevent unauthenticated access, organizational users must be identified and authenticated to prevent potential misuse and compromise of the system.

Organizational users include organizational employees or individuals the organization deems to have equivalent status of employees (e.g., contractors). Organizational users (and processes acting on behalf of users) must be uniquely identified and authenticated to all accesses, except for the following:

1. Accesses explicitly identified and documented by the organization. Organizations document specific user actions that can be performed on the information system without identification or authentication; and

2. Accesses that occur through authorized use of group authenticators without individual authentication. Organizations may require unique identification of individuals in group accounts (e.g., shared privilege accounts) or for detailed accountability of individual activity.

Satisfies: SRG-OS-000104-GPOS-00051, SRG-OS-000121-GPOS-00062

#### Audit

Verify the operating system contains no duplicate User IDs (UIDs) for interactive users by using the following command:

```
$ awk -F ":" 'list[$3]++{print $1, $3}' /etc/passwd
```

If output is produced and the accounts listed are interactive user accounts, this is a finding.

#### Remediation

Edit the file "/etc/passwd" and provide each interactive user account that has a duplicate UID with a unique UID.

#### References

1. CIS Recommendation "Ensure root account is locked"

#### Additional Information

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

<a id="rec-1-78"></a>

### 1.78 UBTU-24-400020 (Automated)

*PDF pages 200-201*

> **Derived for automation** (not CIS text): STIG UBTU-24-400020

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Ubuntu 24.04 LTS must implement smart card logins for multifactor authentication for local and network access to privileged and nonprivileged accounts.

```
GROUP ID: V-270721
RULE ID: SV-270721r1066652
```

#### Rationale

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased.

Multifactor authentication requires using two or more factors to achieve authentication.

Factors include:

1. Something a user knows (e.g., password/PIN);

2. Something a user has (e.g., cryptographic identification device, token); and

3. Something a user is (e.g., biometric).

A privileged account is defined as an information system account with authorizations of a privileged user.

Network access is defined as access to an information system by a user (or a process acting on behalf of a user) communicating through a network (e.g., local area network, wide area network, or the internet).

The DOD common access card (CAC) with DOD-approved PKI is an example of multifactor authentication.

Satisfies: SRG-OS-000105-GPOS-00052, SRG-OS-000107-GPOS-00054, SRG-OS-000106-GPOS-00053, SRG-OS-000108-GPOS-00055

#### Audit

Verify that the "pam_pkcs11.so" module is configured with the following command:

```
$ grep -r pam_pkcs11.so /etc/pam.d/common-auth

auth    [success=2 default=ignore] pam_pkcs11.so
```

If the module is not configured, is missing, or commented out, this is a finding.

#### Remediation

Configure Ubuntu 24.04 LTS to use multifactor authentication for access to accounts. Add or update "pam_pkcs11.so" in "/etc/pam.d/common-auth" to match the following line:

```
auth    [success=2 default=ignore] pam_pkcs11.so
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

<a id="rec-1-79"></a>

### 1.79 UBTU-24-400030 (Automated)

*PDF pages 202-203*

> **Derived for automation** (not CIS text): STIG UBTU-24-400030

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must implement smart card logins for multifactor authentication for local and network access to privileged and nonprivileged accounts over SSH.

```
GROUP ID: V-270722
RULE ID: SV-270722r1067130
```

#### Rationale

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased.

Multifactor authentication requires using two or more factors to achieve authentication.

Factors include:

1. Something a user knows (e.g., password/PIN);

2. Something a user has (e.g., cryptographic identification device, token); and

3. Something a user is (e.g., biometric).

A privileged account is defined as an information system account with authorizations of a privileged user.

Network access is defined as access to an information system by a user (or a process acting on behalf of a user) communicating through a network (e.g., local area network, wide area network, or the internet).

The DOD common access card (CAC) with DOD-approved PKI is an example of multifactor authentication.

Satisfies: SRG-OS-000105-GPOS-00052, SRG-OS-000106-GPOS-00053, SRG-OS-000107-GPOS-00054, SRG-OS-000108-GPOS-00055

#### Audit

Verify the sshd daemon allows public key authentication with the following command:

```
$ sudo grep -r ^PubkeyAuthentication /etc/ssh/sshd_config*

/etc/ssh/sshd_config:PubkeyAuthentication yes
```

If "PubkeyAuthentication" is not set to "yes", is commented out, is missing, or conflicting results are returned, this is a finding.

#### Remediation

Configure the operating system to use multifactor authentication for access to accounts. Set the sshd option "PubkeyAuthentication" to "yes" in the "/etc/ssh/sshd_config" file.

```
PubkeyAuthentication yes
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.4 Require MFA for Remote Network Access<br>Require MFA for remote network access. | ● | ● | ● |
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

CCI-000765 Implement multifactor authentication for network access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)

- NIST SP 800-53 Revision 4 :: IA-2 (1)

- NIST SP 800-53 Revision 5 :: IA-2 (1)

- NIST SP 800-53A :: IA-2 (1).1

<a id="rec-1-80"></a>

### 1.80 UBTU-24-400060 (Automated)

*PDF pages 204-205*

> **Derived for automation** (not CIS text): STIG UBTU-24-400060

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must electronically verify personal identity verification (PIV) credentials.

```
GROUP ID: V-270723
RULE ID: SV-270723r1066658
```

#### Rationale

The use of PIV credentials facilitates standardization and reduces the risk of unauthorized access.

DOD has mandated the use of the common access card (CAC) to support identity management and personal authentication for systems covered under Homeland Security Presidential Directive (HSPD) 12, as well as making the CAC a primary component of layered protection for national security systems.

#### Audit

Verify the operating system electronically verifies PIV credentials via certificate status checking by using the following command:

```
$ sudo grep use_pkcs11_module /etc/pam_pkcs11/pam_pkcs11.conf | sudo awk '/pkcs11_module opensc {/,/}/' /etc/pam_pkcs11/pam_pkcs11.conf | grep cert_policy | grep ocsp_on

cert_policy = ca,signature,ocsp_on;
```

If every returned "cert_policy" line is not set to "ocsp_on", the line is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to do certificate status checking for multifactor authentication. Add or modify all "cert_policy" lines in the "/etc/pam_pkcs11/pam_pkcs11.conf" file with the following:

```
ocsp_on
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.4 Require MFA for Remote Network Access<br>Require MFA for remote network access. | ● | ● | ● |
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

CCI-001954 Electronically verifies Personal Identity Verification-compliant credentials.

- NIST SP 800-53 Revision 4 :: IA-2 (12)

- NIST SP 800-53 Revision 5 :: IA-2 (12)

<a id="rec-1-81"></a>

### 1.81 UBTU-24-400110 (Automated)

*PDF pages 206-207*

> **Derived for automation** (not CIS text): STIG UBTU-24-400110

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must prevent direct login into the root account.

```
GROUP ID: V-270724
RULE ID: SV-270724r1066661
```

#### Rationale

To ensure individual accountability and prevent unauthorized access, organizational users must be individually identified and authenticated.

A group authenticator is a generic account used by multiple individuals. Use of a group authenticator alone does not uniquely identify individual users. Examples of the group authenticator is the Unix OS "root" user account, the Windows "Administrator" account, the "sa" account, or a "helpdesk" account.

For example, the Unix and Windows operating systems offer a "switch user" capability allowing users to authenticate with their individual credentials and, when needed, "switch" to the administrator role. This method provides for unique individual authentication prior to using a group authenticator.

Users (and any processes acting on behalf of users) must be uniquely identified and authenticated for all accesses other than those accesses explicitly identified and documented by the organization, which outlines specific user actions that can be performed on the operating system without identification or authentication.

Requiring individuals to be authenticated with an individual authenticator prior to using a group authenticator allows for traceability of actions, as well as adding an additional level of protection of the actions that can be taken with group account knowledge.

#### Audit

Verify the operating system prevents direct logins to the root account by using the following command:

```
$ sudo passwd -S root

root L 08/09/2022 0 99999 7 -1
```

If the output does not contain "L" in the second field to indicate the account is locked, this is a finding.

#### Remediation

Configure the operating system to prevent direct logins to the root account by using the following command:

```
$ sudo passwd -l root
```

#### References

1. CIS Recommendation "Ensure root account is locked"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-004045 Require users to be individually authenticated before granting access to the shared accounts or resources.

- NIST SP 800-53 Revision 5 :: IA-2 (5)

CCI-000770 The organization requires individuals to be authenticated with an individual authenticator when a group authenticator is employed.

- NIST SP 800-53 :: IA-2 (5) (b)

- NIST SP 800-53 Revision 4 :: IA-2 (5)

- NIST SP 800-53A :: IA-2 (5).2 (ii)

<a id="rec-1-82"></a>

### 1.82 UBTU-24-400220 (Automated)

*PDF pages 208-209*

> **Derived for automation** (not CIS text): STIG UBTU-24-400220

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must store only encrypted representations of passwords.

```
GROUP ID: V-270725
RULE ID: SV-270725r1066664
```

#### Rationale

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. If the information system or application allows the user to consecutively reuse their password when that password has exceeded its defined lifetime, the end result is a password that is not changed as per policy requirements.

#### Audit

Verify the operating system stores only encrypted representations of passwords with the following command:

```
$ grep pam_unix.so /etc/pam.d/common-password

password [success=1 default=ignore] pam_unix.so obscure sha512 shadow remember=5 rounds=100000
```

If "sha512" is missing from the "pam_unix.so" line, this is a finding.

#### Remediation

Configure the operating system to store encrypted representations of passwords. Add or modify the following line in the "/etc/pam.d/common-password" file:

```
password [success=1 default=ignore] pam_unix.so obscure sha512 shadow remember=5 rounds=100000
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

CCI-004062 For password-based authentication, store passwords using an approved salted key derivation function, preferably using a keyed hash.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (d) CCI-000196 The information system, for password-based authentication, stores only cryptographically-protected passwords.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-83"></a>

### 1.83 UBTU-24-400260 (Automated)

*PDF pages 210-211*

> **Derived for automation** (not CIS text): STIG UBTU-24-400260

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enforce password complexity by requiring at least one uppercase character be used.

```
GROUP ID: V-270726
RULE ID: SV-270726r1066667
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Verify the operating system enforces password complexity by requiring at least one uppercase character be used by using the following command:

```
$ grep -i ucredit /etc/security/pwquality.conf

ucredit = -1
```

If "ucredit" is greater than "-1", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce password complexity by requiring that at least one uppercase character be used. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
ucredit = -1
```

#### References

1. CIS Recommendation "Ensure password creation requirements are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h) CCI-000192 The information system enforces password complexity by the minimum number of upper case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-84"></a>

### 1.84 UBTU-24-400270 (Automated)

*PDF pages 212-213*

> **Derived for automation** (not CIS text): STIG UBTU-24-400270

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enforce password complexity by requiring at least one lowercase character be used.

```
GROUP ID: V-270727
RULE ID: SV-270727r1066670
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Verify the operating system enforces password complexity by requiring that at least one lowercase character be used by using the following command:

```
$ grep -i lcredit /etc/security/pwquality.conf

lcredit = -1
```

If "lcredit" is greater than "-1", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce password complexity by requiring that at least one lowercase character be used. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
lcredit = -1
```

#### References

1. CIS Recommendation "Ensure password creation requirements are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000193 The information system enforces password complexity by the minimum number of lower case characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-85"></a>

### 1.85 UBTU-24-400280 (Automated)

*PDF pages 214-215*

> **Derived for automation** (not CIS text): STIG UBTU-24-400280

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enforce password complexity by requiring that at least one numeric character be used.

```
GROUP ID: V-270728
RULE ID: SV-270728r1066673
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Verify the operating system enforces password complexity by requiring that at least one numeric character be used by using the following command:

```
$ grep -i dcredit /etc/security/pwquality.conf

dcredit = -1
```

If "dcredit" is greater than "-1", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce password complexity by requiring that at least one numeric character be used. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
dcredit = -1
```

#### References

1. CIS Recommendation "Ensure password creation requirements are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000194 The information system enforces password complexity by the minimum number of numeric characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-86"></a>

### 1.86 UBTU-24-400290 (Automated)

*PDF pages 216-217*

> **Derived for automation** (not CIS text): STIG UBTU-24-400290

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must require the change of at least eight characters when passwords are changed.

```
GROUP ID: V-270729
RULE ID: SV-270729r1066676
```

#### Rationale

If the operating system allows the user to consecutively reuse extensive portions of passwords, this increases the chances of password compromise by increasing the window of opportunity for attempts at guessing and brute-force attacks.

The number of changed characters refers to the number of changes required with respect to the total number of positions in the current password. In other words, characters may be the same within the two passwords; however, the positions of the like characters must be different.

If the password length is an odd number then number of changed characters must be rounded up. For example, a password length of 15 characters must require the change of at least eight characters.

#### Audit

Verify the operating system requires the change of at least eight characters when passwords are changed by using the following command:

```
$ grep -i difok /etc/security/pwquality.conf

difok = 8
```

If "difok" is less than "8", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to require the change of at least eight characters when passwords are changed. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
difok = 8
```

#### References

1. CIS Recommendation "Ensure the number of changed characters in a new password is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-000195 The information system, for password-based authentication, when new passwords are created, enforces that at least an organization-defined number of characters are changed.

- NIST SP 800-53 :: IA-5 (1) (b)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (b)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-87"></a>

### 1.87 UBTU-24-400300 (Automated)

*PDF pages 218-219*

> **Derived for automation** (not CIS text): STIG UBTU-24-400300

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enforce 24 hours/one day as the minimum password lifetime. Passwords for new users must have a 24 hours/one day minimum password lifetime restriction.

```
GROUP ID: V-270730
RULE ID: SV-270730r1066679
```

#### Rationale

Enforcing a minimum password lifetime helps to prevent repeated password changes to defeat the password reuse or history enforcement requirement. If users are allowed to immediately and continually change their password, then the password could be repeatedly changed in a short period of time to defeat the organization's policy regarding password reuse.

#### Audit

Verify the operating system enforces a 24 hours/one day minimum password lifetime for new user accounts by using the following command:

```
$ grep -i pass_min_days /etc/login.defs

PASS_MIN_DAYS    1
```

If "PASS_MIN_DAYS" is less than "1", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce a 24 hours/one day minimum password lifetime. Add or modify the following line in the "/etc/login.defs" file:

```
PASS_MIN_DAYS    1
```

#### References

1. CIS Recommendation "Ensure minimum password days is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h) CCI-000198 The information system enforces minimum password lifetime restrictions.

- NIST SP 800-53 :: IA-5 (1) (d)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (d)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-88"></a>

### 1.88 UBTU-24-400310 (Automated)

*PDF pages 220-221*

> **Derived for automation** (not CIS text): STIG UBTU-24-400310

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enforce a 60-day maximum password lifetime restriction. Passwords for new users must have a 60-day maximum password lifetime restriction.

```
GROUP ID: V-270731
RULE ID: SV-270731r1066682
```

#### Rationale

Any password, no matter how complex, can eventually be cracked. Therefore, passwords need to be changed periodically. If the operating system does not limit the lifetime of passwords and force users to change their passwords, there is the risk that the operating system passwords could be compromised.

#### Audit

Verify the operating system enforces a 60-day maximum password lifetime for new user accounts by using the following command:

```
$ grep -i pass_max_days /etc/login.defs

PASS_MAX_DAYS    60
```

If "PASS_MAX_DAYS" is less than "60", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce a 60-day maximum password lifetime. Add or modify the following line in the "/etc/login.defs" file:

```
PASS_MAX_DAYS    60
```

#### References

1. CIS Recommendation "Ensure password expiration is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h) CCI-000199 The information system enforces maximum password lifetime restrictions.

- NIST SP 800-53 :: IA-5 (1) (d)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (d)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-89"></a>

### 1.89 UBTU-24-400320 (Automated)

*PDF pages 222-223*

> **Derived for automation** (not CIS text): STIG UBTU-24-400320

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enforce a minimum 15-character password length.

```
GROUP ID: V-270732
RULE ID: SV-270732r1066685
```

#### Rationale

The shorter the password, the lower the number of possible combinations that need to be tested before the password is compromised.

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password length is one factor of several that helps to determine strength and how long it takes to crack a password. Use of more characters in a password helps to exponentially increase the time and/or resources required to compromise the

#### Audit

Verify the pwquality configuration file enforces a minimum 15-character password length by using the following command:

```
$ grep -i minlen /etc/security/pwquality.conf

minlen = 15
```

If "minlen" is not "15" or higher, is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce a minimum 15-character password length. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
minlen = 15
```

#### References

1. CIS Recommendation "Ensure password creation requirements are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h) CCI-000205 The information system enforces minimum password length.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (i)

<a id="rec-1-90"></a>

### 1.90 UBTU-24-400330 (Automated)

*PDF pages 224-225*

> **Derived for automation** (not CIS text): STIG UBTU-24-400330

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must enforce password complexity by requiring that at least one special character be used.

```
GROUP ID: V-270733
RULE ID: SV-270733r1066688
```

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity or strength is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor in determining how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Special characters are those characters that are not alphanumeric. Examples include: ~ ! @ # $ % ^ *.

#### Audit

Verify the operating system enforces password complexity by requiring that at least one special character be used by using the following command:

```
$ grep -i ocredit /etc/security/pwquality.conf

ocredit = -1
```

If "ocredit" is greater than "-1", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to enforce password complexity by requiring that at least one special character be used. Add or modify the following line in the "/etc/security/pwquality.conf" file:

```
ocredit = -1
```

#### References

1. CIS Recommendation "Ensure password creation requirements are configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-004066 For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

CCI-001619 The information system enforces password complexity by the minimum number of special characters used.

- NIST SP 800-53 :: IA-5 (1) (a)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (a)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-91"></a>

### 1.91 UBTU-24-400340 (Automated)

*PDF pages 226-227*

> **Derived for automation** (not CIS text): STIG UBTU-24-400340

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must be configured such that Pluggable Authentication Module (PAM) prohibits the use of cached authentications after one day.

```
GROUP ID: V-270734
RULE ID: SV-270734r1066691
```

#### Rationale

If cached authentication information is out-of-date, the validity of the authentication information may be questionable.

#### Audit

Verify that PAM prohibits the use of cached authentications after one day by using the following command: Note: If smart card authentication is not being used on the system, this requirement is not applicable.

```
$ sudo sudo grep offline_credentials_expiration /etc/sssd/sssd.conf /etc/sssd/conf.d/*.conf

offline_credentials_expiration = 1
```

If "offline_credentials_expiration" is not set to a value of "1" in "/etc/sssd/sssd.conf" or in a file with a name ending in .conf in the "/etc/sssd/conf.d/" directory, this is a finding.

#### Remediation

Configure PAM to prohibit the use of cached authentications after one day. Add or modify the following line in the "/etc/sssd/sssd.conf" file, just below the line "[pam]":

```
offline_credentials_expiration = 1
```

Note: It is valid for this configuration to be in a file with a name that ends with ".conf" and does not begin with a "." in the "/etc/sssd/conf.d/" directory instead of the "/etc/sssd/sssd.conf" file.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-002007 Prohibit the use of cached authenticators after an organization-defined time period.

- NIST SP 800-53 Revision 4 :: IA-5 (13)

- NIST SP 800-53 Revision 5 :: IA-5 (13)

<a id="rec-1-92"></a>

### 1.92 UBTU-24-400360 (Automated)

*PDF pages 228-230*

> **Derived for automation** (not CIS text): STIG UBTU-24-400360

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Ubuntu 24.04 LTS, for PKI-based authentication, SSSD must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor.

```
GROUP ID: V-270735
RULE ID: SV-270735r1066694
```

#### Rationale

Without path validation, an informed trust decision by the relying party cannot be made when presented with any certificate not already explicitly trusted.

A trust anchor is an authoritative entity represented via a public key and associated data. It is used in the context of public key infrastructures, X.509 digital certificates, and DNSSEC.

When there is a chain of trust, usually the top entity to be trusted becomes the trust anchor; it can be, for example, a certification authority (CA). A certification path starts with the subject certificate and proceeds through a number of intermediate certificates up to a trusted root certificate, typically issued by a trusted CA.

This requirement verifies that a certification path to an accepted trust anchor is used for certificate validation and that the path includes status information. Path validation is necessary for a relying party to make an informed trust decision when presented with any certificate not already explicitly trusted. Status information for certification paths includes certificate revocation lists or online certificate status protocol responses. Validation of the certificate status information is out of scope for this requirement.

Satisfies: SRG-OS-000066-GPOS-00034, SRG-OS-000775-GPOS-00230

#### Audit

Verify Ubuntu 24.04 LTS, for PKI-based authentication, has valid certificates by constructing a certification path to an accepted trust anchor.

Ensure the pam service is listed under [sssd] with the following command:

```
$ sudo grep -A 1 '^\[sssd\]' /etc/sssd/sssd.conf

[sssd]
services = nss,pam,ssh
```

If "pam" is not listed in services, this is a finding.

Additionally, ensure the pam service is set to use pam for smart card authentication in the [pam] section of /etc/sssd/sssd.conf with the following command:

```
$ sudo grep -A 1 '^\[pam]' /etc/sssd/sssd.conf

[pam]
pam_cert_auth = True
```

If "pam_cert_auth = True" is not returned, this is a finding.

Ensure "ca" is enabled in "certificate_verification" with the following command:

```
$ sudo grep certificate_verification /etc/sssd/sssd.conf

certificate_verification = ca_cert,ocsp
```

If "certificate_verification" is not set to "ca" or the line is commented out, this is a finding.

#### Remediation

Configure Ubuntu 24.04 LTS, for PKI-based authentication, to validate certificates by constructing a certification path to an accepted trust anchor. Add or update the /etc/sssd/sssd.conf so that the following entries are in the correct sections of the file:

```
$ sudo vi /etc/sssd/sssd.conf
[sssd]
services = nss,pam,ssh
config_file_version = 2

[pam]
pam_cert_auth = True

[domain/example.com]
ldap_user_certificate = usercertificate;binary
certificate_verification = ca_cert,ocsp
ca_cert = /etc/ssl/certs/ca-certificates.crt
```

#### Additional Information

CCI-000185 For public key-based authentication, validate certificates by constructing and verifying a certification path to an accepted trust anchor including checking certificate status information.

- NIST SP 800-53 :: IA-5 (2)

- NIST SP 800-53 Revision 4 :: IA-5 (2) (a)

- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (1)

- NIST SP 800-53A :: IA-5 (2).1

CCI-004909 Include only approved trust anchors in trust stores or certificate stores managed by the organization.

- NIST SP 800-53 Revision 5 :: SC-17 b

<a id="rec-1-93"></a>

### 1.93 UBTU-24-400370 (Manual)

*PDF pages 231-232*

> **Derived for automation** (not CIS text): STIG UBTU-24-400370

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must map the authenticated identity to the user or group account for PKI-based authentication.

```
GROUP ID: V-270736
RULE ID: SV-270736r1066697
```

#### Rationale

Without mapping the certificate used to authenticate to the user account, the ability to determine the identity of the individual user or group will not be available for forensic analysis.

#### Audit

Verify that authenticated certificates are mapped to the appropriate user group in the "/etc/sssd/sssd.conf" file with the following command:

```
$ grep -i ldap_user_certificate /etc/sssd/sssd.conf

ldap_user_certificate=userCertificate;binary
```

#### Remediation

Configure sssd to map authenticated certificates to the appropriate user group by adding the following line to the "/etc/sssd/sssd.conf" file:

```
ldap_user_certificate=userCertificate;binary
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.4 Require MFA for Remote Network Access<br>Require MFA for remote network access. | ● | ● | ● |
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

CCI-000187 For public key-based authentication, map the authenticated identity to the account of the individual or group.

- NIST SP 800-53 :: IA-5 (2)

- NIST SP 800-53 Revision 4 :: IA-5 (2) (c)

- NIST SP 800-53 Revision 5 :: IA-5 (2) (a) (2)

- NIST SP 800-53A :: IA-5 (2).1

<a id="rec-1-94"></a>

### 1.94 UBTU-24-400375 (Automated)

*PDF pages 233-235*

> **Derived for automation** (not CIS text): STIG UBTU-24-400375

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system, for PKI-based authentication, Privileged Access Management (PAM) must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor.

```
GROUP ID: V-270737
RULE ID: SV-270737r1067178
```

#### Rationale

Without path validation, an informed trust decision by the relying party cannot be made when presented with any certificate not already explicitly trusted.

A trust anchor is an authoritative entity represented via a public key and associated data. It is used in the context of public key infrastructures, X.509 digital certificates, and DNSSEC.

When there is a chain of trust, usually the top entity to be trusted becomes the trust anchor; it can be, for example, a certification authority (CA). A certification path starts with the subject certificate and proceeds through a number of intermediate certificates up to a trusted root certificate, typically issued by a trusted CA.

This requirement verifies that a certification path to an accepted trust anchor is used for certificate validation and that the path includes status information. Path validation is necessary for a relying party to make an informed trust decision when presented with any certificate not already explicitly trusted. Status information for certification paths includes certificate revocation lists or online certificate status protocol responses. Validation of the certificate status information is out of scope for this requirement.

Satisfies: SRG-OS-000066-GPOS-00034, SRG-OS-000775-GPOS-00230

#### Audit

Verify the operating system, for PKI-based authentication, has valid certificates by constructing a certification path to an accepted trust anchor. Determine which pkcs11 module is being used via the "use_pkcs11_module" in "/etc/pam_pkcs11/pam_pkcs11.conf" and then ensure "ca" is enabled in "cert_policy" by using the following command:

```
$ sudo grep use_pkcs11_module /etc/pam_pkcs11/pam_pkcs11.conf | sudo awk '/pkcs11_module opensc {/,/}/' /etc/pam_pkcs11/pam_pkcs11.conf | grep cert_policy | grep ca

cert_policy = ca,signature,ocsp_on;
```

If "cert_policy" is not set to "ca", the line is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system for PKI-based authentication, to validate certificates by constructing a certification path to an accepted trust anchor. Add or modify all "cert_policy" lines in the "/etc/pam_pkcs11/pam_pkcs11.conf" file with the following:

```
cert_policy = ca,signature,ocsp_on;
```

Note: If the system is missing an "/etc/pam_pkcs11/" directory and an "/etc/pam_pkcs11/pam_pkcs11.conf", find an example to copy into place and modify accordingly at "/usr/share/doc/libpam-pkcs11/examples/pam_pkcs11.conf.example.gz".

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.4 Require MFA for Remote Network Access<br>Require MFA for remote network access. | ● | ● | ● |
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

CCI-000185 For public key-based authentication, validate certificates by constructing and verifying a certification path to an accepted trust anchor including checking certificate status information.

- NIST SP 800-53 :: IA-5 (2)

- NIST SP 800-53 Revision 4 :: IA-5 (2) (a)

- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (1)

- NIST SP 800-53A :: IA-5 (2).1

CCI-004909 Include only approved trust anchors in trust stores or certificate stores managed by the organization.

- NIST SP 800-53 Revision 5 :: SC-17 b

<a id="rec-1-95"></a>

### 1.95 UBTU-24-400380 (Automated)

*PDF pages 236-237*

> **Derived for automation** (not CIS text): STIG UBTU-24-400380

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system for PKI-based authentication, must implement a local cache of revocation data in case of the inability to access revocation information via the network.

```
GROUP ID: V-270738
RULE ID: SV-270738r1066703
```

#### Rationale

Without configuring a local cache of revocation data, there is the potential to allow access to users who are no longer authorized (users with revoked certificates).

#### Audit

Verify the operating system, , for PKI-based authentication, uses local revocation data when unable to access it from the network by using the following command: Note: If smart card authentication is not being used on the system, this is not applicable.

```
$ grep cert_policy /etc/pam_pkcs11/pam_pkcs11.conf | grep  -E -- 'crl_auto|crl_offline'

cert_policy = ca,signature,ocsp_on,crl_auto;
```

If "cert_policy" is not set to include "crl_auto" or "crl_offline", is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system, for PKI-based authentication, to use local revocation data when unable to access the network to obtain it remotely. Add or update the "cert_policy" option in "/etc/pam_pkcs11/pam_pkcs11.conf" to include "crl_auto" or "crl_offline".

```
cert_policy = ca,signature,ocsp_on, crl_auto;
```

If the system is missing an "/etc/pam_pkcs11/" directory and an "/etc/pam_pkcs11/pam_pkcs11.conf", find an example to copy into place and modify accordingly at "/usr/share/doc/libpam-pkcs11/examples/pam_pkcs11.conf.example.gz".

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 6.4 Require MFA for Remote Network Access<br>Require MFA for remote network access. | ● | ● | ● |
| v8 | 6.5 Require MFA for Administrative Access<br>Require MFA for all administrative access accounts, where supported, on all enterprise assets, whether managed on-site or through a third-party provider. | ● | ● | ● |
| v7 | 16.3 Require Multi-factor Authentication<br>Require multi-factor authentication for all user accounts, on all systems, whether managed onsite or by a third-party provider. |  | ● | ● |

#### Additional Information

CCI-004068 For public key-based authentication, implement a local cache of revocation data to support path discovery and validation.

- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (2)

<a id="rec-1-96"></a>

### 1.96 UBTU-24-400400 (Automated)

*PDF pages 238-239*

> **Derived for automation** (not CIS text): STIG UBTU-24-400400

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must encrypt all stored passwords with a FIPS 140-3-approved cryptographic hashing algorithm.

```
GROUP ID: V-270739
RULE ID: SV-270739r1067124
```

#### Rationale

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

#### Audit

Verify that the shadow password suite configuration is set to encrypt passwords with a FIPS 140-3 approved cryptographic hashing algorithm by using the following command:

```
$ grep -i '^\s*encrypt_method' /etc/login.defs

ENCRYPT_METHOD SHA512
```

If "ENCRYPT_METHOD" does not equal SHA512 or greater, is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to encrypt all stored passwords. Add or modify the following line in the "/etc/login.defs" file:

```
ENCRYPT_METHOD SHA512
```

#### References

1. CIS Recommendation "Ensure strong password hashing algorithm is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

CCI-000803 Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7

- NIST SP 800-53 Revision 4 :: IA-7

- NIST SP 800-53 Revision 5 :: IA-7

- NIST SP 800-53A :: IA-7.1

<a id="rec-1-97"></a>

### 1.97 UBTU-24-500010 (Automated)

*PDF pages 240-242*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-500010

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for privileged activities, nonlocal maintenance, diagnostic sessions and other system-level access.

```
GROUP ID: V-270740
RULE ID: SV-270740r1066709
```

#### Rationale

If events associated with nonlocal administrative access or diagnostic sessions are not logged, a major tool for assessing and investigating attacks would not be available.

This requirement addresses auditing-related issues associated with maintenance tools used specifically for diagnostic and repair actions on organizational information systems.

Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the internet) or an internal network. Local maintenance and diagnostic activities are those activities carried out by individuals physically present at the information system or information system component and not communicating across a network connection.

This requirement applies to hardware/software diagnostic test equipment or tools. This requirement does not cover hardware/software components that may support information system maintenance, yet are a part of the system, for example, the software implementing "ping," "ls," "ipconfig," or the hardware and software implementing the monitoring port of an Ethernet switch.

Satisfies: SRG-OS-000392-GPOS-00172, SRG-OS-000471-GPOS-00215

#### Audit

Verify the audit system audits activities performed during nonlocal maintenance and diagnostic sessions by using the following command:

```
$ sudo auditctl -l | grep sudo.log

-w /var/log/sudo.log -p wa -k maintenance
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to audit activities performed during nonlocal maintenance and diagnostic sessions. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /var/log/sudo.log -p wa -k maintenance
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure events that modify the sudo log file are collected"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-004188 Monitor the use of maintenance tools that execute with increased privilege.

- NIST SP 800-53 Revision 5 :: MA-3 (5)

<a id="rec-1-98"></a>

### 1.98 UBTU-24-500050 (Automated)

*PDF pages 243-244*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-500050

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must use strong authenticators in establishing nonlocal maintenance and diagnostic sessions.

```
GROUP ID: V-270741
RULE ID: SV-270741r1066712
```

#### Rationale

Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the internet) or an internal network. Local maintenance and diagnostic activities are those activities carried out by individuals physically present at the information system or information system component and not communicating across a network connection. Typically, strong authentication requires authenticators that are resistant to replay attacks and employ multifactor authentication. Strong authenticators include, for example, PKI where certificates are stored on a token protected by a password, passphrase, or biometric.

#### Audit

Verify the operating system is configured to use strong authenticators in the establishment of nonlocal maintenance and diagnostic maintenance by using the following command:

```
$ sudo grep -r ^UsePAM /etc/ssh/sshd_config*

/etc/ssh/sshd_config:UsePAM yes
```

If "UsePAM" is not set to "yes", is commented out, is missing, or conflicting results are returned, this is a finding.

#### Remediation

Configure the operating system to use strong authentication when establishing nonlocal maintenance and diagnostic sessions. Add or modify the following line to /etc/ssh/sshd_config:

```
UsePAM yes
```

Restart the SSH server for changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### References

1. CIS Recommendation "Ensure sshd UsePAM is enabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

CCI-000877 Employ strong authentication in the establishment of nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 :: MA-4 c

- NIST SP 800-53 Revision 4 :: MA-4 c

- NIST SP 800-53 Revision 5 :: MA-4 c

- NIST SP 800-53A :: MA-4.1 (iv)

<a id="rec-1-99"></a>

### 1.99 UBTU-24-600000 (Automated)

*PDF pages 245-246*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-600000

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must immediately terminate all network connections associated with SSH traffic after a period of inactivity.

```
GROUP ID: V-270742
RULE ID: SV-270742r1066715
```

#### Rationale

Automatic session termination addresses the termination of user-initiated logical sessions in contrast to the termination of network connections that are associated with communications sessions (i.e., network disconnect). A logical session (for local, network, and remote access) is initiated whenever a user (or process acting on behalf of a user) accesses an organizational information system. Such user sessions can be terminated (and thus terminate user access) without terminating network sessions.

Session termination terminates all processes associated with a user's logical session except those processes that are specifically created by the user (i.e., session owner) to continue after the session is terminated.

Conditions or trigger events requiring automatic session termination can include, for example, organization-defined periods of user inactivity, targeted responses to certain types of incidents, and time-of-day restrictions on information system use.

This capability is typically reserved for specific Ubuntu 24.04 LTS functionality where the system owner, data owner, or organization requires additional assurance.

#### Audit

Verify that all network connections associated with SSH traffic automatically terminate after a period of inactivity with the following command:

```
$ sudo grep -ir ClientAliveCountMax /etc/ssh/sshd_config*

/etc/ssh/sshd_config:ClientAliveCountMax  1
```

If "ClientAliveCountMax" is not to "1", if conflicting results are returned, is commented out, or is missing, this is a finding.

#### Remediation

Configure the SSH server to terminate a user session automatically after the SSH client has become unresponsive. Note: This setting must be applied in conjunction with UBTU-22-255040 to function correctly. Add or modify the following line in the "/etc/ssh/sshd_config" file:

```
ClientAliveCountMax 1
```

Restart the SSH daemon for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### References

1. CIS Recommendation "Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured"

#### Additional Information

CCI-001133 Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10

- NIST SP 800-53 Revision 4 :: SC-10

- NIST SP 800-53 Revision 5 :: SC-10

- NIST SP 800-53A :: SC-10.1 (ii)

<a id="rec-1-100"></a>

### 1.100 UBTU-24-600010 (Automated)

*PDF pages 247-248*

> **Derived for automation** (not CIS text): systemctl restart: sshd.service; STIG UBTU-24-600010

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must immediately terminate all network connections associated with SSH traffic at the end of the session or after 10 minutes of inactivity.

```
GROUP ID: V-270743
RULE ID: SV-270743r1066718
```

#### Rationale

Terminating an idle session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, de-allocating associated TCP/IP address/port pairs at Ubuntu 24.04 LTS level, and de-allocating networking assignments at the application level if multiple application sessions are using a single operating system-level network connection. This does not mean that Ubuntu 24.04 LTS terminates all sessions or network access; it only ends the inactive session and releases the resources associated with that session.

#### Audit

Verify that all network connections associated with SSH traffic are automatically terminated at the end of the session or after 10 minutes of inactivity with the following command:

```
$ grep -ir ClientAliveInterval /etc/ssh/sshd_config*

/etc/ssh/sshd_config:ClientAliveInterval 600
```

If "ClientAliveInterval" does not exist, is not set to a value of "600" or less, if conflicting results are returned, is commented out, or is missing, this is a finding.

#### Remediation

Configure the SSH server to terminate a user session automatically after the SSH client has been unresponsive for 10 minutes. Note: This setting must be applied in conjunction with UBTU-22-255040 to function correctly. Add or modify the following line in the "/etc/ssh/sshd_config" file:

```
ClientAliveInterval 600
```

Restart the SSH daemon for the changes to take effect:

```
$ sudo systemctl restart sshd.service
```

#### References

1. CIS Recommendation "Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured"

#### Additional Information

CCI-001133 Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10

- NIST SP 800-53 Revision 4 :: SC-10

- NIST SP 800-53 Revision 5 :: SC-10

- NIST SP 800-53A :: SC-10.1 (ii)

<a id="rec-1-101"></a>

### 1.101 UBTU-24-600030 (Automated)

*PDF pages 249-250*

> **Derived for automation** (not CIS text): STIG UBTU-24-600030

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must implement NIST FIPS-validated cryptography to protect classified information and for the following: To provision digital signatures, to generate cryptographic hashes, and to protect unclassified information requiring confidentiality and cryptographic protection in accordance with applicable federal laws, Executive Orders, directives, policies, regulations, and standards.

```
GROUP ID: V-270744
RULE ID: SV-270744r1066721
```

#### Rationale

Use of weak or untested encryption algorithms undermines the purposes of utilizing encryption to protect data. The operating system must implement cryptographic modules adhering to the higher standards approved by the federal government since this provides assurance they have been tested and validated.

Satisfies: SRG-OS-000396-GPOS-00176, SRG-OS-000478-GPOS-00223

#### Audit

Verify the system is configured to run in FIPS mode by using the following command:

```
$ grep -i 1 /proc/sys/crypto/fips_enabled

1
```

If a value of "1" is not returned, this is a finding.

#### Remediation

Configure the operating system to run in FIPS mode. Add "fips=1" to the kernel parameter during the operating system install. Enabling a FIPS mode on a pre-existing system involves a number of modifications to the operating system. Refer to the Ubuntu Pro security certification documentation for instructions. A subscription to the "Ubuntu Pro" plan is required to obtain the FIPS Kernel cryptographic modules and enable FIPS. Note: Ubuntu Pro security certification instructions can be found at: https://ubuntu.com/security/certifications/docs/fips-enablement The basic steps use the following commands:

```
$ sudo pro attach <token>
$ sudo pro enable fips-updates
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-002450 Implement organization-defined types of cryptography for each specified cryptography use.

- NIST SP 800-53 Revision 4 :: SC-13

- NIST SP 800-53 Revision 5 :: SC-13 b

<a id="rec-1-102"></a>

### 1.102 UBTU-24-600060 (Automated)

*PDF pages 251-252*

> **Derived for automation** (not CIS text): STIG UBTU-24-600060

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must use DOD PKI-established certificate authorities for verification of the establishment of protected sessions.

```
GROUP ID: V-270745
RULE ID: SV-270745r1066724
```

#### Rationale

Untrusted certificate authorities (CA) can issue certificates, but they may be issued by organizations or individuals that seek to compromise DOD systems or by organizations with insufficient security controls. If the CA used for verifying the certificate is not a DOD-approved CA, trust of this CA has not been established.

The DOD will only accept PKI-certificates obtained from a DOD-approved internal or external certificate authority. Reliance on CAs for the establishment of secure sessions includes, for example, the use of SSL/TLS certificates.

#### Audit

Verify the directory containing the root certificates for the operating system contains certificate files for DOD PKI-established certificate authorities by iterating over all files in the "/etc/ssl/certs" directory and checking if, at least one, has the subject matching "DOD ROOT CA".

```
$ grep -ir DOD /etc/ssl/certs

DOD_PKE_CA_chain.pem
```

If no DOD root certificate is found, this is a finding.

#### Remediation

Configure the operating system to use of DOD PKI-established certificate authorities for verification of the establishment of protected sessions. Edit the "/etc/ca-certificates.conf" file, adding the character "!" to the beginning of all uncommented lines that do not start with the "!" character with the following command:

```
$ sudo sed -i -E 's/^([^!#]+)/!\1/' /etc/ca-certificates.conf
```

Add at least one CA to the "/usr/local/share/ca-certificates" directory in the PEM format. Update the "/etc/ssl/certs" directory with the following command:

```
$ sudo update-ca-certificates
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-002470 Only allow the use of organization-defined certificate authorities for verification of the establishment of protected sessions.

- NIST SP 800-53 Revision 4 :: SC-23 (5)

- NIST SP 800-53 Revision 5 :: SC-23 (5)

<a id="rec-1-103"></a>

### 1.103 UBTU-24-600070 (Automated)

*PDF pages 253-254*

> **Derived for automation** (not CIS text): systemctl is-active: kdump.service; systemctl disable: kdump.service; STIG UBTU-24-600070

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must disable kernel core dumps so that it can fail to a secure state if system initialization fails, shutdown fails or aborts fail.

```
GROUP ID: V-270746
RULE ID: SV-270746r1066727
```

#### Rationale

Kernel core dumps may contain the full contents of system memory at the time of the crash. Kernel core dumps may consume a considerable amount of disk space and may result in denial of service by exhausting the available space on the target file system partition.

#### Audit

Verify that kernel core dumps are disabled unless needed by using the following command:

```
$ systemctl is-active kdump.service

inactive
```

If the "kdump" service is active, ask the system administrator (SA) if the use of the service is required and documented with the information system security officer (ISSO). If the service is active and is not documented, this is a finding.

#### Remediation

If kernel core dumps are not required, disable the "kdump" service with the following command:

```
$ sudo systemctl disable kdump.service
```

If kernel core dumps are required, document the need with the ISSO.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

CCI-001190 Fail to an organization-defined known-system state for the following failures on the indicated components while preserving organization-defined system state information in failure.

- NIST SP 800-53 :: SC-24

- NIST SP 800-53 Revision 4 :: SC-24

- NIST SP 800-53 Revision 5 :: SC-24

- NIST SP 800-53A :: SC-24.1 (iv)

<a id="rec-1-104"></a>

### 1.104 UBTU-24-600090 (Manual)

*PDF pages 255-257*

> **Derived for automation** (not CIS text): STIG UBTU-24-600090

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must implement cryptographic mechanisms to prevent unauthorized disclosure and modification of all information that requires protection at rest.

```
GROUP ID: V-270747
RULE ID: SV-270747r1066730
```

#### Rationale

Operating systems handling data requiring "data at rest" protections must employ cryptographic mechanisms to prevent unauthorized disclosure and modification of the information at rest.

Selection of a cryptographic mechanism is based on the need to protect the integrity of organizational information. The strength of the mechanism is commensurate with the security category and/or classification of the information. Organizations have the flexibility to either encrypt all information on storage devices (i.e., full disk encryption) or encrypt specific data structures (e.g., files, records, or fields).

Satisfies: SRG-OS-000185-GPOS-00079, SRG-OS-000404-GPOS-00183, SRG-OS-000405-GPOS-00184

#### Audit

Verify the operating system prevents unauthorized disclosure or modification of all information requiring at-rest protection by using disk encryption. Note: If there is a documented and approved reason for not having data-at-rest encryption, this requirement is not applicable. Determine the partition layout for the system by using the following command:

```
$ sudo fdisk -l

...
Device               Start               End        Sectors       Size  Type /dev/sda1         2048      2203647       2201600          1G  EFI System /dev/sda2  2203648      6397951       4194304          2G  Linux filesystem /dev/sda3  6397952  536868863  530470912  252.9G  Linux filesystem
...
```

Verify the system partitions are all encrypted by using the following command:

```
# more /etc/crypttab
```

Every persistent disk partition present must have an entry in the file. If any partitions other than the boot partition or pseudo file systems (such as /proc or /sys) are not listed, this is a finding.

#### Remediation

To encrypt an entire partition, dedicate a partition for encryption in the partition layout. Note: Encrypting a partition in an already-installed system is more difficult because it will need to be resized and existing partitions changed.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 14.8 Encrypt Sensitive Information at Rest<br>Encrypt all sensitive information at rest using a tool that requires a secondary authentication mechanism not integrated into the operating system, in order to access the information. |  |  | ● |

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

<a id="rec-1-105"></a>

### 1.105 UBTU-24-600130 (Manual)

*PDF pages 258-259*

> **Derived for automation** (not CIS text): STIG UBTU-24-600130

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must ensure only users who need access to security functions are part of sudo group.

```
GROUP ID: V-270748
RULE ID: SV-270748r1066733
```

#### Rationale

An isolation boundary provides access control and protects the integrity of the hardware, software, and firmware that perform security functions.

Security functions are the hardware, software, and/or firmware of the information system responsible for enforcing the system security policy and supporting the isolation of code and data on which the protection is based. Operating systems implement code separation (i.e., separation of security functions from nonsecurity functions) in a number of ways, including through the provision of security kernels via processor rings or processor modes. For nonkernel code, security function isolation is often achieved through file system protections that serve to protect the code on disk and address space protections that protect executing code.

Developers and implementers can increase the assurance in security functions by employing well-defined security policy models; structured, disciplined, and rigorous hardware and software development techniques; and sound system/security engineering principles. Implementation may include isolation of memory space and libraries.

The operating system restricts access to security functions through the use of access control mechanisms and by implementing least privilege capabilities.

#### Audit

Verify the sudo group has only members who require access to security functions by using the following command:

```
$ grep sudo /etc/group

sudo:x:27:<username>
```

If the sudo group contains users not needing access to security functions, this is a finding.

#### Remediation

Configure the sudo group with only members requiring access to security functions. To remove a user from the sudo group, run:

```
$ sudo gpasswd -d <username> sudo
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

CCI-001084 Isolate security functions from nonsecurity functions.

- NIST SP 800-53 :: SC-3

- NIST SP 800-53 Revision 4 :: SC-3

- NIST SP 800-53 Revision 5 :: SC-3

- NIST SP 800-53A :: SC-3.1 (ii)

<a id="rec-1-106"></a>

### 1.106 UBTU-24-600140 (Automated)

*PDF pages 260-261*

> **Derived for automation** (not CIS text): sysctl kernel.dmesg_restrict=1; STIG UBTU-24-600140

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must restrict access to the kernel message buffer.

```
GROUP ID: V-270749
RULE ID: SV-270749r1067179
```

#### Rationale

Restricting access to the kernel message buffer limits access only to root. This prevents attackers from gaining additional system information as a nonprivileged user.

#### Audit

Verify the operating system is configured to restrict access to the kernel message buffer by using the following command:

```
$ sysctl kernel.dmesg_restrict

kernel.dmesg_restrict = 1
```

If "kernel.dmesg_restrict" is not set to "1" or is missing, this is a finding. Verify that there are no configurations that enable the kernel dmesg function:

```
$ sudo grep -ir kernel.dmesg_restrict /run/sysctl.d/* /etc/sysctl.d/* /usr/local/lib/sysctl.d/* /usr/lib/sysctl.d/* /lib/sysctl.d/* /etc/sysctl.conf 2> /dev/null

/etc/sysctl.d/10-kernel-hardening.conf:kernel.dmesg_restrict = 1
```

If "kernel.dmesg_restrict" is not set to "1", is commented out, is missing, or conflicting results are returned, this is a finding.

#### Remediation

Configure the operating system to restrict access to the kernel message buffer. Add or modify the following line in the "/etc/sysctl.conf" file:

```
kernel.dmesg_restrict = 1
```

Remove any configurations that conflict with the above from the following locations: /run/sysctl.d/ /etc/sysctl.d/ /usr/local/lib/sysctl.d/ /usr/lib/sysctl.d/ /lib/sysctl.d/ /etc/sysctl.conf Reload settings from all system configuration files by using the following command:

```
$ sudo sysctl --system
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

CCI-001090 Prevent unauthorized and unintended information transfer via shared system resources.

- NIST SP 800-53 :: SC-4

- NIST SP 800-53 Revision 4 :: SC-4

- NIST SP 800-53 Revision 5 :: SC-4

- NIST SP 800-53A :: SC-4.1

<a id="rec-1-107"></a>

### 1.107 UBTU-24-600150 (Automated)

*PDF pages 262-263*

> **Derived for automation** (not CIS text): STIG UBTU-24-600150

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must set a sticky bit on all public directories to prevent unauthorized and unintended information transferred via shared system resources.

```
GROUP ID: V-270750
RULE ID: SV-270750r1066739
```

#### Rationale

Preventing unauthorized information transfers mitigates the risk of information, including encrypted representations of information, produced by the actions of prior users/roles (or the actions of processes acting on behalf of prior users/roles) from being available to any current users/roles (or current processes) that obtain access to shared system resources (e.g., registers, main memory, hard disks) after those resources have been released back to information systems. The control of information in shared resources is also commonly referred to as object reuse and residual information protection.

This requirement generally applies to the design of an information technology product, but it can also apply to the configuration of particular information system components that are, or use, such products. This can be verified by acceptance/validation processes in DOD or other government agencies.

There may be shared resources with configurable protections (e.g., files in storage) that may be assessed on specific information system components.

#### Audit

Verify that all public directories have the public sticky bit set by using the following command:

```
$ sudo find / -type d -perm -002 ! -perm -1000
```

If any public directories are found missing the sticky bit, this is a finding.

#### Remediation

Configure all public directories to have the sticky bit set to prevent unauthorized and unintended information transferred via shared system resources. Set the sticky bit on all public directories using the following command, replacing "<public_directory_name>" with any directory path missing the sticky bit:

```
$ sudo chmod +t  <public_directory_name>
```

#### References

1. CIS Recommendation "Ensure world writable files and directories are secured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### Additional Information

CCI-001090 Prevent unauthorized and unintended information transfer via shared system resources.

- NIST SP 800-53 :: SC-4

- NIST SP 800-53 Revision 4 :: SC-4

- NIST SP 800-53 Revision 5 :: SC-4

- NIST SP 800-53A :: SC-4.1

<a id="rec-1-108"></a>

### 1.108 UBTU-24-600160 (Automated)

*PDF pages 264-265*

> **Derived for automation** (not CIS text): systemctl restart: chrony.service; STIG UBTU-24-600160

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must compare internal information system clocks at least every 24 hours with an authoritative time server.

```
GROUP ID: V-270751
RULE ID: SV-270751r1066742
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Synchronizing internal information system clocks provides uniformity of time stamps for information systems with multiple system clocks and systems connected over a network.

Organizations should consider endpoints that may not have regular access to the authoritative time server (e.g., mobile, teleworking, and tactical endpoints).

Satisfies: SRG-OS-000785-GPOS-00250, SRG-OS-000355-GPOS-00143

#### Audit

Verify the operating system is configured to compare the system clock at least every 24 hours to the authoritative time source by using the following command: Note: If the system is not networked, this requirement is not applicable.

```
$ sudo grep maxpoll -ir /etc/chrony*

server [source] iburst maxpoll 16
```

If the parameter "server" is not set, is not set to an authoritative DOD time source, or is commented out, this is a finding. If the "maxpoll" option is set to a number greater than 16, the line is commented out, or is missing, this is a finding.

#### Remediation

Configure the operating system to compare the system clock at least every 24 hours to the authoritative time source. Add or modify the following line in the "/etc/chrony/chrony.conf" file:

```
server [source] iburst maxpoll = 16
```

Restart "chrony.service" for the changes to take effect by using the following command:

```
$ sudo systemctl restart chrony.service
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

CCI-004923 Compare the internal system clocks on an organization-defined frequency with organization-defined authoritative time source.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (a)

CCI-001891 The information system compares internal information system clocks on an organization-defined frequency with an organization-defined authoritative time source.

- NIST SP 800-53 Revision 4 :: AU-8 (1) (a)

<a id="rec-1-109"></a>

### 1.109 UBTU-24-600180 (Automated)

*PDF pages 266-267*

> **Derived for automation** (not CIS text): systemctl restart: chrony.service; STIG UBTU-24-600180

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must synchronize internal information system clocks to the authoritative time source when the time difference is greater than one second.

```
GROUP ID: V-270752
RULE ID: SV-270752r1068365
```

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events.

Synchronizing internal information system clocks provides uniformity of time stamps for information systems with multiple system clocks and systems connected over a network. Organizations should consider setting time periods for different types of systems (e.g., financial, legal, or mission-critical systems).

Organizations should also consider endpoints that may not have regular access to the authoritative time server (e.g., mobile, teleworking, and tactical endpoints). This requirement is related to the comparison done every 24 hours in SRG-OS-000355 because a comparison must be done to determine the time difference.

#### Audit

Verify the operating system synchronizes internal system clocks to the authoritative time source when the time difference is greater than one second. Note: If the system is not networked, this requirement is not applicable. Check the value of "makestep" by using the following command:

```
$ grep -ir makestep /etc/chrony*

makestep 1 -1
```

If "makestep" is not set to "1 -1", is commented out, or is missing, this is a finding.

#### Remediation

Configure chrony to synchronize the internal system clocks to the authoritative source when the time difference is greater than one second by doing the following: Edit the "/etc/chrony/chrony.conf" file and add:

```
makestep 1 -1
```

Restart the chrony service:

```
$ sudo systemctl restart chrony.service
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

CCI-004926 Synchronize the internal system clocks to the authoritative time source when the time difference is greater than organization-defined time period.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (b)

CCI-002046 The information system synchronizes the internal system clocks to the authoritative time source when the time difference is greater than the organization-defined time period.

- NIST SP 800-53 Revision 4 :: AU-8 (1) (b)

<a id="rec-1-110"></a>

### 1.110 UBTU-24-600190 (Automated)

*PDF pages 268-269*

> **Derived for automation** (not CIS text): sysctl net.ipv4.tcp_syncookies=1; STIG UBTU-24-600190

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured to use TCP syncookies.

```
GROUP ID: V-270753
RULE ID: SV-270753r1066748
```

#### Rationale

DoS is a condition when a resource is not available for legitimate users. When this occurs, the organization either cannot accomplish its mission or must operate at degraded capacity.

Managing excess capacity ensures that sufficient capacity is available to counter flooding attacks. Employing increased capacity and service redundancy may reduce the susceptibility to some DoS attacks. Managing excess capacity may include, for example, establishing selected usage priorities, quotas, or partitioning.

#### Audit

Verify the operating system is configured to use TCP syncookies by using the following command:

```
$ sysctl net.ipv4.tcp_syncookies

net.ipv4.tcp_syncookies = 1
```

If the value is not "1", this is a finding. Check the saved value of TCP syncookies by using the following command:

```
 $ sudo grep -ir net.ipv4.tcp_syncookies /etc/sysctl.d/*.conf /run/sysctl.d/*.conf /usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf /lib/sysctl.d/*.conf /etc/sysctl.conf 2> /dev/null
```

If the "net.ipv4.tcp_syncookies" option is not set to "1", is commented out, or is missing, this is a finding. If conflicting results are returned, this is a finding.

#### Remediation

Configure the operating system to use TCP syncookies by using the following command:

```
$ sudo sysctl -w net.ipv4.tcp_syncookies=1
```

If "1" is not the system's default value, add or update the following line in "/etc/sysctl.conf":

```
net.ipv4.tcp_syncookies = 1
```

#### References

1. CIS Recommendation "Ensure tcp syn cookies is enabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

CCI-001095 Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial of service attacks.

- NIST SP 800-53 :: SC-5 (2)

- NIST SP 800-53 Revision 4 :: SC-5 (2)

- NIST SP 800-53 Revision 5 :: SC-5 (2)

- NIST SP 800-53A :: SC-5 (2).1

<a id="rec-1-111"></a>

### 1.111 UBTU-24-600200 (Manual)

*PDF pages 270-272*

> **Derived for automation** (not CIS text): STIG UBTU-24-600200

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the Uncomplicated Firewall (ufw) to rate-limit impacted network interfaces.

```
GROUP ID: V-270754
RULE ID: SV-270754r1066751
```

#### Rationale

Denial of service (DoS) is a condition when a resource is not available for legitimate users. When this occurs, the organization either cannot accomplish its mission or must operate at degraded capacity.

This requirement addresses the configuration of the operating system to mitigate the impact of DoS attacks that have occurred or are ongoing on system availability. For each system, known and potential DoS attacks must be identified and solutions for each type implemented. A variety of technologies exist to limit or, in some cases, eliminate the effects of DoS attacks (e.g., limiting processes or establishing memory partitions). Employing increased capacity and bandwidth, combined with service redundancy, may reduce the susceptibility to some DoS attacks.

#### Audit

Verify an application firewall is configured to rate limit any connection to the system. Check all the services listening to the ports by using the following command:

```
$ ss -l46ut

Netid               State          Recv-Q          Send-Q Local Address:Port            Peer Address:Port               Process
     tcp                 LISTEN               0                     511 *:http                                          *:*
     tcp                 LISTEN               0                     128 [::]:ssh                                        [::]:*
     tcp                 LISTEN               0                     128 [::]:ipp                                        [::]:*
     tcp                 LISTEN               0                     128 [::]:smtp                                    [::]:*
```

For each entry, verify that the ufw is configured to rate limit the service ports by using the following command:

```
$ sudo ufw status

Status: active

     To                           Action     From
     --                             ------         ----
     80/tcp                    LIMIT       Anywhere
     25/tcp                    LIMIT       Anywhere
     Anywhere            DENY       240.9.19.81
     443                           LIMIT      Anywhere
     22/tcp                     LIMIT      Anywhere
     80/tcp (v6)            LIMIT      Anywhere
     25/tcp (v6)            LIMIT      Anywhere
     22/tcp (v6)            LIMIT      Anywhere (v6)

     25                             DENY OUT    Anywhere
     25 (v6)                    DENY OUT    Anywhere (v6)
```

If any port with a state of "LISTEN" that does not have an action of "DENY", is not marked with the "LIMIT" action, this is a finding. If the Status is set to anything other than "active" this is a finding.

#### Remediation

Configure the application firewall to protect against or limit the effects of DoS attacks by ensuring the operating system is implementing rate-limiting measures on impacted network interfaces. For each service with a port listening to connections, run the following command, replacing "<service_name>" with the service that needs to be rate limited. To change the Status of ufw to "active" use the following command:

```
$ sudo ufw enable
```

Check all the services listening to the ports with the following command:

```
$ sudo ss -l46ut
Netid               State                Recv-Q                Send-Q Local Address:Port                               Peer Address:Port Process
tcp                 LISTEN               0                     128 [::]:ssh                                        [::]:*
```

For each service with a port listening to connections, run the following command, replacing "[service]" with the service that needs to be rate limited.

```
$ sudo ufw limit <service_name>
```

Rate-limiting can also be done on an interface. An example of adding a rate limit on the "ens160" interface follows:

```
$ sudo ufw limit in on ens160
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

CCI-002385 Protect against or limit the effects of organization-defined types of denial of service events.

- NIST SP 800-53 Revision 4 :: SC-5

- NIST SP 800-53 Revision 5 :: SC-5 a

<a id="rec-1-112"></a>

### 1.112 UBTU-24-600230 (Automated)

*PDF pages 273-275*

> **Derived for automation** (not CIS text): STIG UBTU-24-600230

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must disable all wireless network adapters.

```
GROUP ID: V-270755
RULE ID: SV-270755r1066754
```

#### Rationale

Without protection of communications with wireless peripherals, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read, altered, or used to compromise the operating system.

This requirement applies to wireless peripheral technologies (e.g., wireless mice, keyboards, displays, etc.) used with an operating system. Wireless peripherals (e.g., Wi-Fi/Bluetooth/IR Keyboards, Mice, and Pointing Devices and Near Field Communications [NFC]) present a unique challenge by creating an open, unsecured port on a computer. Wireless peripherals must meet DOD requirements for wireless data transmission and be approved for use by the AO. Even though some wireless peripherals, such as mice and pointing devices, do not ordinarily carry information that need to be protected, modification of communications with these wireless peripherals may be used to compromise the operating system. Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of communications with wireless peripherals can be accomplished by physical means (e.g., employing physical barriers to wireless radio frequencies) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa. If the wireless peripheral is only passing telemetry data, encryption of the data may not be required.

#### Audit

Verify that there are no wireless interfaces configured on the system by using the following command: Note: If the system does not have any physical wireless network radios, this requirement is not applicable.

```
$ ls -L -d /sys/class/net/*/wireless | xargs dirname | xargs basename
```

If any wireless interface names are listed under "Interface" and have not been documented and approved by the information system security officer (ISSO), this is a finding.

#### Remediation

List all the wireless interfaces with the following command:

```
$ ls -L -d /sys/class/net/*/wireless | xargs dirname | xargs basename
```

For each interface, configure the system to disable wireless network interfaces with the following command:

```
$ sudo ifdown <interface name>
```

For each interface listed, find their respective module with the following command:

```
$ basename $(readlink -f /sys/class/net/<interface name>/device/driver)
```

where must be substituted by the actual interface name. Create a file in the "/etc/modprobe.d" directory and for each module, add the following line:

```
install <module name> /bin/true
```

For each module from the system, execute the following command to remove it:

```
$ sudo modprobe -r <module name>
```

#### References

1. CIS Recommendation "Ensure wireless interfaces are disabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 15.4 Disable Wireless Access on Devices if Not Required<br>Disable wireless access on devices that do not have a business purpose for wireless access. |  |  | ● |
| v7 | 15.5 Limit Wireless Access on Client Devices<br>Configure wireless access on client machines that do have an essential wireless business purpose, to allow access only to authorized wireless networks and to restrict access to other wireless networks. |  |  | ● |

#### Additional Information

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

<a id="rec-1-113"></a>

### 1.113 UBTU-24-700010 (Automated)

*PDF pages 276-277*

> **Derived for automation** (not CIS text): STIG UBTU-24-700010

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate error messages that provide information necessary for corrective actions without revealing information that could be exploited by adversaries.

```
GROUP ID: V-270756
RULE ID: SV-270756r1066757
```

#### Rationale

Any operating system providing too much information in error messages risks compromising the data and security of the structure, and content of error messages needs to be carefully considered by the organization.

Organizations carefully consider the structure/content of error messages. The extent to which information systems are able to identify and handle error conditions is guided by organizational policy and operational requirements. Information that could be exploited by adversaries includes, for example, erroneous logon attempts with passwords entered by mistake as the username, mission/business information that can be derived from (if not stated explicitly by) information recorded, and personal information, such as account numbers, social security numbers, and credit card numbers.

The /var/log/btmp, /var/log/wtmp, and /var/log/lastlog files have group write and global read permissions to allow for the lastlog function to perform. Limiting the permissions beyond this configuration will result in the failure of functions that rely on the lastlog database.

#### Audit

Verify the operating system has all system log files under the "/var/log" directory with a permission set to "640" or less permissive by using the following command: Note: The btmp, wtmp, and lastlog files are excluded. Refer to the Discussion for details.

```
$ sudo find /var/log -perm /137 ! -name '*[bw]tmp' ! -name '*lastlog' -type f -exec stat -c "%n %a" {} \;
```

If the command displays any output, this is a finding.

#### Remediation

Configure the operating system to set permissions of all log files under the "/var/log" directory to "640" or more restricted by using the following command: Note: The btmp, wtmp, and lastlog files are excluded. Refer to the Discussion for details.

```
$ sudo find /var/log -perm /137 ! -name '*[bw]tmp' ! -name '*lastlog' -type f -exec chmod 640 '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001312 Generates error messages that provide information necessary for corrective actions without revealing information that could be exploited.

- NIST SP 800-53 :: SI-11 b

- NIST SP 800-53 Revision 4 :: SI-11 a

- NIST SP 800-53 Revision 5 :: SI-11 a

- NIST SP 800-53A :: SI-11.1 (iii)

<a id="rec-1-114"></a>

### 1.114 UBTU-24-700020 (Automated)

*PDF pages 278-280*

> **Derived for automation** (not CIS text): STIG UBTU-24-700020

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate system journal entries without revealing information that could be exploited by adversaries.

```
GROUP ID: V-270757
RULE ID: SV-270757r1066760
```

#### Rationale

Any operating system providing too much information in error messages risks compromising the data and security of the structure, and content of error messages needs to be carefully considered by the organization.

Organizations carefully consider the structure/content of error messages. The extent to which information systems are able to identify and handle error conditions is guided by organizational policy and operational requirements. Information that could be exploited by adversaries includes, for example, erroneous logon attempts with passwords entered by mistake as the username, mission/business information that can be derived from (if not stated explicitly by) information recorded, and personal information, such as account numbers, social security numbers, and credit card numbers.

#### Audit

Verify the /run/log/journal and /var/log/journal directories have permissions set to "2750" or less permissive by using the following command:

```
$ sudo find /run/log/journal /var/log/journal -type d -exec stat -c "%n %a"
{} \;

/run/log/journal 2750
/var/log/journal 2750
/var/log/journal/3b018e681c904487b11671b9c1987cce 2750
```

If any output returned has a permission set greater than "2750", this is a finding. Verify all files in the /run/log/journal and /var/log/journal directories have permissions set to "640" or less permissive by using the following command:

```
$ sudo find /run/log/journal /var/log/journal  -type f -exec stat -c "%n %a"
{} \;

/var/log/journal/3b018e681c904487b11671b9c1987cce/system@99dcc72bb1134aaeae4bf157aa7606f4-0000000000003c7a-0006073f8d1c0fec.journal 640 /var/log/journal/3b018e681c904487b11671b9c1987cce/system.journal 640 /var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000.journal 640 /var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000@bdedf14602ff4081a77dc7a6debc8626-00000000000062a6-00060b4b414b617a.journal 640 /var/log/journal/3b018e681c904487b11671b9c1987cce
```

If any output returned has a permission set greater than "640", this is a finding.

#### Remediation

Configure the operating system to set the appropriate permissions to the files and directories used by the systemd journal: Add or modify the following lines in the "/usr/lib/tmpfiles.d/systemd.conf" file:

```
z /run/log/journal 2750 root systemd-journal - -
Z /run/log/journal/%m ~2750 root systemd-journal - -
z /var/log/journal 2750 root systemd-journal - -
z /var/log/journal/%m 2750 root systemd-journal - -
z /var/log/journal/%m/system.journal 0750 root systemd-journal - -
```

Restart the system for the changes to take effect.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001312 Generates error messages that provide information necessary for corrective actions without revealing information that could be exploited.

- NIST SP 800-53 :: SI-11 b

- NIST SP 800-53 Revision 4 :: SI-11 a

- NIST SP 800-53 Revision 5 :: SI-11 a

- NIST SP 800-53A :: SI-11.1 (iii)

<a id="rec-1-115"></a>

### 1.115 UBTU-24-700030 (Automated)

*PDF pages 281-282*

> **Derived for automation** (not CIS text): /usr/bin/journalctl mode=740; STIG UBTU-24-700030

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that the "journalctl" command is not accessible by unauthorized users.

```
GROUP ID: V-270758
RULE ID: SV-270758r1066763
```

#### Rationale

Any operating system providing too much information in error messages risks compromising the data and security of the structure, and content of error messages needs to be carefully considered by the organization.

Organizations carefully consider the structure/content of error messages. The extent to which information systems are able to identify and handle error conditions is guided by organizational policy and operational requirements. Information that could be exploited by adversaries includes, for example, erroneous logon attempts with passwords entered by mistake as the username, mission/business information that can be derived from (if not stated explicitly by) information recorded, and personal information, such as account numbers, social security numbers, and credit card numbers.

#### Audit

Verify that the "journalctl" command has a permission set of "740" by using the following command:

```
$ sudo find /usr/bin/journalctl -exec stat -c "%n %a" {} \;

/usr/bin/journalctl 740
```

If "journalctl" is not set to "740", this is a finding.

#### Remediation

Configure "journalctl" to have a permission set of "740":

```
$ sudo chmod 740 /usr/bin/journalctl
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001312 Generates error messages that provide information necessary for corrective actions without revealing information that could be exploited.

- NIST SP 800-53 :: SI-11 b

- NIST SP 800-53 Revision 4 :: SI-11 a

- NIST SP 800-53 Revision 5 :: SI-11 a

- NIST SP 800-53A :: SI-11.1 (iii)

<a id="rec-1-116"></a>

### 1.116 UBTU-24-700040 (Automated)

*PDF pages 283-284*

> **Derived for automation** (not CIS text): /usr/bin/journalctl owner=root; STIG UBTU-24-700040

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that the "journalctl" command is owned by "root".

```
GROUP ID: V-270759
RULE ID: SV-270759r1068367
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, Personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify that the "journalctl" command is owned by "root" by using the following command:

```
$ sudo find /usr/bin/journalctl -exec stat -c "%n %U" {} \;

/usr/bin/journalctl root
```

If "journalctl" is not owned by "root", this is a finding.

#### Remediation

Configure "journalctl" to be owned by "root":

```
$ sudo chown root /usr/bin/journalctl
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-117"></a>

### 1.117 UBTU-24-700050 (Automated)

*PDF pages 285-286*

> **Derived for automation** (not CIS text): STIG UBTU-24-700050

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that the "journalctl" command is group-owned by "root".

```
GROUP ID: V-270760
RULE ID: SV-270760r1066769
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify that the "journalctl" command is group-owned by "root" by using the following command:

```
$ sudo find /usr/bin/journalctl -exec stat -c "%n %G" {} \;

/usr/bin/journalctl root
```

If "journalctl" is not group-owned by "root", this is a finding.

#### Remediation

Configure "journalctl" to be group-owned by "root":

```
$ sudo chown :root /usr/bin/journalctl
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-118"></a>

### 1.118 UBTU-24-700060 (Automated)

*PDF pages 287-288*

> **Derived for automation** (not CIS text): STIG UBTU-24-700060

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the directories used by the system journal to be group-owned by "systemd-journal".

```
GROUP ID: V-270761
RULE ID: SV-270761r1067180
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the /run/log/journal and /var/log/journal directories are group-owned by "systemd-journal" by using the following command:

```
$ sudo find /run/log/journal /var/log/journal  -type d -exec stat -c "%n %G"
{} \;

/run/log/journal systemd-journal
/var/log/journal systemd-journal /var/log/journal/3b018e681c904487b11671b9c1987cce systemd-journal
```

If any output returned is not group-owned by "systemd-journal", this is a finding.

#### Remediation

Configure the operating system to set the appropriate group-ownership to the directories used by the systemd journal: Add or modify the following lines in the "/usr/lib/tmpfiles.d/systemd.conf" file:

```
z /run/log/journal 2640 root systemd-journal - -
z /var/log/journal 2640 root systemd-journal - -
```

Restart the system for the changes to take effect.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-119"></a>

### 1.119 UBTU-24-700070 (Automated)

*PDF pages 289-290*

> **Derived for automation** (not CIS text): STIG UBTU-24-700070

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the files used by the system journal to be group-owned by "systemd-journal".

```
GROUP ID: V-270762
RULE ID: SV-270762r1066775
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the /run/log/journal and /var/log/journal files are group-owned by "systemd-journal" by using the following command:

```
$ sudo find /run/log/journal /var/log/journal  -type f -exec stat -c "%n %G"
{} \;

/var/log/journal/3b018e681c904487b11671b9c1987cce/system@99dcc72bb1134aaeae4bf157aa7606f4-0000000000003c7a-0006073f8d1c0fec.journal systemd-journal /var/log/journal/3b018e681c904487b11671b9c1987cce/system.journal systemd-journal
/var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000.journal systemd-journal
/var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000@bdedf14602ff4081a77dc7a6debc8626-00000000000062a6-00060b4b414b617a.journal systemd-journal /var/log/journal/3b018e681c904487b11671b9c1987cce/system@99dcc72bb1134aaeae4bf157aa7606f4-0000000000005301-000609a409593.journal systemd-journal /var/log/journal/3b018e681c904487b11671b9c1987cce/system@99dcc72bb1134aaeae4bf157aa7606f4-0000000000000001-000604dae53225ee.journal systemd-journal /var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000@bdedf14602ff4081a77dc7a6debc8626-000000000000083b-000604dae72c7e3b.journal systemd-journal
```

If any output returned is not group-owned by "systemd-journal", this is a finding.

#### Remediation

Configure the operating system to set the appropriate group-ownership to the files used by the systemd journal: Add or modify the following line in the "/usr/lib/tmpfiles.d/systemd.conf" file:

```
Z /run/log/journal/%m ~2640 root systemd-journal - -
z /var/log/journal/%m 2640 root systemd-journal - -
z /var/log/journal/%m/system.journal 0640 root systemd-journal - -
```

Restart the system for the changes to take effect.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-120"></a>

### 1.120 UBTU-24-700080 (Automated)

*PDF pages 291-292*

> **Derived for automation** (not CIS text): STIG UBTU-24-700080

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the directories used by the system journal to be owned by "root".

```
GROUP ID: V-270763
RULE ID: SV-270763r1066778
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the /run/log/journal and /var/log/journal directories are owned by "root" by using the following command:

```
$ sudo find /run/log/journal /var/log/journal  -type d -exec stat -c "%n %U"
{} \;

/run/log/journal root
/var/log/journal root
/var/log/journal/3b018e681c904487b11671b9c1987cce root
```

If any output returned is not owned by "root", this is a finding.

#### Remediation

Configure the operating system to set the appropriate ownership to the directories used by the systemd journal: Add or modify the following lines in the "/usr/lib/tmpfiles.d/systemd.conf" file:

```
z /run/log/journal 2640 root systemd-journal - -
z /var/log/journal 2640 root systemd-journal - -
```

Restart the system for the changes to take effect.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-121"></a>

### 1.121 UBTU-24-700090 (Automated)

*PDF pages 293-294*

> **Derived for automation** (not CIS text): STIG UBTU-24-700090

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the files used by the system journal to be owned by "root".

```
GROUP ID: V-270764
RULE ID: SV-270764r1066781
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the /run/log/journal and /var/log/journal files are owned by "root" by using the following command:

```
$ sudo find /run/log/journal /var/log/journal  -type f -exec stat -c "%n %U"
{} \;

/var/log/journal/3b018e681c904487b11671b9c1987cce/system@99dcc72bb1134aaeae4bf157aa7606f4-0000000000003c7a-0006073f8d1c0fec.journal root /var/log/journal/3b018e681c904487b11671b9c1987cce/system.journal root /var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000.journal root /var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000@bdedf14602ff4081a77dc7a6debc8626-00000000000062a6-00060b4b414b617a.journal root /var/log/journal/3b018e681c904487b11671b9c1987cce/system@99dcc72bb1134aaeae4bf157aa7606f4-0000000000005301-000609a409
593.journal root /var/log/journal/3b018e681c904487b11671b9c1987cce/system@99dcc72bb1134aaeae4bf157aa7606f4-0000000000000001-000604dae53225ee.journal root /var/log/journal/3b018e681c904487b11671b9c1987cce/user-1000@bdedf14602ff4081a77dc7a6debc8626-000000000000083b-000604dae72c7e3b.journal root
```

If any output returned is not owned by "root", this is a finding.

#### Remediation

Configure the operating system to set the appropriate ownership to the files used by the systemd journal: Add or modify the following lines in the "/usr/lib/tmpfiles.d/systemd.conf" file:

```
Z /run/log/journal/%m ~2640 root systemd-journal - -
z /var/log/journal/%m 2640 root systemd-journal - -
z /var/log/journal/%m/system.journal 0640 root systemd-journal - -
```

Restart the system for the changes to take effect.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-122"></a>

### 1.122 UBTU-24-700100 (Automated)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): /var/log group=syslog; STIG UBTU-24-700100

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the "/var/log" directory to be group-owned by "syslog".

```
GROUP ID: V-270765
RULE ID: SV-270765r1066784
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify that the operating system configures the "/var/log" directory to be group-owned by "syslog" by using the following command:

```
$ stat -c "%n %G" /var/log

/var/log syslog
```

If the "/var/log" directory is not group-owned by "syslog", this is a finding.

#### Remediation

Configure the operating system to have syslog group-own the "/var/log" directory by using the following command:

```
$ sudo chgrp syslog /var/log
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-123"></a>

### 1.123 UBTU-24-700110 (Automated)

*PDF pages 297-298*

> **Derived for automation** (not CIS text): /var/log owner=root; STIG UBTU-24-700110

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the "/var/log" directory to be owned by "root".

```
GROUP ID: V-270766
RULE ID: SV-270766r1066787
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the operating system configures the "/var/log" directory to be owned by "root" by using the following command:

```
$ stat -c "%n %U" /var/log

/var/log root
```

If the "/var/log" directory is not owned by "root", this is a finding.

#### Remediation

Configure the operating system to have root own the "/var/log" directory by using the following command:

```
$ sudo chown root /var/log
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-124"></a>

### 1.124 UBTU-24-700120 (Automated)

*PDF pages 299-300*

> **Derived for automation** (not CIS text): /var/log mode=0755; STIG UBTU-24-700120

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the "/var/log" directory to have mode "755" or less permissive.

```
ROUP ID: V-270767
RULE ID: SV-270767r1066790
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify the "/var/log" directory has mode of "755" or less permissive by using the following command: Note: If rsyslog is active and enabled on the operating system, this requirement is not applicable.

```
$ stat -c "%n %a" /var/log

/var/log 755
```

If a value of "755" or less permissive is not returned, this is a finding.

#### Remediation

Configure the "/var/log" directory to have permissions of "0755" by using the following command:

```
$ sudo chmod 0755 /var/log
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-125"></a>

### 1.125 UBTU-24-700130 (Automated)

*PDF pages 301-302*

> **Derived for automation** (not CIS text): /var/log/syslog group=adm; STIG UBTU-24-700130

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the "/var/log/syslog" file to be group-owned by "adm".

```
GROUP ID: V-270768
RULE ID: SV-270768r1066793
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify that the operating system configures the "/var/log/syslog" file to be group-owned by "adm" by using the following command:

```
$ stat -c "%n %G" /var/log/syslog

/var/log/syslog adm
```

If the "/var/log/syslog" file is not group-owned by "adm", this is a finding.

#### Remediation

Configure the operating system to have adm group-own the "/var/log/syslog" file by using the following command:

```
$ sudo chgrp adm /var/log/syslog
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-126"></a>

### 1.126 UBTU-24-700140 (Automated)

*PDF pages 303-304*

> **Derived for automation** (not CIS text): /var/log/syslog owner=syslog; STIG UBTU-24-700140

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure "/var/log/syslog" file to be owned by "syslog".

```
GROUP ID: V-270769
RULE ID: SV-270769r1066796
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify that the operating system configures the "/var/log/syslog" file to be owned by "syslog" by using the following command:

```
$ stat -c "%n %U" /var/log/syslog

/var/log/syslog
```

If the "/var/log/syslog" file is not owned by "syslog", this is a finding.

#### Remediation

Configure the operating system to have syslog own the "/var/log/syslog" file by using the following command:

```
$ sudo chown syslog /var/log/syslog
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-127"></a>

### 1.127 UBTU-24-700150 (Automated)

*PDF pages 305-306*

> **Derived for automation** (not CIS text): /var/log/syslog mode=0640; STIG UBTU-24-700150

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure "/var/log/syslog" file with mode "640" or less permissive.

```
GROUP ID: V-270770
RULE ID: SV-270770r1066799
```

#### Rationale

Only authorized personnel should be aware of errors and the details of the errors. Error messages are an indicator of an organization's operational state or can identify the operating system or platform. Additionally, personally identifiable information (PII) and operational information must not be revealed through error messages to unauthorized personnel or their designated representatives.

The structure and content of error messages must be carefully considered by the organization and development team. The extent to which the information system is able to identify and handle error conditions is guided by organizational policy and operational requirements.

#### Audit

Verify that the operating system configures the "/var/log/syslog" file with mode "640" or less permissive by using the following command:

```
$ stat -c "%n %a" /var/log/syslog

/var/log/syslog 640
```

If a value of "640" or less permissive is not returned, this is a finding.

#### Remediation

Configure the operating system to have permissions of "640" for the "/var/log/syslog" file by using the following command:

```
$ sudo chmod 0640 /var/log/syslog
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001314 Reveal error messages only to organization-defined personnel or roles.

- NIST SP 800-53 :: SI-11 c

- NIST SP 800-53 Revision 4 :: SI-11 b

- NIST SP 800-53 Revision 5 :: SI-11 b

- NIST SP 800-53A :: SI-11.1 (iv)

<a id="rec-1-128"></a>

### 1.128 UBTU-24-700300 (Manual)

*PDF pages 307-308*

> **Derived for automation** (not CIS text): STIG UBTU-24-700300

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must implement nonexecutable data to protect its memory from unauthorized code execution.

```
GROUP ID: V-270771
RULE ID: SV-270771r1066802
```

#### Rationale

Some adversaries launch attacks with the intent of executing code in nonexecutable regions of memory or in memory locations that are prohibited. Security safeguards employed to protect memory include, for example, data execution prevention and address space layout randomization. Data execution prevention safeguards can either be hardware-enforced or software-enforced with hardware providing the greater strength of mechanism.

Examples of attacks are buffer overflow attacks.

#### Audit

Verify the NX (no-execution) bit flag is set on the system by using the following command:

```
$ sudo dmesg | grep -i "execute disable"

[    0.000000] NX (Execute Disable) protection: active
```

If "dmesg" does not show "NX (Execute Disable) protection: active", check the hardware capabilities of the installed CPU by using the following command:

```
$ grep flags /proc/cpuinfo | grep -w nx | sort -u

flags       : fpu vme de pse tsc ms nx rdtscp lm constant_tsc
```

If "flags" does not contain the "nx" flag, this is a finding.

#### Remediation

Configure the operating system to enable NX. If "nx" is not showing up in "/proc/cpuinfo", and the system's BIOS setup configuration permits toggling the No Execution bit, set it to "enable".

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

#### Additional Information

CCI-002824 Implement organization-defined controls to protect its memory from unauthorized code execution.

- NIST SP 800-53 Revision 4 :: SI-16

- NIST SP 800-53 Revision 5 :: SI-16

