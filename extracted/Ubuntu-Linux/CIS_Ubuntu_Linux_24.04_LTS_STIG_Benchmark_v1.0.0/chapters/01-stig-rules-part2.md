# CIS Ubuntu Linux 24.04 LTS STIG Benchmark v1.0.0

[Back to index](../README.md)

<a id="rec-1-129"></a>

### 1.129 UBTU-24-700310 (Automated)

*PDF pages 309-310*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=; STIG UBTU-24-700310

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must implement address space layout randomization to protect its memory from unauthorized code execution.

```
GROUP ID: V-270772
RULE ID: SV-270772r1066805
```

#### Rationale

Some adversaries launch attacks with the intent of executing code in nonexecutable regions of memory or in prohibited memory locations. Security safeguards employed to protect memory include, for example, data execution prevention and address space layout randomization. Data execution prevention safeguards can either be hardware-enforced or software-enforced with hardware providing the greater strength of mechanism.

Examples of attacks are buffer overflow attacks.

#### Audit

Verify the operating system implements address space layout randomization (ASLR) by using the following command:

```
$ sysctl kernel.randomize_va_space

kernel.randomize_va_space = 2
```

If no output is returned, verify the kernel parameter "randomize_va_space" is set to "2" by using the following command:

```
$ cat /proc/sys/kernel/randomize_va_space

2
```

If "kernel.randomize_va_space" is not set to "2", this is a finding. Verify that a saved value of the "kernel.randomize_va_space" variable is not defined:

```
$ sudo grep -R "^kernel.randomize_va_space=[^2]" /etc/sysctl.conf /etc/sysctl.d
```

If this returns a result, this is a finding.

#### Remediation

Remove the "kernel.randomize_va_space" entry found in the "/etc/sysctl.conf" file or any file located in the "/etc/sysctl.d/" directory. After the line has been removed, the kernel settings from all system configuration files must be reloaded before any of the changes will take effect. Run the following command to reload all of the kernel system configuration files:

```
$ sudo sysctl --system
```

#### References

1. CIS Recommendation "Ensure address space layout randomization is enabled"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

#### Additional Information

CCI-002824 Implement organization-defined controls to protect its memory from unauthorized code execution.

- NIST SP 800-53 Revision 4 :: SI-16

- NIST SP 800-53 Revision 5 :: SI-16

<a id="rec-1-130"></a>

### 1.130 UBTU-24-700320 (Automated)

*PDF pages 311-311*

> **Derived for automation** (not CIS text): STIG UBTU-24-700320

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that the Advance Package Tool (APT) removes all software components after updated versions have been installed.

```
GROUP ID: V-270773
RULE ID: SV-270773r1066808
```

#### Rationale

Previous versions of software components that are not removed from the information system after updates have been installed may be exploited by adversaries. Some information technology products may remove older versions of software automatically from the information system.

#### Audit

Verify APT is configured to remove all software components after updated versions have been installed by using the following command:

```
$ grep -i remove-unused /etc/apt/apt.conf.d/50unattended-upgrades

Unattended-Upgrade::Remove-Unused-Kernel-Packages "true"; Unattended-Upgrade::Remove-Unused-Dependencies "true";
```

If "Unattended-Upgrade::Remove-Unused-Kernel-Packages" and "Unattended-Upgrade::Remove-Unused-Dependencies" are not set to "true", are commented out, or are missing, this is a finding.

#### Remediation

Configure APT to remove all software components after updated versions have been installed. Add or modify the following lines in the "/etc/apt/apt.conf.d/50unattended-upgrades" file:

```
Unattended-Upgrade::Remove-Unused-Kernel-Packages "true"; Unattended-Upgrade::Remove-Unused-Dependencies "true";
```

#### Additional Information

CCI-002617 Remove previous versions of organization-defined software components after updated versions have been installed.

- NIST SP 800-53 Revision 4 :: SI-2 (6)

- NIST SP 800-53 Revision 5 :: SI-2 (6)

<a id="rec-1-131"></a>

### 1.131 UBTU-24-700400 (Manual)

*PDF pages 312-312*

> **Derived for automation** (not CIS text): STIG UBTU-24-700400

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Ubuntu 24.04 LTS must be a vendor-supported release.

```
GROUP ID: V-270774
RULE ID: SV-270774r1066811
```

#### Rationale

An operating system release is considered "supported" if the vendor continues to provide security patches for the product. With an unsupported release, it will not be possible to resolve security issues discovered in the system software.

#### Audit

Verify the version of Ubuntu 24.04 LTS is vendor supported with the following command:

```
$ grep DISTRIB_DESCRIPTION /etc/lsb-release

DISTRIB_DESCRIPTION="Ubuntu 24.04.1 LTS"
```

If the installed version of Ubuntu 24.04 LTS is not supported, this is a finding.

#### Remediation

Upgrade to a supported version of Ubuntu 24.04 LTS.

#### Additional Information

CCI-002605 Install security-relevant software updates within an organization-defined time period of the release of the updates.

- NIST SP 800-53 Revision 4 :: SI-2 c

- NIST SP 800-53 Revision 5 :: SI-2 c

<a id="rec-1-132"></a>

### 1.132 UBTU-24-900040 (Automated)

*PDF pages 313-314*

> **Derived for automation** (not CIS text): /etc/audit/audit*.{rules,conf} mode=0640; /etc/audit/rules.d/* mode=0640; STIG UBTU-24-900040

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that audit configuration files are not write-accessible by unauthorized users.

```
GROUP ID: V-270775
RULE ID: SV-270775r1068369
```

#### Rationale

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events.

Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

#### Audit

Verify /etc/audit/audit.rules, /etc/audit/rules.d/*, and /etc/audit/auditd.conf files have a mode of "0640" or less permissive with the following command:

```
$ sudo ls -al /etc/audit/ /etc/audit/rules.d/
/etc/audit/:

-rw-r-----   1 root root   804 Nov 25 11:01 auditd.conf
-rw-r-----   1 root root  9128 Dec 27 09:56 audit.rules
-rw-r-----   1 root root   127 Feb  7  2018 audit-stop.rules

drwxr-x---   2 root root  4096 Dec 27 09:56 rules.d

/etc/audit/rules.d/:

-rw-r----- 1 root root 244 Dec 27 09:56 audit.rules
-rw-r----- 1 root root 10357 Dec 27 09:56 stig.rules
```

If /etc/audit/audit.rule, /etc/audit/rules.d/*, or /etc/audit/auditd.conf files have a mode more permissive than "0640", this is a finding.

#### Remediation

Configure "/etc/audit/audit.rules", "/etc/audit/auditd.conf", and "/etc/audit/rules.d/*" files to have a mode of "640" by using the following command:

```
$ sudo chmod -R 0640 /etc/audit/audit*.{rules,conf} /etc/audit/rules.d/*
```

#### References

1. CIS Recommendation "Ensure audit configuration files mode is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-000171 Allow organization-defined personnel or roles to select the event types that are to be logged by specific components of the system.

- NIST SP 800-53 :: AU-12 b

- NIST SP 800-53 Revision 4 :: AU-12 b

- NIST SP 800-53 Revision 5 :: AU-12 b

- NIST SP 800-53A :: AU-12.1 (iii)

<a id="rec-1-133"></a>

### 1.133 UBTU-24-900050 (Automated)

*PDF pages 315-316*

> **Derived for automation** (not CIS text): /etc/audit/audit*.{rules,conf} owner=root; /etc/audit/rules.d/* owner=root; STIG UBTU-24-900050

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must permit only authorized accounts to own the audit configuration files.

```
GROUP ID: V-270776
RULE ID: SV-270776r1066817
```

#### Rationale

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events.

Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

#### Audit

Verify that "/etc/audit/audit.rules", "/etc/audit/auditd.conf", and "/etc/audit/rules.d/*" files are owned by root account by using the following command:

```
$ sudo ls -al /etc/audit/ /etc/audit/rules.d/
/etc/audit/:

-rw-r-----   1 root root   804 Nov 25 11:01 auditd.conf
-rw-r-----   1 root root  9128 Dec 27 09:56 audit.rules
-rw-r-----   1 root root   127 Feb  7  2018 audit-stop.rules

drwxr-x---   2 root root  4096 Dec 27 09:56 rules.d

/etc/audit/rules.d/:

-rw-r----- 1 root root 244 Dec 27 09:56 audit.rules
-rw-r----- 1 root root 10357 Dec 27 09:56 stig.rules
```

If "/etc/audit/audit.rules", "/etc/audit/auditd.conf", or "/etc/audit/rules.d/*" files are owned by a user other than "root", this is a finding.

#### Remediation

Configure "/etc/audit/audit.rules", "/etc/audit/rules.d/*", and "/etc/audit/auditd.conf" files to be owned by root by using the following command:

```
$ sudo chown root /etc/audit/audit*.{rules,conf} /etc/audit/rules.d/*
```

#### References

1. CIS Recommendation "Ensure audit configuration files owner is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-000171 Allow organization-defined personnel or roles to select the event types that are to be logged by specific components of the system.

- NIST SP 800-53 :: AU-12 b

- NIST SP 800-53 Revision 4 :: AU-12 b

- NIST SP 800-53 Revision 5 :: AU-12 b

- NIST SP 800-53A :: AU-12.1 (iii)

<a id="rec-1-134"></a>

### 1.134 UBTU-24-900060 (Automated)

*PDF pages 317-318*

> **Derived for automation** (not CIS text): STIG UBTU-24-900060

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must permit only authorized groups to own the audit configuration files.

```
GROUP ID: V-270777
RULE ID: SV-270777r1066820
```

#### Rationale

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events.

Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

#### Audit

Verify that "/etc/audit/audit.rules", "/etc/audit/auditd.conf", and "/etc/audit/rules.d/*" files are owned by root group by using the following command:

```
$ sudo ls -al /etc/audit/ /etc/audit/rules.d/
/etc/audit/:

-rw-r-----   1 root root   804 Nov 25 11:01 auditd.conf
-rw-r-----   1 root root  9128 Dec 27 09:56 audit.rules
-rw-r-----   1 root root   127 Feb  7  2018 audit-stop.rules

drwxr-x---   2 root root  4096 Dec 27 09:56 rules.d

/etc/audit/rules.d/:

-rw-r----- 1 root root 244 Dec 27 09:56 audit.rules
-rw-r----- 1 root root 10357 Dec 27 09:56 stig.rules
```

If "/etc/audit/audit.rules", "/etc/audit/auditd.conf", or "/etc/audit/rules.d/*" files are owned by a group other than "root", this is a finding.

#### Remediation

Configure "/etc/audit/audit.rules", "/etc/audit/rules.d/*", and "/etc/audit/auditd.conf" files to be owned by root group by using the following command:

```
$ sudo chown :root /etc/audit/audit*.{rules,conf} /etc/audit/rules.d/*
```

#### References

1. CIS Recommendation "Ensure audit configuration files group owner is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-000171 Allow organization-defined personnel or roles to select the event types that are to be logged by specific components of the system.

- NIST SP 800-53 :: AU-12 b

- NIST SP 800-53 Revision 4 :: AU-12 b

- NIST SP 800-53 Revision 5 :: AU-12 b

- NIST SP 800-53A :: AU-12.1 (iii)

<a id="rec-1-135"></a>

### 1.135 UBTU-24-900070 (Automated)

*PDF pages 319-320*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900070

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the su command.

```
GROUP ID: V-270778
RULE ID: SV-270778r1066823
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "su" command by using the following command:

```
$ sudo auditctl -l | grep /bin/su

-a always,exit -F path=/bin/su -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-priv_change
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records when successful/unsuccessful attempts to use the "su" command occur. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/bin/su -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-priv_change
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-136"></a>

### 1.136 UBTU-24-900080 (Automated)

*PDF pages 321-322*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900080

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chfn command.

```
GROUP ID: V-270779
RULE ID: SV-270779r1066826
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "chfn" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/chfn

-a always,exit -F path=/usr/bin/chfn -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-chfn
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "chfn" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chfn -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-chfn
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-137"></a>

### 1.137 UBTU-24-900090 (Automated)

*PDF pages 323-324*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900090

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the mount command.

```
GROUP ID: V-270780
RULE ID: SV-270780r1066829
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "mount" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/mount

-a always,exit -F path=/usr/bin/mount -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-mount
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "mount" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/mount -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-mount
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure successful file system mounts are collected"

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

<a id="rec-1-138"></a>

### 1.138 UBTU-24-900100 (Automated)

*PDF pages 325-326*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900100

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the umount command.

```
GROUP ID: V-270781
RULE ID: SV-270781r1066832
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "umount" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/umount

-a always,exit -F path=/usr/bin/umount -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-umount
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "umount" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/umount -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-umount
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure successful file system mounts are collected"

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

<a id="rec-1-139"></a>

### 1.139 UBTU-24-900110 (Automated)

*PDF pages 327-328*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900110

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the ssh-agent command.

```
GROUP ID: V-270782
RULE ID: SV-270782r1066835
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "ssh-agent" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/ssh-agent

-a always,exit -F path=/usr/bin/ssh-agent -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-ssh
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "ssh-agent" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/ssh-agent -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-ssh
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-140"></a>

### 1.140 UBTU-24-900120 (Automated)

*PDF pages 329-330*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900120

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the ssh-keysign command.

```
GROUP ID: V-270783
RULE ID: SV-270783r1066838
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "ssh-keysign" command by using the following command:

```
$ sudo auditctl -l | grep ssh-keysign

-a always,exit -F path=/usr/lib/openssh/ssh-keysign -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-ssh
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "ssh-keysign" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/lib/openssh/ssh-keysign -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-ssh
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-141"></a>

### 1.141 UBTU-24-900130 (Automated)

*PDF pages 331-333*

> **Derived for automation** (not CIS text): 4 audit rules; STIG UBTU-24-900130

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for any use of the setxattr, fsetxattr, lsetxattr, removexattr, fremovexattr, and lremovexattr system calls.

```
GROUP ID: V-270784
RULE ID: SV-270784r1068371
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The system call rules are loaded into a matching engine that intercepts each syscall that all programs on the system makes. Therefore, it is very important to only use syscall rules when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance is helped, though, by combining syscalls into one rule whenever possible.

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000462-GPOS-00206

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr", and "lremovexattr" system calls by using the following command:

```
$ sudo auditctl -l | grep xattr

-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=-1 -k perm_mod
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=-1 -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
```

If the command does not return audit rules for the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr" and "lremovexattr" syscalls or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr", and "lremovexattr" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=-1 -k perm_mod
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=-1 -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure discretionary access control permission modification events are collected"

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

<a id="rec-1-142"></a>

### 1.142 UBTU-24-900140 (Automated)

*PDF pages 334-335*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900140

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chown, fchown, fchownat, and lchown system calls.

```
GROUP ID: V-270785
RULE ID: SV-270785r1068373
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The system call rules are loaded into a matching engine that intercepts each syscall that all programs on the system makes. Therefore, it is very important to only use syscall rules when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance is helped, though, by combining syscalls into one rule whenever possible.

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000462-GPOS-00206

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chown", "fchown", "fchownat", and "lchown" system calls by using the following command:

```
$ sudo auditctl -l | grep chown

-a always,exit -F arch=b32 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=-1 -k perm_chng
-a always,exit -F arch=b64 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=-1 -k perm_chng
```

If the command does not return audit rules for the "chown", "fchown", "fchownat", and "lchown" syscalls or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chown", "fchown", "fchownat", and "lchown" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules":

```
-a always,exit -F arch=b32 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=-1 -k perm_chng
-a always,exit -F arch=b64 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=-1 -k perm_chng
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure discretionary access control permission modification events are collected"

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

<a id="rec-1-143"></a>

### 1.143 UBTU-24-900150 (Automated)

*PDF pages 336-337*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900150

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chmod, fchmod, and fchmodat system calls.

```
GROUP ID: V-270786
RULE ID: SV-270786r1068375
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The system call rules are loaded into a matching engine that intercepts each syscall that all programs on the system makes. Therefore, it is very important to only use syscall rules when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance is helped, though, by combining syscalls into one rule whenever possible.

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000462-GPOS-00206

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chmod", "fchmod", and "fchmodat" system calls by using the following command:

```
$ sudo auditctl -l | grep chmod

-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -k perm_chng
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -k perm_chng
```

If the command does not return audit rules for the "chmod", "fchmod" and "fchmodat" syscalls or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chmod", "fchmod", and "fchmodat" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules":

```
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -k perm_chng
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -k perm_chng
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure discretionary access control permission modification events are collected"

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

<a id="rec-1-144"></a>

### 1.144 UBTU-24-900160 (Automated)

*PDF pages 338-340*

> **Derived for automation** (not CIS text): 4 audit rules; STIG UBTU-24-900160

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the creat, open, openat, open_by_handle_at, truncate, and ftruncate system calls.

```
GROUP ID: V-270787
RULE ID: SV-270787r1068378
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The system call rules are loaded into a matching engine that intercepts each syscall that all programs on the system makes. Therefore, it is very important to only use syscall rules when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance is helped, though, by combining syscalls into one rule whenever possible.

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000474-GPOS-00219

#### Audit

Verify the audit system generates an audit record upon unsuccessful attempts to use the "creat", "open", "openat", "open_by_handle_at", "truncate", and "ftruncate" system calls by using the following command:

```
$ sudo auditctl -l | grep 'open\|truncate\|creat'

-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k perm_access
-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k perm_access
```

If the command does not return audit rules for the "creat", "open", "openat", "open_by_handle_at", "truncate", and "ftruncate" syscalls or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any unsuccessful use of the "creat", "open", "openat", "open_by_handle_at", "truncate", and "ftruncate" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k perm_access
-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -k perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -k perm_access
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure unsuccessful file access attempts are collected"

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

<a id="rec-1-145"></a>

### 1.145 UBTU-24-900170 (Automated)

*PDF pages 341-342*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900170

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system LTS must generate audit records for successful/unsuccessful uses of the sudo command.

```
GROUP ID: V-270788
RULE ID: SV-270788r1066853
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "sudo" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/sudo

-a always,exit -F path=/usr/bin/sudo -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "sudo" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/sudo -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-146"></a>

### 1.146 UBTU-24-900180 (Automated)

*PDF pages 343-344*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900180

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the sudoedit command.

```
GROUP ID: V-270789
RULE ID: SV-270789r1066856
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "sudoedit" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/sudoedit

-a always,exit -F path=/usr/bin/sudoedit -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "sudoedit" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules":

```
-a always,exit -F path=/usr/bin/sudoedit -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-147"></a>

### 1.147 UBTU-24-900190 (Automated)

*PDF pages 345-346*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900190

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chsh command.

```
GROUP ID: V-270790
RULE ID: SV-270790r1068380
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

The verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chsh" command by using the following command:

```
$ sudo auditctl -l | grep chsh

-a always,exit -F path=/usr/bin/chsh -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Notes: The "-k" allows for specifying an arbitrary identifier, and the string after it does not need to match the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chsh" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chsh -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-148"></a>

### 1.148 UBTU-24-900200 (Automated)

*PDF pages 347-348*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900200

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the newgrp command.

```
GROUP ID: V-270791
RULE ID: SV-270791r1066862
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "newgrp" command by using the following command:

```
$ sudo auditctl -l | grep newgrp

-a always,exit -F path=/usr/bin/newgrp -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "newgrp" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/newgrp -F perm=x -F auid>=1000 -F auid!=-1 -k priv_cmd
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-149"></a>

### 1.149 UBTU-24-900210 (Automated)

*PDF pages 349-350*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900210

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chcon command.

```
GROUP ID: V-270792
RULE ID: SV-270792r1066865
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chcon" command by using the following command:

```
$ sudo auditctl -l | grep chcon

-a always,exit -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chcon" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure successful and unsuccessful attempts to use the chcon command are collected"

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

<a id="rec-1-150"></a>

### 1.150 UBTU-24-900220 (Automated)

*PDF pages 351-352*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900220

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the apparmor_parser command.

```
GROUP ID: V-270793
RULE ID: SV-270793r1066868
```

#### Rationale



#### Audit

Verify the operating system generates an audit record upon successful/unsuccessful attempts to use the "apparmor_parser" command by using the following command:

```
$ sudo auditctl -l | grep apparmor_parser

-a always,exit -F path=/sbin/apparmor_parser -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "apparmor_parser" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/sbin/apparmor_parser -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-151"></a>

### 1.151 UBTU-24-900230 (Automated)

*PDF pages 353-354*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900230

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the setfacl command.

```
GROUP ID: V-270794
RULE ID: SV-270794r1066871
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "setfacl" command by using the following command:

```
$ sudo auditctl -l | grep setfacl

-a always,exit -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "setfacl" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure successful and unsuccessful attempts to use the setfacl command are collected"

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

<a id="rec-1-152"></a>

### 1.152 UBTU-24-900240 (Automated)

*PDF pages 355-356*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900240

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chacl command.

```
GROUP ID: V-270795
RULE ID: SV-270795r1066874
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chacl" command by using the following command:

```
$ sudo auditctl -l | grep chacl

-a always,exit -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chacl" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=-1 -k perm_chng
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure successful and unsuccessful attempts to use the chacl command are collected"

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

<a id="rec-1-153"></a>

### 1.153 UBTU-24-900250 (Automated)

*PDF pages 357-358*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900250

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the use and modification of faillog file.

```
GROUP ID: V-270796
RULE ID: SV-270796r1066877
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000470-GPOS-00214, SRG-OS-000473-GPOS-00218

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful modifications to the "faillog" file by using the following command:

```
$ sudo auditctl -l | grep faillog

-w /var/log/faillog -p wa -k logins
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful modifications to the "faillog" file. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /var/log/faillog -p wa -k logins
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-154"></a>

### 1.154 UBTU-24-900260 (Automated)

*PDF pages 359-360*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900260

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the use and modification of the lastlog file.

```
GROUP ID: V-270797
RULE ID: SV-270797r1066880
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000470-GPOS-00214, SRG-OS-000473-GPOS-00218

#### Audit

Verify the audit system generates an audit record when successful/unsuccessful modifications to the "lastlog" file occur by using the following command:

```
$ sudo auditctl -l | grep lastlog

-w /var/log/lastlog -p wa -k logins
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful modifications to the "lastlog" file. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /var/log/lastlog -p wa -k logins
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure login and logout events are collected"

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

<a id="rec-1-155"></a>

### 1.155 UBTU-24-900270 (Automated)

*PDF pages 361-362*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900270

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the passwd command.

```
GROUP ID: V-270798
RULE ID: SV-270798r1068382
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "passwd" command by using the following command:

```
$ sudo auditctl -l | grep -w passwd

-a always,exit -S all -F path=/usr/bin/passwd -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-passwd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key" allows for specifying an arbitrary identifier, and the string after it does not need to match the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "passwd" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/passwd -F perm=x -F auid>=1000 -F auid!=unset -k privileged-passwd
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-156"></a>

### 1.156 UBTU-24-900280 (Automated)

*PDF pages 363-364*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900280

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the unix_update command.

```
GROUP ID: V-270799
RULE ID: SV-270799r1066886
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "unix_update" command by using the following command:

```
$ sudo auditctl -l | grep -w unix_update

-a always,exit -F path=/sbin/unix_update -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-unix-update
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "unix_update" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/sbin/unix_update -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-unix-update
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-157"></a>

### 1.157 UBTU-24-900290 (Automated)

*PDF pages 365-366*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900290

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the gpasswd command.

```
GROUP ID: V-270800
RULE ID: SV-270800r1066889
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "gpasswd" command by using the following command:

```
$ sudo auditctl -l | grep -w gpasswd

-a always,exit -F path=/usr/bin/gpasswd -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-gpasswd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "gpasswd" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/gpasswd -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-gpasswd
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-158"></a>

### 1.158 UBTU-24-900300 (Automated)

*PDF pages 367-368*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900300

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chage command.

```
GROUP ID: V-270801
RULE ID: SV-270801r1066892
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "chage" command by using the following command:

```
$ sudo auditctl -l | grep -w chage

-a always,exit -F path=/usr/bin/chage -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-chage
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "chage" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chage -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-chage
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-159"></a>

### 1.159 UBTU-24-900310 (Automated)

*PDF pages 369-370*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900310

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the usermod command.

```
GROUP ID: V-270802
RULE ID: SV-270802r1066895
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "usermod" command by using the following command:

```
$ sudo auditctl -l | grep -w usermod

-a always,exit -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-usermod
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "usermod" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=unset -k privileged-usermod
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure successful and unsuccessful attempts to use the usermod command are recorded"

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

<a id="rec-1-160"></a>

### 1.160 UBTU-24-900320 (Automated)

*PDF pages 371-372*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900320

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the crontab command.

```
GROUP ID: V-270803
RULE ID: SV-270803r1066898
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "crontab" command by using the following command:

```
$ sudo auditctl -l | grep -w crontab

-a always,exit -F path=/usr/bin/crontab -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-crontab
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "crontab" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/crontab -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-crontab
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-161"></a>

### 1.161 UBTU-24-900330 (Automated)

*PDF pages 373-374*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900330

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the pam_timestamp_check command.

```
GROUP ID: V-270804
RULE ID: SV-270804r1066901
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "pam_timestamp_check" command by using the following command:

```
$ sudo auditctl -l | grep -w pam_timestamp_check

-a always,exit -F path=/usr/sbin/pam_timestamp_check -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-pam_timestamp_check
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "pam_timestamp_check" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/sbin/pam_timestamp_check -F perm=x -F auid>=1000 -F auid!=-1 -k privileged-pam_timestamp_check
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-162"></a>

### 1.162 UBTU-24-900340 (Automated)

*PDF pages 375-376*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900340

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the init_module and finit_module system calls.

```
GROUP ID: V-270805
RULE ID: SV-270805r106838
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The system call rules are loaded into a matching engine that intercepts each syscall that all programs on the system makes. Therefore, it is very important to only use syscall rules when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance is helped, though, by combining syscalls into one rule whenever possible.

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000471-GPOS-00216

#### Audit

Verify the audit system generates an audit record for any successful/unsuccessful attempts to use the "init_module" and "finit_module" syscalls by using the following command:

```
$ sudo auditctl -l | grep init_module

-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -k module_chng
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -k module_chng
```

If the command does not return audit rules for the "init_module" and "finit_module" syscalls or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "init_module" and "finit_module" syscalls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -k module_chng
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -k module_chng
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure kernel module loading unloading and modification is collected"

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

<a id="rec-1-163"></a>

### 1.163 UBTU-24-900350 (Automated)

*PDF pages 377-378*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900350

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the delete_module system call.

```
GROUP ID: V-270806
RULE ID: SV-270806r1068386
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000477-GPOS-00222

#### Audit

The audit system generates an audit record for any successful/unsuccessful attempts to use the "delete_module" syscall by using the following command:

```
$ sudo auditctl -l | grep -w delete_module

-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=-1 -k module_chng
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=-1 -k module_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "delete_module" syscall. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=-1 -k module_chng
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=-1 -k module_chng
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure kernel module loading unloading and modification is collected"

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

<a id="rec-1-164"></a>

### 1.164 UBTU-24-900510 (Automated)

*PDF pages 379-380*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900510

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records when successful/unsuccessful attempts to modify the /etc/sudoers file occur.

```
GROUP ID: V-270807
RULE ID: SV-270807r1066910
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records for all modifications that affect "/etc/sudoers" by using the following command:

```
$ sudo auditctl -l | grep sudoers

-w /etc/sudoers -p wa -k privilege_modification
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for all modifications that affect "/etc/sudoers". Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /etc/sudoers -p wa -k privilege_modification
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-165"></a>

### 1.165 UBTU-24-900520 (Automated)

*PDF pages 381-382*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900520

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records when successful/unsuccessful attempts to modify the /etc/sudoers.d directory occur.

```
GROUP ID: V-270808
RULE ID: SV-270808r1067100
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records for all modifications that affect "/etc/sudoers.d" directory by using the following command:

```
$ sudo auditctl -l | grep sudoers.d

-w /etc/sudoers.d -p wa -k privilege_modification
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for all modifications that affect "/etc/sudoers.d" directory. Add or modify the following line to "/etc/audit/rules.d/stig.rules":

```
-w /etc/sudoers.d -p wa -k privilege_modification
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. he does not need to match the example above.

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

<a id="rec-1-166"></a>

### 1.166 UBTU-24-900540 (Automated)

*PDF pages 383-384*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900540

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for any successful/unsuccessful use of unlink, unlinkat, rename, renameat, and rmdir system calls.

```
GROUP ID: V-270809
RULE ID: SV-270809r1068388
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The system call rules are loaded into a matching engine that intercepts each syscall that all programs on the system makes. Therefore, it is very important to only use syscall rules when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance is helped, though, by combining syscalls into one rule whenever possible.

#### Audit

Verify the audit system generates audit records for any successful/unsuccessful use of "unlink", "unlinkat", "rename", "renameat", and "rmdir" system calls by using the following command:

```
$ sudo auditctl -l | grep 'unlink\|rename\|rmdir'

-a always,exit -F arch=b64 -S unlink,unlinkat,rename,renameat,rmdir -F auid>=1000 -F auid!=-1 -F key=delete
-a always,exit -F arch=b32 -S unlink,unlinkat,rename,renameat,rmdir -F auid>=1000 -F auid!=-1 -F key=delete
```

If the command does not return audit rules for the "unlink", "unlinkat", "rename", "renameat", and "rmdir" syscalls or the lines are commented out, this is a finding. Note: The "key" allows for specifying an arbitrary identifier, and the string after it does not need to match the example output above.

#### Remediation

Configure the audit system to generate audit events for any successful/unsuccessful use of "unlink", "unlinkat", "rename", "renameat", and "rmdir" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b64 -S unlink,unlinkat,rename,renameat,rmdir -F auid>=1000 -F auid!=-1 -F key=delete
-a always,exit -F arch=b32 -S unlink,unlinkat,rename,renameat,rmdir -F auid>=1000 -F auid!=-1 -F key=delete
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure file deletion events by users are collected"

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

<a id="rec-1-167"></a>

### 1.167 UBTU-24-900590 (Automated)

*PDF pages 385-386*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900590

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the /var/log/wtmp file.

```
GROUP ID: V-270810
RULE ID: SV-270810r1066919
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records showing start and stop times for user access to the system via the "/var/log/wtmp" file by using the following command:

```
$ sudo auditctl -l | grep '/var/log/wtmp'

-w /var/log/wtmp -p wa -k logins
```

If the command does not return a line matching the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit events showing start and stop times for user access via the "/var/log/wtmp" file. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /var/log/wtmp -p wa -k logins
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure session initiation information is collected"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3. NIST SP 800-53 :: AU-12 c NIST SP 800-53 Revision 4 :: AU-12 c NIST SP 800-53 Revision 5 :: AU-12 c NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-168"></a>

### 1.168 UBTU-24-900600 (Automated)

*PDF pages 387-388*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900600

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the /var/run/utmp file.

```
GROUP ID: V-270811
RULE ID: SV-270811r1066922
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records showing start and stop times for user access to the system via the "/var/run/utmp" file by using the following command:

```
$ sudo auditctl -l | grep '/var/run/utmp'

-w /var/run/utmp -p wa -k logins
```

If the command does not return a line matching the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit events showing start and stop times for user access via the "/var/run/utmp" file. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /var/run/utmp -p wa -k logins
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure session initiation information is collected"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-169"></a>

### 1.169 UBTU-24-900610 (Automated)

*PDF pages 389-390*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900610

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the /var/log/btmp file.

```
GROUP ID: V-270812
RULE ID: SV-270812r1066925
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records showing start and stop times for user access to the system via the "/var/log/btmp" file by using the following command:

```
$ sudo auditctl -l | grep '/var/log/btmp'

-w /var/log/btmp -p wa -k logins
```

If the command does not return a line matching the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit events showing start and stop times for user access via the "/var/log/btmp file". Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /var/log/btmp -p wa -k logins
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure session initiation information is collected"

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

<a id="rec-1-170"></a>

### 1.170 UBTU-24-900730 (Automated)

*PDF pages 391-392*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900730

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful attempts to use modprobe command.

```
GROUP ID: V-270813
RULE ID: SV-270813r1066928
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system is configured to audit the execution of the module management program "modprobe" with the following command:

```
$ sudo auditctl -l | grep /sbin/modprobe

-w /sbin/modprobe -p x -k modules
```

If the command does not return a line, or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the operating system to audit the execution of the module management program "modprobe". Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /sbin/modprobe -p x -k modules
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-171"></a>

### 1.171 UBTU-24-900740 (Automated)

*PDF pages 393-394*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-24-900740

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful attempts to use the kmod command.

```
GROUP ID: V-270814
RULE ID: SV-270814r1066931
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the operating system is configured to audit the execution of the module management program "kmod" by using the following command:

```
$ sudo auditctl -l | grep kmod

-w /bin/kmod -p x -k module
```

If the command does not return a line, or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the operating system to audit the execution of the module management program "kmod". Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /bin/kmod -p x -k modules
```

To reload the rules file, issue the following command:

```
$ sudo augenrules --load
```

Note: The "-k " at the end of the line gives the rule a unique meaning to help during an audit investigation. The does not need to match the example above.

#### References

1. CIS Recommendation "Ensure kernel module loading unloading and modification is collected"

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

<a id="rec-1-172"></a>

### 1.172 UBTU-24-900750 (Automated)

*PDF pages 395-396*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-900750

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful attempts to use the fdisk command.

```
GROUP ID: V-270815
RULE ID: SV-270815r1066934
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system is configured to audit the execution of the partition management program "fdisk" by using the following command:

```
$ sudo auditctl -l | grep fdisk

-w /usr/sbin/fdisk -p x -k fdisk
```

If the command does not return a line, or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to audit the execution of the partition management program "fdisk". Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-w /usr/sbin/fdisk -p x -k fdisk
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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-173"></a>

### 1.173 UBTU-24-900920 (Manual)

*PDF pages 397-398*

> **Derived for automation** (not CIS text): STIG UBTU-24-900920

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must allocate audit record storage capacity to store at least one weeks' worth of audit records, when audit records are not immediately sent to a central audit record storage facility.

```
GROUP ID: V-270816
RULE ID: SV-270816r1066937
```

#### Rationale

To ensure operating systems have a sufficient storage capacity in which to write the audit logs, operating systems must be able to allocate audit record storage capacity.

The task of allocating audit record storage capacity is usually performed during initial installation of the operating system.

#### Audit

allocates audit record storage capacity to store at least one week's worth of audit records when audit records are not immediately sent to a central audit record storage facility. Determine which partition the audit records are being written to by using the following command:

```
$ sudo grep ^log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Check the size of the partition that audit records are written to (with the example being "/var/log/audit/") by using the following command:

```
$ sudo df -h /var/log/audit/

/dev/sda2 24G 10.4G 13.6G 43% /var/log/audit
```

If the audit records are not written to a partition made specifically for audit records ("/var/log/audit" as a separate partition), determine the amount of space being used by other files in the partition by using the following command:

```
$ sudo du -sh <audit_partition>

1.8G /var/log/audit
```

Note: The partition size needed to capture a week's worth of audit records is based on the activity level of the system and the total storage capacity available. If the audit record partition is not allocated for sufficient storage capacity, this is a finding.

#### Remediation

Allocate enough storage capacity for at least one week's worth of audit records when audit records are not immediately sent to a central audit record storage facility. If audit records are stored on a partition made specifically for audit records, use the "parted" program to resize the partition with sufficient space to contain one week's worth of audit records. If audit records are not stored on a partition made specifically for audit records, a new partition with sufficient amount of space will need be to be created. Set the auditd server to point to the mount point where the audit records must be located:

```
$ sudo sed -i -E 's@^(log_file\s*=\s*).*@\1 <audit_partition_mountpoint>/audit.log@' /etc/audit/auditd.conf
```

where <audit_partition_mountpoint> is the aforementioned mount point.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

CCI-001849 Allocate audit log storage capacity to accommodate organization-defined audit record retention requirements.

- NIST SP 800-53 Revision 4 :: AU-4

- NIST SP 800-53 Revision 5 :: AU-4

<a id="rec-1-174"></a>

### 1.174 UBTU-24-900950 (Manual)

*PDF pages 399-400*

> **Derived for automation** (not CIS text): STIG UBTU-24-900950

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must have a crontab script running weekly to offload audit events of standalone systems.

```
GROUP ID: V-270817
RULE ID: SV-270817r1066940
```

#### Rationale

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Offloading is a common process in information systems with limited audit storage capacity.

#### Audit

Verify there is a script that offloads audit data and that script runs weekly by using the following command: Note: If the system is not connected to a network, this requirement is not applicable.

```
$ ls /etc/cron.weekly

<audit_offload_script_name>
```

Check if the script inside the file does offloading of audit logs to external media. If the script file does not exist or does not offload audit logs, this is a finding.

#### Remediation

Create a script that offloads audit logs to external media and runs weekly. The script must be located in the "/etc/cron.weekly" directory.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.1 Establish and Maintain an Audit Log Management Process<br>Establish and maintain an audit log management process that defines the enterprise’s logging requirements. At a minimum, address the collection, review, and retention of audit logs for enterprise assets. Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |
| v7 | 6.5 Central Log Management<br>Ensure that appropriate logs are being aggregated to a central log management system for analysis and review. |  | ● | ● |

#### Additional Information

CCI-001851 Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)

- NIST SP 800-53 Revision 5 :: AU-4 (1)

<a id="rec-1-175"></a>

### 1.175 UBTU-24-900960 (Manual)

*PDF pages 401-402*

> **Derived for automation** (not CIS text): STIG UBTU-24-900960

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must immediately notify the system administrator (SA) and information system security officer (ISSO) (at a minimum) when allocated audit record storage volume reaches 75 percent of the repository maximum audit record storage capacity.

```
GROUP ID: V-270818
RULE ID: SV-270818r1066943
```

#### Rationale

If security personnel are not notified immediately when storage volume reaches 75 percent utilization, they are unable to plan for audit record storage capacity expansion.

#### Audit

Verify the operating system is configured to notify the SA and ISSO when the audit record storage volume reaches 75 percent remaining of the repository maximum audit record storage capacity with the following command: Note: If the space_left_action is set to "email", an email package must be available.

```
$ sudo grep ^space_left_action /etc/audit/auditd.conf

space_left_action email
$ sudo grep ^space_left /etc/audit/auditd.conf

space_left 250000
```

If the "space_left" parameter is set to "syslog", is missing, set to blanks, or set to a value less than 25 percent of the space free in the allocated audit record storage, this is a finding. If the "space_left_action" parameter is missing or set to blanks, this is a finding. If the "space_left_action" is set to "email", check the value of the "action_mail_acct" parameter with the following command:

```
$ sudo grep ^action_mail_acct /etc/audit/auditd.conf

action_mail_acct root@localhost
```

The "action_mail_acct" parameter, if missing, defaults to "root". If the "action_mail_acct parameter" is not set to the email address of the SA(s) and/or ISSO, this is a finding. If the "space_left_action" is set to "exec", the system executes a designated script. If this script informs the SA of the event, this is not a finding.

#### Remediation

Edit "/etc/audit/auditd.conf" and set the "space_left_action" parameter to "exec" or "email". If the "space_left_action" parameter is set to "email", set the "action_mail_acct" parameter to an email address for the SA and ISSO. If the "space_left_action" parameter is set to "exec", ensure the command being executed notifies the SA and ISSO. Edit "/etc/audit/auditd.conf" and set the "space_left" parameter to be at least 25 percent of the repository maximum audit record storage capacity.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

CCI-001855 Provide a warning to organization-defined personnel, roles, and/or locations within an organization-defined time period when allocated audit log storage volume reaches an organization-defined percentage of repository maximum audit log storage capacity.

- NIST SP 800-53 Revision 4 :: AU-5 (1)

- NIST SP 800-53 Revision 5 :: AU-5 (1)

<a id="rec-1-176"></a>

### 1.176 UBTU-24-900980 (Automated)

*PDF pages 403-404*

> **Derived for automation** (not CIS text): systemctl restart: auditd.service; STIG UBTU-24-900980

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must alert the information system security officer (ISSO) and system administrator (SA) in the event of an audit processing failure.

```
GROUP ID: V-270819
RULE ID: SV-270819r1068390
```

#### Rationale

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without this notification, the security personnel may be unaware of an impending failure of the audit capability, and system operation may be adversely affected.

Audit processing failures include software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded.

This requirement applies to each audit data storage repository (i.e., distinct information system component where audit records are stored), the centralized audit storage capacity of organizations (i.e., all audit data storage repositories combined), or both.

#### Audit

Verify that the SA and ISSO are notified in the event of an audit processing failure by using the following command: Note: An email package must be installed on the system for email notifications to be sent.

```
$ sudo grep '^action_mail_acct' /etc/audit/auditd.conf

action_mail_acct = <administrator_email_account>
```

If "action_mail_acct" is not set to the email address of the SA and/or ISSO, is commented out, or is missing, this is a finding.

#### Remediation

Configure "auditd" service to notify the SA and ISSO in the event of an audit processing failure. Edit the following line in "/etc/audit/auditd.conf" to ensure administrators are notified via email for those situations:

```
action_mail_acct = <administrator_email_account>
```

Note: Change "administrator_email_account" to the email address of the SA and/or ISSO. Restart the "auditd" service for the changes take effect:

```
$ sudo systemctl restart auditd.service
```

#### References

1. CIS Recommendation "Ensure system is disabled when audit logs are full"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

CCI-000139 Alert organization-defined personnel or roles within an organization-defined time period in the event of an audit logging process failure.

- NIST SP 800-53 :: AU-5 a

- NIST SP 800-53 Revision 4 :: AU-5 a

- NIST SP 800-53 Revision 5 :: AU-5 a

- NIST SP 800-53A :: AU-5.1 (ii)

<a id="rec-1-177"></a>

### 1.177 UBTU-24-901220 (Automated)

*PDF pages 405-406*

> **Derived for automation** (not CIS text): STIG UBTU-24-901220

#### Profile Applicability

- SEVERITY: CAT III

#### Description

The operating system must record time stamps for audit records that can be mapped to Coordinated Universal Time (UTC).

```
GROUP ID: V-270820
RULE ID: SV-270820r1066949
```

#### Rationale

If time stamps are not consistently applied and there is no common time reference, it is difficult to perform forensic analysis.

Time stamps generated by the operating system include date and time. Time is commonly expressed in UTC or local time with an offset from UTC.

#### Audit

Verify the time zone is configured to use UTC by using the following command:

```
$ timedatectl status | grep -i "time zone"

Time zone: Etc/UTC (UTC, +0000)
```

If "Time zone" is not set to UTC or GMT, this is a finding.

#### Remediation

To Configure the operating system time zone to use UTC or GMT, run the following command, replacing [ZONE] with UTC or GMT:

```
$ sudo timedatectl set-timezone [ZONE]
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

CCI-001890 Record time stamps for audit records that use Coordinated Universal Time, have a fixed local time offset from Coordinated Universal Time, or that include the local time offset as part of the time stamp.

- NIST SP 800-53 Revision 4 :: AU-8 b

- NIST SP 800-53 Revision 5 :: AU-8 b

<a id="rec-1-178"></a>

### 1.178 UBTU-24-901230 (Automated)

*PDF pages 407-408*

> **Derived for automation** (not CIS text): STIG UBTU-24-901230

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure audit tools with a mode of "755" or less permissive.

```
GROUP ID: V-270821
RULE ID: SV-270821r1068391
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

Operating systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools and the corresponding rights the user enjoys in order to make access decisions regarding the access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

Satisfies: SRG-OS-000256-GPOS-00097, SRG-OS-000257-GPOS-00098

#### Audit

Verify the operating system configures the audit tools to have a file permission of "755" or less to prevent unauthorized access by using the following command:

```
$ stat -c "%n %a" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/audispd* /sbin/augenrules

/sbin/auditctl 755
/sbin/aureport 755
/sbin/ausearch 755
/sbin/autrace 755
/sbin/auditd 755
/sbin/audispd-zos-remote 755
/sbin/augenrules 755
```

If any of the audit tools have a mode more permissive than "0755", this is a finding.

#### Remediation

Configure the audit tools on the operating system to be protected from unauthorized access by setting the correct permissive mode using the following command:

```
$ sudo chmod 755 <audit_tool_name>
```

Replace "<audit_tool_name>" with the audit tool that does not have the correct permissions.

#### References

1. CIS Recommendation "Ensure audit tools mode is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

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

<a id="rec-1-179"></a>

### 1.179 UBTU-24-901240 (Automated)

*PDF pages 409-410*

> **Derived for automation** (not CIS text): STIG UBTU-24-901240

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure audit tools to be owned by "root".

```
GROUP ID: V-270822
RULE ID: SV-270822r1068392
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

Operating systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools and the corresponding rights the user enjoys in order to make access decisions regarding the access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

Satisfies: SRG-OS-000256-GPOS-00097, SRG-OS-000257-GPOS-00098

#### Audit

Verify the operating system configures the audit tools to be owned by "root" to prevent any unauthorized access with the following command:

```
$ stat -c "%n %U" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/audispd* /sbin/augenrules

/sbin/auditctl root
/sbin/aureport root
/sbin/ausearch root
/sbin/autrace root
/sbin/auditd root
/sbin/audispd root
/sbin/augenrules root
```

If any of the audit tools are not owned by "root", this is a finding.

#### Remediation

Configure the audit tools on the operating system to be protected from unauthorized access by setting the file owner as root using the following command:

```
$ sudo chown root <audit_tool_name>
```

Replace "<audit_tool_name>" with each audit tool not owned by "root".

#### References

1. CIS Recommendation "Ensure audit tools owner is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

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

<a id="rec-1-180"></a>

### 1.180 UBTU-24-901250 (Automated)

*PDF pages 411-412*

> **Derived for automation** (not CIS text): STIG UBTU-24-901250

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must configure the audit tools to be group-owned by root.

```
GROUP ID: V-270823
RULE ID: SV-270823r1068393
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

Operating systems providing tools to interface with audit information will leverage user permissions, roles identifying the user accessing the tools, and the corresponding user rights to make decisions regarding access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

Satisfies: SRG-OS-000257-GPOS-00098, SRG-OS-000256-GPOS-00097

#### Audit

Verify the operating system configures the audit tools to be group-owned by root to prevent any unauthorized access with the following command:

```
$ stat -c "%n %G" /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/audispd*

/sbin/augenrules
/sbin/auditctl root
/sbin/aureport root
/sbin/ausearch root
/sbin/autrace root
/sbin/auditd root
/sbin/audispd root
/sbin/augenrules root
```

If any of the audit tools are not group-owned by root, this is a finding.

#### Remediation

Configure the audit tools on the operating system to be protected from unauthorized access by setting the file group as root using the following command:

```
$ sudo chown :root [audit_tool]
```

Replace "[audit_tool]" with each audit tool not group-owned by root.

#### References

1. CIS Recommendation "Ensure audit tools group owner is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001494 Protect audit tools from unauthorized modification.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9

- NIST SP 800-53A :: AU-9.1

- 

CCI-001493 Protect audit tools from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-181"></a>

### 1.181 UBTU-24-901260 (Automated)

*PDF pages 413-414*

> **Derived for automation** (not CIS text): STIG UBTU-24-901260

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have directories that contain system commands set to a mode of "755" or less permissive.

```
GROUP ID: V-270824
RULE ID: SV-270824r1066961
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

Operating systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools and the corresponding rights the user has in order to make access decisions regarding the deletion of audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Audit

Verify the system commands directories have mode "755" or less permissive by using the following command:

```
$ find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin -perm /022 -type d -exec stat -c "%n %a" '{}' \;
```

If any directories are found to be group-writable or world-writable, this is a finding.

#### Remediation

Configure the operating system commands directories to be protected from unauthorized access. Run the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin -perm /022 -type d -exec chmod -R 755 '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001495 Protect audit tools from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-182"></a>

### 1.182 UBTU-24-901270 (Automated)

*PDF pages 415-416*

> **Derived for automation** (not CIS text): STIG UBTU-24-901270

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have directories that contain system commands owned by "root".

```
GROUP ID: V-270825
RULE ID: SV-270825r1066964
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

Operating systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools and the corresponding rights the user has in order to make access decisions regarding the deletion of audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Audit

Verify the system commands directories are owned by "root" by using the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin ! -user root -type d -exec stat -c "%n %U" '{}' \;
```

If any system commands directories are returned, this is a finding.

#### Remediation

Configure the operating system commands directories to be protected from unauthorized access. Run the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin ! -user root -type d -exec chown root '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001495 Protect audit tools from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-183"></a>

### 1.183 UBTU-24-901280 (Automated)

*PDF pages 417-418*

> **Derived for automation** (not CIS text): STIG UBTU-24-901280

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must have directories that contain system commands group-owned by "root".

```
GROUP ID: V-270826
RULE ID: SV-270826r1066967
```

#### Rationale

Protecting audit information also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit information.

Operating systems providing tools to interface with audit information will leverage user permissions and roles identifying the user accessing the tools and the corresponding rights the user has in order to make access decisions regarding the deletion of audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

#### Audit

Verify the system commands directories are group-owned by "root" by using the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin ! -group root -type d -exec stat -c "%n %G" '{}' \;
```

If any system commands directories are returned that are not Set Group ID up on execution (SGID) files and owned by a privileged account, this is a finding.

#### Remediation

Configure the operating system commands directories to be protected from unauthorized access. Run the following command:

```
$ sudo find /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin ! -group root -type d -exec chgrp root '{}' \;
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-001495 Protect audit tools from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-184"></a>

### 1.184 UBTU-24-901300 (Automated)

*PDF pages 419-420*

> **Derived for automation** (not CIS text): /var/log/audit/* mode=600; STIG UBTU-24-901300

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that audit log files are not read- or write-accessible by unauthorized users.

```
GROUP ID: V-270827
RULE ID: SV-270827r1066970
```

#### Rationale

Unauthorized disclosure of audit records can reveal system and configuration data to attackers, thus compromising its confidentiality.

Audit information includes all information (e.g., audit records, audit settings, audit reports) needed to successfully audit operating system activity.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028

#### Audit

Verify that the audit log files have a mode of "600" or less permissive. Determine where the audit logs are stored by using the following command:

```
$ sudo grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Using the path of the directory containing the audit logs, determine if the audit log files have a mode of "600" or less by using the following command:

```
$ sudo stat -c "%n %a" /var/log/audit/*

/var/log/audit/audit.log 600
```

If the audit log files have a mode more permissive than "600", this is a finding.

#### Remediation

Configure the audit log files to have a mode of "600" or less permissive. Using the path of the directory containing the audit logs, configure the audit log files to have a mode of "600" or less permissive by using the following command:

```
$ sudo chmod 600 /var/log/audit/*
```

#### References

1. CIS Recommendation "Ensure audit log files mode is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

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

<a id="rec-1-185"></a>

### 1.185 UBTU-24-901310 (Automated)

*PDF pages 421-422*

> **Derived for automation** (not CIS text): /var/log/audit/* owner=root; STIG UBTU-24-901310

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured to permit only authorized users ownership of the audit log files.

```
GROUP ID: V-270828
RULE ID: SV-270828r1066973
```

#### Rationale

Unauthorized disclosure of audit records can reveal system and configuration data to attackers, thus compromising its confidentiality.

Audit information includes all information (e.g., audit records, audit settings, audit reports) needed to successfully audit operating system activity.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029

#### Audit

Verify the audit log files are owned by "root" account. Determine where the audit logs are stored by using the following command:

```
$ sudo grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Using the path of the directory containing the audit logs, determine if the audit log files are owned by the "root" user by using the following command:

```
$ sudo stat -c "%n %U" /var/log/audit/*

/var/log/audit/audit.log root
```

If the audit log files are owned by a user other than "root", this is a finding.

#### Remediation

Configure the audit log directory and its underlying files to be owned by "root" user. Using the path of the directory containing the audit logs, configure the audit log files to be owned by "root" user by using the following command:

```
$ sudo chown root /var/log/audit/*
```

#### References

1. CIS Recommendation "Ensure audit log files owner is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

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

<a id="rec-1-186"></a>

### 1.186 UBTU-24-901350 (Automated)

*PDF pages 423-425*

> **Derived for automation** (not CIS text): STIG UBTU-24-901350

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must permit only authorized groups ownership of the audit log files.

```
GROUP ID: V-270829
RULE ID: SV-270829r1066976
```

#### Rationale

Unauthorized disclosure of audit records can reveal system and configuration data to attackers, thus compromising its confidentiality.

Audit information includes all information (e.g., audit records, audit settings, audit reports) needed to successfully audit operating system activity.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029

#### Audit

Verify the group owner of newly created audit logs is "root" by using the following command:

```
$ sudo grep -iw log_group /etc/audit/auditd.conf

log_group = root
```

If "log_group" is not set to "root", this is a finding. Determine where the audit logs are stored with the following command:

```
$ sudo grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Using the path of the directory containing the audit logs, determine if the audit log files are owned by the "root" group with the following command:

```
$ sudo stat -c "%n %G" /var/log/audit/*

/var/log/audit/audit.log root
```

If the audit log files are owned by a group other than "root", this is a finding.

#### Remediation

Configure the audit log directory and its underlying files to be owned by "root" group. Set the "log_group" parameter of the audit configuration file to the "root" value so when a new log file is created, its group owner is properly set:

```
$ sudo sed -i '/^log_group/D' /etc/audit/auditd.conf
$ sudo sed -i /^log_file/a'log_group = root' /etc/audit/auditd.conf
```

Signal the audit daemon to reload the configuration file to update the group owners of existing files:

```
$ sudo systemctl kill auditd -s SIGHUP
```

#### References

1. CIS Recommendation "Ensure audit log files group owner is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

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

<a id="rec-1-187"></a>

### 1.187 UBTU-24-901380 (Automated)

*PDF pages 426-427*

> **Derived for automation** (not CIS text): /var/log/audit mode=750; STIG UBTU-24-901380

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must be configured so that the audit log directory is not write-accessible by unauthorized users.

```
GROUP ID: V-270830
RULE ID: SV-270830r1068397
```

#### Rationale

If audit information were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit information, the operating system must protect audit information from unauthorized deletion. This requirement can be achieved through multiple methods, which will depend upon system architecture and design.

Audit information includes all information (e.g., audit records, audit settings, audit reports) needed to successfully audit information system activity.

#### Audit

Verify that the audit log directory has a mode of "750" or less permissive. Determine where the audit logs are stored by using the following command:

```
$ sudo grep -iw log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Using the path of the directory containing the audit logs, determine if the directory has a mode of "750" or less by using the following command:

```
$ sudo stat -c "%n %a" /var/log/audit

/var/log/audit 750
```

If the audit log directory has a mode more permissive than "750", this is a finding.

#### Remediation

Configure the audit log directory to have a mode of "0750" or less permissive. Determine where the audit logs are stored with the following command:

```
$ sudo grep -iw ^log_file /etc/audit/auditd.conf

log_file = /var/log/audit/audit.log
```

Using the path of the directory containing the audit logs, configure the audit log directory to have a mode of "0750" or less permissive by using the following command:

```
$ sudo chmod -R  750 /var/log/audit
```

#### References

1. CIS Recommendation "Ensure the audit log file directory mode is configured"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

CCI-000164 Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-188"></a>

### 1.188 UBTU-24-909000 (Automated)

*PDF pages 428-429*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-24-909000

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system's audit system must protect auditing rules from unauthorized change.

#### Rationale

Unauthorized disclosure of audit records can reveal system and configuration data to attackers, thus compromising its confidentiality. Audit information includes all information (e.g., audit records, audit settings, audit reports) needed to successfully audit Ubuntu 24.04 LTS system activity. In immutable mode, unauthorized users cannot execute changes to the audit system to potentially hide malicious activity and then put the audit rules back. A system reboot would be noticeable, and a system administrator could then investigate the unauthorized changes.

#### Audit

Verify the audit system prevents unauthorized changes to the rules with the following command:

```
$ grep -E '^-e 2' /etc/audit/audit.rules

-e 2
```

If the audit system is not set to be immutable by adding the "-e 2" option to the end of "/etc/audit/audit.rules", this is a finding.

#### Remediation

Configure the audit system to set the audit rules to be immutable by adding the following line to the end of "/etc/audit/rules.d/audit.rules":

```
-e 2
```

#### References

1. CIS Recommendation "Ensure the audit configuration is immutable"

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

CCI-000163 Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1
