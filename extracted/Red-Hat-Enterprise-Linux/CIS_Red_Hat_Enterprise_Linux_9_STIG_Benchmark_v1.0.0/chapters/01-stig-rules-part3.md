# CIS Red Hat Enterprise Linux 9 STIG Benchmark v1.0.0

[Back to index](../README.md)

<a id="rec-1-398"></a>

### 1.398 RHEL-09-654040 (Automated)

*PDF pages 678-680*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654040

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

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654045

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

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654050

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

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654055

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

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654060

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

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-09-654065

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

> **Derived for automation** (not CIS text): 8 audit rules; STIG RHEL-09-654070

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

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-09-654075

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

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-09-654080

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

<a id="rec-1-407"></a>

### 1.407 RHEL-09-654085 (Automated)

*PDF pages 706-708*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654085

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the chage command.

```
GROUP ID: V-258191
RULE ID: SV-258191r1045358
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000468-GPOS-00212, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "chage" command with the following command:

```
$ sudo auditctl -l | grep chage

-a always,exit -S all -F path=/usr/bin/chage -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-chage
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "chage" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/chage -F perm=x -F auid>=1000 -F auid!=unset -k privileged-chage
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

<a id="rec-1-408"></a>

### 1.408 RHEL-09-654090 (Automated)

*PDF pages 709-711*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654090

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the chsh command.

```
GROUP ID: V-258192
RULE ID: SV-258192r1045361
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "chsh" command with the following command:

```
$ sudo auditctl -l | grep chsh

-a always,exit -S all -F path=/usr/bin/chsh -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "chsh" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/chsh -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

<a id="rec-1-409"></a>

### 1.409 RHEL-09-654095 (Automated)

*PDF pages 712-713*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654095

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the crontab command.

```
GROUP ID: V-258193
RULE ID: SV-258193r1045364
```

#### Rationale



#### Audit

Verify that RHEL 9 is configured to audit the execution of the "crontab" command with the following command:

```
$ sudo auditctl -l | grep crontab

-a always,exit -S all -F path=/usr/bin/crontab -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-crontab
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "crontab" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/crontab -F perm=x -F auid>=1000 -F auid!=unset -k privileged-crontab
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

- 

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-410"></a>

### 1.410 RHEL-09-654100 (Automated)

*PDF pages 714-716*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654100

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the gpasswd command.

```
GROUP ID: V-258194
RULE ID: SV-258194r1045367
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "gpasswd" command with the following command:

```
$ sudo auditctl -l | grep gpasswd

-a always,exit -S all -F path=/usr/bin/gpasswd -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-gpasswd
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "gpasswd" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/gpasswd -F perm=x -F auid>=1000 -F auid!=unset -k privileged-gpasswd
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

<a id="rec-1-411"></a>

### 1.411 RHEL-09-654105 (Automated)

*PDF pages 717-719*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654105

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the kmod command.

```
GROUP ID: V-258195
RULE ID: SV-258195r1045370
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000471-GPOS-00216, SRG-OS-000477-GPOS-00222

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "kmod" command with the following command:

```
$ sudo auditctl -l | grep kmod

-a always,exit -S all -F path=/usr/bin/kmod -F perm=x -F auid>=1000 -F auid!=-1 -F key=modules
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "kmod" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/kmod -F perm=x -F auid>=1000 -F auid!=unset -k modules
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

<a id="rec-1-412"></a>

### 1.412 RHEL-09-654110 (Automated)

*PDF pages 720-722*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654110

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the newgrp command.

```
GROUP ID: V-258196
RULE ID: SV-258196r1045373
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account that is being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "newgrp" command with the following command:

```
$ sudo auditctl -l | grep newgrp

-a always,exit -S all -F path=/usr/bin/newgrp -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "newgrp" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/newgrp -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

<a id="rec-1-413"></a>

### 1.413 RHEL-09-654115 (Automated)

*PDF pages 723-725*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654115

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the pam_timestamp_check command.

```
GROUP ID: V-258197
RULE ID: SV-258197r1045376
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "pam_timestamp_check" command with the following command:

```
$ sudo auditctl -l | grep timestamp

-a always,exit -S all -F path=/usr/sbin/pam_timestamp_check -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-pam_timestamp_check
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "pam_timestamp_check" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/pam_timestamp_check -F perm=x -F auid>=1000 -F auid!=unset -k privileged-pam_timestamp_check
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

<a id="rec-1-414"></a>

### 1.414 RHEL-09-654120 (Automated)

*PDF pages 726-728*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654120

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the passwd command.

```
GROUP ID: V-258198
RULE ID: SV-258198r1045379
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/gshadow" with the following command:

```
$ sudo auditctl -l | egrep '(/usr/bin/passwd)'

-a always,exit -S all -F path=/usr/bin/passwd -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-passwd
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "passwd" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/passwd -F perm=x -F auid>=1000 -F auid!=unset -k privileged-passwd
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

<a id="rec-1-415"></a>

### 1.415 RHEL-09-654125 (Automated)

*PDF pages 729-731*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654125

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the postdrop command.

```
GROUP ID: V-258199
RULE ID: SV-258199r1045382
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "postdrop" command with the following command:

```
$ sudo auditctl -l | grep postdrop

-a always,exit -S all -F path=/usr/sbin/postdrop -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "postdrop" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/postdrop -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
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

CCI-000135 Generate audit records containing the organization-defined additional information that is to be included in the

- audit records.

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

<a id="rec-1-416"></a>

### 1.416 RHEL-09-654130 (Automated)

*PDF pages 732-734*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654130

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the postqueue command.

```
GROUP ID: V-258200
RULE ID: SV-258200r1045385
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "postqueue" command with the following command:

```
$ sudo auditctl -l | grep postqueue

-a always,exit -S all -F path=/usr/sbin/postqueue -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "postqueue" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/postqueue -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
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

<a id="rec-1-417"></a>

### 1.417 RHEL-09-654135 (Automated)

*PDF pages 735-737*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654135

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the ssh-agent command.

```
GROUP ID: V-258201
RULE ID: SV-258201r1045388
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "ssh-agent" command with the following command:

```
$ sudo auditctl -l | grep ssh-agent

-a always,exit -S all -F path=/usr/bin/ssh-agent -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-ssh
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "ssh-agent" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/ssh-agent -F perm=x -F auid>=1000 -F auid!=unset -k privileged-ssh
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

<a id="rec-1-418"></a>

### 1.418 RHEL-09-654140 (Automated)

*PDF pages 738-740*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654140

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the ssh-keysign command.

```
GROUP ID: V-258202
RULE ID: SV-258202r1045391
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "ssh-keysign" command with the following command:

```
$ sudo auditctl -l | grep ssh-keysign

-a always,exit -S all -F path=/usr/libexec/openssh/ssh-keysign -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-ssh
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "ssh-keysign" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/libexec/openssh/ssh-keysign -F perm=x -F auid>=1000 -F auid!=unset -k privileged-ssh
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

<a id="rec-1-419"></a>

### 1.419 RHEL-09-654145 (Automated)

*PDF pages 741-743*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654145

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the su command.

```
GROUP ID: V-258203
RULE ID: SV-258203r1045394
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000064-GPOS-00033, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000466-GPOS-00210

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "su" command with the following command:

```
$ sudo auditctl -l | grep '/usr/bin/su\b'

-a always,exit -S all -F path=/usr/bin/su -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-priv_change
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "su" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/su -F perm=x -F auid>=1000 -F auid!=unset -k privileged-priv_change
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

<a id="rec-1-420"></a>

### 1.420 RHEL-09-654150 (Automated)

*PDF pages 744-746*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654150

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the sudo command.

```
GROUP ID: V-258204
RULE ID: SV-258204r1045397
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000466-GPOS-00210

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "sudo" command with the following command:

```
$ sudo auditctl -l | grep '/usr/bin/sudo\b'

-a always,exit -S all -F path=/usr/bin/sudo -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "sudo" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/sudo -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

<a id="rec-1-421"></a>

### 1.421 RHEL-09-654155 (Automated)

*PDF pages 747-749*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654155

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the sudoedit command.

```
GROUP ID: V-258205
RULE ID: SV-258205r1045400
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "sudoedit" command with the following command:

```
$ sudo auditctl -l | grep /usr/bin/sudoedit

-a always,exit -S all -F path=/usr/bin/sudoedit -F perm=x -F auid>=1000 -F auid!=-1 -F key=priv_cmd
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "sudoedit" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/sudoedit -F perm=x -F auid>=1000 -F auid!=unset -k priv_cmd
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

<a id="rec-1-422"></a>

### 1.422 RHEL-09-654160 (Automated)

*PDF pages 750-752*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654160

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the unix_chkpwd command.

```
GROUP ID: V-258206
RULE ID: SV-258206r1045403
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "unix_chkpwd" command with the following command:

```
$ sudo auditctl -l | grep unix_chkpwd

-a always,exit -S all -F path=/usr/sbin/unix_chkpwd -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "unix_chkpwd" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/unix_chkpwd -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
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

<a id="rec-1-423"></a>

### 1.423 RHEL-09-654165 (Automated)

*PDF pages 753-755*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654165

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the unix_update command.

```
GROUP ID: V-258207
RULE ID: SV-258207r1045406
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000064-GPOS-00033, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "unix_update" command with the following command:

```
$ sudo auditctl -l | grep unix_update

-a always,exit -S all -F path=/usr/sbin/unix_update -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "unix_update" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/unix_update -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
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

<a id="rec-1-424"></a>

### 1.424 RHEL-09-654170 (Automated)

*PDF pages 756-758*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654170

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the userhelper command.

```
GROUP ID: V-258208
RULE ID: SV-258208r1045409
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "userhelper" command with the following command:

```
$ sudo auditctl -l | grep userhelper

-a always,exit -S all -F path=/usr/sbin/userhelper -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-unix-update
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "userhelper" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/userhelper -F perm=x -F auid>=1000 -F auid!=unset -k privileged-unix-update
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

<a id="rec-1-425"></a>

### 1.425 RHEL-09-654175 (Automated)

*PDF pages 759-761*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654175

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the usermod command.

```
GROUP ID: V-258209
RULE ID: SV-258209r1045412
```

#### Rationale

Without generating audit record specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000466-GPOS-00210

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "usermod" command with the following command:

```
$ sudo auditctl -l | grep usermod

-a always,exit -S all -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-usermod
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "usermod " command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/sbin/usermod -F perm=x -F auid>=1000 -F auid!=unset -k privileged-usermod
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

<a id="rec-1-426"></a>

### 1.426 RHEL-09-654180 (Automated)

*PDF pages 762-764*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654180

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must audit all uses of the mount command.

```
GROUP ID: V-258210
RULE ID: SV-258210r1045415
```

#### Rationale

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

When a user logs on, the auid is set to the uid of the account that is being authenticated. Daemons are not user sessions and have the loginuid set to -1. The auid representation is an unsigned 32-bit integer, which equals 4294967295. The audit system interprets -1, 4294967295, and "unset" in the same way.

The system call rules are loaded into a matching engine that intercepts each system call made by all programs on the system. Therefore, it is very important to use system call rules only when absolutely necessary since these affect performance. The more rules, the bigger the performance hit. The performance can be helped, however, by combining system calls into one rule whenever possible.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "mount" command with the following command:

```
$ sudo auditctl -l | grep /usr/bin/mount

-a always,exit -S all -F path=/usr/bin/mount -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-mount
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records upon successful/unsuccessful attempts to use the "mount" command by adding or updating the following rule in "/etc/audit/rules.d/audit.rules":

```
-a always,exit -F path=/usr/bin/mount -F perm=x -F auid>=1000 -F auid!=unset -k privileged-mount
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

<a id="rec-1-427"></a>

### 1.427 RHEL-09-654185 (Automated)

*PDF pages 765-765*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654185

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Successful/unsuccessful uses of the init command in RHEL 9 must generate an audit record.

```
GROUP ID: V-258211
RULE ID: SV-258211r1045418
```

#### Rationale

Misuse of the init command may cause availability issues for the system.

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "init" command with the following command:

```
$ sudo auditctl -l | grep /usr/sbin/init

-a always,exit -S all -F path=/usr/sbin/init -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-init
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "init" command by adding or updating the following rule in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F path=/usr/sbin/init -F perm=x -F auid>=1000 -F auid!=unset -k privileged-init
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-428"></a>

### 1.428 RHEL-09-654190 (Automated)

*PDF pages 766-766*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654190

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Successful/unsuccessful uses of the poweroff command in RHEL 9 must generate an audit record.

```
GROUP ID: V-258212
RULE ID: SV-258212r1045421
```

#### Rationale

Misuse of the poweroff command may cause availability issues for the system.

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "poweroff" command with the following command:

```
$ sudo auditctl -l | grep poweroff

-a always,exit -S all -F path=/usr/sbin/poweroff -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-poweroff
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "poweroff" command by adding or updating the following rule in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F path=/usr/sbin/poweroff -F perm=x -F auid>=1000 -F auid!=unset -k privileged-poweroff
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-429"></a>

### 1.429 RHEL-09-654195 (Automated)

*PDF pages 767-767*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654195

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Successful/unsuccessful uses of the reboot command in RHEL 9 must generate an audit record.

```
GROUP ID: V-258213
RULE ID: SV-258213r1045424
```

#### Rationale

Misuse of the reboot command may cause availability issues for the system.

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "reboot" command with the following command:

```
$ sudo auditctl -l | grep reboot

-a always,exit -S all -F path=/usr/sbin/reboot -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-reboot
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "reboot" command by adding or updating the following rule in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F path=/usr/sbin/reboot -F perm=x -F auid>=1000 -F auid!=unset -k privileged-reboot
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-430"></a>

### 1.430 RHEL-09-654200 (Automated)

*PDF pages 768-768*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654200

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Successful/unsuccessful uses of the shutdown command in RHEL 9 must generate an audit record.

```
GROUP ID: V-258214
RULE ID: SV-258214r1045427
```

#### Rationale

Misuse of the shutdown command may cause availability issues for the system.

#### Audit

Verify that RHEL 9 is configured to audit the execution of the "shutdown" command with the following command:

```
$ sudo cat /etc/audit/rules.d/* | grep shutdown

-a always,exit -S all -F path=/usr/sbin/shutdown -F perm=x -F auid>=1000 -F auid!=-1 -F key=privileged-shutdown
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful uses of the "shutdown" command by adding or updating the following rule in the "/etc/audit/rules.d/audit.rules" file:

```
-a always,exit -F path=/usr/sbin/shutdown -F perm=x -F auid>=1000 -F auid!=unset -k privileged-shutdown
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-431"></a>

### 1.431 RHEL-09-654205 (Automated)

*PDF pages 769-770*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654205

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Successful/unsuccessful uses of the umount system call in RHEL 9 must generate an audit record.

```
GROUP ID: V-258215
RULE ID: SV-258215r1045430
```

#### Rationale

The changing of file permissions could indicate that a user is attempting to gain access to information that would otherwise be disallowed. Auditing DAC modifications can facilitate the identification of patterns of abuse among both authorized and unauthorized users.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

Verify that RHEL 9 generates an audit record for all uses of the "umount" and system call with the following command:

```
$ sudo auditctl -l | grep b32 | grep 'umount\b'

-a always,exit -F arch=b32 -S umount -F auid>=1000 -F auid!=-1 -F key=privileged-umount
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "umount" system call by adding or updating the following rules in "/etc/audit/audit.rules" and adding the following rules to "/etc/audit/rules.d/perm_mod.rules" or updating the existing rules in files in the "/etc/audit/rules.d/" directory:

```
-a always,exit -F arch=b32 -S umount -F auid>=1000 -F auid!=unset -k privileged-umount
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

<a id="rec-1-432"></a>

### 1.432 RHEL-09-654210 (Automated)

*PDF pages 771-772*

> **Derived for automation** (not CIS text): 4 audit rules; STIG RHEL-09-654210

#### Profile Applicability

- SEVERITY: CAT II

#### Description

Successful/unsuccessful uses of the umount2 system call in RHEL 9 must generate an audit record.

```
GROUP ID: V-258216
RULE ID: SV-258216r1045433
```

#### Rationale

The changing of file permissions could indicate that a user is attempting to gain access to information that would otherwise be disallowed. Auditing DAC modifications can facilitate the identification of patterns of abuse among both authorized and unauthorized users.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215

#### Audit

To determine if the system is configured to audit calls to the umount2 system call, run the following command:

```
$ sudo auditctl -l | grep umount2

-a always,exit -F arch=b64 -S umount2 -F auid>=1000 -F auid!=-1 -F key=privileged-umount
-a always,exit -F arch=b32 -S umount2 -F auid>=1000 -F auid!=-1 -F key=privileged-umount
```

If no line is returned, this is a finding.

#### Remediation

Configure the audit system to generate an audit event for any successful/unsuccessful use of the "umount2" system call by adding or updating the following rules in a file in "/etc/audit/rules.d".

```
-a always,exit -F arch=b32 -S umount2 -F auid>=1000 -F auid!=unset -k privileged-umount
-a always,exit -F arch=b64 -S umount2 -F auid>=1000 -F auid!=unset -k privileged-umount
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

<a id="rec-1-433"></a>

### 1.433 RHEL-09-654215 (Automated)

*PDF pages 773-776*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654215

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/sudoers.

```
GROUP ID: V-258217
RULE ID: SV-258217r1045436
```

#### Rationale

The actions taken by system administrators must be audited to keep a record of what was executed on the system, as well as for accountability purposes. Editing the sudoers file may be sign of an attacker trying to establish persistent methods to a system, auditing the editing of the sudoers files mitigates this risk.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/sudoers" with the following command:

```
$ sudo auditctl -l | grep '/etc/sudoers[^.]'

-w /etc/sudoers -p wa -k identity
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/sudoers". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /etc/sudoers -p wa -k identity
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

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

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1 CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-002132 The information system notifies organization-defined personnel or roles for account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

<a id="rec-1-434"></a>

### 1.434 RHEL-09-654220 (Automated)

*PDF pages 777-780*

> **Derived for automation** (not CIS text): 2 audit rules; STIG RHEL-09-654220

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/sudoers.d/ directory.

```
GROUP ID: V-258218
RULE ID: SV-258218r1045439
```

#### Rationale

The actions taken by system administrators must be audited to keep a record of what was executed on the system, as well as for accountability purposes. Editing the sudoers file may be sign of an attacker trying to establish persistent methods to a system, auditing the editing of the sudoers files mitigates this risk.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/sudoers.d/" with the following command:

```
$ sudo auditctl -l | grep /etc/sudoers.d

-w /etc/sudoers.d -p wa -k actions
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/sudoers.d/". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /etc/sudoers.d/ -p wa -k identity
```

To load the rules to the kernel immediately, use the following command:

```
$ sudo augenrules --load
```

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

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

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1 CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-002132 The information system notifies organization-defined personnel or roles for account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

<a id="rec-1-435"></a>

### 1.435 RHEL-09-654225 (Automated)

*PDF pages 781-783*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654225

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/group.

```
GROUP ID: V-258219
RULE ID: SV-258219r1015130
```

#### Rationale

In addition to auditing new user and group accounts, these watches will alert the system administrator(s) to any modifications. Any unexpected users, groups, or modifications must be investigated for legitimacy.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/group" with the following command:

```
$ sudo auditctl -l | egrep '(/etc/group)'

-w /etc/group -p wa -k identity
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/group". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /etc/group -p wa -k identity
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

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

- NIST SP 800-53A :: AU-12.1 (iv) CCI-001403 Automatically audit account modification actions.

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

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-002132 The information system notifies organization-defined personnel or roles for account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

<a id="rec-1-436"></a>

### 1.436 RHEL-09-654230 (Automated)

*PDF pages 784-786*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654230

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/gshadow.

```
GROUP ID: V-258220
RULE ID: SV-258220r1015131
```

#### Rationale

In addition to auditing new user and group accounts, these watches will alert the system administrator(s) to any modifications. Any unexpected users, groups, or modifications should be investigated for legitimacy.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/gshadow" with the following command:

```
$ sudo auditctl -l | egrep '(/etc/gshadow)'

-w /etc/gshadow -p wa -k identity
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/gshadow". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /etc/gshadow -p wa -k identity
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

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

- NIST SP 800-53A :: AU-12.1 (iv) CCI-001403 Automatically audit account modification actions.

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

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-002132 The information system notifies organization-defined personnel or roles for account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

<a id="rec-1-437"></a>

### 1.437 RHEL-09-654235 (Automated)

*PDF pages 787-789*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654235

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/opasswd.

```
GROUP ID: V-258221
RULE ID: SV-258221r1015132
```

#### Rationale

In addition to auditing new user and group accounts, these watches will alert the system administrator(s) to any modifications. Any unexpected users, groups, or modifications should be investigated for legitimacy.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/security/opasswd" with the following command:

```
$ sudo auditctl -l | egrep '(/etc/security/opasswd)'

-w /etc/security/opasswd -p wa -k identity
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/security/opasswd". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /etc/security/opasswd -p wa -k identity
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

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

- NIST SP 800-53A :: AU-12.1 (iv) CCI-001403 Automatically audit account modification actions.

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

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-002132 The information system notifies organization-defined personnel or roles for account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

<a id="rec-1-438"></a>

### 1.438 RHEL-09-654240 (Automated)

*PDF pages 790-793*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654240

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/passwd.

```
GROUP ID: V-258222
RULE ID: SV-258222r1015133
```

#### Rationale

In addition to auditing new user and group accounts, these watches will alert the system administrator(s) to any modifications. Any unexpected users, groups, or modifications should be investigated for legitimacy.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221, SRG-OS-000274-GPOS-00104, SRG-OS-000275-GPOS-00105, SRG-OS-000276-GPOS-00106, SRG-OS-000277-GPOS-00107

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/passwd" with the following command:

```
$ sudo auditctl -l | egrep '(/etc/passwd)'

-w /etc/passwd -p wa -k identity
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/passwd". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /etc/passwd -p wa -k identity
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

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

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-001683 The information system notifies organization-defined personnel or roles for account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii) CCI-001684 The information system notifies organization-defined personnel or roles for account modification actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001685 The information system notifies organization-defined personnel or roles for account disabling actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-001686 The information system notifies organization-defined personnel or roles for account removal actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

CCI-002132 The information system notifies organization-defined personnel or roles for account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

<a id="rec-1-439"></a>

### 1.439 RHEL-09-654245 (Automated)

*PDF pages 794-796*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654245

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /etc/shadow.

```
GROUP ID: V-258223
RULE ID: SV-258223r1015134
```

#### Rationale

In addition to auditing new user and group accounts, these watches will alert the system administrator(s) to any modifications. Any unexpected users, groups, or modifications should be investigated for legitimacy.

Satisfies: SRG-OS-000004-GPOS-00004, SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000304-GPOS-00121, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000470-GPOS-00214, SRG-OS-000471-GPOS-00215, SRG-OS-000239-GPOS-00089, SRG-OS-000240-GPOS-00090, SRG-OS-000241-GPOS-00091, SRG-OS-000303-GPOS-00120, SRG-OS-000466-GPOS-00210, SRG-OS-000476-GPOS-00221

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/etc/passwd with the following command:

```
$ sudo auditctl -l | egrep '(/etc/shadow)'

-w /etc/shadow -p wa -k identity
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/etc/shadow". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /etc/shadow -p wa -k identity
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000018 Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

- NIST SP 800-53A :: AC-2 (4).1 (i and ii)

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

- NIST SP 800-53A :: AU-12.1 (iv) CCI-001403 Automatically audit account modification actions.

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

- NIST SP 800-53 Revision 4 :: AC-2 (4)

- NIST SP 800-53 Revision 5 :: AC-2 (4)

CCI-000015 Support the management of system accounts using (organization-defined automated mechanisms).

- NIST SP 800-53 :: AC-2 (1)

- NIST SP 800-53 Revision 4 :: AC-2 (1)

- NIST SP 800-53 Revision 5 :: AC-2 (1)

- NIST SP 800-53A :: AC-2 (1).1

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

CCI-002132 The information system notifies organization-defined personnel or roles for account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)

<a id="rec-1-440"></a>

### 1.440 RHEL-09-654250 (Automated)

*PDF pages 797-798*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654250

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /var/log/faillock.

```
GROUP ID: V-258224
RULE ID: SV-258224r1014988
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Satisfies: SRG-OS-000392-GPOS-00172, SRG-OS-000470-GPOS-00214, SRG-OS-000473-GPOS-00218

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/var/log/faillock" with the following command:

```
$ sudo auditctl -l | grep /var/log/faillock

-w /var/log/faillock -p wa -k logins
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/var/log/faillock". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /var/log/faillock -p wa -k logins
```

The audit daemon must be restarted for the changes to take effect.

```
$ sudo service auditd restart
```

#### Additional Information

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-441"></a>

### 1.441 RHEL-09-654255 (Automated)

*PDF pages 799-800*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654255

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /var/log/lastlog.

```
GROUP ID: V-258225
RULE ID: SV-258225r1014990
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Satisfies: SRG-OS-000037-GPOS-00015, SRG-OS-000042-GPOS-00020, SRG-OS-000062-GPOS-00031, SRG-OS-000392-GPOS-00172, SRG-OS-000462-GPOS-00206, SRG-OS-000471-GPOS-00215, SRG-OS-000473-GPOS-00218, SRG-OS-000470-GPOS-00214

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/var/log/lastlog" with the following command:

```
$ sudo auditctl -l | grep /var/log/lastlog

-w /var/log/lastlog -p wa -k logins
```

If the command does not return a line, or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/var/log/lastlog". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /var/log/lastlog -p wa -k logins
```

The audit daemon must be restarted for the changes to take effect.

```
$ sudo service auditd restart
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

<a id="rec-1-442"></a>

### 1.442 RHEL-09-654260 (Automated)

*PDF pages 801-802*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654260

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must generate audit records for all account creations, modifications, disabling, and termination events that affect /var/log/tallylog.

```
GROUP ID: V-258226
RULE ID: SV-258226r958846
```

#### Rationale

Without generating audit records specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Satisfies: SRG-OS-000392-GPOS-00172, SRG-OS-000470-GPOS-00214, SRG-OS-000473-GPOS-00218

#### Audit

Verify RHEL 9 generates audit records for all account creations, modifications, disabling, and termination events that affect "/var/log/tallylog" with the following command:

```
$ sudo auditctl -l | grep /var/log/tallylog

-w /var/log/tallylog -p wa -k logins
```

If the command does not return a line, or the line is commented out, is a finding.

#### Remediation

Configure RHEL 9 to generate audit records for all account creations, modifications, disabling, and termination events that affect "/var/log/tallylog". Add or update the following file system rule to "/etc/audit/rules.d/audit.rules":

```
-w /var/log/tallylog -p wa -k logins
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

CCI-002884 Log organization-defined audit events for nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 Revision 4 :: MA-4 (1) (a)

- NIST SP 800-53 Revision 5 :: MA-4 (1) (a)

<a id="rec-1-443"></a>

### 1.443 RHEL-09-654265 (Automated)

*PDF pages 803-804*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654265

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must take appropriate action when a critical audit processing failure occurs.

```
GROUP ID: V-258227
RULE ID: SV-258227r1014992
```

#### Rationale

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without this notification, the security personnel may be unaware of an impending failure of the audit capability, and system operation may be adversely affected.

Audit processing failures include software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded.

Satisfies: SRG-OS-000046-GPOS-00022, SRG-OS-000047-GPOS-00023

#### Audit

Verify the audit service is configured to panic on a critical error with the following command:

```
$ sudo grep "\-f" /etc/audit/audit.rules

-f 2
```

If the value for "-f" is not "2", and availability is not documented as an overriding concern, this is a finding.

#### Remediation

Configure RHEL 9 to shut down when auditing failures occur. Add the following line to the bottom of the /etc/audit/rules.d/audit.rules file:

```
-f 2
```

#### Additional Information

CCI-000139 Alert organization-defined personnel or roles within an organization-defined time period in the event of an audit logging process failure.

- NIST SP 800-53 :: AU-5 a

- NIST SP 800-53 Revision 4 :: AU-5 a

- NIST SP 800-53 Revision 5 :: AU-5 a

- NIST SP 800-53A :: AU-5.1 (ii)

CCI-000140 Take organization-defined actions upon audit failure include, shutting down the system, overwriting oldest audit records, and stopping the generation of audit records.

- NIST SP 800-53 :: AU-5 b

- NIST SP 800-53 Revision 4 :: AU-5 b

- NIST SP 800-53 Revision 5 :: AU-5 b

- NIST SP 800-53A :: AU-5.1 (iv)

<a id="rec-1-444"></a>

### 1.444 RHEL-09-654270 (Automated)

*PDF pages 805-806*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654270

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit system must protect logon UIDs from unauthorized change.

```
GROUP ID: V-258228
RULE ID: SV-258228r991572
```

#### Rationale

If modification of login user identifiers (UIDs) is not prevented, they can be changed by nonprivileged users and make auditing complicated or impossible.

Satisfies: SRG-OS-000462-GPOS-00206, SRG-OS-000475-GPOS-00220, SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029

#### Audit

Verify the audit system prevents unauthorized changes to logon UIDs with the following command:

```
$ sudo grep -i immutable /etc/audit/audit.rules

--loginuid-immutable
```

If the "--loginuid-immutable" option is not returned in the "/etc/audit/audit.rules", or the line is commented out, this is a finding.

#### Remediation

Configure RHEL 9 auditing to prevent modification of login UIDs once they are set by adding the following line to /etc/audit/rules.d/audit.rules:

```
--loginuid-immutable
```

The audit daemon must be restarted for the changes to take effect.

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

CCI-000172 Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c

- NIST SP 800-53 Revision 4 :: AU-12 c

- NIST SP 800-53 Revision 5 :: AU-12 c

- NIST SP 800-53A :: AU-12.1 (iv)

<a id="rec-1-445"></a>

### 1.445 RHEL-09-654275 (Automated)

*PDF pages 807-808*

> **Derived for automation** (not CIS text): 1 audit rules; STIG RHEL-09-654275

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 audit system must protect auditing rules from unauthorized change.

```
GROUP ID: V-258229
RULE ID: SV-258229r958434
```

#### Rationale

Unauthorized disclosure of audit records can reveal system and configuration data to attackers, thus compromising its confidentiality.

Audit information includes all information (e.g., audit records, audit settings, audit reports) needed to successfully audit RHEL 9 system activity.

In immutable mode, unauthorized users cannot execute changes to the audit system to potentially hide malicious activity and then put the audit rules back. A system reboot would be noticeable, and a system administrator could then investigate the unauthorized changes.

Satisfies: SRG-OS-000057-GPOS-00027, SRG-OS-000058-GPOS-00028, SRG-OS-000059-GPOS-00029

#### Audit

Verify the audit system prevents unauthorized changes with the following command:

```
$ sudo grep "^\s*[^#]" /etc/audit/audit.rules | tail -1

-e 2
```

If the audit system is not set to be immutable by adding the "-e 2" option to the end of "/etc/audit/audit.rules", this is a finding.

#### Remediation

Configure the audit system to set the audit rules to be immutable by adding the following line to end of "/etc/audit/rules.d/audit.rules"

```
-e 2
```

The audit daemon must be restarted for the changes to take effect.

#### Additional Information

CCI-000162 Protect audit information from unauthorized access.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1 CCI-000163 Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1 CCI-000164 Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9

- NIST SP 800-53 Revision 4 :: AU-9

- NIST SP 800-53 Revision 5 :: AU-9 a

- NIST SP 800-53A :: AU-9.1

<a id="rec-1-446"></a>

### 1.446 RHEL-09-671010 (Automated)

*PDF pages 809-810*

> **Derived for automation** (not CIS text): STIG RHEL-09-671010

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 must enable FIPS mode.

```
GROUP ID: V-258230
RULE ID: SV-258230r958408
```

#### Rationale

Use of weak or untested encryption algorithms undermines the purposes of utilizing encryption to protect data. The operating system must implement cryptographic modules adhering to the higher standards approved by the federal government since this provides assurance they have been tested and validated. This includes NIST FIPS-validated cryptography for the following: Provisioning digital signatures, generating cryptographic hashes, and to protect data requiring data-at-rest protections in accordance with applicable federal laws, Executive Orders, directives, policies, regulations, and standards.

Satisfies: SRG-OS-000033-GPOS-00014, SRG-OS-000125-GPOS-00065, SRG-OS-000396-GPOS-00176, SRG-OS-000423-GPOS-00187, SRG-OS-000478-GPOS-00223

#### Audit

Verify that RHEL 9 is in FIPS mode with the following command:

```
$ sudo fips-mode-setup --check

FIPS mode is enabled.
```

If FIPS mode is not enabled, this is a finding.

#### Remediation

Configure the operating system to implement FIPS mode with the following command

```
$ sudo fips-mode-setup --enable
```

Reboot the system for the changes to take effect.

#### Additional Information

CCI-000068 Implement cryptographic mechanisms to protect the confidentiality of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

CCI-000877 Employ strong authentication in the establishment of nonlocal maintenance and diagnostic sessions.

- NIST SP 800-53 :: MA-4 c

- NIST SP 800-53 Revision 4 :: MA-4 c

- NIST SP 800-53 Revision 5 :: MA-4 c

- NIST SP 800-53A :: MA-4.1 (iv)

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002450 Implement organization-defined types of cryptography for each specified cryptography use.

- NIST SP 800-53 Revision 4 :: SC-13

- NIST SP 800-53 Revision 5 :: SC-13 b

<a id="rec-1-447"></a>

### 1.447 RHEL-09-671015 (Automated)

*PDF pages 811-812*

> **Derived for automation** (not CIS text): STIG RHEL-09-671015

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must employ FIPS 140-3 approved cryptographic hashing algorithms for all stored passwords.

```
GROUP ID: V-258231
RULE ID: SV-258231r1069375
```

#### Rationale

The system must use a strong hashing algorithm to store the password.

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

Satisfies: SRG-OS-000073-GPOS-00041, SRG-OS-000120-GPOS-00061

#### Audit

Verify the interactive user account passwords are using a strong password hash with the following command:

```
$ sudo cut -d: -f2 /etc/shadow

$6$kcOnRq/5$NUEYPuyL.wghQwWssXRcLRFiiru7f5JPV6GaJhNC2aK5F3PZpE/BCCtwrxRc/AInKMNX3CdMw11m9STiql12f/
```

Password hashes "!" or "*" indicate inactive accounts not available for logon and are not evaluated. If any interactive user password hash does not begin with "$6$", this is a finding.

#### Remediation

Lock all interactive user accounts not using SHA-512 hashing until the passwords can be regenerated with SHA-512.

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

<a id="rec-1-448"></a>

### 1.448 RHEL-09-671020 (Automated)

*PDF pages 813-813*

> **Derived for automation** (not CIS text): STIG RHEL-09-671020

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 IP tunnels must use FIPS 140-3 approved cryptographic algorithms.

```
GROUP ID: V-258232
RULE ID: SV-258232r1045440
```

#### Rationale

Overriding the system crypto policy makes the behavior of the Libreswan service violate expectations, and makes system configuration more fragmented.

#### Audit

Verify that the IPsec service uses the system crypto policy with the following command: Note: If the ipsec service is not installed, this requirement is Not Applicable.

```
$ sudo grep include /etc/ipsec.conf /etc/ipsec.d/*.conf

/etc/ipsec.conf:include /etc/crypto-policies/back-ends/libreswan.config
```

If the ipsec configuration file does not contain "include /etc/crypto-policies/back-ends/libreswan.config", this is a finding.

#### Remediation

Configure Libreswan to use the system cryptographic policy. Add the following line to "/etc/ipsec.conf":

```
include /etc/crypto-policies/back-ends/libreswan.config
```

#### Additional Information

CCI-000068 Implement cryptographic mechanisms to protect the confidentiality of remote access sessions.

- NIST SP 800-53 :: AC-17 (2)

- NIST SP 800-53 Revision 4 :: AC-17 (2)

- NIST SP 800-53 Revision 5 :: AC-17 (2)

- NIST SP 800-53A :: AC-17 (2).1

<a id="rec-1-449"></a>

### 1.449 RHEL-09-671025 (Automated)

*PDF pages 814-815*

> **Derived for automation** (not CIS text): STIG RHEL-09-671025

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 pam_unix.so module must be configured in the password-auth file to use a FIPS 140-3 approved cryptographic hashing algorithm for system authentication.

```
GROUP ID: V-258233
RULE ID: SV-258233r1015136
```

#### Rationale

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and; therefore, cannot be relied upon to provide confidentiality or integrity, and DOD data may be compromised.

RHEL 9 systems utilizing encryption are required to use FIPS-compliant mechanisms for authenticating to cryptographic modules.

FIPS 140-3 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DOD requirements. This allows for Security Levels 1, 2, 3, or 4 for use on a general-purpose computing system.

#### Audit

Verify that the pam_unix.so module is configured to use sha512 in /etc/pam.d/password-auth with the following command:

```
$ grep "^password.*pam_unix.so.*sha512" /etc/pam.d/password-auth

password sufficient pam_unix.so sha512
```

If "sha512" is missing, or the line is commented out, this is a finding. If the system administrator (SA) can demonstrate that the required configuration is contained in a PAM configuration file included or substacked from the system-auth file, this is not a finding.

#### Remediation

Configure RHEL 9 to use a FIPS 140-3 approved cryptographic hashing algorithm for system authentication. Edit/modify the following line in the "/etc/pam.d/password-auth" file to include the sha512 option for pam_unix.so:

```
password sufficient pam_unix.so sha512
```

#### Additional Information

CCI-004062 For password-based authentication, store passwords using an approved salted key derivation function, preferably using a keyed hash.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (d)

CCI-000196 The information system, for password-based authentication, stores only cryptographically-protected passwords.

- NIST SP 800-53 :: IA-5 (1) (c)

- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)

- NIST SP 800-53A :: IA-5 (1).1 (v)

<a id="rec-1-450"></a>

### 1.450 RHEL-09-672020 (Manual)

*PDF pages 816-818*

> **Derived for automation** (not CIS text): STIG RHEL-09-672020

#### Profile Applicability

- SEVERITY: CAT I

#### Description

RHEL 9 cryptographic policy must not be overridden.

GROUP ID: V-258236 RULE ID: SV-258236r1051253

#### Rationale

Centralized cryptographic policies simplify applying secure ciphers across an operating system and the applications that run on that operating system. Use of weak or untested encryption algorithms undermines the purposes of using encryption to protect data.

Satisfies: SRG-OS-000396-GPOS-00176, SRG-OS-000393-GPOS-00173, SRG-OS-000394-GPOS-00174

#### Audit

Verify that RHEL 9 cryptographic policies are not overridden. Verify that the configured policy matches the generated policy with the following command:

```
$ sudo update-crypto-policies --check && echo PASS

The configured policy matches the generated policy
PASS
```

If the last line is not "PASS", this is a finding. List all of the crypto backends configured on the system with the following command:

```
$ ls -l /etc/crypto-policies/back-ends/

lrwxrwxrwx. 1 root root  40 Nov 13 16:29 bind.config -> /usr/share/crypto-policies/FIPS/bind.txt
lrwxrwxrwx. 1 root root  42 Nov 13 16:29 gnutls.config -> /usr/share/crypto-policies/FIPS/gnutls.txt
lrwxrwxrwx. 1 root root  40 Nov 13 16:29 java.config -> /usr/share/crypto-policies/FIPS/java.txt
lrwxrwxrwx. 1 root root  46 Nov 13 16:29 javasystem.config -> /usr/share/crypto-policies/FIPS/javasystem.txt
lrwxrwxrwx. 1 root root  40 Nov 13 16:29 krb5.config -> /usr/share/crypto-policies/FIPS/krb5.txt
lrwxrwxrwx. 1 root root  45 Nov 13 16:29 libreswan.config -> /usr/share/crypto-policies/FIPS/libreswan.txt
lrwxrwxrwx. 1 root root  42 Nov 13 16:29 libssh.config -> /usr/share/crypto-policies/FIPS/libssh.txt
-rw-r--r--. 1 root root 398 Nov 13 16:29 nss.config
lrwxrwxrwx. 1 root root  43 Nov 13 16:29 openssh.config -> /usr/share/crypto-policies/FIPS/openssh.txt
lrwxrwxrwx. 1 root root  49 Nov 13 16:29 opensshserver.config -> /usr/share/crypto-policies/FIPS/opensshserver.txt
lrwxrwxrwx. 1 root root  46 Nov 13 16:29 opensslcnf.config -> /usr/share/crypto-policies/FIPS/opensslcnf.txt
lrwxrwxrwx. 1 root root  43 Nov 13 16:29 openssl.config -> /usr/share/crypto-policies/FIPS/openssl.txt
lrwxrwxrwx. 1 root root  48 Nov 13 16:29 openssl_fips.config -> /usr/share/crypto-policies/FIPS/openssl_fips.txt
```

If the paths do not point to the respective files under /usr/share/crypto-policies/FIPS path, this is a finding. Note: nss.config should not be hyperlinked.

#### Remediation

Configure RHEL 9 to correctly implement the systemwide cryptographic policies by reinstalling the crypto-policies package contents. Reinstall crypto-policies with the following command:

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

CCI-002450 Implement organization-defined types of cryptography for each specified cryptography use.

- NIST SP 800-53 Revision 4 :: SC-13

- NIST SP 800-53 Revision 5 :: SC-13 b

CCI-002890 Implement organization-defined cryptographic mechanisms to protect the integrity of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

CCI-003123 Implement organization-defined cryptographic mechanisms to protect the confidentiality of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)

- NIST SP 800-53 Revision 5 :: MA-4 (6)

<a id="rec-1-451"></a>

### 1.451 RHEL-09-672025 (Manual)

*PDF pages 819-820*

> **Derived for automation** (not CIS text): STIG RHEL-09-672025

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must use mechanisms meeting the requirements of applicable federal laws, executive orders, directives, policies, regulations, standards, and guidance for authentication to a cryptographic module.

GROUP ID: V-258237 RULE ID: SV-258237r1051256

#### Rationale

Overriding the system crypto policy makes the behavior of Kerberos violate expectations and makes system configuration more fragmented.

#### Audit

Verify that the symlink exists and targets the correct Kerberos cryptographic policy with the following command:

```
$ file /etc/crypto-policies/back-ends/krb5.config
```

If command output shows the following line, Kerberos is configured to use the systemwide crypto policy:

```
/etc/crypto-policies/back-ends/krb5.config: symbolic link to /usr/share/crypto-policies/FIPS/krb5.txt
```

If the symlink does not exist or points to a different target, this is a finding.

#### Remediation

Configure Kerberos to use system cryptographic policy. Create a symlink pointing to system crypto policy in the Kerberos configuration using the following command:

```
$ sudo ln -s /etc/crypto-policies/back-ends/krb5.config /usr/share/crypto-policies/FIPS/krb5.txt
```

#### Additional Information

CCI-000803 Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7

- NIST SP 800-53 Revision 4 :: IA-7

- NIST SP 800-53 Revision 5 :: IA-7

- NIST SP 800-53A :: IA-7.1

<a id="rec-1-452"></a>

### 1.452 RHEL-09-672050 (Automated)

*PDF pages 821-822*

> **Derived for automation** (not CIS text): STIG RHEL-09-672050

#### Profile Applicability

- SEVERITY: CAT II

#### Description

RHEL 9 must implement DOD-approved encryption in the bind package.

```
GROUP ID: V-258242
RULE ID: SV-258242r958908
```

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 9 incorporates system-wide crypto policies by default. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/ directory.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000426-GPOS-00190

#### Audit

Verify that BIND uses the system crypto policy with the following command: Note: If the "bind" package is not installed, this requirement is Not Applicable.

```
$ sudo grep include /etc/named.conf

include "/etc/crypto-policies/back-ends/bind.config";'
```

If BIND is installed and the BIND config file doesn't contain the include "/etc/crypto-policies/back-ends/bind.config" directive, or the line is commented out, this is a finding.

#### Remediation

Configure BIND to use the system crypto policy. Add the following line to the "options" section in "/etc/named.conf":

```
include "/etc/crypto-policies/back-ends/bind.config";
```

#### Additional Information

CCI-002418 Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8

- NIST SP 800-53 Revision 5 :: SC-8

CCI-002422 Maintain the confidentiality and/or integrity of information during reception.

- NIST SP 800-53 Revision 4 :: SC-8 (2)

- NIST SP 800-53 Revision 5 :: SC-8 (2)
