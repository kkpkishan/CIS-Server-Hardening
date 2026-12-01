# CIS Ubuntu Linux 22.04 LTS STIG Benchmark v1.0.0

[Back to index](../README.md)

<a id="rec-1-132"></a>

### 1.132 UBTU-22-653075 (Automated)

*PDF pages 304-305*

> **Derived for automation** (not CIS text): STIG UBTU-22-653075

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must permit only authorized groups to own the audit configuration files.

```
GROUP ID: V-260603
RULE ID: SV-260603r958444
```

#### Rationale

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events.

Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

#### Audit

Verify that "/etc/audit/audit.rules", "/etc/audit/auditd.conf", and "/etc/audit/rules.d/*" files are owned by root group by using the following command:

```
$ sudo ls -al /etc/audit/audit.rules /etc/audit/auditd.conf /etc/audit/rules.d/* | awk '{print $4, $9}'

root /etc/audit/audit.rules
root /etc/audit/auditd.conf
root /etc/audit/rules.d/audit.rules
```

If "/etc/audit/audit.rules", "/etc/audit/auditd.conf", or "/etc/audit/rules.d/*" files are owned by a group other than "root", this is a finding.

#### Remediation

Configure "/etc/audit/audit.rules", "/etc/audit/rules.d/*", and "/etc/audit/auditd.conf" files to be owned by root group by using the following command:

```
$ sudo chown -R :root /etc/audit/audit.rules /etc/audit/auditd.conf /etc/audit/rules.d/*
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

<a id="rec-1-133"></a>

### 1.133 UBTU-22-654010 (Automated)

*PDF pages 306-307*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654010

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the apparmor_parser command.

```
GROUP ID: V-260604
RULE ID: SV-260604r958446
```

#### Rationale



#### Audit

Verify the operating system generates an audit record upon successful/unsuccessful attempts to use the "apparmor_parser" command by using the following command:

```
$ sudo auditctl -l | grep apparmor_parser

-a always,exit -S all -F path=/sbin/apparmor_parser -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "apparmor_parser" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/sbin/apparmor_parser -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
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

<a id="rec-1-134"></a>

### 1.134 UBTU-22-654015 (Automated)

*PDF pages 308-309*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654015

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chacl command.

```
GROUP ID: V-260605
RULE ID: SV-260605r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chacl" command by using the following command:

```
$ sudo auditctl -l | grep chacl

-a always,exit -S all -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chacl" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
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

<a id="rec-1-135"></a>

### 1.135 UBTU-22-654020 (Automated)

*PDF pages 310-311*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654020

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chage command.

```
GROUP ID: V-260606
RULE ID: SV-260606r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "chage" command by using the following command:

```
$ sudo auditctl -l | grep -w chage

-a always,exit -S all -F path=/usr/bin/chage -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-chage
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "chage" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chage -F perm=x -F auid>=1000 -F auid!=unset -k privileged-chage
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

### 1.136 UBTU-22-654025 (Automated)

*PDF pages 312-313*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654025

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chcon command.

```
GROUP ID: V-260607
RULE ID: SV-260607r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chcon" command by using the following command:

```
$ sudo auditctl -l | grep chcon

-a always,exit -S all -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chcon" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chcon -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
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

<a id="rec-1-137"></a>

### 1.137 UBTU-22-654030 (Automated)

*PDF pages 314-315*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654030

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chfn command.

```
GROUP ID: V-260608
RULE ID: SV-260608r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "chfn" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/chfn

-a always,exit -S all -F path=/usr/bin/chfn -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-chfn
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "chfn" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chfn -F perm=x -F auid>=1000 -F auid!=unset -k privileged-chfn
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

<a id="rec-1-138"></a>

### 1.138 UBTU-22-654035 (Automated)

*PDF pages 316-317*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654035

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chsh command.

```
GROUP ID: V-260609
RULE ID: SV-260609r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

The verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "chsh" command by using the following command:

```
$ sudo auditctl -l | grep chsh

-a always,exit -S all -F path=/usr/bin/chsh -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Notes: The "-k" allows for specifying an arbitrary identifier, and the string after it does not need to match the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chsh" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/chsh -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

<a id="rec-1-139"></a>

### 1.139 UBTU-22-654040 (Automated)

*PDF pages 318-319*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654040

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the crontab command.

```
GROUP ID: V-260610
RULE ID: SV-260610r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "crontab" command by using the following command:

```
$ sudo auditctl -l | grep -w crontab

-a always,exit -S all -F path=/usr/bin/crontab -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-crontab
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "crontab" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/crontab -F perm=x -F auid>=1000 -F auid!=unset -k privileged-crontab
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

- 

<a id="rec-1-140"></a>

### 1.140 UBTU-22-654045 (Automated)

*PDF pages 320-321*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654045

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful attempts to use the fdisk command.

```
GROUP ID: V-260611
RULE ID: SV-260611r991586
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

<a id="rec-1-141"></a>

### 1.141 UBTU-22-654050 (Automated)

*PDF pages 322-323*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654050

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the gpasswd command.

```
GROUP ID: V-260612
RULE ID: SV-260612r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "gpasswd" command by using the following command:

```
$ sudo auditctl -l | grep -w gpasswd

-a always,exit -S all -F path=/usr/bin/gpasswd -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-gpasswd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "gpasswd" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/gpasswd -F perm=x -F auid>=1000 -F auid!=unset -k privileged-gpasswd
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

<a id="rec-1-142"></a>

### 1.142 UBTU-22-654055 (Automated)

*PDF pages 324-325*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654055

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful attempts to use the kmod command.

```
GROUP ID: V-260613
RULE ID: SV-260613r991586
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

<a id="rec-1-143"></a>

### 1.143 UBTU-22-654060 (Automated)

*PDF pages 326-327*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654060

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful attempts to use modprobe command.

```
GROUP ID: V-260614
RULE ID: SV-260614r991586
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

<a id="rec-1-144"></a>

### 1.144 UBTU-22-654065 (Automated)

*PDF pages 328-329*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654065

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the mount command.

```
GROUP ID: V-260615
RULE ID: SV-260615r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "mount" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/mount

-a always,exit -S all -F path=/usr/bin/mount -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-mount
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "mount" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/mount -F perm=x -F auid>=1000 -F auid!=unset -k privileged-mount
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

<a id="rec-1-145"></a>

### 1.145 UBTU-22-654070 (Automated)

*PDF pages 330-331*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654070

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the newgrp command.

```
GROUP ID: V-260616
RULE ID: SV-260616r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "newgrp" command by using the following command:

```
$ sudo auditctl -l | grep newgrp

-a always,exit -S all -F path=/usr/bin/newgrp -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "newgrp" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/newgrp -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

### 1.146 UBTU-22-654075 (Automated)

*PDF pages 332-333*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654075

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the pam_timestamp_check command.

```
GROUP ID: V-260617
RULE ID: SV-260617r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "pam_timestamp_check" command by using the following command:

```
$ sudo auditctl -l | grep -w pam_timestamp_check

-a always,exit -S all -F path=/usr/sbin/pam_timestamp_check -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-pam_timestamp_check
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "pam_timestamp_check" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/sbin/pam_timestamp_check -F perm=x -F auid>=1000 -F auid!=unset -k privileged-pam_timestamp_check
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

### 1.147 UBTU-22-654080 (Automated)

*PDF pages 334-335*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654080

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the passwd command.

```
GROUP ID: V-260618
RULE ID: SV-260618r958446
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

<a id="rec-1-148"></a>

### 1.148 UBTU-22-654085 (Automated)

*PDF pages 336-337*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654085

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the setfacl command.

```
GROUP ID: V-260619
RULE ID: SV-260619r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "setfacl" command by using the following command:

```
$ sudo auditctl -l | grep setfacl

-a always,exit -S all -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "setfacl" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/setfacl -F perm=x -F auid>=1000 -F auid!=unset -k perm_chng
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

<a id="rec-1-149"></a>

### 1.149 UBTU-22-654090 (Automated)

*PDF pages 338-339*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654090

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the ssh-agent command.

```
GROUP ID: V-260620
RULE ID: SV-260620r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "ssh-agent" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/ssh-agent

-a always,exit -S all -F path=/usr/bin/ssh-agent -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-ssh
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "ssh-agent" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/ssh-agent -F perm=x -F auid>=1000 -F auid!=unset -k privileged-ssh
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

<a id="rec-1-150"></a>

### 1.150 UBTU-22-654095 (Automated)

*PDF pages 340-341*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654095

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the ssh-keysign command.

```
GROUP ID: V-260621
RULE ID: SV-260621r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "ssh-keysign" command by using the following command:

```
$ sudo auditctl -l | grep ssh-keysign

-a always,exit -S all -F path=/usr/lib/openssh/ssh-keysign -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-ssh
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "ssh-keysign" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/lib/openssh/ssh-keysign -F perm=x -F auid>=1000 -F auid!=unset -k privileged-ssh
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

### 1.151 UBTU-22-654100 (Automated)

*PDF pages 342-343*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654100

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the su command.

```
GROUP ID: V-260622
RULE ID: SV-260622r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "su" command by using the following command:

```
$ sudo auditctl -l | grep /bin/su

-a always,exit -S all -F path=/bin/su -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-priv_change
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records when successful/unsuccessful attempts to use the "su" command occur. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/bin/su -F perm=x -F auid>=1000 -F auid!=unset -k privileged-priv_change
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

<a id="rec-1-152"></a>

### 1.152 UBTU-22-654105 (Automated)

*PDF pages 344-345*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654105

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system LTS must generate audit records for successful/unsuccessful uses of the sudo command.

```
GROUP ID: V-260623
RULE ID: SV-260623r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "sudo" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/sudo

-a always,exit -S all -F path=/usr/bin/sudo -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "sudo" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/sudo -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

<a id="rec-1-153"></a>

### 1.153 UBTU-22-654110 (Automated)

*PDF pages 346-347*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654110

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the sudoedit command.

```
GROUP ID: V-260624
RULE ID: SV-260624r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates an audit record upon successful/unsuccessful attempts to use the "sudoedit" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/sudoedit

-a always,exit -S all -F path=/usr/bin/sudoedit -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "sudoedit" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules":

```
-a always,exit -F path=/usr/bin/sudoedit -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

### 1.154 UBTU-22-654115 (Automated)

*PDF pages 348-349*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654115

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the umount command.

```
GROUP ID: V-260625
RULE ID: SV-260625r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify the audit system generates audit records upon successful/unsuccessful attempts to use the "umount" command by using the following command:

```
$ sudo auditctl -l | grep /usr/bin/umount

-a always,exit -S all -F path=/usr/bin/umount -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-umount
```

If the command does not return lines that match the example or the lines are commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "umount" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/usr/bin/umount -F perm=x -F auid>=1000 -F auid!=unset -k privileged-umount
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

<a id="rec-1-155"></a>

### 1.155 UBTU-22-654120 (Automated)

*PDF pages 350-351*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654120

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the unix_update command.

```
GROUP ID: V-260626
RULE ID: SV-260626r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "unix_update" command by using the following command:

```
$ sudo auditctl -l | grep -w unix_update

-a always,exit -S all -F path=/sbin/unix_update -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "unix_update" command. Add or modify the following line in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F path=/sbin/unix_update -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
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

### 1.156 UBTU-22-654125 (Automated)

*PDF pages 352-353*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654125

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the usermod command.

```
GROUP ID: V-260627
RULE ID: SV-260627r958446
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

#### Audit

Verify that an audit event is generated for any successful/unsuccessful use of the "usermod" command by using the following command:

```
$ sudo auditctl -l | grep -w usermod

-a always,exit -S all -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-usermod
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

<a id="rec-1-157"></a>

### 1.157 UBTU-22-654130 (Automated)

*PDF pages 354-356*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654130

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/group.

```
GROUP ID: V-260628
RULE ID: SV-260628r958368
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

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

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

<a id="rec-1-158"></a>

### 1.158 UBTU-22-654135 (Automated)

*PDF pages 357-359*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654135

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/gshadow.

```
GROUP ID: V-260629
RULE ID: SV-260629r958368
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

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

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

<a id="rec-1-159"></a>

### 1.159 UBTU-22-654140 (Automated)

*PDF pages 360-362*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654140

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/opasswd.

```
GROUP ID: V-260630
RULE ID: SV-260630r958368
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

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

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

<a id="rec-1-160"></a>

### 1.160 UBTU-22-654145 (Automated)

*PDF pages 363-365*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654145

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/passwd.

```
GROUP ID: V-260631
RULE ID: SV-260631r958368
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

<a id="rec-1-161"></a>

### 1.161 UBTU-22-654150 (Automated)

*PDF pages 366-368*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654150

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/shadow.

```
GROUP ID: V-260632
RULE ID: SV-260632r958368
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

If the command does not return a line that matches the example or the line is commented out, this is a finding. Note: The "-k" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/shadow". Add or modify the following line to "/etc/audit/rules.d/stig.rules":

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

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001405 Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-002130 Automatically audit account enabling actions.

1. NIST SP 800-53 Revision 4 :: AC-2 (4)

2. NIST SP 800-53 Revision 5 :: AC-2 (4)

<a id="rec-1-162"></a>

### 1.162 UBTU-22-654155 (Automated)

*PDF pages 369-370*

> **Derived for automation** (not CIS text): 4 audit rules; STIG UBTU-22-654155

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chmod, fchmod, and fchmodat system calls.

```
GROUP ID: V-260633
RULE ID: SV-260633r958446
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

-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_chng
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

If the command does not return audit rules for the "chmod", "fchmod" and "fchmodat" syscalls or the lines are commented out, this is a finding.

Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chmod", "fchmod", and "fchmodat" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules":

```
-a always,exit -F arch=b32 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=unset -k perm_chng
-a always,exit -F arch=b64 -S chmod,fchmod,fchmodat -F auid>=1000 -F auid!=unset -k perm_chng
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

<a id="rec-1-163"></a>

### 1.163 UBTU-22-654160 (Automated)

*PDF pages 371-372*

> **Derived for automation** (not CIS text): 4 audit rules; STIG UBTU-22-654160

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the chown, fchown, fchownat, and lchown system calls.

```
GROUP ID: V-260634
RULE ID: SV-260634r958446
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

-a always,exit -F arch=b32 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=-1 -F key=perm_chng
-a always,exit -F arch=b64 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=-1 -F key=perm_chng
```

If the command does not return audit rules for the "chown", "fchown", "fchownat", and "lchown" syscalls or the lines are commented out, this is a finding.

Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "chown", "fchown", "fchownat", and "lchown" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules":

```
-a always,exit -F arch=b32 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=unset -k perm_chng
-a always,exit -F arch=b64 -S chown,fchown,fchownat,lchown -F auid>=1000 -F auid!=unset -k perm_chng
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

<a id="rec-1-164"></a>

### 1.164 UBTU-22-654165 (Automated)

*PDF pages 373-375*

> **Derived for automation** (not CIS text): 8 audit rules; STIG UBTU-22-654165

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the creat, open, openat, open_by_handle_at, truncate, and ftruncate system calls.

```
GROUP ID: V-260635
RULE ID: SV-260635r958446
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

-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=perm_access
-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=-1 -F key=perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=-1 -F key=perm_access
```

If the command does not return audit rules for the "creat", "open", "openat", "open_by_handle_at", "truncate", and "ftruncate" syscalls or the lines are commented out, this is a finding.

Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any unsuccessful use of the "creat", "open", "openat", "open_by_handle_at", "truncate", and "ftruncate" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k perm_access
-a always,exit -F arch=b32 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EPERM -F auid>=1000 -F auid!=unset -k perm_access
-a always,exit -F arch=b64 -S creat,open,openat,open_by_handle_at,truncate,ftruncate -F exit=-EACCES -F auid>=1000 -F auid!=unset -k perm_access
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

<a id="rec-1-165"></a>

### 1.165 UBTU-22-654170 (Automated)

*PDF pages 376-377*

> **Derived for automation** (not CIS text): 4 audit rules; STIG UBTU-22-654170

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the delete_module system call.

```
GROUP ID: V-260636
RULE ID: SV-260636r958446
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000477-GPOS-00222

#### Audit

The audit system generates an audit record for any successful/unsuccessful attempts to use the "delete_module" syscall by using the following command:

```
$ sudo auditctl -l | grep -w delete_module

-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=-1 -F key=module_chng
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=-1 -F key=module_chng
```

If the command does not return a line that matches the example or the line is commented out, this is a finding.

Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "delete_module" syscall. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S delete_module -F auid>=1000 -F auid!=unset -k module_chng
-a always,exit -F arch=b64 -S delete_module -F auid>=1000 -F auid!=unset -k module_chng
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

<a id="rec-1-166"></a>

### 1.166 UBTU-22-654175 (Automated)

*PDF pages 378-379*

> **Derived for automation** (not CIS text): 4 audit rules; STIG UBTU-22-654175

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for successful/unsuccessful uses of the init_module and finit_module system calls.

```
GROUP ID: V-260637
RULE ID: SV-260637r958446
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

-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -F key=module_chng
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=-1 -F key=module_chng
```

If the command does not return audit rules for the "init_module" and "finit_module" syscalls or the lines are commented out, this is a finding.

Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "init_module" and "finit_module" syscalls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k module_chng
-a always,exit -F arch=b64 -S init_module,finit_module -F auid>=1000 -F auid!=unset -k module_chng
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

<a id="rec-1-167"></a>

### 1.167 UBTU-22-654180 (Automated)

*PDF pages 380-382*

> **Derived for automation** (not CIS text): 6 audit rules; STIG UBTU-22-654180

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for any use of the setxattr, fsetxattr, lsetxattr, removexattr, fremovexattr, and lremovexattr system calls.

```
GROUP ID: V-260638
RULE ID: SV-260638r958446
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

-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=-1 -F key=perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
```

If the command does not return audit rules for the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr" and "lremovexattr" syscalls or the lines are commented out, this is a finding.

Note: The "key=" value is arbitrary and can be different from the example output above.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "setxattr", "fsetxattr", "lsetxattr", "removexattr", "fremovexattr", and "lremovexattr" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
-a always,exit -F arch=b32 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid=0 -k perm_mod
-a always,exit -F arch=b64 -S setxattr,fsetxattr,lsetxattr,removexattr,fremovexattr,lremovexattr -F auid>=1000 -F auid!=unset -k perm_mod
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

<a id="rec-1-168"></a>

### 1.168 UBTU-22-654185 (Automated)

*PDF pages 383-384*

> **Derived for automation** (not CIS text): 4 audit rules; STIG UBTU-22-654185

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for any successful/unsuccessful use of unlink, unlinkat, rename, renameat, and rmdir system calls.

```
GROUP ID: V-260639
RULE ID: SV-260639r991577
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

If the command does not return audit rules for the "unlink", "unlinkat", "rename", "renameat", and "rmdir" syscalls or the lines are commented out, this is a finding.

Note: The "key" allows for specifying an arbitrary identifier, and the string after it does not need to match the example output above.

#### Remediation

Configure the audit system to generate audit events for any successful/unsuccessful use of "unlink", "unlinkat", "rename", "renameat", and "rmdir" system calls. Add or modify the following lines in the "/etc/audit/rules.d/stig.rules" file:

```
-a always,exit -F arch=b64 -S unlink,unlinkat,rename,renameat,rmdir -F auid>=1000 -F auid!=unset -k delete
-a always,exit -F arch=b32 -S unlink,unlinkat,rename,renameat,rmdir -F auid>=1000 -F auid!=unset -k delete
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

<a id="rec-1-169"></a>

### 1.169 UBTU-22-654190 (Automated)

*PDF pages 385-386*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654190

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for all events that affect the systemd journal files.

```
GROUP ID: V-260640
RULE ID: SV-260640r991589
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

<a id="rec-1-170"></a>

### 1.170 UBTU-22-654195 (Automated)

*PDF pages 387-388*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654195

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the /var/log/btmp file.

```
GROUP ID: V-260641
RULE ID: SV-260641r991581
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

<a id="rec-1-171"></a>

### 1.171 UBTU-22-654200 (Automated)

*PDF pages 389-390*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654200

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the /var/log/wtmp file.

```
GROUP ID: V-260642
RULE ID: SV-260642r991581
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

<a id="rec-1-172"></a>

### 1.172 UBTU-22-654205 (Automated)

*PDF pages 391-392*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654205

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the /var/run/utmp file.

```
GROUP ID: V-260643
RULE ID: SV-260643r991581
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

<a id="rec-1-173"></a>

### 1.173 UBTU-22-654210 (Automated)

*PDF pages 393-394*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654210

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the use and modification of faillog file.

```
GROUP ID: V-260644
RULE ID: SV-260644r958446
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

<a id="rec-1-174"></a>

### 1.174 UBTU-22-654215 (Automated)

*PDF pages 395-396*

> **Derived for automation** (not CIS text): 2 audit rules; STIG UBTU-22-654215

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for the use and modification of the lastlog file.

```
GROUP ID: V-260645
RULE ID: SV-260645r958446
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

Satisfies: SRG-OS-000064-GPOS-00033, SRG-OS-000470-GPOS-00214, SRG-OS-000473-GPOS-00218

#### Audit

Verify the audit system generates an audit record when successful/unsuccessful modifications to the "lastlog" file occur by using the following command:

```
$ sudo auditctl -l | grep lastlog

-w /var/log/lastlog -p wa -k login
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

<a id="rec-1-175"></a>

### 1.175 UBTU-22-654220 (Automated)

*PDF pages 397-398*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654220

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records when successful/unsuccessful attempts to modify the /etc/sudoers file occur.

```
GROUP ID: V-260646
RULE ID: SV-260646r991575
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

<a id="rec-1-176"></a>

### 1.176 UBTU-22-654225 (Automated)

*PDF pages 399-400*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654225

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records when successful/unsuccessful attempts to modify the /etc/sudoers.d directory occur.

```
GROUP ID: V-260647
RULE ID: SV-260647r991575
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

<a id="rec-1-177"></a>

### 1.177 UBTU-22-654230 (Automated)

*PDF pages 401-402*

> **Derived for automation** (not CIS text): 5 audit rules; STIG UBTU-22-654230

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must prevent all software from executing at higher privilege levels than users executing the software and the audit system must be configured to audit the execution of privileged functions.

```
GROUP ID: V-260648
RULE ID: SV-260648r958730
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

<a id="rec-1-178"></a>

### 1.178 UBTU-22-654235 (Automated)

*PDF pages 403-405*

> **Derived for automation** (not CIS text): 1 audit rules; STIG UBTU-22-654235

#### Profile Applicability

- SEVERITY: CAT II

#### Description

The operating system must generate audit records for privileged activities, nonlocal maintenance, diagnostic sessions and other system-level access.

```
GROUP ID: V-260649
RULE ID: SV-260649r986298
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

If the command does not return lines that match the example or the lines are commented out, this is a finding.

Note: The "-k" value is arbitrary and can be different from the example output above.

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

<a id="rec-1-179"></a>

### 1.179 UBTU-22-671010 (Automated)

*PDF pages 406-407*

> **Derived for automation** (not CIS text): STIG UBTU-22-671010

#### Profile Applicability

- SEVERITY: CAT I

#### Description

The operating system must implement NIST FIPS-validated cryptography to protect classified information and for the following: To provision digital signatures, to generate cryptographic hashes, and to protect unclassified information requiring confidentiality and cryptographic protection in accordance with applicable federal laws, Executive Orders, directives, policies, regulations, and standards.

```
GROUP ID: V-260650
RULE ID: SV-260650r987791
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

Configure the operating system to run in FIPS mode. Add "fips=1" to the kernel parameter during the operating system install. Enabling a FIPS mode on a pre-existing system involves a number of modifications to the operating system. Refer to the Ubuntu Pro security certification documentation for instructions. A subscription to the "Ubuntu Pro" plan is required to obtain the FIPS Kernel cryptographic modules and enable FIPS. Note: Ubuntu Pro security certification instructions can be found at: https://ubuntu.com/security/certifications/docs/fips-enablement

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 5.5 Implement Automated Configuration Monitoring Systems<br>Utilize a Security Content Automation Protocol (SCAP) compliant configuration monitoring system to verify all security configuration elements, catalog approved exceptions, and alert when unauthorized changes occur. |  | ● | ● |

#### Additional Information

CCI-002450 Implement organization-defined types of cryptography for each specified cryptography use.

- NIST SP 800-53 Revision 4 :: SC-13

- NIST SP 800-53 Revision 5 :: SC-13 b
