# CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 5 Access Control

## 5.1 Configure SSH Server

Secure Shell (SSH) is a secure, encrypted replacement for common login services such as `telnet`, `ftp`, `rlogin`, `rsh`, and `rcp`. It is strongly recommended that sites abandon older clear-text login protocols and use SSH to prevent session hijacking and sniffing of sensitive data off the network.

The recommendations in this section only apply if the SSH daemon is installed on the system, **if remote access is not required the SSH daemon can be removed and** **this section skipped**.

`sshd_config`:

- The openSSH daemon configuration directives, `Include` and `Match`, may cause the audits in this section's recommendations to report incorrectly. It is recommended that these options only be used if they're needed and fully understood. If these options are configured in accordance with local site policy, they should be accounted for when following the recommendations in this section.

- The default `Include` location is the `/etc/ssh/sshd_config.d` directory. This default has been accounted for in this section. If a file has an additional `Include` that isn't this default location, the files should be reviewed to verify that the recommended setting is not being over-ridden.

- The audits of the running configuration in this section are run in the context of the root user, the local host name, and the local host's IP address. If a `Match` block exists that matches one of these criteria, the output of the audit will be from the match block. The respective matched criteria should be replaced with a non-matching substitution.

- `Include`: `o` Include the specified configuration file(s). `o` Multiple pathnames may be specified and each pathname may contain glob(7) wildcards that will be expanded and processed in lexical order. `o` Files without absolute paths are assumed to be in `/etc/ssh/`. `o` An Include directive may appear inside a Match block to perform conditional inclusion.

- `Match`: `o` Introduces a conditional block. If all of the criteria on the Match line are satisfied, the keywords on the following lines override those set in the global section of the config file, until either another Match line or the end of the file. If a keyword appears in multiple Match blocks that are satisfied, only the first instance of the keyword is applied. `o` The arguments to Match are one or more criteria-pattern pairs or the single token All which matches all criteria. The available criteria are User, Group, Host, LocalAddress, LocalPort, and Address. `o` The match patterns may consist of single entries or comma-separated lists and may use the wildcard and negation operators described in the PATTERNS section of ssh_config(5). `o` The patterns in an Address criteria may additionally contain addresses to match in CIDR address/masklen format, such as `192.0.2.0/24` or `2001:db8::/32`. Note that the mask length provided must be consistent with the address - it is an error to specify a mask length that is too long for the address or one with bits set in this host portion of the address. For example, `192.0.2.0/33` and `192.0.2.0/8`, respectively. `o` Only a subset of keywords may be used on the lines following a Match keyword. Available keywords are available in the ssh_config man page.

- Once all configuration changes have been made to `/etc/ssh/sshd_config` or any included configuration files, the `sshd` configuration must be reloaded

Command to re-load the SSH daemon configuration:

```
# systemctl reload-or-restart sshd
```

`sshd` command:

- `-T` - Extended test mode. Check the validity of the configuration file, output the effective configuration to stdout and then exit. Optionally, Match rules may be applied by specifying the connection parameters using one or more `-C` options.

- `-C` - connection_spec. Specify the connection parameters to use for the -T extended test mode. If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr`, `user`, `host`, `laddr`, `lport`, and `rdomain` and correspond to source address, user, resolved source host name, local address, local port number and routing domain respectively.

<a id="rec-5-1-1"></a>

### 5.1.1 Ensure openssh-server is installed (Automated)

*PDF pages 802-803*

> **Derived for automation** (not CIS text): packages install: openssh-server.x86_64; STIG RHEL-08-040159

#### Profile Applicability

- STIG

#### Description

All networked systems must have SSH installed.

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000424-GPOS-00188, SRG-OS-000425-GPOS-00189, SRG-OS-000426-GPOS-00190

#### Audit

Verify SSH is installed with the following command:

```
# dnf list installed openssh-server

openssh-server.x86_64 8.0p1-5.el8 @anaconda
```

If the "SSH server" package is not installed, this is a finding.

#### Remediation

Install SSH packages onto the host with the following command:

```
# dnf install openssh-server.x86_64
```

#### References

1. NIST SP 800-53 Revision 5 :: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244549
Rule ID: SV-244549r916422
STIG ID: RHEL-08-040159
Severity: CAT II
```

<a id="rec-5-1-2"></a>

### 5.1.2 Ensure permissions on /etc/ssh/sshd_config are configured (Automated)

*PDF pages 804-806*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config mode=u-x,og-rwx; /etc/ssh/sshd_config owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The file `/etc/ssh/sshd_config`, and files ending in `.conf` in the `/etc/ssh/sshd_config.d` directory, contain configuration specifications for `sshd`.

#### Rationale

configuration specifications for `sshd` need to be protected from unauthorized changes by non-privileged users.

#### Audit

Run the following script and verify `/etc/ssh/sshd_config` and files ending in `.conf` in the `/etc/ssh/sshd_config.d` directory are:

- Mode `0600` or more restrictive

- Owned by the `root` user

- Group owned by the group `root`.

```
#!/usr/bin/env bash

{
   a_output=(); a_output2=()
   perm_mask='0177' && maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
   f_sshd_files_chk()
   {
      while IFS=: read -r l_mode l_user l_group; do
         a_out2=()
         [ $(( $l_mode & $perm_mask )) -gt 0 ] && a_out2+=("    Is mode: \"$l_mode\"" \
         "    should be mode: \"$maxperm\" or more restrictive")
         [ "$l_user" != "root" ] && a_out2+=("    Is owned by \"$l_user\" should be owned by \"root\"")
         [ "$l_group" != "root" ] && a_out2+=("    Is group owned by \"$l_user\" should be group owned by \"root\"")
         if [ "${#a_out2[@]}" -gt "0" ]; then
            a_output2+=("  - File: \"$l_file\":" "${a_out2[@]}")
         else
            a_output+=("  - File: \"$l_file\":" "    Correct: mode ($l_mode), owner ($l_user)" \
            "    and group owner ($l_group) configured")
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   }
   [ -e "/etc/ssh/sshd_config" ] && l_file="/etc/ssh/sshd_config" && f_sshd_files_chk
   while IFS= read -r -d $'\0' l_file; do
      [ -e "$l_file" ] && f_sshd_files_chk
   done < <(find /etc/ssh/sshd_config.d -type f -name '*.conf' \( -perm /077 -o ! -user root -o ! -group root \) -print0 2>/dev/null)
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}" ""
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}"
      [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "" "- Correctly set:" "${a_output[@]}" ""
   fi
}
```

**- IF -** other locations are listed in an `Include` statement, `*.conf` files in these locations should also be checked.

#### Remediation

Run the following script to set ownership and permissions on `/etc/ssh/sshd_config` and files ending in `.conf` in the `/etc/ssh/sshd_config.d` directory:

```
#!/usr/bin/env bash

{
   chmod u-x,og-rwx /etc/ssh/sshd_config
   chown root:root /etc/ssh/sshd_config
   while IFS= read -r -d $'\0' l_file; do
      if [ -e "$l_file" ]; then
         chmod u-x,og-rwx "$l_file"
         chown root:root "$l_file"
      fi
   done < <(find /etc/ssh/sshd_config.d -type f -print0 2>/dev/null)
}
```

**- IF -** other locations are listed in an `Include` statement, `*.conf` files in these locations access should also be modified.

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1098, T1098.004, T1543, T1543.002 TA0005 M1022

<a id="rec-5-1-3"></a>

### 5.1.3 Ensure permissions on SSH private host key files are configured (Automated)

*PDF pages 807-810*

> **Derived for automation** (not CIS text): STIG RHEL-08-010490

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

An SSH private key is one of two files used in SSH public key authentication. In this authentication method, the possession of the private key is proof of identity. Only a private key that corresponds to a public key will be able to authenticate successfully. The private keys need to be stored and handled carefully, and no copies of the private key should be distributed.

#### Rationale

If an unauthorized user obtains the private SSH host key file, the host could be impersonated

#### Audit

Run the following script to verify SSH private host key files are owned by the root user and either:

- owned by the group root and mode `0600` or more restrictive

**- OR -**

- owned by the group designated to own openSSH private keys and mode `0640` or more restrictive

```
#!/usr/bin/env bash

{
   a_output=(); a_output2=()
   l_ssh_group_name="$(awk -F: '($1 ~ /^(ssh_keys|_?ssh)$/) {print $1}' /etc/group)"
   f_file_chk()
   {
      while IFS=: read -r l_file_mode l_file_owner l_file_group; do
         a_out2=()
         [ "$l_file_group" = "$l_ssh_group_name" ] && l_pmask="0137" || l_pmask="0177"
         l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
         if [ $(( $l_file_mode & $l_pmask )) -gt 0 ]; then
            a_out2+=("    Mode: \"$l_file_mode\" should be mode: \"$l_maxperm\" or more restrictive")
         fi
         if [ "$l_file_owner" != "root" ]; then
            a_out2+=("    Owned by: \"$l_file_owner\" should be owned by \"root\"")
         fi
         if [[ ! "$l_file_group" =~ ($l_ssh_group_name|root) ]]; then
            a_out2+=("    Owned by group \"$l_file_group\" should be group owned by: \"$l_ssh_group_name\" or \"root\"")
         fi
         if [ "${#a_out2[@]}" -gt "0" ]; then
            a_output2+=("  - File: \"$l_file\"${a_out2[@]}")
         else
            a_output+=("  - File: \"$l_file\"" \
            "    Correct: mode: \"$l_file_mode\", owner: \"$l_file_owner\" and group owner: \"$l_file_group\" configured")
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   }
   while IFS= read -r -d $'\0' l_file; do
      if ssh-keygen -lf &>/dev/null "$l_file"; then
         file "$l_file" | grep -Piq -- '\bopenssh\h+([^#\n\r]+\h+)?private\h+key\b' && f_file_chk
      fi
   done < <(find -L /etc/ssh -xdev -type f -print0 2>/dev/null)
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}" ""
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}"
      [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "" "- Correctly set:" "${a_output[@]}" ""
   fi
}
```

#### Remediation

Run the following script to set mode, ownership, and group on the private SSH host key files:

```
#!/usr/bin/env bash

{
   a_output=(); a_output2=(); l_ssh_group_name="$(awk -F: '($1 ~ /^(ssh_keys|_?ssh)$/) {print $1}' /etc/group)"
   f_file_access_fix()
   {
      while IFS=: read -r l_file_mode l_file_owner l_file_group; do
         a_out2=()
         [ "$l_file_group" = "$l_ssh_group_name" ] && l_pmask="0137" || l_pmask="0177"
         l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
         if [ $(( $l_file_mode & $l_pmask )) -gt 0 ]; then
            a_out2+=("    Mode: \"$l_file_mode\" should be mode: \"$l_maxperm\" or more restrictive" \
            "    updating to mode: \:$l_maxperm\"")
            if [ "l_file_group" = "$l_ssh_group_name" ]; then
               chmod u-x,g-wx,o-rwx "$l_file"
            else
               chmod u-x,go-rwx "$l_file"
            fi
         fi
         if [ "$l_file_owner" != "root" ]; then
            a_out2+=("    Owned by: \"$l_file_owner\" should be owned by \"root\"" \
            "    Changing ownership to \"root\"")
            chown root "$l_file"
         fi
         if [[ ! "$l_file_group" =~ ($l_ssh_group_name|root) ]]; then
            [ -n "$l_ssh_group_name" ] && l_new_group="$l_ssh_group_name" || l_new_group="root"
            a_out2+=("    Owned by group \"$l_file_group\" should be group owned by: \"$l_ssh_group_name\" or \"root\"" \
            "    Changing group ownership to \"$l_new_group\"")
            chgrp "$l_new_group" "$l_file"
         fi
         if [ "${#a_out2[@]}" -gt "0" ]; then
            a_output2+=("  - File: \"$l_file\"" "${a_out2[@]}")
         else
            a_output+=("  - File: \"$l_file\"" \
            "Correct: mode: \"$l_file_mode\", owner: \"$l_file_owner\", and group owner: \"$l_file_group\" configured")
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   }
   while IFS= read -r -d $'\0' l_file; do
      if ssh-keygen -lf &>/dev/null "$l_file"; then
         file "$l_file" | grep -Piq -- '\bopenssh\h+([^#\n\r]+\h+)?private\h+key\b' && f_file_access_fix
      fi
   done < <(find -L /etc/ssh -xdev -type f -print0 2>/dev/null)
   if [ "${#a_output2[@]}" -le "0" ]; then
      printf '%s\n' "" " - No access changes required" ""
   else
      printf '%s\n' "" " - Remediation results:" "${a_output2[@]}" ""
   fi
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230287
Rule ID: SV-230287r880714
STIG ID: RHEL-08-010490
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1552, T1552.004 TA0003, TA0006 M1022

<a id="rec-5-1-4"></a>

### 5.1.4 Ensure permissions on SSH public host key files are configured (Automated)

*PDF pages 811-814*

> **Derived for automation** (not CIS text): STIG RHEL-08-010480

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

An SSH public key is one of two files used in SSH public key authentication. In this authentication method, a public key is a key that can be used for verifying digital signatures generated using a corresponding private key. Only a public key that corresponds to a private key will be able to authenticate successfully.

#### Rationale

If a public host key file is modified by an unauthorized user, the SSH service may be compromised.

#### Audit

Run the following command and verify Access does not grant write or execute permissions to group or other for all returned files: Run the following script to verify SSH public host key files are mode `0644` or more restrictive, owned by the `root` user, and owned by the `root` group:

```
#!/usr/bin/env bash

{
   a_output=(); a_output2=()
   l_pmask="0133"; l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
   f_file_chk()
   {
      while IFS=: read -r l_file_mode l_file_owner l_file_group; do
         a_out2=()
         if [ $(( $l_file_mode & $l_pmask )) -gt 0 ]; then
            a_out2+=("    Mode: \"$l_file_mode\" should be mode: \"$l_maxperm\" or more restrictive")
         fi
         if [ "$l_file_owner" != "root" ]; then
            a_out2+=("    Owned by: \"$l_file_owner\" should be owned by: \"root\"")
         fi
         if [ "$l_file_group" != "root" ]; then
            a_out2+=("    Owned by group \"$l_file_group\" should be group owned by group: \"root\"")
         fi
         if [ "${#a_out2[@]}" -gt "0" ]; then
            a_output2+=("  - File: \"$l_file\"" "${a_out2[@]}")
         else
            a_output+=("  - File: \"$l_file\"" \
            "    Correct: mode: \"$l_file_mode\", owner: \"$l_file_owner\" and group owner: \"$l_file_group\" configured")
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   }
   while IFS= read -r -d $'\0' l_file; do
      if ssh-keygen -lf &>/dev/null "$l_file"; then
         file "$l_file" | grep -Piq -- '\bopenssh\h+([^#\n\r]+\h+)?public\h+key\b' && f_file_chk
      fi
   done < <(find -L /etc/ssh -xdev -type f -print0 2>/dev/null)
   if [ "${#a_output2[@]}" -le 0 ]; then
      [ "${#a_output[@]}" -le 0 ] && a_output+=("  - No openSSH public keys found")
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}" ""
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}"
      [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "" "- Correctly set:" "${a_output[@]}" ""
   fi
}
```

#### Remediation

Run the following script to set mode, ownership, and group on the public SSH host key files:

```
#!/usr/bin/env bash

{
   a_output=(); a_output2=()
   l_pmask="0133"; l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
   f_file_access_fix()
   {
      while IFS=: read -r l_file_mode l_file_owner l_file_group; do
         a_out2=()
         [ $(( $l_file_mode & $l_pmask )) -gt 0 ] && \
            a_out2+=("    Mode: \"$l_file_mode\" should be mode: \"$l_maxperm\" or more restrictive" \
            "    updating to mode: \"$l_maxperm\"") && chmod u-x,go-wx "$l_file"
         [ "$l_file_owner" != "root" ] && \
            a_out2+=("    Owned by: \"$l_file_owner\" should be owned by \"root\"" \
            "    Changing ownership to \"root\"") && chown root "$l_file"
         [ "$l_file_group" != "root" ] && \
            a_out2+=("    Owned by group \"$l_file_group\" should be group owned by: \"root\"" \
            "    Changing group ownership to \"root\"") && chgrp root "$l_file"
         if [ "${#a_out2[@]}" -gt "0" ]; then
            a_output2+=("  - File: \"$l_file\"" "${a_out2[@]}")
         else
            a_output+=("  - File: \"$l_file\"" \
            "    Correct: mode: \"$l_file_mode\", owner: \"$l_file_owner\", and group owner: \"$l_file_group\" configured")
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   }
   while IFS= read -r -d $'\0' l_file; do
      if ssh-keygen -lf &>/dev/null "$l_file"; then
         file "$l_file" | grep -Piq -- '\bopenssh\h+([^#\n\r]+\h+)?public\h+key\b' && f_file_access_fix
      fi
   done < <(find -L /etc/ssh -xdev -type f -print0 2>/dev/null)
   if [ "${#a_output2[@]}" -le "0" ]; then
      printf '%s\n' "" " - No access changes required" ""
   else
      printf '%s\n' " - Remediation results:" "${a_output2[@]}" ""
   fi
}
```

#### Default Value

644 0/root 0/root

#### References

1. NIST SP 800-53 Rev. 5: AC-3 CM-6 b MP-2

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230286
Rule ID: SV-230286r627750
STIG ID: RHEL-08-010480
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1557, T1557.000 TA0003, TA0006 M1022

<a id="rec-5-1-5"></a>

### 5.1.5 Ensure sshd access is configured (Automated)

*PDF pages 815-818*

> **Derived for automation** (not CIS text): sshd allowusers=<userlist> allowgroups=<grouplist> denyusers=<userlist> denygroups=<grouplist>

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least one of the following options be leveraged:

- `AllowUsers`: `o` The `AllowUsers` variable gives the system administrator the option of allowing specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host.

- `AllowGroups`: `o` The `AllowGroups` variable gives the system administrator the option of allowing specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

- `DenyUsers`: `o` The `DenyUsers` variable gives the system administrator the option of denying specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host.

- `DenyGroups`: `o` The `DenyGroups` variable gives the system administrator the option of denying specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

#### Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.

#### Audit

Run the following command and verify the output:

```
# sshd -T | grep -Pi -- '^\h*(allow|deny)(users|groups)\h+\H+'
```

Verify that the output matches at least one of the following lines:

```
allowusers <userlist>
-OR-
allowgroups <grouplist>
-OR-
denyusers <userlist>
-OR-
denygroups <grouplist>
```

Review the list(s) to ensure included users and/or groups follow local site policy

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -Pi --
'^\h*(allow|deny)(users|groups)\h+\H+'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain).

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set one or more of the parameters above any `Include` and `Match` set statements as follows:

```
AllowUsers <userlist>
 - AND/OR -
AllowGroups <grouplist>
```

**Note:**

- First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a `.conf` file in a `Include` directory.

- **Be advised** that these options are "ANDed" together. If both `AllowUsers` and `AllowGroups` are set, connections will be limited to the list of users that are also a member of an allowed group. It is recommended that only one be set for clarity and ease of administration.

- It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user or group and forget to add it to the deny list.

#### Default Value

None

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021, T1021.004 TA0008 M1018

<a id="rec-5-1-6"></a>

### 5.1.6 Ensure sshd Banner is configured (Automated)

*PDF pages 819-821*

> **Derived for automation** (not CIS text): sshd banner=/etc/issue.net

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `Banner` parameter specifies a file whose contents must be sent to the remote user before authentication is permitted. By default, no banner is displayed.

#### Rationale

Banners are used to warn connecting users of the particular site's policy regarding connection. Presenting a warning message prior to the normal user login may assist the prosecution of trespassers on the computer system.

#### Audit

Run the following command to verify `Banner` is set:

```
# sshd -T | grep -Pi -- '^banner\h+\/\H+'
```

Example:

```
banner /etc/issue.net
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -Pi -- '^banner\h+\/\H+'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain). Run the following command and verify that the contents or the file being called by the `Banner` argument match site policy:

```
# [ -e "$(sshd -T | awk '$1 == "banner" {print $2}')" ] && cat "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

Run the following command and verify no results are returned:

```
# grep -Psi -- "(\\\v|\\\r|\\\m|\\\s|\b$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `Banner` parameter above any `Include` and `Match` entries as follows:

```
Banner /etc/issue.net
```

**Note:** First occurrence of a option takes precedence, Match set statements withstanding. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location. Edit the file being called by the `Banner` argument with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform` Example:

```
# printf '%s\n' "Authorized users only. All activity may be monitored and reported." > "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

TA0001, TA0007 M1035

<a id="rec-5-1-7"></a>

### 5.1.7 Ensure sshd Ciphers are configured (Automated)

*PDF pages 822-825*

> **Derived for automation** (not CIS text): systemctl reload: sshd; sshd ciphers=-3des-cbc,aes128-cbc,aes192-cbc,aes256-cbc,chacha20-poly1305@openssh.com

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This variable limits the ciphers that SSH can use during communication.

**Notes:**

- Some organizations may have stricter requirements for approved ciphers.

- Ensure that ciphers used are in compliance with site policy.

- The only "strong" ciphers currently FIPS 140 compliant are: `o` aes256-gcm@openssh.com `o` aes128-gcm@openssh.com `o` aes256-ctr `o` aes192-ctr `o` aes128-ctr

#### Rationale

Weak ciphers that are used for authentication to the cryptographic module cannot be relied upon to provide confidentiality or integrity, and system data may be compromised.

- The Triple DES ciphers, as used in SSH, have a birthday bound of approximately four billion blocks, which makes it easier for remote attackers to obtain clear text data via a birthday attack against a long-duration encrypted session, aka a "Sweet32" attack.

- Error handling in the SSH protocol; Client and Server, when using a block cipher algorithm in Cipher Block Chaining (CBC) mode, makes it easier for remote attackers to recover certain plain text data from an arbitrary block of cipher text in an SSH session via unknown vectors.

#### Audit

Run the following command to verify none of the "weak" ciphers are being used:

```
# sshd -T | grep -Pi -- '^ciphers\h+\"?([^#\n\r]+,)?((3des|blowfish|cast128|aes(128|192|256))-cbc|arcfour(128|256)?|rijndael-cbc@lysator\.liu\.se|chacha20-poly1305@openssh\.com)\b'
```

**- IF -** a line is returned, review the list of ciphers. If the line includes `chacha20-``poly1305@openssh.com`, review `CVE-2023-48795` and verify the system has been patched. No ciphers in the list below should be returned as they're considered "weak":

```
3des-cbc
aes128-cbc
aes192-cbc
aes256-cbc
```

#### Remediation

**Note:**

- First occurrence of an option takes precedence.

- Though ciphers may be configured through the `Ciphers` option in the `/etc/ssh/sshd_config` file, it is recommended that the ciphers available to openSSH server are configured through system-wide-crypto-policy

- If the recommendations in the subsection "Configure system wide crypto policy" have been followed, this Audit should be in a passing state. Please review that section before following this Remediation Procedure

- By default, system-wide-crypto-policy is applied to the openSSH server. If the following defaults don't exist due to modifications or upgrade from a earlier release, the system-wide-crypto-policy may not be included by the openSSH server. It is recommended that these defaults be restored, created, or the line `Include /etc/crypto-policies/back-ends/opensshserver.config` be added before any lines containing the `Cipher` argument.

- Defaults: `o` The file `/etc/ssh/sshd_config` includes the line: `Include` `/etc/ssh/sshd_config.d/*.conf`. This line must appear before any lines containing the `Cipher` argument `o` This directory `/etc/ssh/sshd_config.d/` includes a file `/etc/ssh/sshd_config.d/50-redhat.conf` `o` The file `/etc/ssh/sshd_config.d/50-redhat.conf` includes the line `Include /etc/crypto-policies/back-ends/opensshserver.config` `o` The file `/etc/crypto-policies/back-ends/opensshserver.config` is generated by system-wide-crypto-policy

**- IF -** `CVE-2023-48795` has been addressed, and it meets local site policy, `chacha20-``poly1305` may be removed from the list of excluded ciphers. Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify the the following line:

```
cipher@SSH = -3DES-CBC -AES-128-CBC -AES-192-CBC -AES-256-CBC -CHACHA20-POLY1305
```

Example:

```
# printf '%s\n' "# This is a subpolicy to disable weak ciphers" "# for the SSH protocol (libssh and OpenSSH)" "cipher@SSH = -3DES-CBC -AES-128-CBC -AES-192-CBC -AES-256-CBC -CHACHA20-POLY1305" >> /etc/crypto-policies/policies/modules/NO-SSHWEAKCIPHERS.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
# update-crypto-policies --set DEFAULT:NO-SHA1:NO-WEAKMAC:NO-SSHCBC:NO-SSHCHACHA20:NO-SSHWEAKCIPHERS
```

Run the following command to reload the openSSH server to make your cryptographic settings effective:

```
# systemctl reload-or-restart sshd
```

**- OR -** If system-wide-crypto-policy is not being used to configure available ciphers (**This is not recommended**) Edit the /etc/ssh/sshd_config file and add/modify the `Ciphers` line to contain a comma separated list of the site unapproved (weak) Ciphers preceded with a `-` above any `Include` entries: Example:

```
Ciphers -3des-cbc,aes128-cbc,aes192-cbc,aes256-cbc,chacha20-poly1305@openssh.com
```

#### Default Value

Ciphers chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

2. https://nvd.nist.gov/vuln/detail/CVE-2019-1543

3. https://nvd.nist.gov/vuln/detail/CVE-2016-2183

4. https://nvd.nist.gov/vuln/detail/CVE-2008-5161

5. https://www.openssh.com/txt/cbc.adv

6. https://www.openssh.com/txt/cbc.adv

7. SSHD_CONFIG(5)

8. NIST SP 800-53 Rev. 5: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1040, T1040.000, T1557 TA0006 M1041

<a id="rec-5-1-8"></a>

### 5.1.8 Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured (Automated)

*PDF pages 826-828*

> **Derived for automation** (not CIS text): sshd clientaliveinterval=15 clientalivecountmax=3

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

**Note:** To clarify, the two settings described below are only meant for idle connections from a protocol perspective and are not meant to check if the user is active or not. An idle user does not mean an idle connection. SSH does not and never had, intentionally, the capability to drop idle users. In SSH versions before `8.2p1` there was a bug that caused these values to behave in such a manner that they were abused to disconnect idle users. This bug has been resolved in `8.2p1` and thus it can no longer be abused disconnect idle users.

The two options `ClientAliveInterval` and `ClientAliveCountMax` control the timeout of SSH sessions. Taken directly from `man 5 sshd_config`:

- `ClientAliveInterval` Sets a timeout interval in seconds after which if no data has been received from the client, sshd(8) will send a message through the encrypted channel to request a response from the client. The default is 0, indicating that these messages will not be sent to the client.

- `ClientAliveCountMax` Sets the number of client alive messages which may be sent without sshd(8) receiving any messages back from the client. If this threshold is reached while client alive messages are being sent, sshd will disconnect the client, terminating the session. It is important to note that the use of client alive messages is very different from TCPKeepAlive. The client alive messages are sent through the encrypted channel and therefore will not be spoofable. The TCP keepalive option en‐abled by TCPKeepAlive is spoofable. The client alive mechanism is valuable when the client or server depend on knowing when a connection has become unresponsive. The default value is 3. If ClientAliveInterval is set to 15, and ClientAliveCountMax is left at the default, unresponsive SSH clients will be disconnected after approximately 45 seconds. Setting a zero ClientAliveCountMax disables connection termination.

#### Rationale

In order to prevent resource exhaustion, appropriate values should be set for both `ClientAliveInterval` and `ClientAliveCountMax`. Specifically, looking at the source code, `ClientAliveCountMax` must be greater than zero in order to utilize the ability of SSH to drop idle connections. If connections are allowed to stay open indefinitely, this can potentially be used as a DDOS attack or simple resource exhaustion could occur over unreliable networks.

The example set here is a 45 second timeout. Consult your site policy for network timeouts and apply as appropriate.

#### Audit

Run the following command and verify `ClientAliveInterval` and `ClientAliveCountMax` are greater than zero:

```
# sshd -T | grep -Pi -- '(clientaliveinterval|clientalivecountmax)'
```

Example Output:

```
clientaliveinterval 15
clientalivecountmax 3
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -Pi -- '(clientaliveinterval|clientalivecountmax)'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain).

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `ClientAliveInterval` and `ClientAliveCountMax` parameters above any `Include` and `Match` entries according to site policy. Example:

```
ClientAliveInterval 15
ClientAliveCountMax 3
```

**Note:** First occurrence of a option takes precedence, Match set statements withstanding. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location.

#### Default Value

ClientAliveInterval 0

ClientAliveCountMax 3

#### References

1. SSHD_CONFIG(5)

2. SSHD(8)

3. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### Additional Information

https://bugzilla.redhat.com/show_bug.cgi?id=1873547

https://github.com/openssh/openssh-portable/blob/V_8_9/serverloop.c#L137

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003 TA0001 M1026

<a id="rec-5-1-9"></a>

### 5.1.9 Ensure sshd DisableForwarding is enabled (Automated)

*PDF pages 829-831*

> **Derived for automation** (not CIS text): sshd disableforwarding=yes

#### Profile Applicability

- Level 1 - Workstation

- Level 2 - Server

#### Description

The `DisableForwarding` parameter disables all forwarding features, including X11, ssh-agent(1), TCP and StreamLocal. This option overrides all other forwarding-related options and may simplify restricted configurations.

- X11Forwarding provides the ability to tunnel X11 traffic through the connection to enable remote graphic connections.

- ssh-agent is a program to hold private keys used for public key authentication. Through use of environment variables the agent can be located and automatically used for authentication when logging in to other machines using ssh.

- SSH port forwarding is a mechanism in SSH for tunneling application ports from the client to the server, or servers to clients. It can be used for adding encryption to legacy applications, going through firewalls, and some system administrators and IT professionals use it for opening backdoors into the internal network from their home machines.

#### Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.

anyone with root privilege on the the intermediate server can make free use of ssh-agent to authenticate them to other servers

Leaving port forwarding enabled can expose the organization to security risks and backdoors. SSH connections are protected with strong encryption. This makes their contents invisible to most deployed network monitoring and traffic filtering solutions. This invisibility carries considerable risk potential if it is used for malicious purposes such as data exfiltration. Cybercriminals or malware could exploit SSH to hide their unauthorized communications, or to exfiltrate stolen data from the target network.

#### Impact

SSH tunnels are widely used in many corporate environments. In some environments the applications themselves may have very limited native support for security. By utilizing tunneling, compliance with SOX, HIPAA, PCI-DSS, and other standards can be achieved without having to modify the applications.

#### Audit

Run the following command to verify `DisableForwarding` is set to `yes`:

```
# sshd -T | grep -i disableforwarding

disableforwarding yes
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `DisableForwarding` parameter to `yes` above any `Include` entry as follows:

```
DisableForwarding yes
```

**Note:** First occurrence of a option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location.

#### References

1. sshd_config(5)

2. SSHD(8)

3. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1210, T1210.000 TA0008 M1042

<a id="rec-5-1-10"></a>

### 5.1.10 Ensure sshd GSSAPIAuthentication is disabled (Automated)

*PDF pages 832-834*

> **Derived for automation** (not CIS text): sshd gssapiauthentication=no; STIG RHEL-08-010522

#### Profile Applicability

- Level 1 - Workstation

- Level 2 - Server

- STIG

#### Description

The `GSSAPIAuthentication` parameter specifies whether user authentication based on GSSAPI is allowed

#### Rationale

Allowing GSSAPI authentication through SSH exposes the system's GSSAPI to remote hosts, and should be disabled to reduce the attack surface of the system

#### Audit

Run the following command to verify `GSSAPIAuthentication` is set to `no`:

```
# sshd -T | grep gssapiauthentication

gssapiauthentication no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep gssapiauthentication
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `GSSAPIAuthentication` parameter to `no` above any `Include` and `Match` entries as follows:

```
GSSAPIAuthentication no
```

**Note:** First occurrence of an option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### Default Value

GSSAPIAuthentication no

#### References

1. SSHD_CONFIG(5)

2. SSHD(8)

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-244528
Rule ID: SV-244528r952106
STIG ID: RHEL-08-010522
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0001 M1042

<a id="rec-5-1-11"></a>

### 5.1.11 Ensure sshd HostbasedAuthentication is disabled (Automated)

*PDF pages 835-836*

> **Derived for automation** (not CIS text): sshd hostbasedauthentication=no

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `HostbasedAuthentication` parameter specifies if authentication is allowed through trusted hosts via the user of `.rhosts`, or `/etc/hosts.equiv`, along with successful public key client host authentication.

#### Rationale

Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, disabling the ability to use `.rhosts` files in SSH provides an additional layer of protection.

#### Audit

Run the following command to verify `HostbasedAuthentication` is set to `no`:

```
# sshd -T | grep hostbasedauthentication

hostbasedauthentication no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep hostbasedauthentication
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `HostbasedAuthentication` parameter to `no` above any `Include` and `Match` entries as follows:

```
HostbasedAuthentication no
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### Default Value

HostbasedAuthentication no

#### References

1. SSHD_CONFIG(5)

2. SSHD(8)

3. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0001 M1042

<a id="rec-5-1-12"></a>

### 5.1.12 Ensure sshd IgnoreRhosts is enabled (Automated)

*PDF pages 837-838*

> **Derived for automation** (not CIS text): sshd ignorerhosts=yes

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `IgnoreRhosts` parameter specifies that `.rhosts` and `.shosts` files will not be used in `RhostsRSAAuthentication` or `HostbasedAuthentication`.

#### Rationale

Setting this parameter forces users to enter a password when authenticating with SSH.

#### Audit

Run the following command to verify `IgnoreRhosts` is set to `yes`:

```
# sshd -T | grep ignorerhosts

ignorerhosts yes
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep ignorerhosts
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `IgnoreRhosts` parameter to `yes` above any `Include` and `Match` entries as follows:

```
IgnoreRhosts yes
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### Default Value

IgnoreRhosts yes

#### References

1. SSHD_CONFIG(5)

2. SSHD(8)

3. NIST SP 800-53 Rev. 5: CM-1,CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0001 M1027

<a id="rec-5-1-13"></a>

### 5.1.13 Ensure sshd KexAlgorithms is configured (Automated)

*PDF pages 839-842*

> **Derived for automation** (not CIS text): systemctl reload: sshd; sshd kexalgorithms=-diffie-hellman-group1-sha1,diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Key exchange is any method in cryptography by which cryptographic keys are exchanged between two parties, allowing use of a cryptographic algorithm. If the sender and receiver wish to exchange encrypted messages, each must be equipped to encrypt messages to be sent and decrypt messages received

**Notes:**

- Kex algorithms have a higher preference the earlier they appear in the list

- Some organizations may have stricter requirements for approved Key exchange algorithms

- Ensure that Key exchange algorithms used are in compliance with site policy

- The only Key Exchange Algorithms currently FIPS 140 approved are: `o` ecdh-sha2-nistp256 `o` ecdh-sha2-nistp384 `o` ecdh-sha2-nistp521 `o` diffie-hellman-group-exchange-sha256 `o` diffie-hellman-group16-sha512 `o` diffie-hellman-group18-sha512 `o` diffie-hellman-group14-sha256

#### Rationale

Key exchange methods that are considered weak should be removed. A key exchange method may be weak because too few bits are used, or the hashing algorithm is considered too weak. Using weak algorithms could expose connections to man-in-the-middle attacks

#### Audit

Run the following command to verify none of the "weak" Key Exchange algorithms are being used:

```
# sshd -T | grep -Pi -- 'kexalgorithms\h+([^#\n\r]+,)?(diffie-hellman-group1-sha1|diffie-hellman-group14-sha1|diffie-hellman-group-exchange-sha1)\b'

Nothing should be returned
```

The following are considered "weak" Key Exchange Algorithms, and should not be used:

```
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
```

#### Remediation

**Note:**

- First occurrence of an option takes precedence.

- Though key_exchange may be configured through the `KexAlgorithms` option in the `/etc/ssh/sshd_config` file, it is recommended that the key_exchange available to openSSH server are configured through system-wide-crypto-policy

- If the recommendations in the subsection "Configure system wide crypto policy" have been followed, this Audit should be in a passing state. Please review that section before following this Remediation Procedure

- By default, system-wide-crypto-policy is applied to the openSSH server. If the following defaults don't exist due to modifications or upgrade from a earlier release, the system-wide-crypto-policy may not be included by the openSSH server. It is recommended that these defaults be restored, created, or the line `Include /etc/crypto-policies/back-ends/opensshserver.config` be added before any lines containing the `KexAlgorithms` argument.

- Defaults: `o` The file `/etc/ssh/sshd_config` includes the line: `Include` `/etc/ssh/sshd_config.d/*.conf`. This line must appear before any lines containing the `KexAlgorithms` argument `o` This directory `/etc/ssh/sshd_config.d/` includes a file `/etc/ssh/sshd_config.d/50-redhat.conf` `o` The file `/etc/ssh/sshd_config.d/50-redhat.conf` includes the line `Include /etc/crypto-policies/back-ends/opensshserver.config` `o` The file `/etc/crypto-policies/back-ends/opensshserver.config` is generated by system-wide-crypto-policy Follow the Remediation Procedure in "Ensure system wide crypto policy disables sha1 hash and signature support" **This is and excerpt of the Remediation Procedure from "Ensure system wide** **crypto policy disables sha1 hash and signature support":**

Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify the following lines:

```
hash = -SHA1
sign = -*-SHA1
sha1_in_certs = 0
```

Example:

```
# printf '%s\n' "# This is a subpolicy dropping the SHA1 hash and signature support" "hash = -SHA1" "sign = -*-SHA1" "sha1_in_certs = 0" >> /etc/crypto-policies/policies/modules/NO-SHA1.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
# update-crypto-policies --set DEFAULT:NO-SHA1:NO-WEAKMAC:NO-SSHCBC:NO-SSHCHACHA20:NO-SSHETM:NO-SSHWEAKCIPHERS
```

Run the following command to reload the openSSH server to make your cryptographic settings effective:

```
# systemctl reload-or-restart sshd
```

**- OR -** If system-wide-crypto-policy is not being used to configure available KexAlgorithms (**This is not recommended**) Edit the `/etc/ssh/sshd_config` file and add/modify the `KexAlgorithms` line to contain a comma separated list of the site unapproved (weak) KexAlgorithms preceded with a `-` above any `Include` entries: Example:

```
KexAlgorithms -diffie-hellman-group1-sha1,diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1
```

#### Default Value

KexAlgorithms sntrup761x25519-sha512@openssh.com,curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group14-sha256

#### References

1. https://ubuntu.com/server/docs/openssh-crypto-configuration

2. NIST SP 800-53 Rev. 5: SC-8

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

The supported algorithms are:

```
curve25519-sha256
curve25519-sha256@libssh.org
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group14-sha256
diffie-hellman-group16-sha512
diffie-hellman-group18-sha512
diffie-hellman-group-exchange-sha1
diffie-hellman-group-exchange-sha256
ecdh-sha2-nistp256
ecdh-sha2-nistp384
ecdh-sha2-nistp521
sntrup4591761x25519-sha512@tinyssh.org
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1040, T1040.000, T1557, T1557.000 TA0006 M1041

<a id="rec-5-1-14"></a>

### 5.1.14 Ensure sshd LoginGraceTime is configured (Automated)

*PDF pages 843-844*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `LoginGraceTime` parameter specifies the time allowed for successful authentication to the SSH server. The longer the Grace period is the more open unauthenticated connections can exist. Like other session controls in this session the Grace Period should be limited to appropriate organizational limits to ensure the service is available for needed access.

#### Rationale

Setting the `LoginGraceTime` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. It will also limit the number of concurrent unauthenticated connections While the recommended setting is 60 seconds (1 Minute), set the number based on site policy.

#### Audit

Run the following command and verify that output `LoginGraceTime` is between `1` and `60` seconds:

```
# sshd -T | grep logingracetime

logingracetime 60
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `LoginGraceTime` parameter to `60` seconds or less above any `Include` entry as follows:

```
LoginGraceTime 60
```

**Note:** First occurrence of a option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location.

#### Default Value

LoginGraceTime 120

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-6

3. SSHD(8)

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1110, T1110.001, T1110.003, T1110.004 TA0006 M1036

<a id="rec-5-1-15"></a>

### 5.1.15 Ensure sshd LogLevel is configured (Automated)

*PDF pages 845-846*

> **Derived for automation** (not CIS text): sshd loglevel=VERBOSE\|INFO

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

SSH provides several logging levels with varying amounts of verbosity. The `DEBUG` options are specifically not recommended other than strictly for debugging SSH communications. These levels provide so much data that it is difficult to identify important security information, and may violate the privacy of users.

#### Rationale

The `INFO` level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field.

The `VERBOSE` level specifies that login and logout activity as well as the key fingerprint for any SSH key used for login will be logged. This information is important for SSH key management, especially in legacy environments.

#### Audit

Run the following command and verify that output matches `loglevel VERBOSE` or `loglevel INFO`:

```
# sshd -T | grep loglevel

loglevel VERBOSE
   - OR -
loglevel INFO
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep loglevel
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `LogLevel` parameter to `VERBOSE` or `INFO` above any `Include` and `Match` entries as follows:

```
LogLevel VERBOSE
   - OR -
LogLevel INFO
```

**Note:** First occurrence of an option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### Default Value

LogLevel INFO

#### References

1. https://www.ssh.com/ssh/sshd_config/

2. NIST SP 800-53 Rev. 5: AU-3, AU-12, SI-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.006 TA0005

<a id="rec-5-1-16"></a>

### 5.1.16 Ensure sshd MACs are configured (Automated)

*PDF pages 847-850*

> **Derived for automation** (not CIS text): systemctl reload: sshd; sshd macs=-hmac-md5,hmac-md5-96,hmac-ripemd160,hmac-sha1-96,umac-64@openssh.com,hmac-md5-etm@openssh.com,hmac-md5-96-etm@openssh.com,hmac-ripemd160-etm@openssh.com,hmac-sha1-96-etm@openssh.com,umac-64-etm@openssh.com,umac-128-etm@openssh.com

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This variable limits the types of MAC algorithms that SSH can use during communication.

**Notes:**

- Some organizations may have stricter requirements for approved MACs.

- Ensure that MACs used are in compliance with site policy.

- The only "strong" MACs currently FIPS 140 approved are: `o` HMAC-SHA1 `o` HMAC-SHA2-256 `o` HMAC-SHA2-384 `o` HMAC-SHA2-512

#### Rationale

MD5 and 96-bit MAC algorithms are considered weak and have been shown to increase exploitability in SSH downgrade attacks. Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the SSH tunnel and capture credentials and information.

#### Audit

Run the following command to verify none of the "weak" MACs are being used:

```
# sshd -T | grep -Pi -- 'macs\h+([^#\n\r]+,)?(hmac-md5|hmac-md5-96|hmac-ripemd160|hmac-sha1-96|umac-64@openssh\.com|hmac-md5-etm@openssh\.com|hmac-md5-96-etm@openssh\.com|hmac-ripemd160-etm@openssh\.com|hmac-sha1-96-etm@openssh\.com|umac-64-etm@openssh\.com|umac-128-etm@openssh\.com)\b'

Nothing should be returned
```

**Note:** Review `CVE-2023-48795` and verify the system has been patched. If the system has not been patched, review the use of the Encrypt Then Mac (etm) MACs. The following are considered "weak" MACs, and should not be used:

```
hmac-md5
hmac-md5-96
hmac-ripemd160
hmac-sha1-96
umac-64@openssh.com
hmac-md5-etm@openssh.com
hmac-md5-96-etm@openssh.com
hmac-ripemd160-etm@openssh.com
hmac-sha1-96-etm@openssh.com
umac-64-etm@openssh.com
umac-128-etm@openssh.com
```

#### Remediation

**Note:**

- First occurrence of an option takes precedence.

- Though MACs may be configured through the `MACs` option in the `/etc/ssh/sshd_config` file, it is recommended that the MACs available to openSSH server are configured through system-wide-crypto-policy

- If the recommendations in the subsection "Configure system wide crypto policy" have been followed, this Audit should be in a passing state. Please review that section before following this Remediation Procedure

- By default, system-wide-crypto-policy is applied to the openSSH server. If the following defaults don't exist due to modifications or upgrade from a earlier release, the system-wide-crypto-policy may not be included by the openSSH server. It is recommended that these defaults be restored, created, or the line `Include /etc/crypto-policies/back-ends/opensshserver.config` be added before any lines containing the `MACs` argument.

- Defaults: `o` The file `/etc/ssh/sshd_config` includes the line: `Include` `/etc/ssh/sshd_config.d/*.conf`. This line must appear before any lines containing the `MACs` argument `o` This directory `/etc/ssh/sshd_config.d/` includes a file `/etc/ssh/sshd_config.d/50-redhat.conf` `o` The file `/etc/ssh/sshd_config.d/50-redhat.conf` includes the line `Include /etc/crypto-policies/back-ends/opensshserver.config` `o` The file `/etc/crypto-policies/back-ends/opensshserver.config` is generated by system-wide-crypto-policy

**- IF -** `CVE-2023-48795` has not been reviewed and addressed, Recommendation "Ensure system wide crypto policy disables EtM for ssh" should be followed. Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify the the following line:

```
mac@SSH = -HMAC-MD5* -UMAC-64* -UMAC-128*
```

Example:

```
# printf '%s\n' "# This is a subpolicy to disable weak MACs" "# for the SSH protocol (libssh and OpenSSH)" "mac@SSH = -HMAC-MD5* -UMAC-64* -UMAC-128*" >> /etc/crypto-policies/policies/modules/NO-SSHWEAKMACS.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
# update-crypto-policies --set DEFAULT:NO-SHA1:NO-WEAKMAC:NO-SSHCBC:NO-SSHCHACHA20:NO-SSHETM:NO-SSHWEAKCIPHERS:NO-SSHWEAKMACS
```

Run the following command to reload the openSSH server to make your cryptographic settings effective:

```
# systemctl reload-or-restart sshd
```

**- OR -** If system-wide-crypto-policy is not being used to configure available ciphers (**This is not recommended**) Edit the `/etc/ssh/sshd_config` file and add/modify the `MACs` line to contain a comma separated list of the site unapproved (weak) MACs preceded with a `-` above any `Include` entries: Example:

```
MACs -hmac-md5,hmac-md5-96,hmac-ripemd160,hmac-sha1-96,umac-64@openssh.com,hmac-md5-etm@openssh.com,hmac-md5-96-etm@openssh.com,hmac-ripemd160-etm@openssh.com,hmac-sha1-96-etm@openssh.com,umac-64-etm@openssh.com,umac-128-etm@openssh.com
```

**- IF -** `CVE-2023-48795` has not been reviewed and addressed, the following `etm` MACs should be added to the exclude list: hmac-sha1-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com

#### Default Value

MACs umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

2. More information on SSH downgrade attacks can be found here: http://www.mitls.org/pages/attacks/SLOTH

3. SSHD_CONFIG(5)

4. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1040, T1040.000, T1557, T1557.000 TA0006 M1041

<a id="rec-5-1-17"></a>

### 5.1.17 Ensure sshd MaxAuthTries is configured (Automated)

*PDF pages 851-852*

> **Derived for automation** (not CIS text): sshd maxauthtries=4

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `MaxAuthTries` parameter specifies the maximum number of authentication attempts permitted per connection. When the login failure count reaches half the number, error messages will be written to the `syslog` file detailing the login failure.

#### Rationale

Setting the `MaxAuthTries` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. While the recommended setting is 4, set the number based on site policy.

#### Audit

Run the following command and verify that `MaxAuthTries` is `4` or less:

```
# sshd -T | grep maxauthtries

maxauthtries 4
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep maxauthtries
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxAuthTries` parameter to `4` or less above any `Include` and `Match` entries as follows:

```
MaxAuthTries 4
```

**Note:** First occurrence of an option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### Default Value

MaxAuthTries 6

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: AU-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1110, T1110.001, T1110.003 TA0006 M1036

<a id="rec-5-1-18"></a>

### 5.1.18 Ensure sshd MaxSessions is configured (Automated)

*PDF pages 853-854*

> **Derived for automation** (not CIS text): sshd maxsessions=10

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `MaxSessions` parameter specifies the maximum number of open sessions permitted from a given connection.

#### Rationale

To protect a system from denial of service due to a large number of concurrent sessions, use the rate limiting function of MaxSessions to protect availability of sshd logins and prevent overwhelming the daemon.

#### Audit

Run the following command and verify that `MaxSessions` is `10` or less:

```
# sshd -T | grep -i maxsessions

maxsessions 10
```

Run the following command and verify the output:

```
grep -Psi -- '^\h*MaxSessions\h+\"?(1[1-9]|[2-9][0-9]|[1-9][0-9][0-9]+)\b' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf

Nothing should be returned
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep maxsessions
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxSessions` parameter to `10` or less above any `Include` and `Match` entries as follows:

```
MaxSessions 10
```

**Note:** First occurrence of an option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### Default Value

MaxSessions 10

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1499, T1499.002 TA0040

<a id="rec-5-1-19"></a>

### 5.1.19 Ensure sshd MaxStartups is configured (Automated)

*PDF pages 855-856*

> **Derived for automation** (not CIS text): sshd maxstartups=10:30:60

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `MaxStartups` parameter specifies the maximum number of concurrent unauthenticated connections to the SSH daemon.

#### Rationale

To protect a system from denial of service due to a large number of pending authentication connection attempts, use the rate limiting function of MaxStartups to protect availability of sshd logins and prevent overwhelming the daemon.

#### Audit

Run the following command to verify `MaxStartups` is `10:30:60` or more restrictive:

```
# sshd -T | awk '$1 ~ /^\s*maxstartups/{split($2, a, ":");{if(a[1] > 10 || a[2] > 30 || a[3] > 60) print $0}}'
```

Nothing should be returned

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxStartups` parameter to `10:30:60` or more restrictive above any `Include` entries as follows:

```
MaxStartups 10:30:60
```

**Note:** First occurrence of a option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location.

#### Default Value

MaxStartups 10:30:100

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1499, T1499.002 TA0040

<a id="rec-5-1-20"></a>

### 5.1.20 Ensure sshd PermitEmptyPasswords is disabled (Automated)

*PDF pages 857-859*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd permitemptypasswords=no; STIG RHEL-08-020330

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

The `PermitEmptyPasswords` parameter specifies if the SSH server allows login to accounts with empty password strings.

#### Rationale

Disallowing remote shell access to accounts that have an empty password reduces the probability of unauthorized access to the system.

#### Audit

Run the following command to verify `PermitEmptyPasswords` is set to `no`:

```
# sshd -T | grep permitemptypasswords

permitemptypasswords no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep permitemptypasswords
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit `/etc/ssh/sshd_config` and set the `PermitEmptyPasswords` parameter to `no` above any `Include` and `Match` entries as follows:

```
PermitEmptyPasswords no
```

**Note:** First occurrence of an option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location. The SSH daemon must be restarted for the changes to take effect. To restart the SSH daemon, run the following command:

```
# systemctl reload-or-restart sshd.service
```

#### Default Value

PermitEmptyPasswords no

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Revision 5 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230380
Rule ID: SV-230380r951612
STIG ID: RHEL-08-020330
Severity: CAT I
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021 TA0008 M1042

<a id="rec-5-1-21"></a>

### 5.1.21 Ensure sshd PermitRootLogin is disabled (Automated)

*PDF pages 860-862*

> **Derived for automation** (not CIS text): sshd permitrootlogin=no; STIG RHEL-08-010550

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

The `PermitRootLogin` parameter specifies if the root user can log in using SSH. The default is `prohibit-password`.

#### Rationale

Disallowing `root` logins over SSH requires system admins to authenticate using their own individual account, then escalating to `root`. This limits opportunity for non-repudiation and provides a clear audit trail in the event of a security incident.

#### Audit

Run the following command to verify `PermitRootLogin` is set to `no`:

```
# sshd -T | grep permitrootlogin

permitrootlogin no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep permitrootlogin
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `PermitRootLogin` parameter to `no` above any `Include` and `Match` entries as follows:

```
PermitRootLogin no
```

**Note:** First occurrence of an option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### Default Value

PermitRootLogin without-password

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5:AC-6

3. NIST SP 800-53A :: IA-2 (5).2 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230296
Rule ID: SV-230296r951608
STIG ID: RHEL-08-010550
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021 TA0008 M1042

<a id="rec-5-1-22"></a>

### 5.1.22 Ensure sshd PermitUserEnvironment is disabled (Automated)

*PDF pages 863-864*

> **Derived for automation** (not CIS text): sshd permituserenvironment=no; STIG RHEL-08-010830

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

The `PermitUserEnvironment` option allows users to present environment options to the SSH daemon.

#### Rationale

Permitting users the ability to set environment variables through the SSH daemon could potentially allow users to bypass security controls (e.g. setting an execution path that has SSH executing trojan'd programs)

#### Audit

Run the following command to verify `PermitUserEnviroment` is set to `no`:

```
# sshd -T | grep permituserenvironment

permituserenvironment no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `PermitUserEnvironment` parameter to `no` above any `Include` entries as follows:

```
PermitUserEnvironment no
```

**Note:** First occurrence of an option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location.

#### Default Value

PermitUserEnvironment no

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1,CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

4. NIST SP 800-53A :: CM-6.1 (iv)

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230330
Rule ID: SV-230330r951610
STIG ID: RHEL-08-010830
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021 TA0008 M1042

<a id="rec-5-1-23"></a>

### 5.1.23 Ensure sshd UsePAM is enabled (Automated)

*PDF pages 865-866*

> **Derived for automation** (not CIS text): sshd usepam=yes

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `UsePAM` directive enables the Pluggable Authentication Module (PAM) interface. If set to `yes` this will enable PAM authentication using `ChallengeResponseAuthentication` and `PasswordAuthentication` directives in addition to PAM account and session module processing for all authentication types.

#### Rationale

When `usePAM` is set to `yes`, PAM runs through account and session types properly. This is important if you want to restrict access to services based off of IP, time or other factors of the account. Additionally, you can make sure users inherit certain environment variables on login or disallow access to the server

#### Audit

Run the following command to verify `UsePAM` is set to `yes`:

```
# sshd -T | grep -i usepam

usepam yes
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `UsePAM` parameter to `yes` above any `Include` entries as follows:

```
UsePAM yes
```

**Note:** First occurrence of an option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location.

#### Default Value

UsePAM yes

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021, T1021.004 TA0001 M1035

<a id="rec-5-1-24"></a>

### 5.1.24 Ensure sshd private key files have a passcode (Manual)

*PDF pages 867-868*

> **Derived for automation** (not CIS text): STIG RHEL-08-010100

#### Profile Applicability

- STIG

#### Description

A private key is a file that helps to enable secure connections through encryption.

#### Rationale

The operating system's certificate-based authentication must enforce authorized access to the corresponding private key.

If an unauthorized user obtains access to a private key without a passcode, that user would have unauthorized access to any system where the associated public key has been installed.

#### Audit

Verify the SSH private key files have a passcode. For each private key stored on the system, run the following command to verify the SSH private key files have a passcode:

```
# ssh-keygen -y -f </path/to/file>
```

verify the contents of the key are not displayed.

#### Remediation

Run the following command to create a new private and public key pair that utilizes a passcode:

```
# ssh-keygen -n <passphrase>
```

#### References

1. NIST SP 800-53 :: IA-5 (2)

2. NIST SP 800-53A :: IA-5 (2).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

Red Hat Enterprise Linux 8

```
Red Hat Enterprise Linux 8
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230230
RULE ID: SV-230230r627750
STIG ID: RHEL-08-010100
SEVERITY: CAT II
```

<a id="rec-5-1-25"></a>

### 5.1.25 Ensure sshd X11Forwarding is disabled (Automated)

*PDF pages 869-870*

> **Derived for automation** (not CIS text): sshd x11forwarding=no; STIG RHEL-08-040340

#### Profile Applicability

- STIG

#### Description

The X11Forwarding parameter provides the ability to tunnel X11 traffic through the connection to enable remote graphic connections.

#### Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.

#### Audit

Run the following command to verify `x11forwarding` is set to `no`:

```
# sshd -T | grep x11forwarding

x11forwarding no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep x11forwarding
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `X11Forwarding` parameter to `no` above any `Include` and `Match` entries as follows:

```
X11Forwarding no
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230555
Rule ID: SV-230555r951618
STIG ID: RHEL-08-040340
Severity: CAT II
```

<a id="rec-5-1-26"></a>

### 5.1.26 Ensure sshd ClientAliveInterval is configured (Automated)

*PDF pages 871-873*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd clientaliveinterval=600; STIG RHEL-08-010201

#### Profile Applicability

- STIG

#### Description

The SSH daemon must be configured with a timeout interval.

#### Rationale

Terminating an idle SSH session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle SSH session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, de-allocating associated TCP/IP address/port pairs at the operating system level and de-allocating networking assignments at the application level if multiple application sessions are using a single operating system-level network connection. This does not mean that the operating system terminates all sessions or network access; it only ends the inactive session and releases the resources associated with that session.

RHEL 8 operating systems utilize "/etc/ssh/sshd_config" for configurations of OpenSSH. Within the sshd_config the product of the values of "ClientAliveInterval" and "ClientAliveCountMax" are used to establish the inactivity threshold. The "ClientAliveInterval" is a timeout interval in seconds after which if no data has been received from the client, sshd will send a message through the encrypted channel to request a response from the client. The "ClientAliveCountMax" is the number of client alive messages that may be sent without sshd receiving any messages back from the client. If this threshold is met, sshd will disconnect the client. For more information on these settings and others, refer to the "sshd_config" man pages.

Satisfies: SRG-OS-000163-GPOS-00072, SRG-OS-000126-GPOS-00066, SRG-OS-000279-GPOS-00109

#### Audit

Run the following command to verify `ClientAliveInterval` is set to a value of `600` or less:

```
# sshd -T | grep clientalive

ClientAliveInterval 600
ClientAliveCountMax 0
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep clientalive
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `ClientAliveInterval` parameter to a value of `600` or less above any `Include` and `Match` entries as follows:

```
ClientAliveInterval 600
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location. In order for the changes to take effect, the SSH daemon must be restarted.

```
# systemctl reload-or-restart sshd.service
```

#### References

1. NIST SP 800-53 :: SC-10

2. NIST SP 800-53A :: SC-10.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244525
Rule ID: SV-244525r951596
STIG ID: RHEL-08-010201
Severity: CAT II
```

<a id="rec-5-1-27"></a>

### 5.1.27 Ensure sshd ClientAliveCountMax is configured (Automated)

*PDF pages 874-876*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd clientalivecountmax=1; STIG RHEL-08-010200

#### Profile Applicability

- STIG

#### Description

The operating system must be configured so that all network connections associated with SSH traffic terminate after becoming unresponsive.

#### Rationale

Terminating an unresponsive SSH session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle SSH session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, deallocating associated TCP/IP address/port pairs at the operating system level and deallocating networking assignments at the application level if multiple application sessions are using a single operating system-level network connection. This does not mean the operating system terminates all sessions or network access; it only ends the unresponsive session and releases the resources associated with that session.

RHEL 8 uses /etc/ssh/sshd_config for configurations of OpenSSH. Within the sshd_config, the product of the values of "ClientAliveInterval" and "ClientAliveCountMax" is used to establish the inactivity threshold. The "ClientAliveInterval" is a timeout interval in seconds after which if no data has been received from the client, sshd will send a message through the encrypted channel to request a response from the client. The "ClientAliveCountMax" is the number of client alive messages that may be sent without sshd receiving any messages back from the client. If this threshold is met, sshd will disconnect the client. For more information on these settings and others, refer to the sshd_config man pages.

Satisfies: SRG-OS-000163-GPOS-00072, SRG-OS-000126-GPOS-00066, SRG-OS-000279-GPOS-00109

#### Impact

In some cases this setting may cause termination of long-running scripts over SSH or remote automation tools which rely on SSH. In developing the local site policy, the requirements of such scripts should be considered and appropriate ServerAliveInterval and ClientAliveInterval settings should be calculated to insure operational continuity.

#### Audit

Run the following command to verify `ClientAliveCountMax` is set to `1`:

```
# sshd -T | grep clientalivecountmax

clientalivecountmax 1
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep clientalivecountmax
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `ClientAliveCountMax` parameter to `1` above any `Include` and `Match` entries as follows:

```
ClientAliveCountMax 1
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location. For the changes to take effect, the SSH daemon must be restarted:

```
# systemctl reload-or-restart sshd.service
```

#### Default Value

ClientAliveInterval 0

ClientAliveCountMax 3

#### References

1. https://man.openbsd.org/sshd_config

2. NIST SP 800-53 Revision 5 :: SC-10

3. NIST SP 800-53A :: SC-10.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230244
Rule ID: SV-230244r951594
STIG ID: RHEL-08-010200
Severity: CAT II
```

<a id="rec-5-1-28"></a>

### 5.1.28 Ensure the SSH server is configured to use only MACs employing FIPS 140-2-approved algorithms (Automated)

*PDF pages 877-879*

> **Derived for automation** (not CIS text): STIG RHEL-08-010290

#### Profile Applicability

- STIG

#### Description

The SSH server must be configured to use only Message Authentication Codes (MACs) employing FIPS 140-2 validated cryptographic hash algorithms.

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DoD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 8 operating systems incorporate system-wide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the /etc/sysconfig/sshd file. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/opensshserver.config file.

The system will attempt to use the first hash presented by the client that matches the server list. Listing the values "strongest to weakest" is a method to ensure the use of the strongest hash available to secure the SSH connection.

Satisfies: SRG-OS-000250-GPOS-00093, SRG-OS-000393-GPOS-00173, SRG-OS-000394-GPOS-00174, SRG-OS-000125-GPOS-00065

#### Audit

Verify the SSH server is configured to use only MACs employing FIPS 140-2-approved algorithms with the following command:

```
# grep -i macs /etc/crypto-policies/back-ends/opensshserver.config

-oMACS=hmac-sha2-512,hmac-sha2-256,hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com
```

If the MACs entries in the "opensshserver.config" file have any hashes other than "hmac-sha2-512" and "hmac-sha2-256", the order differs from the example above, they are missing, or commented out, this is a finding.

#### Remediation

Configure the SSH server to use only MACs employing FIPS 140-2-approved algorithms by updating the "/etc/crypto-policies/back-ends/opensshserver.config" file with the following line:

```
-oMACS=hmac-sha2-512,hmac-sha2-256,hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com
```

A reboot is required for the changes to take effect.

#### References

1. NIST SP 800-53 Revision 5 :: AC-17 (2)

2. NIST SP 800-53A :: AC-17 (2).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230251
Rule ID: SV-230251r917870
STIG ID: RHEL-08-010290
Severity: CAT II
```

<a id="rec-5-1-29"></a>

### 5.1.29 Ensure the SSH server is configured to use only ciphers employing FIPS 140-2-approved algorithms (Automated)

*PDF pages 880-881*

> **Derived for automation** (not CIS text): STIG RHEL-08-010291

#### Profile Applicability

- STIG

#### Description

The operating system must implement DoD-approved encryption to protect the confidentiality of SSH server connections.

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Remote access (e.g., RDP) is access to DoD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the secret key used to generate the hash.

RHEL 8 operating systems incorporate system-wide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the /etc/sysconfig/sshd file. The employed algorithms can be viewed in the /etc/crypto-policies/back-ends/opensshserver.config file.

The system will attempt to use the first hash presented by the client that matches the server list. Listing the values "strongest to weakest" is a method to ensure the use of the strongest hash available to secure the SSH connection.

Satisfies: SRG-OS-000250-GPOS-00093, SRG-OS-000393-GPOS-00173, SRG-OS-000394-GPOS-00174, SRG-OS-000125-GPOS-00065

#### Audit

Verify the SSH server is configured to use only ciphers employing FIPS 140-2-approved algorithms with the following command:

```
# grep -i ciphers /etc/crypto-policies/back-ends/opensshserver.config

CRYPTO_POLICY='-oCiphers=aes256-ctr,aes192-ctr,aes128-ctr,aes256-gcm@openssh.com,aes128-gcm@openssh.com'
```

If the cipher entries in the "opensshserver.config" file have any ciphers other than "aes256-ctr,aes192-ctr,aes128-ctr", the order differs from the example above, they are missing, or commented out, this is a finding.

#### Remediation

Configure the RHEL 8 SSH server to use only ciphers employing FIPS 140-2-approved algorithms by updating the "/etc/crypto-policies/back-ends/opensshserver.config" file with the following line:

```
-oCiphers=aes256-ctr,aes192-ctr,aes128-ctr,aes256-gcm@openssh.com,aes128-gcm@openssh.com
```

A reboot is required for the changes to take effect.

#### References

1. NIST SP 800-53 Revision 5 :: AC-17 (2)

2. NIST SP 800-53A :: AC-17 (2).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230252
Rule ID: SV-230252r917873
STIG ID: RHEL-08-010291
Severity: CAT II
```

<a id="rec-5-1-30"></a>

### 5.1.30 Ensure sshd is configured to use only FIPS-validated key exchange algorithms (Automated)

*PDF pages 882-883*

> **Derived for automation** (not CIS text): STIG RHEL-08-040342

#### Profile Applicability

- STIG

#### Description

SSH server should be configured to use only FIPS-validated key exchange algorithms.

#### Rationale

Without cryptographic integrity protections provided by FIPS-validated cryptographic algorithms, information can be viewed and altered by unauthorized users without detection.

RHEL 8 incorporates system-wide crypto policies by default. The SSH configuration file has no effect on the ciphers, MACs, or algorithms unless specifically defined in the `/etc/sysconfig/sshd file`. The employed algorithms can be viewed in the `/etc/crypto-policies/back-ends/opensshserver.config` file.

The system will attempt to use the first algorithm presented by the client that matches the server list. Listing the values "strongest to weakest" is a method to ensure the use of the strongest algorithm available to secure the SSH connection.

#### Audit

Run the following command to verify that the SSH server is configured to use only FIPS-validated key exchange algorithms:

```
# grep -i kexalgorithms /etc/crypto-policies/back-ends/opensshserver.config

CRYPTO_POLICY='-oKexAlgorithms=ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512'
```

If the entries following `KexAlgorithms` have any algorithms defined other than "ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512", appear in different order than shown, or are missing or commented out, this is a finding.

#### Remediation

Edit the `/etc/crypto-policies/back-ends/opensshserver.config` file and add/modify the `KexAlgorithms` to use only FIPS-validated key exchange algorithms:

```
-oKexAlgorithms=ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512
```

A reboot is required for the changes to take effect.

#### References

1. NIST SP 800-53 :: AC-17 (2)

2. NIST SP 800-53A :: AC-17 (2).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-255924
Rule ID: SV-255924r917888
STIG ID: RHEL-08-040342
Severity: CAT II
```

<a id="rec-5-1-31"></a>

### 5.1.31 Ensure the SSH server uses strong entropy (Automated)

*PDF pages 884-885*

> **Derived for automation** (not CIS text): STIG RHEL-08-010292

#### Profile Applicability

- STIG

#### Description

Administrators must ensure the SSH server uses strong entropy.

#### Rationale

The most important characteristic of a random number generator is its randomness, namely its ability to deliver random numbers that are impossible to predict. Entropy in computer security is associated with the unpredictability of a source of randomness. The random source with high entropy tends to achieve a uniform distribution of random values. Random number generators are one of the most important building blocks of cryptosystems.

The SSH implementation in RHEL 8 operating systems uses the OPENSSL library, which does not use high-entropy sources by default. By using the "SSH_USE_STRONG_RNG" environment variable the OPENSSL random generator is reseeded from "/dev/random". This setting is not recommended on computers without the hardware random generator because insufficient entropy causes the connection to be blocked until enough entropy is available.

#### Audit

Verify the operating system SSH server uses strong entropy with the following command: **Note:** If the operating system is RHEL versions 8.0 or 8.1, this requirement is not applicable.

```
# grep -i ssh_use_strong_rng /etc/sysconfig/sshd

SSH_USE_STRONG_RNG=32
```

If the "SSH_USE_STRONG_RNG" line does not equal "32", is commented out or missing, this is a finding.

#### Remediation

Configure the operating system SSH server to use strong entropy. Add or modify the following line in the "/etc/sysconfig/sshd" file.

```
SSH_USE_STRONG_RNG=32
```

The SSH service must be restarted for changes to take effect.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230253
Rule ID: SV-230253r627750
STIG ID: RHEL-08-010292
Severity: CAT III
```

<a id="rec-5-1-32"></a>

### 5.1.32 Ensure sshd StrictModes is enabled (Automated)

*PDF pages 886-887*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd strictmodes=yes; STIG RHEL-08-010500

#### Profile Applicability

- STIG

#### Description

The operating system's SSH daemon must perform strict mode checking of home directory configuration files.

#### Rationale

If other users have access to modify user-specific SSH configuration files, they may be able to log on to the system as another user.

#### Audit

Ensure the SSH daemon performs strict mode checking of home directory configuration files. Run the following command to verify `StrictModes` is set to `yes`:

```
# sshd -T | grep -i strictmodes

strictmodes yes
```

If "StrictModes" is set to "no", is missing, or the returned line is commented out, this is a finding.

#### Remediation

Configure SSH to perform strict mode checking of home directory configuration files. Edit the `/etc/ssh/sshd_config` file to set the `StrictModes` parameter to `yes` above any `Include` entry as follows:

```
StrictModes yes
```

**Note:** First occurrence of a option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location. The SSH daemon must be restarted for the changes to take effect. To restart the SSH daemon, run the following command:

```
# systemctl reload-or-restart sshd.service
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

Vul ID: V-230288
Rule ID: SV-230288r951600
STIG ID: RHEL-08-010500
Severity: CAT II
```

<a id="rec-5-1-33"></a>

### 5.1.33 Ensure sshd Banner is configured to display the Standard Mandatory DoD Notice and Consent Banner (Manual)

*PDF pages 888-892*

> **Derived for automation** (not CIS text): sshd banner=/etc/issue.net; STIG RHEL-08-010040

#### Profile Applicability

- STIG

#### Description

The `Banner` parameter specifies a file whose contents must be sent to the remote user before authentication is permitted. By default, no banner is displayed.

#### Rationale

Display of a standardized and approved use notification before granting access to the operating system ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users and are not required when such human interfaces do not exist.

The banner must be formatted in accordance with applicable DoD policy

Use the following verbiage for operating systems that can accommodate banners of 1300 characters:

```
You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

Use the following verbiage for operating systems that have severe limitations on the number of characters that can be displayed in the banner:

```
I've read & consent to terms in IS user agreem't.
```

Satisfies: SRG-OS-000023-GPOS-00006, SRG-OS-000228-GPOS-00088

#### Audit

Run the following command to verify `Banner` is set:

```
# sshd -T | grep -Pi -- '^banner\h+\/\H+'
```

Example:

```
banner /etc/issue.net
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -Pi -- '^banner\h+\/\H+'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain). Run the following command and verify that the contents or the file being called by the `Banner` argument match site policy:

```
# [ -e "$(sshd -T | awk '$1 == "banner" {print $2}')" ] && cat "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

Verify output is:

```
You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."
```

Run the following command and verify no results are returned:

```
# grep -Psi -- "(\\\v|\\\r|\\\m|\\\s|\b$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `Banner` parameter above any `Include` and `Match` entries as follows:

```
Banner /etc/issue.net
```

**Note:** First occurrence of a option takes precedence, Match set statements withstanding. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location. Edit the file being called by the `Banner` argument with the appropriate contents according to your site policy: Example:

```
# a_dod_banner=("You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only." "" "By using this IS (which includes any device attached to this IS), you consent to the following conditions:" "" "-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration" "testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and" "counterintelligence (CI) investigations." "" "-At any time, the USG may inspect and seize data stored on this IS." "" "-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search," "and may be disclosed or used for any USG-authorized purpose." "" "-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal" "benefit or privacy." "" "-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of" "the content of privileged communications, or work product, related to personal representation or services by attorneys," "psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User" "Agreement for details.")

# printf '%s\n' "${a_dod_banner[@]}" > "$(sshd -T | awk '$1 == "banner"
{print $2}')"
```

#### References

1. NIST SP 800-53 :: AC-8 a

2. NIST SP 800-53A :: AC-8.1 (ii)

#### Additional Information

Red Hat Enterprise Linux 8

```
Red Hat Enterprise Linux 8
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230225
RULE ID: SV-230225r951590
STIG ID: RHEL-08-010040
SEVERITY: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

TA0001, TA0007 M1035

<a id="rec-5-1-34"></a>

### 5.1.34 Ensure sshd IgnoreUserKnownHosts is enabled (Automated)

*PDF pages 893-894*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd ignoreuserknownhosts=yes; STIG RHEL-08-010520

#### Profile Applicability

- STIG

#### Description

The operating system's SSH daemon must not allow authentication using known host’s authentication.

#### Rationale

Configuring this setting for the SSH daemon provides additional assurance that remote logon via SSH will require a password, even in the event of misconfiguration elsewhere.

#### Audit

Verify the SSH daemon does not allow authentication using known host’s authentication. Run the following command to verify `IgnoreUserKnownHosts` is set to `yes`:

```
# sshd -T | grep ignoreuserknownhosts

ignoreuserknownhosts yes
```

If the value is returned as "no", the returned line is commented out, or no output is returned, this is a finding.

#### Remediation

Configure the SSH daemon to not allow authentication using known host’s authentication. Edit the `/etc/ssh/sshd_config` file to set the `IgnoreUserKnownHosts` parameter to `yes` above any `Include` entry as follows:

```
IgnoreUserKnownHosts yes
```

**Note:** First occurrence of a option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location. The SSH daemon must be restarted for the changes to take effect. To restart the SSH daemon, run the following command:

```
# systemctl reload-or-restart sshd.service
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230290
Rule ID: SV-230290r951602
STIG ID: RHEL-08-010520
Severity: CAT II
```

<a id="rec-5-1-35"></a>

### 5.1.35 Ensure sshd X11UseLocalhost is enabled (Automated)

*PDF pages 895-896*

> **Derived for automation** (not CIS text): sshd x11uselocalhost=yes; STIG RHEL-08-040341

#### Profile Applicability

- STIG

#### Description

The SSH daemon must prevent remote hosts from connecting to the proxy display.

#### Rationale

When X11 forwarding is enabled, there may be additional exposure to the server and client displays if the sshd proxy display is configured to listen on the wildcard address. By default, sshd binds the forwarding server to the loopback address and sets the hostname part of the DIPSLAY environment variable to localhost. This prevents remote hosts from connecting to the proxy display.

#### Audit

Verify the SSH daemon prevents remote hosts from connecting to the proxy display. Run the following command to verify `X11UseLocalhost` is set to `yes`:

```
# sshd -T | grep x11uselocalhost

x11uselocalhost yes
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep x11uselocalhost
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Configure the SSH daemon to prevent remote hosts from connecting to the proxy display. Edit the `/etc/ssh/sshd_config` file to set the `X11UseLocalhost` parameter to `yes` above any `Include` and `Match` entries as follows:

```
X11UseLocalhost yes
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location.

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

Vul ID: V-230556
Rule ID: SV-230556r951620
STIG ID: RHEL-08-040341
Severity: CAT II
```

<a id="rec-5-1-36"></a>

### 5.1.36 Ensure sshd KerberosAuthentication is disabled (Automated)

*PDF pages 897-898*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd kerberosauthentication=no; STIG RHEL-08-010521

#### Profile Applicability

- STIG

#### Description

The operating system's SSH daemon must not allow Kerberos authentication, except to fulfill documented and validated mission requirements.

#### Rationale

Configuring these settings for the SSH daemon provides additional assurance that remote logon via SSH will not use unused methods of authentication, even in the event of misconfiguration elsewhere.

#### Audit

Verify the SSH daemon does not allow Kerberos authentication. Run the following command to verify `KerberosAuthentication` is set to `no`:

```
# sshd -T | grep kerberosauthentication

kerberosauthentication no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep kerberosauthentication
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain) If the value is returned as `yes`, the returned line is commented out, no output is returned, or has not been documented with the ISSO, this is a finding.

#### Remediation

Configure the SSH daemon to not allow Kerberos authentication. Edit the `/etc/ssh/sshd_config` file to set the `KerberosAuthentication` parameter to `no` above any `Include` and `Match` entries as follows:

```
KerberosAuthentication no
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location. The SSH daemon must be restarted for the changes to take effect. To restart the SSH daemon, run the following command:

```
# systemctl reload-or-restart sshd.service
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230291
Rule ID: SV-230291r952105
STIG ID: RHEL-08-010521
Severity: CAT II
```

<a id="rec-5-1-37"></a>

### 5.1.37 Ensure sshd RekeyLimit is configured (Automated)

*PDF pages 899-901*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd rekeylimit=1G 1h; STIG RHEL-08-040161

#### Profile Applicability

- STIG

#### Description

The operating system must force a frequent session key renegotiation for SSH connections to the server.

`RekeyLimit` Specifies the maximum amount of data that may be transmitted before the session key is renegotiated, optionally followed a maximum amount of time that may pass before the session key is renegotiated. The first argument is specified in bytes and may have a suffix of `K`, `M`, or `G` to indicate Kilobytes, Megabytes, or Gigabytes, respectively. The default is between `1G` and `4G`, depending on the cipher. The optional second value is specified in seconds and may use any of the units documented in the `TIME FORMATS` section. The default value for `RekeyLimit` is default none, which means that rekeying is performed after the cipher's default amount of data has been sent or received and no time based rekeying is done.

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Session key regeneration limits the chances of a session key becoming compromised.

Satisfies: SRG-OS-000033-GPOS-00014, SRG-OS-000420-GPOS-00186, SRG-OS-000424-GPOS-00188

#### Audit

Verify the SSH server is configured to force frequent session key renegotiation. Run the following command to verify `RekeyLimit` is set:

```
# sshd -T | grep rekeylimit

rekeylimit 1G 1h
```

If `RekeyLimit` does not have a maximum data amount and maximum time defined, is missing or commented out, this is a finding.

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep rekeylimit
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Configure the system to force a frequent session key renegotiation for SSH connections to the server. Edit the `/etc/ssh/sshd_config` file to set the `RekeyLimit` parameter to `1G 1h` above any `Include` and `Match` entries as follows:

```
RekeyLimit 1G 1h
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. If `Include` locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in `Include` location. Restart the SSH daemon for the settings to take effect.

```
# systemctl reload-or-restart sshd.service
```

#### References

1. NIST SP 800-53 Revision 5 :: AC-17 (2)

2. NIST SP 800-53A :: AC-17 (2).1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024
Vul ID: V-230527
Rule ID: SV-230527r951616
STIG ID: RHEL-08-040161
Severity: CAT II
```

<a id="rec-5-1-38"></a>

### 5.1.38 Ensure sshd PrintLastLog is enabled (Automated)

*PDF pages 902-903*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd printlastlog=yes; STIG RHEL-08-020350

#### Profile Applicability

- STIG

#### Description

The operating system must display the date and time of the last successful account logon upon an SSH logon.

#### Rationale

Providing users with feedback on when account accesses via SSH last occurred facilitates user recognition and reporting of unauthorized account use.

#### Audit

Verify SSH provides users with feedback on when account accesses last occurred. Run the following command to verify `PrintLastLog` is set to `yes`:

```
# sshd -T | grep -i printlastlog

printlastlog yes
```

If the "PrintLastLog" keyword is set to "no", is missing, or is commented out, this is a finding.

#### Remediation

Configure SSH to provide users with feedback on when account accesses last occurred by setting the required configuration options in "/etc/pam.d/sshd" or in the "sshd_config" file used by the system ("/etc/ssh/sshd_config" will be used in the example) (this file may be named differently or be in a different location if using a version of SSH that is provided by a third-party vendor). Modify the "PrintLastLog" line in "/etc/ssh/sshd_config" to match the following:

```
PrintLastLog yes
```

Edit the `/etc/ssh/sshd_config` file to set the `PrintLastLog` parameter to `yes` above any `Include` entry as follows:

```
PrintLastLog yes
```

**Note:** First occurrence of a option takes precedence. If Include locations are enabled, used, and order of precedence is understood in your environment, the entry may be created in a file in Include location. The SSH service must be restarted for changes to "sshd_config" to take effect. Run the following command to restart the ssh daemon service:

```
# systemctl reload-or-restart sshd.service
```

#### References

1. NIST SP 800-53 Revision 5 :: AC-9

2. NIST SP 800-53A :: AC-9.1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230382
Rule ID: SV-230382r951614
STIG ID: RHEL-08-020350
Severity: CAT II
```

<a id="rec-5-1-39"></a>

### 5.1.39 Ensure SSH is loaded and active (Automated)

*PDF pages 904-905*

> **Derived for automation** (not CIS text): systemctl unmask: sshd.service; systemctl enable --now: sshd.service; STIG RHEL-08-040160

#### Profile Applicability

- STIG

#### Description

All networked systems must have and implement SSH to protect the confidentiality and integrity of transmitted and received information, as well as information during preparation for transmission.

#### Rationale

Without protection of the transmitted information, confidentiality and integrity may be compromised because unprotected communications can be intercepted and either read or altered.

This requirement applies to both internal and external networks and all types of information system components from which information can be transmitted (e.g., servers, mobile devices, notebook computers, printers, copiers, scanners, and facsimile machines). Communication paths outside the physical protection of a controlled boundary are exposed to the possibility of interception and modification.

Protecting the confidentiality and integrity of organizational information can be accomplished by physical means (e.g., employing physical distribution systems) or by logical means (e.g., employing cryptographic techniques). If physical means of protection are employed, then logical means (cryptography) do not have to be employed, and vice versa.

Satisfies: SRG-OS-000423-GPOS-00187, SRG-OS-000424-GPOS-00188, SRG-OS-000425-GPOS-00189, SRG-OS-000426-GPOS-00190

#### Audit

Run the following command to verify SSH is loaded and active:

```
# systemctl list-units | grep sshd.service

sshd.service   loaded active running   OpenSSH server daemon
```

If "sshd" does not show a status of "active" and "running", this is a finding.

#### Remediation

Run the following commands to unmask, enable, and start `sshd.service`:

```
# systemctl unmask sshd.service
# systemctl --now enable sshd.service
```

#### References

1. NIST SP 800-53 Revision 5 :: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230526
Rule ID: SV-230526r916422
STIG ID: RHEL-08-040160
Severity: CAT II
```

## 5.2 Configure privilege escalation

There are various tools which allows a permitted user to execute a command as the superuser or another user, as specified by the security policy.

**sudo**

https://www.sudo.ws/

The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

`sudo` supports a plug-in architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plug-ins to work seamlessly with the `sudo` front end. The default security policy is `sudoers`, which is configured via the file `/etc/sudoers` and any entries in `/etc/sudoers.d`.

**pkexec**

https://www.freedesktop.org/software/polkit/docs/0.105/pkexec.1.html

<a id="rec-5-2-1"></a>

### 5.2.1 Ensure sudo is installed (Automated)

*PDF pages 907-908*

> **Derived for automation** (not CIS text): packages install: sudo

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`sudo` allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

#### Rationale

`sudo` supports a plug-in architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plug-ins to work seamlessly with the `sudo` front end. The default security policy is `sudoers`, which is configured via the file `/etc/sudoers` and any entries in `/etc/sudoers.d`.

The security policy determines what privileges, if any, a user has to run `sudo`. The policy may require that users authenticate themselves with a password or another authentication mechanism. If authentication is required, `sudo` will exit if the user's password is not entered within a configurable time limit. This limit is policy-specific.

#### Audit

Verify that `sudo` is installed. Run the following command:

```
# dnf list sudo

Installed Packages
sudo.x86_64            <VERSION>        @anaconda
Available Packages
sudo.x86_64            <VERSION>        updates
```

#### Remediation

Run the following command to install sudo

```
# dnf install sudo
```

#### References

1. SUDO(8)

2. NIST SP 800-53 Rev. 5: AC-6(2), AC-6(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

<a id="rec-5-2-2"></a>

### 5.2.2 Ensure the sudoers file has the default include directory (Automated)

*PDF pages 909-910*

> **Derived for automation** (not CIS text): STIG RHEL-08-010379

#### Profile Applicability

- STIG

#### Description

The default "include" directory should be specified for the `/etc/sudoers` file. It allows adding separate sudo privilege files for specified users or groups, keeping the main sudoers file organized and reducing the risk of error.

#### Rationale

The `sudo` command allows authorized users to run programs (including shells) as other users, system users, and root. The `/etc/sudoers` file is used to configure authorized `sudo` users as well as the programs they are allowed to run. Some configuration options in the `/etc/sudoers` file allow configured users to run programs without re-authenticating. Use of these configuration options makes it easier for one compromised account to be used to compromise other accounts.

It is possible to include other sudoers files from within the sudoers file currently being parsed using the #include and #includedir directives. When `sudo` reaches this line it will suspend processing of the current file (`/etc/sudoers`) and switch to the specified file/directory. Once the end of the included file(s) is reached, the rest of `/etc/sudoers` will be processed. Files that are included may themselves include other files. A hard limit of 128 nested include files is enforced to prevent include file loops.

#### Impact

If the `include` and `includedir` directives are not present in the `/etc/sudoers` file, this requirement is not applicable.

#### Audit

Run the following command to verify that the `/etc/sudoers` file specifies only the default "include" directory:

```
# grep include /etc/sudoers

/etc/sudoers.d
```

If the results are not `/etc/sudoers.d` or additional files or directories are specified, this is a finding. Run the following command to ensure the system does not have nested "include" files or directories within the `/etc/sudoers.d` directory:

```
# grep -r include /etc/sudoers.d
```

Nothing should be returned.

#### Remediation

Edit the `/etc/sudoers` file to only include the `/etc/sudoers.d` directory with `visudo -``f <PATH TO FILE>` and add or modify the following line:

```
#includedir /etc/sudoers.d
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.6 Use of Dedicated Machines For All Administrative Tasks<br>Ensure administrators use a dedicated machine for all administrative tasks or tasks requiring administrative access. This machine will be segmented from the organization's primary network and not be allowed Internet access. This machine will not be used for reading e-mail, composing documents, or browsing the Internet. |  |  | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-251711
Rule ID: SV-251711r833385
STIG ID: RHEL-08-010379
Severity: CAT II
```

<a id="rec-5-2-3"></a>

### 5.2.3 Ensure sudo commands use pty (Automated)

*PDF pages 911-913*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`sudo` can be configured to run only from a pseudo terminal (`pseudo-pty`).

#### Rationale

Attackers can run a malicious program using `sudo` which would fork a background process that remains even when the main program has finished executing.

#### Impact

**WARNING:** Editing the `sudo` configuration incorrectly can cause `sudo` to stop functioning. Always use `visudo` to modify `sudo` configuration files.

#### Audit

Verify that `sudo` can only run other commands from a pseudo terminal. Run the following command to verify `Defaults use_pty` is set:

```
# grep -rPi -- '^\h*Defaults\h+([^#\n\r]+,\h*)?use_pty\b' /etc/sudoers*
```

Verify the output matches:

```
/etc/sudoers:Defaults use_pty
```

Run the follow command to to verify `Defaults !use_pty` is not set:

```
# grep -rPi -- '^\h*Defaults\h+([^#\n\r]+,\h*)?!use_pty\b' /etc/sudoers*
```

Nothing should be returned

#### Remediation

Edit the file `/etc/sudoers` with `visudo` or a file in `/etc/sudoers.d/` with `visudo -f` `<PATH TO FILE>` and add the following line:

```
Defaults use_pty
```

Edit the file `/etc/sudoers` with `visudo` and any files in `/etc/sudoers.d/` with `visudo` `-f <PATH TO FILE>` and remove any occurrence of `!use_pty`

**Note:**

- sudo will read each file in `/etc/sudoers.d`, skipping file names that end in `~` or contain a `.` character to avoid causing problems with package manager or editor temporary/backup files.

- Files are parsed in sorted lexical order. That is, `/etc/sudoers.d/01_first` will be parsed before `/etc/sudoers.d/10_second`.

- Be aware that because the sorting is lexical, not numeric, `/etc/sudoers.d/1_whoops` would be loaded after `/etc/sudoers.d/10_second`.

- Using a consistent number of leading zeroes in the file names can be used to avoid such problems.

#### References

1. SUDO(8)

2. VISUDO(8)

3. sudoers(5)

4. NIST SP 800-53 Rev. 5: AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.003, T1548, T1548.003 TA0001, TA0003 M1026, M1038

<a id="rec-5-2-4"></a>

### 5.2.4 Ensure sudo log file exists (Automated)

*PDF pages 914-916*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `Defaults logfile` entry sets the path to the sudo log file. Setting a path turns on logging to a file; negating this option turns it off. By default, sudo logs via syslog.

#### Rationale

Defining a dedicated log file for sudo simplifies auditing of sudo commands and creation of auditd rules for sudo.

#### Impact

**WARNING:** Editing the `sudo` configuration incorrectly can cause `sudo` to stop functioning. Always use `visudo` to modify `sudo` configuration files.

Creation of additional log files can cause disk space exhaustion if not correctly managed. You should configure `logrotate` to manage the sudo log in accordance with your local policy.

#### Audit

Run the following command to verify that sudo has a custom log file configured

```
# grep -rPsi "^\h*Defaults\h+([^#]+,\h*)?logfile\h*=\h*(\"|\')?\H+(\"|\')?(,\h*\H+\h*)*\h*(#.*)?$" /etc/sudoers*
```

Example output:

```
Defaults logfile="/var/log/sudo.log"
```

#### Remediation

Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo -f <PATH TO` `FILE>` and add the following line:

```
Defaults  logfile="<PATH TO CUSTOM LOG FILE>"
```

Example

```
Defaults logfile="/var/log/sudo.log"
```

**Notes:**

- sudo will read each file in `/etc/sudoers.d`, skipping file names that end in `~` or contain a `.` character to avoid causing problems with package manager or editor temporary/backup files.

- Files are parsed in sorted lexical order. That is, `/etc/sudoers.d/01_first` will be parsed before `/etc/sudoers.d/10_second`.

- Be aware that because the sorting is lexical, not numeric, `/etc/sudoers.d/1_whoops` would be loaded after `/etc/sudoers.d/10_second`.

- Using a consistent number of leading zeroes in the file names can be used to avoid such problems.

#### References

1. SUDO(8)

2. VISUDO(8)

3. sudoers(5)

4. NIST SP 800-53 Rev. 5: AU-3, AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

visudo edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.006 TA0004 M1026

<a id="rec-5-2-5"></a>

### 5.2.5 Ensure users must provide password for escalation (Automated)

*PDF pages 917-918*

> **Derived for automation** (not CIS text): STIG RHEL-08-010380

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

- STIG

#### Description

The operating system must be configured so that users must provide a password for privilege escalation.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.

Satisfies: SRG-OS-000373-GPOS-00156, SRG-OS-000373-GPOS-00157, SRG-OS-000373-GPOS-00158

#### Impact

This will prevent automated processes from being able to elevate privileges.

#### Audit

**Note:** If passwords are not being used for authentication, this is not applicable. Verify the operating system requires users to supply a password for privilege escalation. Check the configuration of the `/etc/sudoers` and `/etc/sudoers.d/*` files with the following command:

```
# grep -r "^[^#].*NOPASSWD" /etc/sudoers*
```

If any line is found refer to the remediation procedure below.

#### Remediation

Based on the outcome of the audit procedure, use `visudo -f <PATH TO FILE>` to edit the relevant sudoers file. Remove any line with occurrences of `NOPASSWD` tags in the file.

#### References

1. NIST SP 800-53 Rev. 5: AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230271
Rule ID: SV-230271r854026
STIG ID: RHEL-08-010380
Severity: CAT II
```

<a id="rec-5-2-6"></a>

### 5.2.6 Ensure the sudoers file restricts sudo access to authorized personnel (Automated)

*PDF pages 919-920*

> **Derived for automation** (not CIS text): STIG RHEL-08-010382

#### Profile Applicability

- STIG

#### Description

The operating system must restrict privilege elevation to authorized personnel.

#### Rationale

The sudo command allows a user to execute programs with elevated (administrator) privileges. It prompts the user for their password and confirms your request to execute a command by checking a file, called sudoers. If the "sudoers" file is not configured correctly, any user defined on the system can initiate privileged actions on the target system.

#### Audit

Verify the "sudoers" file restricts sudo access to authorized personnel:

```
# grep -iw 'ALL' /etc/sudoers /etc/sudoers.d/*
```

If the either of the following entries are returned, this is a finding:

```
ALL ALL=(ALL) ALL
ALL ALL=(ALL:ALL) ALL
```

#### Remediation

Remove the following entries from the sudoers file:

```
ALL ALL=(ALL) ALL
ALL ALL=(ALL:ALL) ALL
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-237641
Rule ID: SV-237641r646893
STIG ID: RHEL-08-010382
Severity: CAT II
```

<a id="rec-5-2-7"></a>

### 5.2.7 Ensure re-authentication for privilege escalation is not disabled globally (Automated)

*PDF pages 921-922*

> **Derived for automation** (not CIS text): STIG RHEL-08-010381

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

The operating system must be configured so that users must re-authenticate for privilege escalation.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.

#### Audit

Verify the operating system requires users to re-authenticate for privilege escalation. Check the configuration of the `/etc/sudoers` and `/etc/sudoers.d/*` files with the following command:

```
# grep -r "^[^#].*\!authenticate" /etc/sudoers*
```

If any line is found with a `!authenticate` tag, refer to the remediation procedure below.

#### Remediation

Configure the operating system to require users to reauthenticate for privilege escalation. Based on the outcome of the audit procedure, use `visudo -f <PATH TO FILE>` to edit the relevant sudoers file. Remove any occurrences of `!authenticate` tags in the file(s).

#### References

1. NIST SP 800-53 Rev. 5: AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230272
Rule ID: SV-230272r854027
STIG ID: RHEL-08-010381
Severity: CAT II
```

<a id="rec-5-2-8"></a>

### 5.2.8 Ensure the sudoers security policy is configured to use the invoking user's password for privilege escalation (Automated)

*PDF pages 923-924*

> **Derived for automation** (not CIS text): STIG RHEL-08-010383

#### Profile Applicability

- STIG

#### Description

The operating system must use the invoking user's password for privilege escalation when using "sudo".

#### Rationale

The sudoers security policy requires that users authenticate themselves before they can use sudo. When sudoers requires authentication, it validates the invoking user's credentials. If the rootpw, targetpw, or runaspw flags are defined and not disabled, by default the operating system will prompt the invoking user for the "root" user password.

For more information on each of the listed configurations, reference the sudoers(5) manual page.

#### Audit

Verify that the sudoers security policy is configured to use the invoking user's password for privilege escalation.

```
# grep -E '(!rootpw|!targetpw|!runaspw)' /etc/sudoers /etc/sudoers.d/* | grep -v '#'

/etc/sudoers:Defaults !targetpw
/etc/sudoers:Defaults !rootpw
/etc/sudoers:Defaults !runaspw
```

If no results are returned, this is a finding. If "Defaults !targetpw" is not defined, this is a finding. If "Defaults !rootpw" is not defined, this is a finding. If "Defaults !runaspw" is not defined, this is a finding.

#### Remediation

Define the following in the Defaults section of the `/etc/sudoers` file or a configuration file in the `/etc/sudoers.d/` directory:

```
Defaults !targetpw
Defaults !rootpw
Defaults !runaspw
```

Remove any configurations that conflict with the above from the following locations: `/etc/sudoers` `/etc/sudoers.d/`

#### References

1. NIST SP 800-53 Revision 5 :: AC-6 (5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 5.4 Deploy System Configuration Management Tools<br>Deploy system configuration management tools that will automatically enforce and redeploy configuration settings to systems at regularly scheduled intervals. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-237642
Rule ID: SV-237642r880727
STIG ID: RHEL-08-010383
Severity: CAT II
```

<a id="rec-5-2-9"></a>

### 5.2.9 Ensure sudo timestamp_timeout is configured (Automated)

*PDF pages 925-926*

> **Derived for automation** (not CIS text): STIG RHEL-08-010384

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

`sudo` caches used credentials for a default of 5 minutes. This is for ease of use when there are multiple administrative tasks to perform. The timeout can be modified to suit local security policies.

#### Rationale

Setting a timeout value reduces the window of opportunity for unauthorized privileged access to another user.

#### Audit

Ensure that the caching timeout is no more than 15 minutes. Example:

```
# grep -roP "timestamp_timeout=\K[0-9]*" /etc/sudoers*
```

If there is no `timestamp_timeout` configured in `/etc/sudoers*` then the default is 5 minutes. This default can be checked with:

```
# sudo -V | grep "Authentication timestamp timeout:"
```

**Note:** A value of `-1` means that the timeout is disabled. Depending on the configuration of the `timestamp_type`, this could mean for all terminals / processes of that user and not just that one single terminal session.

#### Remediation

If the currently configured timeout is larger than 15 minutes, edit the file listed in the audit section with `visudo -f <PATH TO FILE>` and modify the entry `timestamp_timeout=` to 15 minutes or less as per your site policy. The value is in minutes. This particular entry may appear on its own, or on the same line as `env_reset`. See the following two examples:

```
Defaults    env_reset, timestamp_timeout=15
Defaults    timestamp_timeout=15
Defaults    env_reset
```

#### References

1. https://www.sudo.ws/man/1.9.0/sudoers.man.html

2. NIST SP 800-53 Revision 4 :: IA-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-237643
Rule ID: SV-237643r861088
STIG ID: RHEL-08-010384
Severity: CAT II
```

<a id="rec-5-2-10"></a>

### 5.2.10 Ensure access to the su command is restricted (Automated)

*PDF pages 927-928*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `su` command allows a user to run a command or shell as another user. The program has been superseded by `sudo`, which allows for more granular control over privileged access. Normally, the `su` command can be executed by any user. By uncommenting the `pam_wheel.so` statement in `/etc/pam.d/su`, the `su` command will only allow users in a specific groups to execute `su`. This group should be empty to reinforce the use of `sudo` for privileged access.

#### Rationale

Restricting the use of `su` , and using `sudo` in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via `sudo` , whereas `su` can only record that a user executed the `su` program.

#### Audit

Run the following command and verify the output matches the line:

```
# grep -Pi '^\h*auth\h+(?:required|requisite)\h+pam_wheel\.so\h+(?:[^#\n\r]+\h+)?((?!\2)(use_uid\b|group=\H+\b))\h+(?:[^#\n\r]+\h+)?((?!\1)(use_uid\b|group=\H+\b))(\h+.*)?$' /etc/pam.d/su

auth required pam_wheel.so use_uid group=<group_name>
```

Run the following command and verify that the group specified in `<group_name>` contains no users:

```
# grep <group_name> /etc/group

<group_name>:x:<GID>:
```

There should be no users listed after the Group ID field.

#### Remediation

Create an empty group that will be specified for use of the `su` command. The group should be named according to site policy. Example:

```
# groupadd sugroup
```

Add the following line to the `/etc/pam.d/su` file, specifying the empty group:

```
auth required pam_wheel.so use_uid group=sugroup
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078 TA0005 M1026

<a id="rec-5-2-11"></a>

### 5.2.11 Ensure pam_succeed_if does not exist in /etc/pam.d/sudo (Automated)

*PDF pages 929-930*

> **Derived for automation** (not CIS text): STIG RHEL-08-010385

#### Profile Applicability

- STIG

#### Description

The operating system (OS) must not be configured to bypass password requirements for privilege escalation.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.

Satisfies: SRG-OS-000373-GPOS-00156, SRG-OS-000373-GPOS-00157, SRG-OS-000373-GPOS-00158

#### Audit

Verify the operating system is not be configured to bypass password requirements for privilege escalation. Check the configuration of the "/etc/pam.d/sudo" file with the following command:

```
# grep pam_succeed_if /etc/pam.d/sudo
```

If any occurrences of "pam_succeed_if" is returned from the command, this is a finding.

#### Remediation

Configure the operating system to require users to supply a password for privilege escalation. Check the configuration of the "/etc/ pam.d/sudo" file with the following command:

```
# vi /etc/pam.d/sudo
```

Remove any occurrences of "pam_succeed_if" in the file.

#### References

1. NIST SP 800-53 Revision 4 :: IA-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-251712
RULE ID: SV-251712r854083
STIG ID: RHEL-08-010385
SEVERITY: CAT II
```

