# CIS Amazon Linux 2023 Benchmark v2.0.0

[Back to index](../README.md)

## 5 Access Control

The Recommendations in this section provide guidance for controlling access to the system and for authenticating and authorizing users. They cover hardening the OpenSSH server, configuring privilege escalation, the Pluggable Authentication Modules (PAM) stack, and user account and environment defaults. Review the overview of each subsection for setting-specific guidance before applying its recommendations.

## 5.1 Configure SSH Server

The Recommendations in this subsection harden the OpenSSH server (sshd): protecting access to its configuration and host key files, ensuring strong cryptographic algorithms, and setting the authentication, session, and logging controls that reduce the risk of unauthorized remote access.

**Note:** The recommendations in this section only apply if SSH server is installed on the system. If remote access is not required the SSH server can be removed and this section skipped.

Secure Shell (SSH) is a secure, encrypted replacement for common login services such as `telnet`, `ftp`, `rlogin`, `rsh`, and `rcp`. It is strongly recommended that sites abandon older clear-text login protocols and use SSH to prevent session hijacking and sniffing of sensitive data off the network.

`sshd_config`:

- First occurrence of an option takes precedence.

- The default `Include` location is the `/etc/ssh/sshd_config.d` directory.

- The audits of the running configuration in this section are run in the context of the root user, the local host name, and the local host's IP address. If a `Match` block exists that matches one of these criteria, the output of the audit will be from the match block. The respective matched criteria should be replaced with a non-matching substitution. To audit a setting that may be governed by a `Match` block, re-run the audit supplying the relevant connection parameters, for example: `#` `sshd -T -C user=<user> | grep <keyword>`.

- Defaults:

- The file `/etc/ssh/sshd_config` includes the line: `Include` `/etc/ssh/sshd_config.d/*.conf`. This line must appear before any lines containing the `Ciphers`, `MACs`, or `KexAlgorithms` arguments

- This directory `/etc/ssh/sshd_config.d/` includes a file `/etc/ssh/sshd_config.d/50-redhat.conf`

- The file `/etc/ssh/sshd_config.d/50-redhat.conf` includes the line `Include /etc/crypto-policies/back-``ends/opensshserver.config`

- On Amazon Linux 2023, `50-redhat.conf` also sets `SyslogFacility` `AUTHPRIV`, `ChallengeResponseAuthentication no`, `GSSAPIAuthentication yes`, `GSSAPICleanupCredentials no`, `UsePAM yes`, `X11Forwarding yes`, and `PrintMotd no`. Because the first occurrence of an option takes precedence and the `Include` line is near the top of `/etc/ssh/sshd_config`, set these options above the `Include` line, or in a drop-in file that sorts before `50-redhat.conf` (for example `/etc/ssh/sshd_config.d/40-cis.conf`).

- `Ciphers`, `MACs`, and `KexAlgorithms`:

- Though these options may be configured through the `Ciphers`, `MACs`, and `KexAlgorithms` options in the `/etc/ssh/sshd_config` file, it is **highly** recommended that they are configured through system-wide crypto policy.

- If the recommendations in the subsection "Configure system wide crypto policy" have been followed, the audits should be in a passing state. Please review that section before following the Remediation Procedure for these Recommendations.

- By default, system-wide crypto policy is applied to the OpenSSH server. If the following defaults don't exist due to modifications or upgrade from an earlier release, the system-wide crypto policy may not be included by the OpenSSH server. It is recommended that these defaults be restored, created, or the line `Include /etc/crypto-policies/back-``ends/opensshserver.config` be added before any lines containing the `Ciphers`, `MACs`, or `KexAlgorithms` arguments.

- `Include`:

- Include the specified configuration file(s).

- Multiple pathnames may be specified and each pathname may contain glob(7) wildcards that will be expanded and processed in lexical order.

- Files without absolute paths are assumed to be in `/etc/ssh/`.

- An Include directive may appear inside a Match block to perform conditional inclusion.

- `Match`:

- Introduces a conditional block. If all of the criteria on the Match line are satisfied, the keywords on the following lines override those set in the global section of the config file, until either another Match line or the end of the file. If a keyword appears in multiple Match blocks that are satisfied, only the first instance of the keyword is applied.

- The arguments to Match are one or more criteria-pattern pairs or the single token All which matches all criteria. The available criteria are User, Group, Host, LocalAddress, LocalPort, RDomain, and Address.

- The match patterns may consist of single entries or comma-separated lists and may use the wildcard and negation operators described in the PATTERNS section of ssh_config(5).

- The patterns in an Address criteria may additionally contain addresses to match in CIDR address/masklen format, such as `192.0.2.0/24` or `2001:db8::/32`. Note that the mask length provided must be consistent with the address: it is an error to specify a mask length that is too long for the address or one with bits set in this host portion of the address. For example, `192.0.2.0/33` and `192.0.2.0/8`, respectively.

- Only a subset of keywords may be used on the lines following a Match keyword. Available keywords are available in the ssh_config man page.

- Once changes have been made to the `sshd` configuration, the `sshd.service` must be reloaded.

Command to re-load the SSH daemon configuration:

```
# systemctl reload-or-restart sshd.service
```

`sshd` command:

- `-T`: Extended test mode. Check the validity of the configuration file, output the effective configuration to stdout and then exit. Optionally, Match rules may be applied by specifying the connection parameters using one or more `-C` options.

- `-C`: connection_spec. Specify the connection parameters to use for the -T extended test mode. If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr`, `user`, `host`, `laddr`, `lport`, and `rdomain` and correspond to source address, user, resolved source host name, local address, local port number and routing domain respectively.

**FIPS mode note (Amazon Linux 2023):** If you enable FIPS mode on AL2023 (which activates the FIPS system-wide cryptographic policy and, for FIPS 140-3 validation, uses kernel 6.1), Ed25519 SSH user keys are not supported. An Amazon EC2 instance launched with an Ed25519 key pair can become inaccessible after FIPS mode is enabled; generate and use RSA keys instead for hosts that must operate in FIPS mode. See Enable FIPS Mode on AL2023 (https://docs.aws.amazon.com/linux/al2023/ug/fips-mode.html).

<a id="rec-5-1-1"></a>

### 5.1.1 Ensure access to /etc/ssh/sshd_config is configured (Automated)

*PDF pages 563-564*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config mode=u-x,og-rwx; /etc/ssh/sshd_config owner=root group=root

#### Profile Applicability

- Level 1 - Server

#### Description

The file `/etc/ssh/sshd_config`, and files ending in `.conf` in the `/etc/ssh/sshd_config.d` directory, contain configuration specifications for `sshd`.

#### Rationale

Configuration specifications for `sshd` need to be protected from unauthorized access by non-privileged users.

#### Impact

Restricting `/etc/ssh/sshd_config` and its drop-in `.conf` files to mode `0600`, owner and group `root`, removes read access for non-root users and processes. Any configuration-management, monitoring, or user workflow that reads the SSH server configuration without elevated privileges will need to run with root privileges.

#### Audit

Run the following commands to verify that `/etc/ssh/sshd_config` and the `.conf` files in the `/etc/ssh/sshd_config.d` directory are mode `0600` or more restrictive and are owned by the user and group `root`.

Verify the main configuration file. Nothing should be returned:

```
# find /etc/ssh/sshd_config -maxdepth 0 \( -perm /177 -o ! -user root -o ! -group root \) 2>/dev/null
```

Verify the drop-in `.conf` files. Nothing should be returned:

```
# find /etc/ssh/sshd_config.d/ -type f -name '*.conf' \( -perm /177 -o ! -user root -o ! -group root \) 2>/dev/null
```

**Note:** Mode `0600` or more restrictive means the file grants no group or other access and no execute permission for the owner. If other locations are listed in an `Include` statement, the `.conf` files in those locations should also be checked.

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

**- IF -** other locations are listed in an `Include` statement, the access of the `*.conf` files in those locations should also be modified.

#### Default Value

`/etc/ssh/sshd_config` and `/etc/ssh/sshd_config.d/50-redhat.conf` are mode `0600`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-6 (1)

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-2"></a>

### 5.1.2 Ensure access to /etc/ssh/sshd_config.d/ directory is configured (Automated)

*PDF pages 565-567*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config.d/ owner=root group=root; /etc/ssh/sshd_config.d/ mode=0700

#### Profile Applicability

- Level 1 - Server

#### Description

`/etc/ssh/sshd_config.d/` is the default drop-in configuration directory for the OpenSSH server daemon (sshd). The line `Include` `/etc/ssh/sshd_config.d/*.conf` shipped in the default `/etc/ssh/sshd_config` causes every file in this directory ending in `.conf` to be processed as part of the effective server configuration, with first-occurrence-wins precedence over directives that follow the Include in the parent file.

This recommendation governs the directory itself: ownership of `/etc/ssh/sshd_config.d/`, and the mode bits applied to the directory inode. It complements the recommendation that governs the parent `/etc/ssh/sshd_config` file and the `.conf` drop-in files inside this directory, which does not constrain the directory entry itself.

More information about the OpenSSH server configuration is available in the "Configure SSH Server" section overview.

#### Rationale

A drop-in configuration directory with mode `0755` is world-readable and world-traversable. Any local user can therefore:

- Enumerate the per-host SSH server policy

- Read the contents of any `.conf` drop-in that itself is world-readable

- Reconnoitre for related artifacts: AllowGroups lists, ListenAddress restrictions, banner paths, alternative HostKey paths, and AuthorizedKeysFile overrides each reveal information useful to an attacker performing local reconnaissance prior to privilege escalation or lateral movement.

Configuration specifications for `sshd`, including the per-host overrides contained in this directory, need to be protected from unauthorized disclosure as well as unauthorized modification by non-privileged users. Restricting the directory to mode `0700`, owned by `root:root`, ensures that only the root user can list, traverse, or modify the directory, matching the protection already required for the parent `sshd_config` file and the `.conf` files inside the directory.

#### Impact

None on a default installation: Amazon Linux 2023 ships `/etc/ssh/sshd_config.d/` with mode `0700`, owned by `root:root`.

#### Audit

Run the following command to verify ownership and mode on `/etc/ssh/sshd_config.d/` are configured:

```
# find /etc/ssh/sshd_config.d/ -maxdepth 0 \( ! -user root -o ! -group root -o -perm /077 \)
```

Nothing should be returned.

**Note:** If the SSH server has been configured to read drop-in files from an `Include` location other than `/etc/ssh/sshd_config.d/`, the additional directory or directories listed by that `Include` statement should also be checked against the same criteria.

Example identification of additional Include locations:

```
# grep -Pi -- '^\h*Include\h+' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf
```

For each path returned, repeat the audit substituting the path for `/etc/ssh/sshd_config.d/` and adjusting `-maxdepth` if the path is a glob or contains a wildcard.

#### Remediation

Run the following commands to set ownership and mode on `/etc/ssh/sshd_config.d/`:

```
# chown root:root /etc/ssh/sshd_config.d/
# chmod 0700 /etc/ssh/sshd_config.d/
```

**Note:** If the SSH server reads drop-in files from an additional `Include` location, apply the same ownership and mode to each such directory.

No service reload is required: the directory mode does not affect the running `sshd` process, only future reads of the directory.

#### Default Value

`/etc/ssh/sshd_config.d/` is mode `0700`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-6 (1)

2. NIST CSF 2.0: PR.AA-05

3. SSHD_CONFIG(5)

4. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-3"></a>

### 5.1.3 Ensure access to SSH private host key files is configured (Automated)

*PDF pages 568-570*

#### Profile Applicability

- Level 1 - Server

#### Description

An SSH private key is one of two files used in SSH public key authentication. In this authentication method, the possession of the private key is proof of identity. Only a private key that corresponds to a public key will be able to authenticate successfully. The private keys need to be stored and handled carefully, and no copies of the private key should be distributed.

#### Rationale

If an unauthorized user obtains the private SSH host key file, the host could be impersonated.

#### Impact

sshd enforces the ownership and permissions of host private keys, so an incorrect combination can cause a key to be ignored, and if no usable host key remains, sshd will not start. Acceptable access is owner root with either group root and mode 0600 or more restrictive, or (where host-based authentication via `ssh-keysign` is used) group ssh_keys and mode 0640 or more restrictive; over-restricting a host-based-authentication key to `root:root 0600` will disable that authentication.

#### Audit

Verify that each SSH private host key file is owned by user root and is either:

- group-owned by root with mode 0600 or more restrictive, or

- group-owned by ssh_keys with mode 0640 or more restrictive (the ssh_keys group is used only where the distribution provides it, for host-based authentication).

Run the following script to list any private host key file that does not meet the above. Host key files are read from the running sshd configuration (so keys in non-default locations or with non-default names are included), and mode is tested with a permission bitmask (so more-restrictive modes also pass). Nothing should be returned:

```
#!/usr/bin/env bash
{
   l_ssh_group=""
   grep -Psiq -- '^\h*ID_LIKE="?([^#\n\r]+)?\bfedora\b' /etc/os-release 2>/dev/null && \
      grep -Psq -- '^ssh_keys\b' /etc/group 2>/dev/null && l_ssh_group="ssh_keys"
   while IFS= read -r l_file; do
      ssh-keygen -lf "$l_file" &>/dev/null || continue
      while IFS=: read -r l_mode l_owner l_group; do
         [ "$l_group" = "$l_ssh_group" ] && l_mask="0137" || l_mask="0177"
         if [ $(( l_mode & l_mask )) -gt 0 ] || [ "$l_owner" != "root" ] || \
            { [ "$l_group" != "$l_ssh_group" ] && [ "$l_group" != "root" ]; }; then
            printf '%s\n' "\"$l_file\": mode $l_mode owner $l_owner group $l_group"
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   done < <(sshd -T 2>/dev/null | awk '$1=="hostkey"{print $2}')
}
```

#### Remediation

Run the following script to set the owner and restrict permissions on each SSH private host key file from the running sshd configuration:

```
#!/usr/bin/env bash
{
   while IFS= read -r l_file; do
      ssh-keygen -lf "$l_file" &>/dev/null || continue
      chown root:root "$l_file"
      chmod u-x,go-rwx "$l_file"
   done < <(sshd -T 2>/dev/null | awk '$1=="hostkey"{print $2}')
}
```

**- OR -** where host-based authentication requires the ssh_keys group to read the host keys, set group ownership to ssh_keys with mode 0640 or more restrictive instead:

```
#!/usr/bin/env bash
{
   while IFS= read -r l_file; do
      ssh-keygen -lf "$l_file" &>/dev/null || continue
      chown root:ssh_keys "$l_file"
      chmod u-x,g-wx,o-rwx "$l_file"
   done < <(sshd -T 2>/dev/null | awk '$1=="hostkey"{print $2}')
}
```

#### Default Value

Private host keys are mode `0640`, owned by `root` with group `ssh_keys`.

#### References

1. NIST SP 800-53:rev5:IA-5 g

2. NIST CSF 2.0: PR.AA-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-4"></a>

### 5.1.4 Ensure access to SSH public host key files is configured (Automated)

*PDF pages 571-573*

#### Profile Applicability

- Level 1 - Server

#### Description

An SSH public key is one of two files used in SSH public key authentication. In this authentication method, a public key is a key that can be used for verifying digital signatures generated using a corresponding private key. Only a public key that corresponds to a private key will be able to authenticate successfully.

#### Rationale

If a public host key file is modified by an unauthorized user, the SSH service may be compromised.

#### Impact

Public host key files are intended to be readable; enforcing mode 0644, owner and group root, only removes excess write and execute permissions and does not affect normal SSH operation.

#### Audit

Verify that each SSH public host key file is owned by user root and group root, with mode 0644 or more restrictive.

Run the following script to list any public host key file that does not meet the above. Public host key files are the ".pub" of each host key in the running sshd configuration, and mode is tested with a permission bitmask (so more-restrictive modes also pass). Nothing should be returned:

```
#!/usr/bin/env bash
{
   l_ssh_group=""
   grep -Psiq -- '^\h*ID_LIKE="?([^#\n\r]+)?\bfedora\b' /etc/os-release 2>/dev/null && \
      grep -Psq -- '^ssh_keys\b' /etc/group 2>/dev/null && l_ssh_group="ssh_keys"
   while IFS= read -r l_key; do
      l_file="${l_key}.pub"
      ssh-keygen -lf "$l_file" &>/dev/null || continue
      while IFS=: read -r l_mode l_owner l_group; do
         if [ $(( l_mode & 0133 )) -gt 0 ] || [ "$l_owner" != "root" ] || \
            { [ "$l_group" != "$l_ssh_group" ] && [ "$l_group" != "root" ]; }; then
            printf '%s\n' "\"$l_file\": mode $l_mode owner $l_owner group $l_group"
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   done < <(sshd -T 2>/dev/null | awk '$1=="hostkey"{print $2}')
}
```

#### Remediation

Run the following script to set the owner, group, and restrict permissions on each SSH public host key file from the running sshd configuration:

```
#!/usr/bin/env bash
{
   while IFS= read -r l_key; do
      l_file="${l_key}.pub"
      [ -e "$l_file" ] || continue
      chown root:root "$l_file"
      chmod u-x,go-wx "$l_file"
   done < <(sshd -T 2>/dev/null | awk '$1=="hostkey"{print $2}')
}
```

#### Default Value

Public host keys are mode `0644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:IA-5 h

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-1-5"></a>

### 5.1.5 Ensure sshd Ciphers are configured (Automated)

*PDF pages 574-576*

> **Derived for automation** (not CIS text): systemctl reload: sshd

#### Profile Applicability

- Level 1 - Server

#### Description

Secure Shell (SSH) ciphers are encryption algorithms used by the SSH protocol to secure data transmitted between a client and a server. They protect the privacy and integrity of the connection, using symmetric encryption to encrypt data after a secure session is established. During connection setup, the client and server negotiate to select the strongest available cipher that both support, ensuring the connection is as secure as possible.

More information about the openSSH server configuration is available in the "Configure SSH Server" section overview.

#### Rationale

Weak ciphers that are used for authentication to the cryptographic module cannot be relied upon to provide confidentiality or integrity, and system data may be compromised.

#### Impact

A too restrictive list of ciphers can lead to the "no matching cipher found" error during an SSH connection. This error indicates that the SSH client and server are unable to agree on a common cipher to use for the secure communication. This typically occurs due to a mismatch in supported ciphers or when older, less secure ciphers are disabled on one side but still expected by the other.

#### Audit

Run the following script to list any weak ciphers that are enabled. Nothing should be returned:

```
#!/usr/bin/env bash
{
   a_weak=(3des-cbc blowfish-cbc cast128-cbc aes128-cbc aes192-cbc aes256-cbc arcfour arcfour128 arcfour256 rijndael-cbc@lysator.liu.se)
   l_offered="$(sshd -T | awk '$1=="ciphers"{print $2}' | tr ',' '\n')"
   for l_alg in "${a_weak[@]}"; do
      grep -Fxq -- "$l_alg" <<< "$l_offered" && printf '%s\n' "$l_alg"
   done
}
```

**Note:** (advisory, chacha20-poly1305 and CVE-2023-48795) The following command is an advisory check only and is not part of the pass/fail assessment above. It reports whether the chacha20-poly1305@openssh.com cipher is offered:

`# sshd -T 2>&1 | awk '($1=="ciphers" && $2~/chacha20-``poly1305@openssh\.com/){print}'`

On OpenSSH 9.6 and later the Terrapin attack (CVE-2023-48795) is mitigated by default through strict key exchange, so a returned line does not by itself indicate a weakness. On earlier OpenSSH releases, if a line is returned, review CVE-2023-48795 and verify the system has been patched, and consider excluding chacha20-poly1305 through the system-wide crypto policy. On Amazon Linux 2023, `openssh-server` 8.7p1 includes the backported strict key exchange fix for CVE-2023-48795 (see `rpm -q --``changelog openssh-server`).

#### Remediation

The ciphers available to the SSH server are governed by the system-wide crypto policy. Disable the weak ciphers by configuring the system-wide crypto policy as described in the "Configure system wide crypto policy" section.

**- IF -** `CVE-2023-48795` (Terrapin) has not been reviewed and addressed, chacha20-poly1305 should also be disabled through the system-wide crypto policy.

Once the crypto policy has been updated, reload the SSH daemon:

```
# systemctl reload-or-restart sshd
```

#### Default Value

`Ciphers aes256-gcm@openssh.com,chacha20-``poly1305@openssh.com,aes256-ctr,aes128-gcm@openssh.com,aes128-``ctr` (system-wide crypto policy `DEFAULT`)

#### References

1. NIST SP 800-53:rev5:SC-13 b

2. NIST CSF 2.0: PR.DS-02

3. https://nvd.nist.gov/vuln/detail/CVE-2019-1543

4. https://nvd.nist.gov/vuln/detail/CVE-2016-2183

5. https://nvd.nist.gov/vuln/detail/CVE-2008-5161

6. https://www.openssh.com/txt/cbc.adv

7. SSHD_CONFIG(5)

8. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

<a id="rec-5-1-6"></a>

### 5.1.6 Ensure sshd KexAlgorithms is configured (Automated)

*PDF pages 577-579*

> **Derived for automation** (not CIS text): systemctl reload: sshd

#### Profile Applicability

- Level 1 - Server

#### Description

Key exchange is any method in cryptography by which cryptographic keys are exchanged between two parties, allowing use of a cryptographic algorithm. If the sender and receiver wish to exchange encrypted messages, each must be equipped to encrypt messages to be sent and decrypt messages received.

**Note:**

- Kex algorithms have a higher preference the earlier they appear in the list.

- Some organizations may have stricter requirements for approved key exchange algorithms.

- Ensure that the key exchange algorithms used are in compliance with site policy.

- The only key exchange algorithms currently FIPS 140 approved are `ecdh-sha2-nistp256`, `ecdh-sha2-``nistp384`, `ecdh-sha2-nistp521`, `diffie-hellman-``group-exchange-sha256`, `diffie-hellman-``group16-sha512`, `diffie-hellman-group18-``sha512`, and `diffie-hellman-group14-sha256`.

#### Rationale

Key exchange methods that are considered weak should be removed. A key exchange method may be weak because too few bits are used, or the hashing algorithm is considered too weak. Using weak algorithms could expose connections to man-in-the-middle attacks.

#### Impact

A too restrictive list of key exchange algorithms can lead to a "no matching key exchange method found" error during connection establishment, when a client and the server share no common algorithm. Verify that peers required to connect to this host support at least one of the retained algorithms before applying.

#### Audit

Run the following script to list any weak key exchange algorithms that are enabled. Nothing should be returned:

```
#!/usr/bin/env bash
{
   a_weak=(diffie-hellman-group1-sha1 diffie-hellman-group14-sha1 diffie-hellman-group-exchange-sha1)
   l_offered="$(sshd -T | awk '$1=="kexalgorithms"{print $2}' | tr ',' '\n')"
   for l_alg in "${a_weak[@]}"; do
      grep -Fxq -- "$l_alg" <<< "$l_offered" && printf '%s\n' "$l_alg"
   done
}
```

The following are considered "weak" Key Exchange Algorithms, and should not be used:

```
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
```

#### Remediation

The key exchange algorithms available to the SSH server are governed by the system-wide crypto policy. The weak key exchange algorithms in scope are SHA1-based; disable them by disabling SHA1 hash and signature support in the system-wide crypto policy as described in the "Configure system wide crypto policy" section.

Once the crypto policy has been updated, reload the SSH daemon:

```
# systemctl reload-or-restart sshd
```

#### Default Value

`KexAlgorithms curve25519-sha256,curve25519-``sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-``sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-``hellman-group14-sha256,diffie-hellman-group16-sha512,diffie-``hellman-group18-sha512` (system-wide crypto policy `DEFAULT`)

#### References

1. NIST SP 800-53:rev5:SC-13 b

2. NIST CSF 2.0: PR.DS-02

3. SSHD(8)

4. SSHD_CONFIG(5)

5. https://ubuntu.com/server/docs/openssh-crypto-configuration

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

The key exchange algorithms supported by a given host depend on the installed OpenSSH version and the active system-wide crypto policy. Current OpenSSH releases on this platform support algorithms such as:

curve25519-sha256 curve25519-sha256@libssh.org ecdh-sha2-nistp256 ecdh-sha2-nistp384 ecdh-sha2-nistp521 diffie-hellman-group-exchange-sha256 diffie-hellman-group16-sha512 diffie-hellman-group18-sha512 diffie-hellman-group14-sha256 sntrup761x25519-sha512@openssh.com

Newer OpenSSH releases additionally support the post-quantum hybrid key exchange mlkem768x25519-sha256. Run "sshd -T | grep -i kexalgorithms" to view the algorithms active on the host.

<a id="rec-5-1-7"></a>

### 5.1.7 Ensure sshd MACs are configured (Automated)

*PDF pages 580-582*

> **Derived for automation** (not CIS text): systemctl reload: sshd

#### Profile Applicability

- Level 1 - Server

#### Description

This variable limits the types of MAC algorithms that SSH can use during communication.

**Note:**

- Some organizations may have stricter requirements for approved MACs.

- Ensure that the MACs used are in compliance with site policy.

- The only "strong" MACs currently FIPS 140 approved are HMAC-SHA1, HMAC-SHA2-256, HMAC-SHA2-384, and HMAC-SHA2-512.

#### Rationale

MD5-based, RIPEMD-160, 96-bit-truncated, and 64-bit (UMAC-64) MAC algorithms are considered weak and have been shown to increase exploitability in SSH downgrade attacks. Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the SSH tunnel and capture credentials and information.

#### Impact

A too restrictive list of MAC algorithms can lead to a "no matching MAC found" error during connection establishment, when a client and the server share no common algorithm. Verify that peers required to connect to this host support at least one of the retained MACs before applying.

#### Audit

Run the following script to list any weak MACs that are enabled. Nothing should be returned:

```
#!/usr/bin/env bash
{
   a_weak=(hmac-md5 hmac-md5-96 hmac-ripemd160 hmac-sha1-96 umac-64@openssh.com hmac-md5-etm@openssh.com hmac-md5-96-etm@openssh.com hmac-ripemd160-etm@openssh.com hmac-sha1-96-etm@openssh.com umac-64-etm@openssh.com)
   l_offered="$(sshd -T | awk '$1=="macs"{print $2}' | tr ',' '\n')"
   for l_alg in "${a_weak[@]}"; do
      grep -Fxq -- "$l_alg" <<< "$l_offered" && printf '%s\n' "$l_alg"
   done
}
```

**Note:** Review `CVE-2023-48795` and verify the system has been patched. If the system has not been patched, review the use of the Encrypt Then Mac (etm) MACs. On Amazon Linux 2023, `openssh-server` 8.7p1 includes the backported strict key exchange fix for CVE-2023-48795 (see `rpm -q --``changelog openssh-server`).

The following are considered "weak" MACs, and should not be used:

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
```

#### Remediation

The MAC algorithms available to the SSH server are governed by the system-wide crypto policy. Disable the weak MACs by configuring the system-wide crypto policy as described in the "Configure system wide crypto policy" section.

**- IF -** `CVE-2023-48795` (Terrapin) has not been reviewed and addressed, the Encrypt-then-MAC (EtM) MACs should also be disabled through the system-wide crypto policy.

Once the crypto policy has been updated, reload the SSH daemon:

```
# systemctl reload-or-restart sshd
```

#### Default Value

`MACs hmac-sha2-256-etm@openssh.com,hmac-sha1-``etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-512-``etm@openssh.com,hmac-sha2-256,hmac-sha1,umac-``128@openssh.com,hmac-sha2-512` (system-wide crypto policy `DEFAULT`)

#### References

1. NIST SP 800-53:rev5:SC-13 b

2. NIST CSF 2.0: PR.DS-02

3. More information on SSH downgrade attacks can be found here: http://www.mitls.org/pages/attacks/SLOTH

4. SSHD_CONFIG(5)

5. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

<a id="rec-5-1-8"></a>

### 5.1.8 Ensure sshd access is configured (Automated)

*PDF pages 583-585*

> **Derived for automation** (not CIS text): sshd allowusers=<userlist> allowgroups=<grouplist>

#### Profile Applicability

- Level 1 - Server

#### Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least one of the following options be leveraged:

- `AllowUsers`:

- The `AllowUsers` variable gives the system administrator the option of allowing specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host.

- `AllowGroups`:

- The `AllowGroups` variable gives the system administrator the option of allowing specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

- `DenyUsers`:

- The `DenyUsers` variable gives the system administrator the option of denying specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host.

- `DenyGroups`:

- The `DenyGroups` variable gives the system administrator the option of denying specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

#### Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.

#### Impact

Restricting SSH access to specific users or groups means accounts that are not on the allow list (or that appear on the deny list) can no longer log in over SSH. Ensure the allow/deny lists include every account that legitimately requires remote access before applying, or authorized administrators may be locked out.

#### Audit

Run the following command and verify the output:

```
# sshd -T | grep -Pi -- '^\h*(allow|deny)(users|groups)\h+\H+'
```

Verify that the output includes at least one of the following lines: `allowusers` `<userlist>`, `allowgroups <grouplist>`, `denyusers <userlist>`, or `denygroups <grouplist>`.

Review the list(s) to ensure included users and/or groups follow local site policy.

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set one or more of the parameters above any `Include` and `Match` set statements as follows:

```
AllowUsers <userlist>
AllowGroups <grouplist>
```

Set one or both of these parameters.

**Note:**

- **Be advised** that these options are "ANDed" together. If both `AllowUsers` and `AllowGroups` are set, connections will be limited to the list of users that are also a member of an allowed group. It is recommended that only one be set for clarity and ease of administration.

- It is easier to manage an allow list than a deny list: a new user or group that should be denied can easily be left out of a deny list.

#### Default Value

No `AllowUsers`, `AllowGroups`, `DenyUsers`, or `DenyGroups` option is set.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-9"></a>

### 5.1.9 Ensure sshd Banner is configured (Automated)

*PDF pages 586-587*

> **Derived for automation** (not CIS text): sshd banner=/etc/issue.net

#### Profile Applicability

- Level 1 - Server

#### Description

The `Banner` parameter specifies a file whose contents must be sent to the remote user before authentication is permitted. By default, no banner is displayed.

#### Rationale

Banners are used to warn connecting users of the particular site's policy regarding connection. Presenting a warning message prior to the normal user login may assist the prosecution of trespassers on the computer system.

#### Impact

Configuring a banner presents a pre-authentication notice to every user before login. Automated SSH clients, scripts, or monitoring that do not expect banner text should be verified to still operate correctly, and the banner content must be maintained in line with organizational policy.

#### Audit

Run the following command to verify `Banner` is set:

```
# sshd -T | grep -Pi -- '^banner\h+\/\H+'
```

Example:

```
banner /etc/issue.net
```

Run the following command and verify that the contents or the file being called by the `Banner` argument match site policy:

```
# [ -e "$(sshd -T | awk '$1 == "banner" {print $2}')" ] && cat "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

Run the following command and verify no results are returned:

```
# grep -Psi -- "(\\\v|\\\r|\\\m|\\\s|\b$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `Banner` parameter above any `Include` and `Match` entries as follows:

```
Banner /etc/issue.net
```

Edit the file being called by the `Banner` argument with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform`

Example:

```
# printf '%s\n' "Authorized users only. All activity may be monitored and reported." > "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

#### Default Value

`Banner none`: no banner is sent.

#### References

1. NIST SP 800-53:rev5:AC-8 a

2. NIST CSF 2.0: PR

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-10"></a>

### 5.1.10 Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured (Automated)

*PDF pages 588-590*

> **Derived for automation** (not CIS text): sshd clientaliveinterval=15 clientalivecountmax=3

#### Profile Applicability

- Level 1 - Server

#### Description

**Note:** To clarify, the two settings described below are only meant for idle connections from a protocol perspective and are not meant to check if the user is active or not. An idle user does not mean an idle connection. SSH does not and never had, intentionally, the capability to drop idle users. In SSH versions before `8.2p1` there was a bug that caused these values to behave in such a manner that they were abused to disconnect idle users. This bug has been resolved in `8.2p1` and thus it can no longer be abused to disconnect idle users.

The two options `ClientAliveInterval` and `ClientAliveCountMax` control the timeout of SSH sessions. Taken directly from `man 5 sshd_config`:

- `ClientAliveInterval` Sets a timeout interval in seconds after which if no data has been received from the client, sshd(8) will send a message through the encrypted channel to request a response from the client. The default is 0, indicating that these messages will not be sent to the client.

- `ClientAliveCountMax` Sets the number of client alive messages which may be sent without sshd(8) receiving any messages back from the client. If this threshold is reached while client alive messages are being sent, sshd will disconnect the client, terminating the session. It is important to note that the use of client alive messages is very different from TCPKeepAlive. The client alive messages are sent through the encrypted channel and therefore will not be spoofable. The TCP keepalive option enabled by TCPKeepAlive is spoofable. The client alive mechanism is valuable when the client or server depend on knowing when a connection has become unresponsive.

The default value is 3. If ClientAliveInterval is set to 15, and ClientAliveCountMax is left at the default, unresponsive SSH clients will be disconnected after approximately 45 seconds. Setting a zero ClientAliveCountMax disables connection termination.

#### Rationale

In order to prevent resource exhaustion, appropriate values should be set for both `ClientAliveInterval` and `ClientAliveCountMax`. Specifically, looking at the source code, `ClientAliveCountMax` must be greater than zero in order to utilize the ability of SSH to drop idle connections. If connections are allowed to stay open indefinitely, this can potentially be used as a DDOS attack or simple resource exhaustion could occur over unreliable networks.

The example set here is a 45 second timeout. Consult your site policy for network timeouts and apply as appropriate.

#### Impact

With ClientAliveInterval and ClientAliveCountMax configured, connections that stop responding at the protocol level are disconnected after the configured interval. Long-running but idle interactive sessions, or sessions over unreliable links, may be terminated and need to be re-established; set the values in line with site policy.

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

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `ClientAliveInterval` and `ClientAliveCountMax` parameters above any `Include` and `Match` entries according to site policy.

Example:

```
ClientAliveInterval 15
ClientAliveCountMax 3
```

#### Default Value

`ClientAliveInterval 0` and `ClientAliveCountMax 3`

#### References

1. NIST SP 800-53:rev5:SC-10

2. NIST CSF 2.0: PR.IR-04

3. SSHD_CONFIG(5)

4. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

https://bugzilla.redhat.com/show_bug.cgi?id=1873547

https://github.com/openssh/openssh-portable/blob/V_8_9/serverloop.c#L137

<a id="rec-5-1-11"></a>

### 5.1.11 Ensure sshd DisableForwarding is enabled (Automated)

*PDF pages 591-592*

> **Derived for automation** (not CIS text): sshd disableforwarding=yes

#### Profile Applicability

- Level 2 - Server

#### Description

The `DisableForwarding` parameter disables all forwarding features, including X11, ssh-agent(1), TCP and StreamLocal. This option overrides all other forwarding-related options and may simplify restricted configurations.

- X11Forwarding provides the ability to tunnel X11 traffic through the connection to enable remote graphic connections.

- ssh-agent is a program to hold private keys used for public key authentication. Through use of environment variables the agent can be located and automatically used for authentication when logging in to other machines using ssh.

- SSH port forwarding is a mechanism in SSH for tunneling application ports from the client to the server, or servers to clients. It can be used for adding encryption to legacy applications, going through firewalls, and some system administrators and IT professionals use it for opening backdoors into the internal network from their home machines.

#### Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.

Anyone with root privilege on the intermediate server can make free use of ssh-agent to authenticate as the user to other servers.

Leaving port forwarding enabled can expose the organization to security risks and backdoors. SSH connections are protected with strong encryption. This makes their contents invisible to most deployed network monitoring and traffic filtering solutions. This invisibility carries considerable risk potential if it is used for malicious purposes such as data exfiltration. Cybercriminals or malware could exploit SSH to hide their unauthorized communications, or to exfiltrate stolen data from the target network.

#### Impact

Enabling `DisableForwarding` turns off all SSH forwarding features (X11, ssh-agent, TCP, and StreamLocal). Environments that rely on SSH tunneling (for example, to add encryption to legacy applications, to traverse firewalls, or to run remote X11 applications) will lose that capability and must adopt an alternative before this recommendation is applied.

#### Audit

Run the following command to verify `DisableForwarding` is set to `yes`:

```
# sshd -T | grep -i disableforwarding
```

Verify the output is:

```
disableforwarding yes
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `DisableForwarding` parameter to `yes` above any `Include` entry as follows:

```
DisableForwarding yes
```

#### Default Value

`DisableForwarding no`. `/etc/ssh/sshd_config.d/50-redhat.conf` sets `X11Forwarding yes`.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-01

3. SSHD(8)

4. sshd_config(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-5-1-12"></a>

### 5.1.12 Ensure sshd GSSAPIAuthentication is disabled (Automated)

*PDF pages 593-594*

> **Derived for automation** (not CIS text): sshd gssapiauthentication=no

#### Profile Applicability

- Level 2 - Server

#### Description

The `GSSAPIAuthentication` parameter specifies whether user authentication based on GSSAPI is allowed.

#### Rationale

Allowing GSSAPI authentication through SSH exposes the system's GSSAPI to remote hosts, and should be disabled to reduce the attack surface of the system

#### Impact

Disabling GSSAPI authentication prevents Kerberos (GSSAPI) logins over SSH. Environments that rely on Kerberos single sign-on for SSH must use another authentication method.

#### Audit

Run the following command to verify `GSSAPIAuthentication` is set to `no`:

```
# sshd -T | grep gssapiauthentication
```

Verify the output is:

```
gssapiauthentication no
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `GSSAPIAuthentication` parameter to `no` above any `Include` and `Match` entries as follows:

```
GSSAPIAuthentication no
```

#### Default Value

`GSSAPIAuthentication yes`, set by `/etc/ssh/sshd_config.d/50-``redhat.conf`. Because the first occurrence of an option takes precedence, set `GSSAPIAuthentication no` above the `Include` line in `/etc/ssh/sshd_config`.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-01

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-13"></a>

### 5.1.13 Ensure sshd HostbasedAuthentication is disabled (Automated)

*PDF pages 595-596*

> **Derived for automation** (not CIS text): sshd hostbasedauthentication=no

#### Profile Applicability

- Level 1 - Server

#### Description

The `HostbasedAuthentication` parameter specifies if authentication is allowed through trusted hosts via the use of `.rhosts`, or `/etc/hosts.equiv`, along with successful public key client host authentication.

#### Rationale

Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, disabling the ability to use `.rhosts` files in SSH provides an additional layer of protection.

#### Impact

Host-based authentication can no longer be used; users and services must authenticate with keys or passwords.

#### Audit

Run the following command to verify `HostbasedAuthentication` is set to `no`:

```
# sshd -T | grep hostbasedauthentication
```

Verify the output is:

```
hostbasedauthentication no
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `HostbasedAuthentication` parameter to `no` above any `Include` and `Match` entries as follows:

```
HostbasedAuthentication no
```

#### Default Value

`HostbasedAuthentication no`

#### References

1. NIST SP 800-53:rev5:IA-2

2. NIST CSF 2.0: PR.AA-03

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-14"></a>

### 5.1.14 Ensure sshd IgnoreRhosts is enabled (Automated)

*PDF pages 597-598*

> **Derived for automation** (not CIS text): sshd ignorerhosts=yes

#### Profile Applicability

- Level 1 - Server

#### Description

The `IgnoreRhosts` parameter specifies that `.rhosts` and `.shosts` files will not be used in `HostbasedAuthentication`.

#### Rationale

Setting this parameter forces users to enter a password when authenticating with SSH.

#### Impact

Enabling IgnoreRhosts prevents .rhosts and .shosts files from being used during authentication. Any workflow that relies on rhosts-style host-based trust will stop working and must be migrated to key-based authentication before this recommendation is applied.

#### Audit

Run the following command to verify `IgnoreRhosts` is set to `yes`:

```
# sshd -T | grep ignorerhosts
```

Verify the output is:

```
ignorerhosts yes
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `IgnoreRhosts` parameter to `yes` above any `Include` entry as follows:

```
IgnoreRhosts yes
```

#### Default Value

`IgnoreRhosts yes`

#### References

1. NIST SP 800-53:rev5:IA-2

2. NIST CSF 2.0: PR.AA-03

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-15"></a>

### 5.1.15 Ensure sshd LoginGraceTime is configured (Automated)

*PDF pages 599-600*

> **Derived for automation** (not CIS text): sshd logingracetime=60

#### Profile Applicability

- Level 1 - Server

#### Description

The `LoginGraceTime` parameter specifies the time allowed for successful authentication to the SSH server. The longer the Grace period is the more open unauthenticated connections can exist. Like other session controls in this section the Grace Period should be limited to appropriate organizational limits to ensure the service is available for needed access.

#### Rationale

Setting the `LoginGraceTime` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. It will also limit the number of concurrent unauthenticated connections. While the recommended setting is 60 seconds (1 minute), set the number based on site policy.

#### Impact

Reducing `LoginGraceTime` shortens the window in which a connecting client must complete authentication. On slow or high-latency links, or where interactive multi-factor prompts take time to complete, legitimate users may occasionally exceed a very low grace time and have to reconnect; set the value in line with site policy.

#### Audit

Run the following command and verify that output `LoginGraceTime` is between `1` and `60` seconds:

```
# sshd -T | grep logingracetime
```

Verify the output is:

```
logingracetime 60
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `LoginGraceTime` parameter to `60` seconds or less above any `Include` entry as follows:

```
LoginGraceTime 60
```

#### Default Value

`LoginGraceTime 120`

#### References

1. NIST SP 800-53:rev5:SC-5 a

2. NIST CSF 2.0: PR.IR-04

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-16"></a>

### 5.1.16 Ensure sshd LogLevel is configured (Automated)

*PDF pages 601-602*

> **Derived for automation** (not CIS text): sshd loglevel=VERBOSE\|INFO

#### Profile Applicability

- Level 1 - Server

#### Description

SSH provides several logging levels with varying amounts of verbosity. The `DEBUG` options are specifically not recommended other than strictly for debugging SSH communications. These levels provide so much data that it is difficult to identify important security information, and may violate the privacy of users.

#### Rationale

The `INFO` level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field.

The `VERBOSE` level specifies that login and logout activity as well as the key fingerprint for any SSH key used for login will be logged. This information is important for SSH key management, especially in legacy environments.

#### Impact

Setting LogLevel to INFO or VERBOSE increases the volume of SSH log data; VERBOSE additionally records the key fingerprint used for each login. Ensure log storage, rotation, and any downstream log collection are sized to accommodate the additional volume.

#### Audit

Run the following command and verify that output matches `loglevel VERBOSE` or `loglevel INFO`:

```
# sshd -T | grep loglevel
```

Verify the output is one of:

```
loglevel VERBOSE
loglevel INFO
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `LogLevel` parameter to `VERBOSE` or `INFO` above any `Include` and `Match` entries as follows:

```
LogLevel VERBOSE
```

**- OR -**

```
LogLevel INFO
```

#### Default Value

`LogLevel INFO`

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

3. https://www.ssh.com/ssh/sshd_config/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-5-1-17"></a>

### 5.1.17 Ensure sshd MaxAuthTries is configured (Automated)

*PDF pages 603-604*

> **Derived for automation** (not CIS text): sshd maxauthtries=4

#### Profile Applicability

- Level 1 - Server

#### Description

The `MaxAuthTries` parameter specifies the maximum number of authentication attempts permitted per connection. When the login failure count reaches half the number, error messages will be written to the `syslog` file detailing the login failure.

#### Rationale

Setting the `MaxAuthTries` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. While the recommended setting is 4, set the number based on site policy.

#### Impact

Lowering MaxAuthTries reduces the number of authentication attempts permitted per connection. Users whose clients try several keys before the correct one, or who mistype a passphrase, may reach the limit sooner and have to reconnect; set the value in line with site policy.

#### Audit

Run the following command and verify that `MaxAuthTries` is `4` or less:

```
# sshd -T | grep maxauthtries
```

Verify the output is:

```
maxauthtries 4
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxAuthTries` parameter to `4` or less above any `Include` and `Match` entries as follows:

```
MaxAuthTries 4
```

#### Default Value

`MaxAuthTries 6`

#### References

1. NIST SP 800-53:rev5:AC-7 a

2. NIST CSF 2.0: PR.AA-03

3. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-18"></a>

### 5.1.18 Ensure sshd MaxStartups is configured (Automated)

*PDF pages 605-606*

> **Derived for automation** (not CIS text): sshd maxstartups=10:30:60

#### Profile Applicability

- Level 1 - Server

#### Description

The `MaxStartups` parameter specifies the maximum number of concurrent unauthenticated connections to the SSH daemon.

#### Rationale

To protect a system from denial of service due to a large number of pending authentication connection attempts, use the rate limiting function of MaxStartups to protect availability of sshd logins and prevent overwhelming the daemon.

#### Impact

Tightening MaxStartups causes the daemon to begin randomly dropping new unauthenticated connections earlier as concurrent connection attempts rise. On hosts that legitimately receive many simultaneous connections, tune the value so that authorized clients are not dropped under normal load.

#### Audit

Run the following command to verify `MaxStartups` is `10:30:60` or more restrictive:

```
# sshd -T | awk '$1 ~ /^\s*maxstartups/{split($2, a, ":");{if(a[1] > 10 || a[2] > 30 || a[3] > 60) print $0}}'
```

Nothing should be returned.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxStartups` parameter to `10:30:60` or more restrictive above any `Include` entries as follows:

```
MaxStartups 10:30:60
```

#### Default Value

`MaxStartups 10:30:100`

#### References

1. NIST SP 800-53:rev5:SC-5 a

2. NIST CSF 2.0: PR.IR-03

3. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-19"></a>

### 5.1.19 Ensure sshd MaxSessions is configured (Automated)

*PDF pages 607-608*

> **Derived for automation** (not CIS text): sshd maxsessions=10

#### Profile Applicability

- Level 1 - Server

#### Description

The `MaxSessions` parameter specifies the maximum number of open sessions permitted from a given connection.

#### Rationale

To protect a system from denial of service due to a large number of concurrent sessions, use the rate limiting function of MaxSessions to protect availability of sshd logins and prevent overwhelming the daemon.

#### Impact

Limiting MaxSessions caps the number of open sessions (channels) permitted per SSH connection. Users or tools that multiplex many sessions over a single connection may reach the limit and need to open additional connections; set the value in line with site policy.

#### Audit

Run the following command and verify that `MaxSessions` is `10` or less:

```
# sshd -T | grep -i maxsessions
```

Verify the output is:

```
maxsessions 10
```

Run the following command and verify the output:

```
# grep -Psi -- '^\h*MaxSessions\h+\"?(1[1-9]|[2-9][0-9]|[1-9][0-9][0-9]+)\b' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf
```

Nothing should be returned.

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxSessions` parameter to `10` or less above any `Include` and `Match` entries as follows:

```
MaxSessions 10
```

#### Default Value

`MaxSessions 10`

#### References

1. NIST SP 800-53:rev5:SC-5 a

2. NIST CSF 2.0: PR.IR-03

3. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-20"></a>

### 5.1.20 Ensure sshd PermitEmptyPasswords is disabled (Automated)

*PDF pages 609-610*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd permitemptypasswords=no

#### Profile Applicability

- Level 1 - Server

#### Description

The `PermitEmptyPasswords` parameter specifies if the SSH server allows login to accounts with empty password strings.

#### Rationale

Disallowing remote shell access to accounts that have an empty password reduces the probability of unauthorized access to the system.

#### Impact

This setting is the default. Ensuring PermitEmptyPasswords is no prevents login to accounts that have an empty password; any account intentionally configured without a password will be unable to authenticate over SSH and must be given a credential or an alternative access method.

#### Audit

Run the following command to verify `PermitEmptyPasswords` is set to `no`:

```
# sshd -T | grep permitemptypasswords
```

Verify the output is:

```
permitemptypasswords no
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit `/etc/ssh/sshd_config` and set the `PermitEmptyPasswords` parameter to `no` above any `Include` and `Match` entries as follows:

```
PermitEmptyPasswords no
```

The SSH daemon must be restarted for the changes to take effect. To restart the SSH daemon, run the following command:

```
# systemctl reload-or-restart sshd.service
```

#### Default Value

`PermitEmptyPasswords no`

#### References

1. NIST SP 800-53:rev5:IA-2

2. NIST CSF 2.0: PR.AA-03

3. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-21"></a>

### 5.1.21 Ensure sshd PermitRootLogin is disabled (Automated)

*PDF pages 611-612*

> **Derived for automation** (not CIS text): sshd permitrootlogin=no

#### Profile Applicability

- Level 1 - Server

#### Description

The `PermitRootLogin` parameter specifies if the root user can log in using SSH. The default is `prohibit-password`.

#### Rationale

Disallowing `root` logins over SSH requires system admins to authenticate using their own individual account, then escalating to `root`. This limits opportunity for non-repudiation and provides a clear audit trail in the event of a security incident.

#### Impact

With `PermitRootLogin` set to `no`, the root account cannot authenticate directly over SSH. Administrators must connect with an individual account and then escalate privileges. Any automation or process that logs in directly as root over SSH will need to be reworked to use a named account before this recommendation is applied.

#### Audit

Run the following command to verify `PermitRootLogin` is set to `no`:

```
# sshd -T | grep permitrootlogin
```

Verify the output is:

```
permitrootlogin no
```

**Note:** This setting can be overridden within a Match block. If Match blocks are configured, also verify the effective value for the relevant contexts as described in the section overview.

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `PermitRootLogin` parameter to `no` above any `Include` and `Match` entries as follows:

```
PermitRootLogin no
```

#### Default Value

`PermitRootLogin prohibit-password` (`sshd -T` reports it as `without-``password`)

#### References

1. NIST SP 800-53:rev5:IA-2 (5)

2. NIST CSF 2.0: PR.AA-02

3. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-22"></a>

### 5.1.22 Ensure sshd PermitUserEnvironment is disabled (Automated)

*PDF pages 613-614*

> **Derived for automation** (not CIS text): sshd permituserenvironment=no

#### Profile Applicability

- Level 1 - Server

#### Description

The `PermitUserEnvironment` option allows users to present environment options to the SSH daemon.

#### Rationale

Permitting users the ability to set environment variables through the SSH daemon could potentially allow users to bypass security controls (e.g. setting an execution path that has SSH executing trojan'd programs)

#### Impact

Disabling PermitUserEnvironment prevents users from setting environment options at login (for example through a ~/.ssh/environment file). Workflows that rely on user-supplied SSH environment variables will need to use an alternative mechanism before this recommendation is applied.

#### Audit

Run the following command to verify `PermitUserEnvironment` is set to `no`:

```
# sshd -T | grep permituserenvironment
```

Verify the output is:

```
permituserenvironment no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `PermitUserEnvironment` parameter to `no` above any `Include` entries as follows:

```
PermitUserEnvironment no
```

#### Default Value

`PermitUserEnvironment no`

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-01

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-1-23"></a>

### 5.1.23 Ensure sshd UsePAM is enabled (Automated)

*PDF pages 615-616*

> **Derived for automation** (not CIS text): sshd usepam=yes

#### Profile Applicability

- Level 1 - Server

#### Description

The `UsePAM` directive enables the Pluggable Authentication Module (PAM) interface. If set to `yes` this will enable PAM authentication using `ChallengeResponseAuthentication` and `PasswordAuthentication` directives in addition to PAM account and session module processing for all authentication types.

#### Rationale

When `UsePAM` is set to `yes`, PAM runs through account and session types properly. This is important if you want to restrict access to services based off of IP, time or other factors of the account. Additionally, you can make sure users inherit certain environment variables on login or disallow access to the server

#### Impact

Enabling `UsePAM` (the platform default) has no adverse operational impact on a standard configuration. `UsePAM` must remain enabled for PAM-based account and session processing (including access restrictions, resource limits, and session setup) to take effect; disabling it is not supported on this platform.

#### Audit

Run the following command to verify `UsePAM` is set to `yes`:

```
# sshd -T | grep -i usepam
```

Verify the output is:

```
usepam yes
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `UsePAM` parameter to `yes` above any `Include` entries as follows:

```
UsePAM yes
```

#### Default Value

`UsePAM yes`, set in both `/etc/ssh/sshd_config` and `/etc/ssh/sshd_config.d/50-redhat.conf`.

**Note:** The upstream OpenSSH compiled default for `UsePAM` is `no`. Setting `UsePAM no` is not supported on this platform.

#### References

1. NIST SP 800-53:rev5:AC-2 (11)

2. NIST CSF 2.0: PR.AA-05

3. SSHD(8)

4. SSHD_CONFIG(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.2 Configure privilege escalation

The Recommendations in this subsection configure privilege escalation using sudo. The recommendations ensure sudo is installed, restrict the ownership and permissions of the sudoers configuration files and the `/etc/sudoers.d` drop-in directory, harden sudo Defaults options (such as password handling and credential caching), and restrict use of the su command.

sudo reads its configuration from `/etc/sudoers`, which normally ends with an `#includedir /etc/sudoers.d` directive that pulls in the files under that directory; the effective configuration is the combination of `/etc/sudoers` and the files in `/etc/sudoers.d`. When the same `Defaults` setting appears more than once, the last matching definition takes effect, so a value set in a later-parsed drop-in file can override an earlier one. When auditing or remediating any setting below, account for all of these files (not just `/etc/sudoers`), and always edit sudoers files with `visudo`, which validates syntax before saving so a mistake cannot lock out privilege escalation.

On Amazon Linux 2023:

- On Amazon EC2, cloud-init creates `/etc/sudoers.d/90-cloud-init-``users` granting `ec2-user NOPASSWD:ALL`, and `ec2-user` normally has no password. Ensure administrators have a working authentication method before removing `NOPASSWD` entries.

- sudo 1.9.15 is shipped, and the `use_pty` option is on by default in sudo 1.9.14 and later.

<a id="rec-5-2-1"></a>

### 5.2.1 Ensure sudo is installed (Automated)

*PDF pages 618-619*

> **Derived for automation** (not CIS text): packages query: sudo; packages install: sudo

#### Profile Applicability

- Level 1 - Server

#### Description

`sudo` allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

#### Rationale

`sudo` supports a plug-in architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plug-ins to work seamlessly with the `sudo` front end. The default security policy is `sudoers`, which is configured via the file `/etc/sudoers` and any entries in `/etc/sudoers.d`.

The security policy determines what privileges, if any, a user has to run `sudo`. The policy may require that users authenticate themselves with a password or another authentication mechanism. If authentication is required, `sudo` will exit if the user's password is not entered within a configurable time limit. This limit is policy-specific.

#### Audit

Verify that the sudo package is installed. Run the following command:

```
# rpm -q sudo
```

The output should list the installed package, for example:

```
sudo-<version>
```

#### Remediation

Run the following command to install `sudo`:

```
# dnf install sudo
```

#### Default Value

`sudo` is installed (version 1.9.15p5).

#### References

1. NIST SP 800-53:rev5:AC-6

2. NIST CSF 2.0: PR.AA-05

3. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-2-2"></a>

### 5.2.2 Ensure access on sudoers configuration files is configured (Automated)

*PDF pages 620-621*

> **Derived for automation** (not CIS text): /etc/sudoers owner=root group=root; /etc/sudoers mode=u-wx,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The sudo configuration is defined in `/etc/sudoers` and in any files included from `/etc/sudoers.d/`. These files determine which users may escalate privileges and under what conditions.

#### Rationale

If a sudoers file is writable by a user other than root, that user could grant unauthorized privilege escalation; if it is readable beyond root, the escalation policy is disclosed. Restricting each sudoers file to mode 0440 or more restrictive, owned by root and group root, ensures only root can read or modify the escalation policy. sudo refuses to run if these files are group- or world-writable.

#### Audit

Verify that `/etc/sudoers` and every file in `/etc/sudoers.d/` is mode `0440` or more restrictive and is owned by user root and group root. Run the following command to list any file that does not meet these requirements:

```
# find /etc/sudoers /etc/sudoers.d/ -type f \( -perm /0337 -o ! -user root -o ! -group root \)
```

Nothing should be returned.

#### Remediation

Set the owner, group, and permissions on the sudoers files so that only root can read or modify them:

```
# chown root:root /etc/sudoers
# chmod u-wx,g-wx,o-rwx /etc/sudoers
# find /etc/sudoers.d/ -type f -exec chown root:root {} +
# find /etc/sudoers.d/ -type f -exec chmod u-wx,g-wx,o-rwx {} +
```

Modify sudoers content only with `visudo`.

#### Default Value

`/etc/sudoers` and the files in `/etc/sudoers.d/` are mode `0440`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-6 (1)

2. NIST CSF 2.0: PR.AA-05

3. SUDOERS(5)

4. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-3"></a>

### 5.2.3 Ensure access on the /etc/sudoers.d directory is configured (Automated)

*PDF pages 622-623*

> **Derived for automation** (not CIS text): /etc/sudoers.d owner=root group=root; /etc/sudoers.d mode=g-w,o-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

`/etc/sudoers.d/` is the drop-in directory sudo includes via the `#includedir` directive in `/etc/sudoers`. Files placed there become part of the effective sudo policy.

#### Rationale

If `/etc/sudoers.d/` is writable by a user other than root, that user could add a drop-in file granting unauthorized privilege escalation; if it is world-accessible, the presence and names of its policy files are exposed. Restricting the directory to mode 0750 or more restrictive, owned by root and group root, ensures only root can add, remove, or list drop-in policy files.

#### Audit

Verify that the `/etc/sudoers.d/` directory is mode `0750` or more restrictive and is owned by user root and group root. Run the following command:

```
# find /etc/sudoers.d -maxdepth 0 -type d \( -perm /0027 -o ! -user root -o ! -group root \)
```

Nothing should be returned.

#### Remediation

Set the owner, group, and permissions on the directory so that only root can add, remove, or list drop-in policy files:

```
# chown root:root /etc/sudoers.d
# chmod g-w,o-rwx /etc/sudoers.d
```

#### Default Value

`/etc/sudoers.d/` is mode `0750`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-6 (1)

2. NIST CSF 2.0: PR.AA-05

3. SUDOERS(5)

4. SUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-2-4"></a>

### 5.2.4 Ensure sudo commands use pty (Automated)

*PDF pages 624-626*

#### Profile Applicability

- Level 1 - Server

#### Description

`sudo` can be configured to run only from a pseudo terminal (`pseudo-pty`).

#### Rationale

Attackers can run a malicious program using `sudo` which would fork a background process that remains even when the main program has finished executing.

#### Audit

Verify that `sudo` runs commands in a pseudo terminal. The `use_pty` option is on by default in sudo 1.9.14 and later, so the setting is compliant unless it is disabled with `!use_pty`.

Run the following command to verify `Defaults !use_pty` is not set:

```
# grep -rPi -- '^\h*Defaults\h+([^#\n\r]+,\h*)?!use_pty\b' /etc/sudoers /etc/sudoers.d/
```

Nothing should be returned.

**Note:** Amazon Linux 2023 ships sudo 1.9.15. Run `sudo -V | head -1` to display the version; on sudo releases earlier than 1.9.14, `Defaults` `use_pty` must also be set explicitly.

#### Remediation

Edit the file `/etc/sudoers` with `visudo` and any files in `/etc/sudoers.d/` with `visudo -f <PATH TO FILE>` and remove any occurrence of `!use_pty`.

To make the setting explicit (required on sudo releases earlier than 1.9.14), add the following line to `/etc/sudoers` or a file in `/etc/sudoers.d/`:

```
Defaults use_pty
```

Because sudo applies the last matching `Defaults` definition, place this setting so that no later-parsed file in `/etc/sudoers.d` overrides it; see this section's overview for how the sudoers files combine.

**Note:**

- sudo will read each file in `/etc/sudoers.d`, skipping file names that end in `~` or contain a `.` character to avoid causing problems with package manager or editor temporary/backup files.

- Files are parsed in sorted lexical order. That is, `/etc/sudoers.d/01_first` will be parsed before `/etc/sudoers.d/10_second`.

- Be aware that because the sorting is lexical, not numeric, `/etc/sudoers.d/1_whoops` would be loaded after `/etc/sudoers.d/10_second`.

- Using a consistent number of leading zeroes in the file names can be used to avoid such problems.

#### Default Value

`use_pty` is on by default in sudo 1.9.14 and later. Amazon Linux 2023 ships sudo 1.9.15 and does not set `!use_pty`.

#### References

1. NIST SP 800-53:rev5:AC-12

2. NIST CSF 2.0: PR

3. SUDO(8)

4. VISUDO(8)

5. sudoers(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-2-5"></a>

### 5.2.5 Ensure sudo log file exists (Automated)

*PDF pages 627-629*

#### Profile Applicability

- Level 1 - Server

#### Description

The `Defaults logfile` entry sets the path to the sudo log file. Setting a path turns on logging to a file; negating this option turns it off. By default, sudo logs via syslog.

#### Rationale

Defining a dedicated log file for sudo simplifies auditing of sudo commands and creation of auditd rules for sudo.

#### Impact

Creation of additional log files can cause disk space exhaustion if not correctly managed. You should configure `logrotate` to manage the sudo log in accordance with your local policy.

#### Audit

Verify that sudo is configured to write to a custom log file. Run the following command:

```
# grep -rPsi "^\h*Defaults\h+([^#]+,\h*)?logfile\h*=\h*(\"|\')?\H+(\"|\')?(,\h*\H+\h*)*\h*(#.*)?$" /etc/sudoers /etc/sudoers.d/
```

The output should show a `logfile` entry, for example:

```
Defaults logfile="/var/log/sudo.log"
```

#### Remediation

Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo -f <PATH` `TO FILE>` and add the following line:

```
Defaults logfile="<PATH TO CUSTOM LOG FILE>"
```

Example:

```
Defaults logfile="/var/log/sudo.log"
```

Because sudo applies the last matching `Defaults` definition, place this setting so that no later-parsed file in `/etc/sudoers.d` overrides it; see this section's overview for how the sudoers files combine.

**Note:**

- sudo will read each file in `/etc/sudoers.d`, skipping file names that end in `~` or contain a `.` character to avoid causing problems with package manager or editor temporary/backup files.

- Files are parsed in sorted lexical order. That is, `/etc/sudoers.d/01_first` will be parsed before `/etc/sudoers.d/10_second`.

- Be aware that because the sorting is lexical, not numeric, `/etc/sudoers.d/1_whoops` would be loaded after `/etc/sudoers.d/10_second`.

- Using a consistent number of leading zeroes in the file names can be used to avoid such problems.

#### Default Value

No `logfile` is set; sudo logs through syslog.

#### References

1. NIST SP 800-53:rev5:AC-6 (9)

2. NIST CSF 2.0: PR.PS-04

3. SUDO(8)

4. sudoers(5)

5. VISUDO(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.8 Collect Command-Line Audit Logs<br>Collect command-line audit logs. Example implementations include collecting audit logs from PowerShell®, BASH™, and remote administrative terminals. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

visudo edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later.

<a id="rec-5-2-6"></a>

### 5.2.6 Ensure users must provide password for escalation (Automated)

*PDF pages 630-631*

#### Profile Applicability

- Level 2 - Server

#### Description

sudo can be configured to require users to authenticate before running commands with elevated privileges. The `NOPASSWD` tag, where present in the sudoers configuration, lets a user run sudo commands without entering a password; without it, sudo prompts for the user's password before escalating privileges.

#### Rationale

The NOPASSWD tag allows a user to run commands via sudo without re-entering a password. Requiring a password for privilege escalation verifies the invoking user's identity before elevated commands run, and limits an attacker with access to an unlocked session or a compromised account from escalating privileges without knowing the account password.

#### Impact

Applying this removes passwordless sudo, so service or automation accounts that rely on non-interactive (passwordless) privilege escalation (for example, database failover or orchestration tooling) will no longer be able to escalate without providing a password. On Amazon EC2, cloud-init grants `ec2-user NOPASSWD:ALL` in `/etc/sudoers.d/90-cloud-init-users`, and `ec2-user` normally has no password (it logs in with an SSH key). Before removing `NOPASSWD`, set a password for each administrative account (or configure another authentication method that sudo can use), or the instance can be left without administrative access.

#### Audit

Verify that users must supply a password for privilege escalation, that is, that no sudoers entry uses the `NOPASSWD` tag.

**Note:** If passwords are not being used for authentication, this is not applicable.

Run the following command to check `/etc/sudoers` and the files in `/etc/sudoers.d/`:

```
# grep -r "^[^#].*NOPASSWD" /etc/sudoers /etc/sudoers.d/
```

Nothing should be returned. A returned line indicates a `NOPASSWD` tag is in use; refer to the remediation procedure.

#### Remediation

Based on the outcome of the audit procedure, use `visudo -f <PATH TO FILE>` to edit the relevant sudoers file.

**Note:** Before removing a `NOPASSWD` entry, ensure the affected account has a password or another authentication method that sudo can use. On Amazon EC2, cloud-init grants `ec2-user NOPASSWD:ALL` in `/etc/sudoers.d/90-``cloud-init-users`, and `ec2-user` normally has no password (it logs in with an SSH key).

Remove any line with occurrences of `NOPASSWD` tags in the file.

Because sudo applies the last matching `Defaults` (and per-rule) definition, ensure no later-parsed file in `/etc/sudoers.d` re-introduces a `NOPASSWD` tag; see this section's overview for how the sudoers files combine.

#### Default Value

`/etc/sudoers.d/90-cloud-init-users`, created by cloud-init, contains `ec2-``user ALL=(ALL) NOPASSWD:ALL`.

#### References

1. NIST SP 800-53:rev5:IA-11

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

Some service or automation accounts legitimately require passwordless sudo. Where operationally necessary, grant it narrowly: limited to the specific command(s) and the specific account (and runas target where possible) rather than a blanket NOPASSWD, and treated as a documented, risk-accepted exception with compensating controls (the account restricted to non-interactive/service use, sudo activity logged and monitored, and host/network isolation). The audit still flags the entry, so the exception remains visible and owned.

<a id="rec-5-2-7"></a>

### 5.2.7 Ensure re-authentication for privilege escalation is not disabled globally (Automated)

*PDF pages 632-633*

#### Profile Applicability

- Level 1 - Server

#### Description

By default sudo re-authenticates the invoking user before escalating privileges. The `!authenticate` tag, where present in the sudoers configuration, disables that re-authentication; without it, sudo prompts the user to confirm their identity before running elevated commands.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.

#### Impact

Where !authenticate was in use, affected users will be prompted for their password when escalating privileges rather than escalating without one. This likewise affects any non-interactive or automation context that relied on !authenticate to escalate without a prompt.

#### Audit

Verify that re-authentication for privilege escalation is not disabled, that is, that no sudoers entry uses the `!authenticate` tag.

Run the following command to check `/etc/sudoers` and the files in `/etc/sudoers.d/`:

```
# grep -r '^[^#].*!authenticate' /etc/sudoers /etc/sudoers.d/
```

Nothing should be returned. A returned line with a `!authenticate` tag indicates re-authentication has been disabled; refer to the remediation procedure.

#### Remediation

Configure the operating system to require users to reauthenticate for privilege escalation.

Based on the outcome of the audit procedure, use `visudo -f <PATH TO FILE>` to edit the relevant sudoers file.

Remove any occurrences of `!authenticate` tags in the file(s).

Because sudo applies the last matching definition, ensure no later-parsed file in `/etc/sudoers.d` re-introduces an `!authenticate` tag; see this section's overview for how the sudoers files combine.

#### Default Value

No `!authenticate` tag is set.

#### References

1. NIST SP 800-53:rev5:IA-11

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

Some service or automation accounts legitimately require non-interactive privilege escalation. Where operationally necessary, grant it narrowly: limited to the specific command(s) and the specific account rather than disabling re-authentication broadly, and treated as a documented, risk-accepted exception with compensating controls (the account restricted to non-interactive/service use, sudo activity logged and monitored, and host/network isolation). The audit still flags the entry, so the exception remains visible and owned.

<a id="rec-5-2-8"></a>

### 5.2.8 Ensure sudo pwfeedback is configured (Automated)

*PDF pages 634-635*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pwfeedback` option provides visual feedback (for example, an asterisk) for each character as the sudo password is typed. When not enabled (the default), no feedback is displayed.

#### Rationale

Visual feedback discloses the exact length of the password to anyone able to observe the terminal or a session recording, weakening it against shoulder-surfing and offline analysis. The option has also been associated with input-handling defects in older versions of sudo. Leaving `pwfeedback` disabled removes the length side-channel and keeps sudo on its hardened default.

#### Audit

Verify that the sudo pwfeedback option is not enabled (this is the secure default). Run the following command to review the sudoers configuration:

```
# grep -rPi -- '^\h*Defaults\h+([^#]+,\h*)?pwfeedback\b' /etc/sudoers /etc/sudoers.d/
```

Nothing should be returned.

#### Remediation

Ensure sudo does not display feedback while the password is typed. Edit the appropriate sudoers file with `visudo` and remove any line that enables pwfeedback, or explicitly disable it:

```
# visudo
```

Add or correct the line:

```
Defaults !pwfeedback
```

#### Default Value

`pwfeedback` is not set (disabled).

#### References

1. NIST SP 800-53:rev5:IA-6

2. NIST CSF 2.0: PR.AA-03

3. SUDOERS(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-2-9"></a>

### 5.2.9 Ensure sudo visiblepw is configured (Automated)

*PDF pages 636-637*

#### Profile Applicability

- Level 1 - Server

#### Description

The `visiblepw` sudo option controls whether sudo will prompt for a password on a terminal that cannot disable local echo. When not enabled (the default), sudo refuses to run rather than prompt for a password that would be displayed as it is typed.

#### Rationale

If `visiblepw` is enabled, sudo prompts for a password even when the terminal cannot suppress echo (for example, a command run over SSH without a pseudo-terminal). The password is then entered in cleartext where it can be observed, captured in a screen or session recording, or written to logs. Leaving `visiblepw` disabled ensures a password is only requested when it can be entered without being displayed.

#### Impact

Automated or non-interactive workflows that invoke sudo without a pseudo-terminal will fail with a password-prompt error rather than exposing the password. Allocate a pseudo-terminal (for example, `ssh -t`) for such workflows, or use an appropriate documented exception.

#### Audit

Verify that the sudo visiblepw option is not enabled (this is the secure default). Run the following command to review the sudoers configuration:

```
# grep -rPi -- '^\h*Defaults\h+([^#]+,\h*)?visiblepw\b' /etc/sudoers /etc/sudoers.d/
```

Nothing should be returned.

#### Remediation

Ensure sudo will not prompt for a password on a terminal where it would be displayed. Edit the appropriate sudoers file with `visudo` and remove any line that enables visiblepw, or explicitly disable it:

```
# visudo
```

Add or correct the line:

```
Defaults !visiblepw
```

#### Default Value

`Defaults !visiblepw` is set in `/etc/sudoers`.

#### References

1. NIST SP 800-53:rev5:IA-6

2. NIST CSF 2.0: PR.AA-03

3. SUDOERS(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-2-10"></a>

### 5.2.10 Ensure sudo timestamp_timeout is configured (Automated)

*PDF pages 638-639*

#### Profile Applicability

- Level 1 - Server

#### Description

sudo `timestamp_timeout` controls how long a user's sudo privileges remain active after the initial password entry.

#### Rationale

A timeout value reduces the window of opportunity for unauthorized privileged sudo access.

#### Impact

A shorter authentication timeout causes users to re-enter their password more often within a session.

#### Audit

Verify that `timestamp_timeout` is not disabled and is not set greater than 15 minutes.

Run the following command to list any configured value:

```
# grep -roPi -- 'timestamp_timeout\h*=\h*\K-?[0-9.]+' /etc/sudoers /etc/sudoers.d/
```

Verify that no returned value is negative (a negative value disables the timeout) or greater than `15`.

If no `timestamp_timeout` is configured in these files, sudo's compiled default of 5 minutes applies, which is within the required maximum of 15 minutes.

#### Remediation

Edit the file listed in the audit section with `visudo -f <PATH TO FILE>` and modify the entry `timestamp_timeout=` to 15 minutes or less as per your site policy. The value is in minutes. This particular entry may appear on its own, or on the same line as `env_reset`. See the following two examples:

Example 1:

```
Defaults    env_reset, timestamp_timeout=15
```

Example 2:

```
Defaults    timestamp_timeout=15
Defaults    env_reset
```

Because sudo applies the last matching `Defaults` definition, place this setting so that no later-parsed file in `/etc/sudoers.d` overrides it with a larger value; see this section's overview for how the sudoers files combine.

#### Default Value

`timestamp_timeout` is not set; the compiled default is 5 minutes.

#### References

1. NIST SP 800-53:rev5:IA-11

2. NIST CSF 2.0: PR.AA-03

3. https://www.sudo.ws/man/1.9.0/sudoers.man.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-2-11"></a>

### 5.2.11 Ensure sudo timestamp_type is configured (Automated)

*PDF pages 640-641*

#### Profile Applicability

- Level 1 - Server

#### Description

After a successful authentication, sudo caches the credential for a short period. The `timestamp_type` option controls the scope of that cached credential: `tty` (per terminal, the default), `ppid` (per parent process), `kernel`, or `global` (one record shared by all of the user's processes and sessions).

#### Rationale

With `timestamp_type=global`, one successful sudo authentication is honored by every concurrent process and session belonging to that user, widening the window in which an unattended or hijacked session can escalate privileges without re-authenticating. Scoping the timestamp to the terminal (the default, `tty`) limits credential reuse to the session in which the user actually authenticated.

#### Impact

Users who operate multiple terminals may be prompted to authenticate in each terminal rather than once for all sessions.

#### Audit

Verify that sudo's authentication timestamp is not shared across all of a user's sessions

- that is, timestamp_type is not set to global (the default tty scope, or any non-global value, is compliant). Run the following command:

```
# grep -rPi -- 'timestamp_type\h*=\h*global' /etc/sudoers /etc/sudoers.d/
```

Nothing should be returned.

#### Remediation

Ensure the sudo authentication timestamp is scoped to the terminal rather than shared globally. Edit the appropriate sudoers file with `visudo` and remove any `Defaults` `timestamp_type=global`, or set a non-global value:

```
# visudo
```

```
Defaults timestamp_type=tty
```

#### Default Value

`tty` (the compiled default; `timestamp_type` is not set).

#### References

1. NIST SP 800-53:rev5:IA-11

2. NIST CSF 2.0: PR.AA-03

3. SUDOERS(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-2-12"></a>

### 5.2.12 Ensure access to the su command is restricted (Automated)

*PDF pages 642-644*

#### Profile Applicability

- Level 1 - Server

#### Description

The `su` command allows a user to run a command or shell as another user. The program has been superseded by `sudo`, which allows for more granular control over privileged access. Normally, the `su` command can be executed by any user. By uncommenting the `pam_wheel.so` statement in `/etc/pam.d/su`, the `su` command will only allow users in a specific group to execute `su`. This group should be empty to reinforce the use of `sudo` for privileged access.

#### Rationale

Restricting the use of `su`, and using `sudo` in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via `sudo`, whereas `su` can only record that a user executed the `su` program.

#### Impact

Restricting the su command to an empty group effectively prevents its use; administrators must use sudo for privilege escalation. Ensure the appropriate users have sudo access configured before applying.

#### Audit

Verify that access to the su command is restricted to an empty group via `pam_wheel.so`.

Run the following command:

```
# grep -Pi '^\h*auth\h+(?:required|requisite)\h+pam_wheel\.so\h+(?:[^#\n\r]+\h+)?((?!\2)(use_uid\b|group=\H+\b))\h+(?:[^#\n\r]+\h+)?((?!\1)(use_uid\b|group=\H+\b))(\h+.*)?$' /etc/pam.d/su
```

Verify the output matches:

```
auth required pam_wheel.so use_uid group=<group_name>
```

Run the following command and verify that the group specified in `<group_name>` contains no users:

```
# grep <group_name> /etc/group
```

Verify the output does not contain any users in the relevant group:

```
<group_name>:x:<GID>:
```

**Note:** Confirming that the specified group contains no users is a manual verification step.

#### Remediation

Create an empty group that will be specified for use of the `su` command. The group should be named according to site policy.

Example:

```
# groupadd sugroup
```

Add the following line to the `/etc/pam.d/su` file, specifying the empty group:

```
auth required pam_wheel.so use_uid group=sugroup
```

#### Default Value

The `pam_wheel.so` lines in `/etc/pam.d/su` are commented out, so `su` is not restricted.

#### References

1. NIST SP 800-53:rev5:AC-6 (5)

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.3 Pluggable Authentication Modules

The Recommendations in this subsection cover Pluggable Authentication Modules (PAM): the PAM packages, authselect, and the arguments of the PAM modules.

Pluggable Authentication Modules (PAM) provide the modular framework that programs use to authenticate users on Linux, implemented as shared modules configured under `/etc/pam.d`. This Benchmark manages the PAM configuration through authselect, which applies a selected profile to compose the authentication stack rather than having those files edited by hand. On Amazon Linux 2023, authselect is available from the Amazon Linux repository but is not installed by default; until a profile is selected, `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are the files shipped by the `pam` package. This section covers that configuration across three areas: the software packages that supply PAM and its tooling (`pam`, `authselect`, and `libpwquality`), kept at a current version; the authselect profile that manages PAM, and the enabling of the key modules it composes (pam_faillock, pam_pwquality, pam_pwhistory, and pam_unix); and the arguments that tune those modules, covering account lockout, password quality, password history, and the pam_unix password settings.

Together these establish a coherent, centrally managed authentication policy: failed-logon lockout to slow credential guessing, password quality and history requirements to resist weak or reused passwords, and a strong password-hashing configuration. Because the stack is managed by authselect, configuration changes should be made through authselect rather than by editing the effective PAM files directly, since a later profile application overwrites manual edits. Systems that delegate authentication to a centralized identity provider (for example an IdM or Active Directory domain through SSSD) may manage parts of this configuration outside these files and should be assessed accordingly.

## 5.3.1 Configure PAM software packages

The Recommendations in this subsection ensure the packages that provide Pluggable Authentication Modules (PAM) and password-quality checking are installed and kept up to date.

`pam` provides the PAM authentication framework used across login and privilege-escalation services; `authselect` manages the system's active PAM profile; and `libpwquality` provides the password-quality checking used by `pam_pwquality`. Keeping these packages current ensures the modules and options relied on by the recommendations in the remaining subsections are available, and that security fixes are applied.

On Amazon Linux 2023, `authselect` is available from the Amazon Linux repository but is not installed by default.

<a id="rec-5-3-1-1"></a>

### 5.3.1.1 Ensure latest version of pam is installed (Automated)

*PDF pages 646-647*

> **Derived for automation** (not CIS text): packages query: pam; packages install: pam

#### Profile Applicability

- Level 1 - Server

#### Description

The pam package provides the Pluggable Authentication Modules (PAM) framework and the core modules used by the system's authentication, login, and password-change services.

#### Rationale

To ensure the system has access to the PAM module functionality used by this Benchmark, the installed version of `pam` should be 1.5.1-8 or later.

#### Audit

Run the following command to verify that `pam` version 1.5.1-8 or later is installed:

```
# rpm -q pam
```

The version returned should be 1.5.1-8 or later.

Example output:

```
pam-1.5.1-8.amzn2023.0.8.x86_64
```

#### Remediation

Run the following command to install or update `pam` to the latest version:

```
# dnf install pam
```

#### Default Value

`pam` 1.5.1-8 is installed (`pam-1.5.1-8.amzn2023.0.6` on release 2023.9.20251020).

#### References

1. NIST SP 800-53:rev5:SI-2 c

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |

<a id="rec-5-3-1-2"></a>

### 5.3.1.2 Ensure latest version of authselect is installed (Automated)

*PDF pages 648-650*

> **Derived for automation** (not CIS text): packages query: authselect; packages install: authselect

#### Profile Applicability

- Level 1 - Server

#### Description

Authselect is a utility that simplifies the configuration of user authentication. Authselect offers ready-made profiles that can be universally used with all modern identity management systems.

You can create and deploy a custom profile by customizing one of the default profiles: the sssd, winbind, or the nis profile. This is particularly useful if modifying a ready-made authselect profile is not enough for your needs. When you deploy a custom profile, the profile is applied to every user logging into the given host. This is the recommended method, so that the existing profiles can remain unmodified.

Authselect only modifies files in the following locations:

- `/etc/nsswitch.conf`

- `/etc/pam.d/*`

- `/etc/dconf/db/distro.d/*`

#### Rationale

To ensure the system has access to the authselect functionality used by this Benchmark, the installed version of `authselect` should be 1.2.5-1 or later. On Amazon Linux 2023, `authselect` is available from the Amazon Linux repository but is not installed by default.

#### Impact

If local site customizations have been made to an authselect default or custom profile created with the `--symlink-pam` option, these customizations may be over-written by updating authselect.

**WARNING:**

Do not use authselect if:

- Your host is part of Linux Identity Management. Joining your host to an IdM domain with the `ipa-client-install` command automatically configures SSSD authentication on your host.

- Your host is part of Active Directory via SSSD. Calling the `realm join` command to join your host to an Active Directory domain automatically configures SSSD authentication on your host.

It is **not** recommended to change the authselect profiles configured by `ipa-client-``install` or `realm join`. If you need to modify them, display the current settings before making any modifications, so you can revert back to them if necessary.

#### Audit

Run the following command to verify that `authselect` version 1.2.5-1 or later is installed:

```
# rpm -q authselect
```

The version returned should be 1.2.5-1 or later.

Example output:

```
authselect-1.2.5-1.amzn2023.0.1.x86_64
```

#### Remediation

Run the following command to install or update `authselect` to the latest version:

```
# dnf install authselect
```

#### Default Value

`authselect` is not installed. Version 1.2.5-1 (`authselect-1.2.5-``1.amzn2023.0.1`) is available from the Amazon Linux 2023 repository.

#### References

1. NIST SP 800-53:rev5:SI-2

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-1-3"></a>

### 5.3.1.3 Ensure latest version of libpwquality is installed (Automated)

*PDF pages 651-652*

> **Derived for automation** (not CIS text): packages query: libpwquality; packages install: libpwquality

#### Profile Applicability

- Level 1 - Server

#### Description

`libpwquality` provides common functions for password quality checking and scoring them based on their apparent randomness. The library also provides a function for generating random passwords with good pronounceability.

This module can be plugged into the password stack of a given service to provide some plug-in strength-checking for passwords. The code was originally based on the `pam_cracklib` module, and the module is backwards compatible with its options.

#### Rationale

Strong password requirements reduce the risk of successful password guessing and brute-force attacks. Ensuring a current version of `libpwquality` is installed makes the password-quality checking features used by this Benchmark available.

#### Audit

Run the following command to verify that `libpwquality` version 1.4.4-6 or later is installed:

```
# rpm -q libpwquality
```

The version returned should be 1.4.4-6 or later.

Example output:

```
libpwquality-1.4.4-6.amzn2023.0.2.x86_64
```

#### Remediation

Run the following command to install or update `libpwquality` to the latest version:

```
# dnf install libpwquality
```

#### Default Value

`libpwquality` 1.4.4-6 is installed (`libpwquality-1.4.4-6.amzn2023.0.2`).

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.3.2 Configure authselect

The Recommendations in this subsection verify that key PAM authentication features are in use and are configured through authselect: `pam_faillock` (account lockout after failed authentication), `pam_pwquality` (password-complexity checking), `pam_pwhistory` (password-reuse prevention), and `pam_unix` (standard local password authentication).

authselect is the recommended method for managing PAM on this platform. It renders the effective `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` files (along with `nsswitch` and related `dconf` settings) from a single managed profile, giving one supported source of truth that is reproducible and upgrade-safe. Manual edits to the generated files are overwritten the next time `authselect apply-``changes` runs, so ad hoc changes made directly to `/etc/pam.d` are not durable. `authselect check` verifies that the deployed files are consistent with the active profile, which detects drift or tampering.

An authselect profile is a set of template files. The default profiles ship read-only under `/usr/share/authselect`; to persist customizations, create a custom profile (`authselect create-profile <name> -b <base>`), which is stored under `/etc/authselect/custom/<name>`, select it (`authselect select` `custom/<name>`), enable the optional features required by this section (`authselect` `enable-feature with-faillock` and `authselect enable-feature` `without-nullok`; `pam_pwquality` and `pam_unix` are part of the base profile and are not feature toggles, and `pam_pwhistory` is added to the custom profile templates because authselect 1.2.5 has no `with-pwhistory` feature), and run `authselect` `apply-changes` to regenerate the effective `/etc/pam.d` files. Because the default profile templates carry the faillock lines unconditionally inside `{include if "with-``faillock"}` guards, the presence of a module line in a template does not prove the feature is enabled; the audits in this section therefore inspect the effective `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` files that PAM enforces at runtime.

**Amazon Linux 2023**

Amazon Linux 2023 does not install authselect by default: `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are files shipped by the `pam` package, and `/etc/nsswitch.conf` is a regular file. authselect 1.2.5 is available from the Amazon Linux repository and provides the `minimal`, `sssd`, `nis` and `winbind` profiles. Install it, then create and select a custom profile based on `minimal` (local users) or `sssd` (identities managed through SSSD):

```
# dnf install authselect
# authselect create-profile custom-profile -b minimal
# authselect select custom/custom-profile with-faillock without-nullok --force
```

Selecting a profile replaces `system-auth`, `password-auth`, `postlogin`, `fingerprint-auth`, `smartcard-auth` and `/etc/nsswitch.conf` with links to files generated in `/etc/authselect`, and stores a backup of the replaced files in `/var/lib/authselect/backups/`.

**Restoring a valid authselect configuration**

If `authselect check` reports the configuration is not valid, the deployed `/etc/pam.d` files have drifted from the active profile (typically from manual edits). Restore a consistent, authselect-managed state:

1. If an authselect profile is already active, regenerate the files from it:

```
# authselect apply-changes
```

This overwrites any out-of-band edits to the generated files.

2. If no authselect profile is active, select one (with the required features) and apply it:

```
# authselect select <profile> <features>
# authselect apply-changes
```

Use `--force` if existing files must be overwritten.

**Systems where PAM is managed outside authselect**

A system whose PAM stack is managed by another method (for example, direct edits to `/etc/pam.d` or a third-party configuration manager) will report `authselect check` as not valid and will be assessed as non-compliant by design. Where local site policy requires managing PAM by another method, ensure the covered features (`pam_faillock`, `pam_pwquality`, `pam_pwhistory`, and `pam_unix`) are enabled through that method, then formally document and risk-accept the deviation.

**Identity Management and Active Directory-joined hosts**

On hosts joined to a Linux Identity Management (IdM) domain or to Active Directory, authselect is configured automatically by the domain-join tooling (`ipa-client-``install` for IdM, and `realm join` through SSSD for Active Directory). Do not manually alter the authselect profile these tools configure, as doing so can disrupt domain authentication. If a change is required (for example, to enable a feature covered by this section), first record the current settings with `authselect current` so the configuration can be restored, then make the change through authselect and run `authselect apply-changes`.

<a id="rec-5-3-2-1"></a>

### 5.3.2.1 Ensure PAM is managed by an active authselect profile (Automated)

*PDF pages 655-658*

> **Derived for automation** (not CIS text): packages install: authselect

#### Profile Applicability

- Level 1 - Server

#### Description

authselect renders and manages the system's PAM configuration from a single active profile. When PAM is managed by authselect, the effective `/etc/pam.d/system-``auth` and `/etc/pam.d/password-auth` files are generated from that profile and their consistency can be verified, providing one supported, reproducible source of truth for authentication configuration.

#### Rationale

A custom profile is required to customize many of the PAM options.

Modifications made to a default profile may be overwritten during an update.

When you deploy a profile, the profile is applied to every user logging into the given host.

#### Impact

Converting a system to authselect management regenerates `/etc/pam.d/system-``auth` and `/etc/pam.d/password-auth` from the active profile, overwriting any manual edits to those files.

On Amazon Linux 2023, PAM is not managed by authselect by default: `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are files shipped by the `pam` package. Selecting a profile with `--force` replaces `system-auth`, `password-auth`, `postlogin`, `fingerprint-auth`, `smartcard-auth` and `/etc/nsswitch.conf` with links to files generated in `/etc/authselect`, and stores a backup of the replaced files in `/var/lib/authselect/backups/`. The `minimal` profile also removes `sss` from the `nsswitch.conf` maps, sets `hosts` to `resolve` `[!UNAVAIL=return] files myhostname dns`, sets `yescrypt` as the `pam_unix` hashing algorithm, and adds `pam_faildelay`. Review these changes before applying them to a system that uses SSSD or a customized `nsswitch.conf`.

#### Audit

Verify PAM is managed by an active authselect profile and the configuration is consistent with it.

Run the following command to verify an authselect profile is active:

```
# authselect current
```

Example output:

```
Profile ID: custom/custom-profile
Enabled features:
- with-faillock
- without-nullok
```

A returned Profile ID indicates an authselect profile is active.

Run the following command to verify the configuration is consistent with the active profile:

```
# authselect check
```

Example output:

```
Current configuration is valid.
```

A valid result indicates PAM is managed by authselect and has not been modified outside it.

**Note:** The `/etc/pam.d/system-auth` and `/etc/pam.d/password-``auth` files are generated by authselect and are the configuration enforced at runtime. If `authselect check` reports the configuration is not valid, PAM has been modified outside authselect.

#### Remediation

Configure the system to manage PAM through an authselect profile.

On Amazon Linux 2023, install authselect first:

```
# dnf install authselect
```

Create a custom profile based on the `minimal` profile (local users), select it with the features used by this Benchmark, and apply it:

```
# authselect create-profile custom-profile -b minimal
# authselect select custom/custom-profile with-faillock without-nullok --force
# authselect apply-changes
```

`--force` is required on a system not previously managed by authselect. authselect stores a backup of the files it replaces in `/var/lib/authselect/backups/`.

**Note:** On a system that authenticates through SSSD (for example, a host joined to an IdM or Active Directory domain), use the `sssd` profile as the base instead of `minimal`. A custom profile is required because `pam_pwhistory` is added to the profile templates; authselect 1.2.5 does not provide it as a feature.

If `authselect check` reports the configuration is not valid, restore a valid configuration as described in the section overview.

#### Default Value

`authselect` is not installed, and PAM is not managed by an authselect profile: `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are files shipped by the `pam` package.

#### References

1. NIST SP 800-53:rev5:CM-6 (1)

2. NIST CSF 2.0: PR.PS-01

3. authselect(8)

4. https://docs.oracle.com/en/operating-systems/oracle-linux/9/userauth/OL9-USERAUTH.pdf

5. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_authentication_and_authorization_in_rhel/configuring-user-authentication-using-authselect_configuring-authentication-and-authorization-in-rhel#creating-and-deploying-your-own-authselect-profile_configuring-user-authentication-using-authselect

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.6 Securely Manage Enterprise Assets and Software<br>Securely manage enterprise assets and software. Example implementations include managing configuration through version- controlled-infrastructure-as-code and accessing administrative interfaces over secure network protocols, such as Secure Shell (SSH) and Hypertext Transfer Protocol Secure (HTTPS). Do not use insecure management protocols, such as Telnet (Teletype Network) and HTTP, unless operationally essential. | ● | ● | ● |
| v7 | 5.4 Deploy System Configuration Management Tools<br>Deploy system configuration management tools that will automatically enforce and redeploy configuration settings to systems at regularly scheduled intervals. |  | ● | ● |

#### Additional Information

With the option `--base-on=BASE-ID` (or `-b=BASE-ID`) a new profile is based on the profile named BASE-ID.

The base profile location is determined with these steps:

1. If BASE-ID starts with the prefix `custom/` it is a custom profile.

2. Try if BASE-ID is found in vendor profiles.

3. Try if BASE-ID is found in default profiles.

4. Return an error.

The authselect option `--force` (or `-f`) causes authselect to write changes even when the previous configuration was not created by authselect (for example, files created by another tool or by manual changes). This option automatically backs up system files before writing any change unless `--nobackup` is set.

Example:

```
# authselect select custom/custom-profile --backup=PAM_CONFIG_BACKUP --force
```

**Note:** The PAM and authselect packages must be versions `pam-1.5.1-8` and `authselect-1.2.5-1` or newer.

<a id="rec-5-3-2-2"></a>

### 5.3.2.2 Ensure pam_faillock module is enabled (Automated)

*PDF pages 659-661*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pam_faillock.so` module maintains a list of failed authentication attempts per user during a specified interval and locks the account in case there were more than the configured number of consecutive failed authentications (this is defined by the `deny` parameter in the faillock configuration). It stores the failure records into per-user files in the tally directory.

#### Rationale

Locking out user IDs after n unsuccessful consecutive login attempts mitigates brute force password attacks against your systems.

#### Impact

Enabling `pam_faillock` introduces account-lockout behavior: after the configured number of consecutive failed authentication attempts an account is locked for the configured interval. An aggressive threshold can lock out legitimate users and become a self-inflicted denial-of-service vector, so confirm the lockout thresholds are appropriate for the environment and be familiar with the unlock procedure (`faillock --user` `<name> --reset`).

#### Audit

Verify the pam_faillock module is enabled in the effective PAM configuration on an authselect-managed system.

1. Run the following command to verify the configuration is managed by authselect and is consistent with the active profile:

```
# authselect check
```

Example output:

```
Current configuration is valid.
```

2. Run the following command to verify the `pam_faillock.so` lines are present in the effective files PAM reads at runtime:

```
# grep -P -- '\bpam_faillock\.so\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

An `auth` preauth line, an `auth` authfail line, and an `account` line for `pam_faillock.so` in both files indicate the module is enabled.

Example output:

```
/etc/pam.d/system-auth:auth        required      pam_faillock.so preauth /etc/pam.d/system-auth:auth        required      pam_faillock.so authfail /etc/pam.d/system-auth:account     required      pam_faillock.so /etc/pam.d/password-auth:auth      required      pam_faillock.so preauth /etc/pam.d/password-auth:auth      required      pam_faillock.so authfail /etc/pam.d/password-auth:account   required      pam_faillock.so
```

**Note:** `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are generated by authselect and are the configuration enforced at runtime. If `authselect check` reports the configuration is not valid, PAM has been modified outside authselect and these files are not authoritative.

#### Remediation

On a system already managed by an authselect profile, run the following commands to enable the faillock feature and apply the changes:

```
# authselect enable-feature with-faillock
# authselect apply-changes
```

authselect regenerates `/etc/pam.d/system-auth` and `/etc/pam.d/password-``auth` with the pam_faillock.so lines.

If the system is not yet managed by authselect, or `authselect check` reports the configuration is not valid, first establish or restore the profile as described in the section overview, then run the commands above.

#### Default Value

`pam_faillock.so` is not configured in `/etc/pam.d/system-auth` or `/etc/pam.d/password-auth`.

#### References

1. NIST SP 800-53:rev5:AC-7

2. NIST CSF 2.0: PR.AA-03

3. pam_faillock(8) - Linux man page

4. faillock(8) - Linux man page

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-2-3"></a>

### 5.3.2.3 Ensure pam_pwquality module is enabled (Automated)

*PDF pages 662-664*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pam_pwquality.so` module performs password quality checking. This module can be plugged into the password stack of a given service to provide strength-checking for passwords. The code was originally based on pam_cracklib module and the module is backwards compatible with its options.

The action of this module is to prompt the user for a password and check its strength against a system dictionary and a set of rules for identifying poor choices.

The first action is to prompt for a single password, check its strength and then, if it is considered strong, prompt for the password a second time (to verify that it was typed correctly on the first occasion). All being well, the password is passed on to subsequent modules to be installed as the new authentication token.

#### Rationale

Use of unique, complex passwords helps to increase the time and resources required to compromise the password.

#### Impact

`pam_pwquality` enforces password-complexity requirements when users set or change passwords. Overly strict complexity settings can frustrate users, increase help-desk password-reset volume, and encourage insecure workarounds, so complexity thresholds should be balanced against usability.

#### Audit

Verify the pam_pwquality module is enabled in the effective PAM configuration on an authselect-managed system.

1. Run the following command to verify the configuration is managed by authselect and is consistent with the active profile:

```
# authselect check
```

Example output:

```
Current configuration is valid.
```

2. Run the following command to verify the `pam_pwquality.so` line is present in the effective files PAM reads at runtime:

```
# grep -P -- '\bpam_pwquality\.so\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

A `password` (`requisite` or `required`) line for `pam_pwquality.so` in both files indicates the module is enabled.

Example output:

```
/etc/pam.d/system-auth:password    requisite     pam_pwquality.so local_users_only /etc/pam.d/password-auth:password  requisite     pam_pwquality.so local_users_only
```

**Note:** `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are generated by authselect and are the configuration enforced at runtime. If `authselect check` reports the configuration is not valid, PAM has been modified outside authselect and these files are not authoritative.

#### Remediation

pam_pwquality is part of the default authselect profiles, so a system using a default profile already provides it.

On a system already managed by an authselect profile, ensure the active profile includes pam_pwquality:

- The default profiles include it; no change is required.

- If a custom profile has removed it, add the following line to the custom profile's `system-auth` and `password-auth` templates in `/etc/authselect/custom/<profile>/`:

```
password    requisite    pam_pwquality.so
```

Then apply the configuration:

```
# authselect apply-changes
```

If the system is not yet managed by authselect, or `authselect check` reports the configuration is not valid, first establish or restore the profile as described in the section overview.

**Note:** `pam_pwquality` is a base-profile module; there is no `with-``pwquality` feature to enable (unlike `with-faillock`).

#### Default Value

`/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` contain `password` `requisite pam_pwquality.so try_first_pass local_users_only` `retry=3 authtok_type=` (files shipped by the `pam` package).

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-2-4"></a>

### 5.3.2.4 Ensure pam_pwhistory module is enabled (Automated)

*PDF pages 665-668*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pam_pwhistory.so` module saves the last passwords for each user in order to force password change history and keep the user from alternating between the same password too frequently.

#### Rationale

Requiring users not to reuse their passwords makes it less likely that an attacker will be able to guess the password or use a compromised password.

#### Impact

`pam_pwhistory` prevents reuse of recently used passwords by recording password history. Users may need more effort to choose a new password that has not been used recently, and a larger remembered-history depth increases that effort.

#### Audit

Verify the pam_pwhistory module is enabled in the effective PAM configuration on an authselect-managed system.

1. Run the following command to verify the configuration is managed by authselect and is consistent with the active profile:

```
# authselect check
```

Example output:

```
Current configuration is valid.
```

2. Run the following command to verify the `pam_pwhistory.so` line is present in the effective files PAM reads at runtime:

```
# grep -P -- '\bpam_pwhistory\.so\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

A `password` (`requisite` or `required`) line for `pam_pwhistory.so` in both files indicates the module is enabled.

Example output:

```
/etc/pam.d/system-auth:password    requisite     pam_pwhistory.so remember=24 enforce_for_root use_authtok
/etc/pam.d/password-auth:password  requisite     pam_pwhistory.so remember=24 enforce_for_root use_authtok
```

**Note:** `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are generated by authselect and are the configuration enforced at runtime. If `authselect check` reports the configuration is not valid, PAM has been modified outside authselect and these files are not authoritative.

#### Remediation

authselect 1.2.5, shipped with Amazon Linux 2023, has no `with-pwhistory` feature (`authselect enable-feature with-pwhistory` fails with `Unknown profile` `feature`), so `pam_pwhistory.so` is added to the active custom profile.

On a system using a custom authselect profile, add the following line to the password stack of the profile's `system-auth` and `password-auth` templates in `/etc/authselect/custom/<profile>/`, directly after the `pam_pwquality.so` line:

```
password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
```

Example:

```
#!/usr/bin/env bash

{
   l_profile="$(head -1 /etc/authselect/authselect.conf | grep 'custom/')"
   for l_pam_file in system-auth password-auth; do
      l_file="/etc/authselect/$l_profile/$l_pam_file"
      grep -Pq -- '^\h*password\h+(requisite|required)\h+pam_pwhistory\.so\b' "$l_file" || \
         sed -ri '/^\s*password\s+requisite\s+pam_pwquality\.so/a password requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok' "$l_file"
   done
   authselect apply-changes
}
```

authselect regenerates `/etc/pam.d/system-auth` and `/etc/pam.d/password-``auth` with the `pam_pwhistory.so` line.

If the system is not yet managed by a custom authselect profile, or `authselect` `check` reports the configuration is not valid, first establish or restore the profile as described in the section overview, then add the line as above.

#### Default Value

`pam_pwhistory.so` is not configured in `/etc/pam.d/system-auth` or `/etc/pam.d/password-auth`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-2-5"></a>

### 5.3.2.5 Ensure pam_unix module is enabled (Automated)

*PDF pages 669-671*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pam_unix.so` module is the standard Unix authentication module. It uses standard calls from the system's libraries to retrieve and set account information as well as authentication. Usually this is obtained from the `/etc/passwd` and the `/etc/shadow` file as well if shadow is enabled.

#### Rationale

Requiring users to use authentication makes it less likely that an attacker will be able to access the system.

#### Impact

`pam_unix` is included in the default authselect profiles and provides standard local password authentication, so ensuring the active profile includes it has no adverse operational impact on a default configuration.

#### Audit

Verify the pam_unix module is enabled in the effective PAM configuration on an authselect-managed system.

1. Run the following command to verify the configuration is managed by authselect and is consistent with the active profile:

```
# authselect check
```

Example output:

```
Current configuration is valid.
```

2. Run the following command to verify the `pam_unix.so` lines are present in the effective files PAM reads at runtime:

```
# grep -P -- '\bpam_unix\.so\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

An `auth` line, an `account` line, a `password` line, and a `session` line for `pam_unix.so` in both files indicate the module is enabled.

Example output:

```
/etc/pam.d/system-auth:auth        sufficient    pam_unix.so /etc/pam.d/system-auth:account     required      pam_unix.so /etc/pam.d/system-auth:password    sufficient    pam_unix.so /etc/pam.d/system-auth:session     required      pam_unix.so /etc/pam.d/password-auth:auth      sufficient    pam_unix.so /etc/pam.d/password-auth:account   required      pam_unix.so /etc/pam.d/password-auth:password  sufficient    pam_unix.so /etc/pam.d/password-auth:session   required      pam_unix.so
```

**Note:** `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are generated by authselect and are the configuration enforced at runtime. If `authselect check` reports the configuration is not valid, PAM has been modified outside authselect and these files are not authoritative.

#### Remediation

pam_unix is part of the default authselect profiles, so a system using a default profile already provides it.

On a system already managed by an authselect profile, ensure the active profile includes pam_unix:

- The default profiles include it; no change is required.

- If a custom profile has removed it, restore its `auth`, `account`, `password`, and `session` pam_unix.so entries to the custom profile's `system-auth` and `password-auth` templates in `/etc/authselect/custom/<profile>/` (copy them from the corresponding default profile under `/usr/share/authselect/default/<profile>/`).

Then apply the configuration:

```
# authselect apply-changes
```

If the system is not yet managed by authselect, or `authselect check` reports the configuration is not valid, first establish or restore the profile as described in the section overview.

**Note:** `pam_unix` is a base-profile module; there is no `with-unix` feature to enable (unlike `with-faillock`).

#### Default Value

`/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` contain `pam_unix.so` auth, account, password and session lines (files shipped by the `pam` package).

#### References

1. NIST SP 800-53:rev5:IA-2

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.3.3 Configure PAM Arguments

The Recommendations in this subsection cover the arguments of the `pam_faillock`, `pam_pwquality`, `pam_pwhistory`, and `pam_unix` modules.

Pluggable Authentication Modules (PAM) uses arguments to pass information to a pluggable module during authentication for a particular module type. These arguments allow the PAM configuration files for particular programs to use a common PAM module but in different ways.

Invalid arguments are ignored and do not otherwise affect the success or failure of the PAM module. When an invalid argument is passed, an error is usually written to the system log (on Amazon Linux 2023, the systemd journal; view it with `journalctl`). However, since the reporting method is controlled by the PAM module, the module must be written correctly to log the error.

## 5.3.3.1 Configure pam_faillock module

The Recommendations in this subsection configure the `pam_faillock` module's account-lockout behavior: the number of failed authentication attempts before an account is locked, how long a locked account remains locked, and whether the root account is subject to lockout.

`faillock.conf` provides a way to configure the settings for locking a user after multiple failed authentication attempts, and is read by the `pam_faillock` module.

The `pam_faillock` module must first be enabled through the active authselect profile (via the profile's faillock feature) for these settings to take effect. On an authselect-managed system, `authselect apply-changes` regenerates the PAM configuration from the profile template, including any arguments placed inline on the `pam_faillock.so` lines, so inline arguments are not durable. Because authselect does not manage `/etc/security/faillock.conf`, it is the durable and preferred location for the lockout values configured in this section.

`faillock.conf` uses a simple `name = value` format, with comments starting with `#`. Whitespace at the start of a line, at the end of a line, and around the `=` sign is ignored.

Options relevant to this section:

- `deny=<n>`: lock the account after `<n>` consecutive failed authentication attempts within the `fail_interval` window. A value of 0 disables the lockout. The default is 3.

- `fail_interval=<n>`: the interval, in seconds, within which the consecutive failures counted by `deny` must occur. The default is 900 (15 minutes).

- `unlock_time=<n>`: re-enable access `<n>` seconds after the lockout. A value of 0 means the account is not automatically unlocked and must be reset with the `faillock(8)` command. The default is 600 (10 minutes).

- `even_deny_root`: apply the lockout to the root account as well as regular accounts.

- `root_unlock_time=<n>`: implies `even_deny_root`; re-enable access to the root account `<n>` seconds after lockout. If not set, it defaults to the `unlock_time` value.

See `faillock.conf(5)` for the complete set of options.

Example `/etc/security/faillock.conf`:

```
deny=5
unlock_time=900
even_deny_root
```

**Note:** A locked account is re-enabled automatically after `unlock_time` elapses, or can be unlocked immediately by resetting its failure records with the following command:

```
# faillock --user <username> --reset
```

**Note:** On Amazon Linux 2023, `pam_faillock` stores failure records in `/run/faillock`, which `systemd-tmpfiles` creates at boot from `/usr/lib/tmpfiles.d/pam.conf`. `pam_faillock` does not create the directory itself; if it is removed, failures are not recorded until it is recreated (for example, with `systemd-tmpfiles --create` `/usr/lib/tmpfiles.d/pam.conf`).

<a id="rec-5-3-3-1-1"></a>

### 5.3.3.1.1 Ensure password failed attempts lockout is configured (Automated)

*PDF pages 674-675*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pam_faillock` module locks an account after a number of consecutive failed authentication attempts. The `deny` option, set in `/etc/security/faillock.conf`, defines that threshold: the number of consecutive failed authentication attempts after which the account is locked. A value of `0` disables the lockout.

#### Rationale

Locking an account after a defined number of consecutive failed authentication attempts limits the number of password guesses an attacker can make in a short period, mitigating brute force and password-spraying attacks. Setting `deny` to a low, non-zero value ensures an account is locked before an attacker can attempt a large number of credentials.

#### Audit

Run the following command to verify that the number of failed authentication attempts before the account is locked is no greater than `5` and meets local site policy:

```
# grep -Pi -- '^\h*deny\h*=\h*[1-5]\b' /etc/security/faillock.conf
```

Example output:

```
deny = 5
```

Run the following command to verify that the `deny` argument has not been set, or is set to 5 or less and meets local site policy:

```
# grep -Pi -- '^\h*auth\h+(requisite|required|sufficient)\h+pam_faillock\.so\h+([^#\n\r]+\h+)?deny\h*=\h*(0|[6-9]|[1-9][0-9]+)\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Create or edit the following line in `/etc/security/faillock.conf` setting the `deny` option to `5` or less:

```
deny = 5
```

Run the following script to remove the `deny` argument from the `pam_faillock.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*auth\s+(requisite|required|sufficient)\s+pam_faillock\.so.*)(\s+deny\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`deny` is not set in `/etc/security/faillock.conf`; the default is `3`.

#### References

1. NIST SP 800-53:rev5:AC-7 a

2. NIST CSF 2.0: PR.AA-03

3. faillock.conf(5)

4. pam_faillock(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.10 Enforce Automatic Device Lockout on Portable End-User Devices<br>Enforce automatic device lockout following a predetermined threshold of local failed authentication attempts on portable end- user devices, where supported. For laptops, do not allow more than |  | ● | ● |
| v8 | 20 failed authentication attempts; for tablets and smartphones, no<br>more than 10 failed authentication attempts. Example implementations include Microsoft® InTune Device Lock and Apple® Configuration Profile maxFailedAttempts. |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-1-2"></a>

### 5.3.3.1.2 Ensure password unlock time is configured (Automated)

*PDF pages 676-678*

#### Profile Applicability

- Level 1 - Server

#### Description

The `unlock_time` option, set in `/etc/security/faillock.conf`, controls how long a locked account remains locked before access is automatically re-enabled. Access is restored `unlock_time` seconds after the account is locked. A value of `0` means the account is never automatically unlocked and access can only be restored by resetting the faillock entries with the `faillock(8)` command.

#### Rationale

A nonzero `unlock_time` automatically restores access after the configured interval, balancing protection against brute force attacks with the operational cost of locked-out accounts and reducing administrative overhead. Setting `unlock_time` to `0` maximizes protection by keeping an account locked until an administrator resets it, at the cost of requiring manual recovery.

#### Impact

Use of `unlock_time=0` may allow an attacker to cause denial of service to legitimate users. This will also require a systems administrator with elevated privileges to unlock the account.

#### Audit

Run the following command to verify that the time in seconds before the account is unlocked is either `0` (never) or `900` (15 minutes) or more and meets local site policy:

```
# grep -Pi -- '^\h*unlock_time\h*=\h*(0|9[0-9][0-9]|[1-9][0-9]{3,})\b' /etc/security/faillock.conf
```

Example output:

```
unlock_time = 900
```

Run the following command to verify that the `unlock_time` argument has not been set, or is either `0` (never) or `900` (15 minutes) or more and meets local site policy:

```
# grep -Pi -- '^\h*auth\h+(requisite|required|sufficient)\h+pam_faillock\.so\h+([^#\n\r]+\h+)?unlock_time\h*=\h*([1-9]|[1-9][0-9]|[1-8][0-9][0-9])\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Set password unlock time to conform to site policy. `unlock_time` should be `0` (never), or `900` seconds or greater.

Edit `/etc/security/faillock.conf` and update or add the following line:

```
unlock_time = 900
```

Run the following script to remove the `unlock_time` argument from the `pam_faillock.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*auth\s+(requisite|required|sufficient)\s+pam_faillock\.so.*)(\s+unlock_time\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`unlock_time` is not set in `/etc/security/faillock.conf`; the default is `600`.

#### References

1. NIST SP 800-53:rev5:AC-7 b

2. NIST CSF 2.0: PR.AA-03

3. faillock.conf(5)

4. pam_faillock(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

**Note:**

- The directory that `pam_faillock` uses to store failure records is usually cleared on system boot, so access is also re-enabled after a reboot. If that is undesirable, set a different tally directory with the `dir` option.

- It is usually undesirable to permanently lock out users, as they can easily become the target of a denial-of-service attack unless usernames are random and kept secret from potential attackers.

- The maximum configurable value for `unlock_time` is `604800` (7 days).

<a id="rec-5-3-3-1-3"></a>

### 5.3.3.1.3 Ensure password failed attempts lockout includes root account (Automated)

*PDF pages 679-682*

#### Profile Applicability

- Level 2 - Server

#### Description

`even_deny_root`: the root account can become locked as well as regular accounts.

`root_unlock_time=n`: this option implies `even_deny_root`. Allow access to the root account `n` seconds after it is locked. If the option is not specified, the value is the same as that of the `unlock_time` option.

#### Rationale

By default the root account is exempt from `pam_faillock` lockout, leaving it able to be subjected to unlimited password-guessing attempts. Because root is a high-value target, including it in the lockout with `even_deny_root` applies the same brute force protection to the most privileged account. A finite `root_unlock_time` can be used to balance this protection against the need to recover the root account.

#### Impact

Enabling `even_deny_root` causes the root account to be locked after repeated failed authentication attempts, the same as any other account. On a system with no alternate privileged access path (for example, no `sudo`-capable user and no console or single-user recovery), a locked root account can block emergency administration. Before enabling this on remote or headless systems, ensure an alternate recovery path exists, or set a finite `root_unlock_time` so the root account unlocks automatically after the configured interval. Setting `root_unlock_time=0` keeps the root account locked until an administrator resets the faillock entries, which may cause a denial of service to legitimate administrators.

#### Audit

Run the following command to verify that `even_deny_root` and/or `root_unlock_time` is enabled:

```
# grep -Pi -- '^\h*(even_deny_root|root_unlock_time\h*=\h*\d+)\b' /etc/security/faillock.conf
```

Example output:

```
even_deny_root
```

**- AND/OR -**

```
root_unlock_time = 60
```

Run the following command to verify that **- IF -** `root_unlock_time` is set, it is set to `60` (One minute) or more:

```
# grep -Pi -- '^\h*root_unlock_time\h*=\h*([1-9]|[1-5][0-9])\b' /etc/security/faillock.conf
```

Nothing should be returned.

Run the following command to check the `pam_faillock.so` module for the `root_unlock_time` argument. Verify **- IF -** `root_unlock_time` is set, it is set to `60` (One minute) or more:

```
# grep -Pi -- '^\h*auth\h+([^#\n\r]+\h+)pam_faillock\.so\h+([^#\n\r]+\h+)?root_unlock_time\h*=\h*([1-9]|[1-5][0-9])\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Edit `/etc/security/faillock.conf`:

- Remove or update any line containing `root_unlock_time`, **- OR -** set it to a value of `60` or more

- Update or add the following line:

```
even_deny_root
```

Run the following script to remove the `even_deny_root` and `root_unlock_time` arguments from the `pam_faillock.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*auth\s+(.*)\s+pam_faillock\.so.*)(\s+even_deny_root)(.*$)/\1\4/' "$l_authselect_file"
     sed -ri 's/(^\s*auth\s+(.*)\s+pam_faillock\.so.*)(\s+root_unlock_time\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`even_deny_root` and `root_unlock_time` are not set; the root account is not locked by `pam_faillock`.

#### References

1. NIST SP 800-53:rev5:AC-7 b

2. NIST CSF 2.0: PR.AA-03

3. faillock.conf(5)

4. pam_faillock(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.3.3.2 Configure pam_pwquality module

The Recommendations in this subsection configure the pam_pwquality module's password-quality requirements: minimum length, character complexity, the number of changed characters, limits on repeated and sequential characters, dictionary checking, and whether these requirements apply to the root account.

The `pam_pwquality.so` module checks the strength of passwords. It performs checks such as making sure a password is not a dictionary word, that it is a certain length, and that it contains a mix of characters (for example alphabetic, numeric, and other classes). These checks are configurable by any of:

- use of the module arguments on the `pam_pwquality.so` line

- modifying the `/etc/security/pwquality.conf` configuration file

- creating a `.conf` file in the `/etc/security/pwquality.conf.d/` directory

`pam_pwquality` is enabled through the active authselect profile. Running `authselect apply-changes` regenerates the PAM configuration from the profile, so any pwquality arguments placed inline on the `pam_pwquality.so` lines are not durable; they are removed the next time the profile is applied. For this reason these settings must be set in `/etc/security/pwquality.conf` or in a `.conf` file in `/etc/security/pwquality.conf.d/` to be durable; a value configured only inline will not pass the audit and must be moved to the durable configuration.

pwquality reads the module arguments first, then `/etc/security/pwquality.conf`, then the `*.conf` files in `/etc/security/pwquality.conf.d/` in ASCII order, with the last value read taking precedence. The recommended durable location for these settings is a `.conf` file in `/etc/security/pwquality.conf.d/`.

Example `/etc/security/pwquality.conf.d/50-pwquality.conf` file:

```
minlen = 14
minclass = 4
difok = 2
maxrepeat = 3
maxsequence = 3
dictcheck = 1
enforce_for_root
```

<a id="rec-5-3-3-2-1"></a>

### 5.3.3.2.1 Ensure password number of changed characters is configured (Automated)

*PDF pages 684-686*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pwquality difok` option sets the number of characters in a password that must not be present in the old password.

#### Rationale

A new password that differs from the previous password in only a few characters can be trivially derived from a known, compromised, or expired password. Requiring that a minimum number of characters differ from the old password prevents users from making minor, predictable variations of a prior password when it is changed.

#### Audit

Run the following command to verify that the `difok` option is set to `2` or more and follows local site policy:

```
# grep -Psi -- '^\h*difok\h*=\h*([2-9]|[1-9][0-9]+)\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Example output:

```
/etc/security/pwquality.conf.d/50-pwdifok.conf:difok = 2
```

Verify returned value(s) are `2` or more and meet local site policy.

Run the following command to verify that `difok` is not set, is `2` or more, and conforms to local site policy:

```
# grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?difok\h*=\h*([0-1])\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Create or modify a file ending in `.conf` in the `/etc/security/pwquality.conf.d/` directory or the file `/etc/security/pwquality.conf` and add or modify the following line to set `difok` to `2` or more. Ensure setting conforms to local site policy:

```
difok = 2
```

Example:

```
# sed -ri 's/^\s*difok\s*=/# &/' /etc/security/pwquality.conf
# printf '%s\n' "" "difok = 2" >> /etc/security/pwquality.conf.d/50-pwdifok.conf
```

Run the following script to remove setting `difok` on the `pam_pwquality.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+difok\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`difok` is not set; the default is `1`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

3. pwquality.conf(5)

4. pam_pwquality(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-2-2"></a>

### 5.3.3.2.2 Ensure password length is configured (Automated)

*PDF pages 687-689*

#### Profile Applicability

- Level 1 - Server

#### Description

The `minlen` option sets the minimum acceptable length for a new password. When character-class credits are enabled (the default), each credited class can count as one additional character toward satisfying this minimum. The value cannot be set lower than

6.

#### Rationale

The effort required to guess or crack a password, particularly through offline brute-force attacks, grows rapidly as the password lengthens. Enforcing a minimum password length raises the work factor an attacker must expend and reduces the effectiveness of exhaustive guessing.

#### Audit

Run the following command to verify that password length is `14` or more characters, and conforms to local site policy:

```
# grep -Psi -- '^\h*minlen\h*=\h*(1[4-9]|[2-9][0-9]|[1-9][0-9]{2,})\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Example output:

```
/etc/security/pwquality.conf.d/50-pwlength.conf:minlen = 14
```

Verify returned value(s) are no less than `14` characters and meet local site policy.

Run the following command to verify that `minlen` is not set, or is `14` or more characters, and conforms to local site policy:

```
# grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?minlen\h*=\h*([0-9]|1[0-3])\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Create or modify a file ending in `.conf` in the `/etc/security/pwquality.conf.d/` directory or the file `/etc/security/pwquality.conf` and add or modify the following line to set password length of `14` or more characters. Ensure that password length conforms to local site policy.

Example:

```
# sed -ri 's/^\s*minlen\s*=/# &/' /etc/security/pwquality.conf
# printf '%s\n' "" "minlen = 14" >> /etc/security/pwquality.conf.d/50-pwlength.conf
```

Run the following script to remove setting `minlen` on the `pam_pwquality.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+minlen\s*=\s*[0-9]+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`minlen` is not set; the default is `8`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

3. pwquality.conf(5)

4. pam_pwquality(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-2-3"></a>

### 5.3.3.2.3 Ensure password complexity is configured (Manual)

*PDF pages 690-694*

#### Profile Applicability

- Level 1 - Server

#### Description

Password complexity can be set through:

- `minclass`: the minimum number of classes of characters required in a new password (digits, uppercase, lowercase, others). For example, `minclass = 4` requires digits, uppercase, lowercase, and special characters.

- `dcredit`: the maximum credit for having digits in the new password. If less than `0`, it is the minimum number of digits in the new password. For example, `dcredit = -1` requires at least one digit.

- `ucredit`: the maximum credit for having uppercase characters in the new password. If less than `0`, it is the minimum number of uppercase characters in the new password. For example, `ucredit = -1` requires at least one uppercase character.

- `ocredit`: the maximum credit for having other characters in the new password. If less than `0`, it is the minimum number of other characters in the new password. For example, `ocredit = -1` requires at least one special character.

- `lcredit`: the maximum credit for having lowercase characters in the new password. If less than `0`, it is the minimum number of lowercase characters in the new password. For example, `lcredit = -1` requires at least one lowercase character.

#### Rationale

Requiring a password to draw from multiple classes of characters (digits, uppercase letters, lowercase letters, and other characters) enlarges the pool of possible passwords an attacker must search. A larger keyspace increases the password's resistance to guessing and brute-force attacks.

#### Impact

**CIS password complexity requirements may differ from those mandated by local** **site policy or other frameworks; where they conflict, adherence to site-specific** **policy is imperative.**

#### Audit

Run the following command to verify that complexity conforms to local site policy:

```
# grep -Psi -- '^\h*(minclass|[dulo]credit)\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Example output:

```
/etc/security/pwquality.conf.d/50-pwcomplexity.conf:minclass = 4
```

**- AND/OR -**

```
/etc/security/pwquality.conf.d/50-pwcomplexity.conf:dcredit = -1 /etc/security/pwquality.conf.d/50-pwcomplexity.conf:ucredit = -1 /etc/security/pwquality.conf.d/50-pwcomplexity.conf:ocredit = -1 /etc/security/pwquality.conf.d/50-pwcomplexity.conf:lcredit = -1
```

Run the following command to verify that:

- `minclass` is not set to less than `4`

- `dcredit`, `ucredit`, `lcredit`, and `ocredit` are not set to `0` or greater

```
# grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?(minclass=[0-3]|[dulo]credit=[^-]\d*)\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Create or modify a file ending in `.conf` in the `/etc/security/pwquality.conf.d/` directory or the file `/etc/security/pwquality.conf` and add or modify the following line to set:

- `minclass = 4`

**- AND/OR -**

- `dcredit = -_N_`

- `ucredit = -_N_`

- `ocredit = -_N_`

- `lcredit = -_N_`

Example:

```
# sed -ri 's/^\s*minclass\s*=/# &/' /etc/security/pwquality.conf
# printf '\n%s' "minclass = 4" >> /etc/security/pwquality.conf.d/50-pwcomplexity.conf
```

**- AND/OR -**

```
# sed -ri 's/^\s*[dulo]credit\s*=/# &/' /etc/security/pwquality.conf
# printf '%s\n' "" "dcredit = -1" "ucredit = -1" "ocredit = -1" "lcredit = -1" > /etc/security/pwquality.conf.d/50-pwcomplexity.conf
```

Run the following script to remove setting `minclass`, `dcredit`, `ucredit`, `lcredit`, and `ocredit` on the `pam_pwquality.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+minclass\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+dcredit\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+ucredit\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+lcredit\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+ocredit\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

**Note:** CIS password complexity requirements may differ from those mandated by local site policy or other frameworks; where they conflict, adherence to site-specific policy is imperative.

#### Default Value

`minclass`, `dcredit`, `ucredit`, `lcredit` and `ocredit` are not set; each defaults to

`0`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

3. pwquality.conf(5)

4. pam_pwquality(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-2-4"></a>

### 5.3.3.2.4 Ensure password same consecutive characters is configured (Automated)

*PDF pages 695-696*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pwquality maxrepeat` option sets the maximum number of allowed same consecutive characters in a new password.

#### Rationale

Long runs of a single repeated character are low in entropy and are among the first patterns tried by password-guessing tools. Limiting the number of consecutive identical characters allowed in a password forces greater variety and increases the difficulty of guessing it.

#### Audit

Run the following command to verify that the `maxrepeat` option is set to `3` or less, not `0`, and follows local site policy:

```
# grep -Psi -- '^\h*maxrepeat\h*=\h*[1-3]\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Example output:

```
/etc/security/pwquality.conf.d/50-pwrepeat.conf:maxrepeat = 3
```

Verify returned value(s) are `3` or less, not `0`, and meet local site policy.

Run the following command to verify that `maxrepeat` is not set, is `3` or less, not `0`, and conforms to local site policy:

```
# grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?maxrepeat\h*=\h*(0|[4-9]|[1-9][0-9]+)\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Create or modify a file ending in `.conf` in the `/etc/security/pwquality.conf.d/` directory or the file `/etc/security/pwquality.conf` and add or modify the following line to set `maxrepeat` to `3` or less and not `0`. Ensure setting conforms to local site policy:

Example:

```
# sed -ri 's/^\s*maxrepeat\s*=/# &/' /etc/security/pwquality.conf
# printf '%s\n' "" "maxrepeat = 3" >> /etc/security/pwquality.conf.d/50-pwrepeat.conf
```

Run the following script to remove setting `maxrepeat` on the `pam_pwquality.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+maxrepeat\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`maxrepeat` is not set; the default is `0` (disabled).

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

3. pwquality.conf(5)

4. pam_pwquality(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-2-5"></a>

### 5.3.3.2.5 Ensure password maximum sequential characters is configured (Automated)

*PDF pages 697-698*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pwquality maxsequence` option sets the maximum length of monotonic character sequences in the new password. Examples of such sequence are `12345` or `fedcb`. The check is disabled if the value is `0`.

**Note:** Most such passwords will not pass the simplicity check unless the sequence is only a minor part of the password.

#### Rationale

Monotonic character sequences such as 12345, abcde, or a keyboard walk are predictable and are commonly attempted by password-guessing tools. Limiting the maximum length of such a sequence in a new password removes an easily guessed construction pattern.

#### Audit

Run the following command to verify that the `maxsequence` option is set to `3` or less, not `0`, and follows local site policy:

```
# grep -Psi -- '^\h*maxsequence\h*=\h*[1-3]\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Example output:

```
/etc/security/pwquality.conf.d/50-pwmaxsequence.conf:maxsequence = 3
```

Verify returned value(s) are `3` or less, not `0`, and meet local site policy.

Run the following command to verify that `maxsequence` is not set, is `3` or less, not `0`, and conforms to local site policy:

```
# grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?maxsequence\h*=\h*(0|[4-9]|[1-9][0-9]+)\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Create or modify a file ending in `.conf` in the `/etc/security/pwquality.conf.d/` directory or the file `/etc/security/pwquality.conf` and add or modify the following line to set `maxsequence` to `3` or less and not `0`. Ensure setting conforms to local site policy:

Example:

```
# sed -ri 's/^\s*maxsequence\s*=/# &/' /etc/security/pwquality.conf
# printf '%s\n' "" "maxsequence = 3" >> /etc/security/pwquality.conf.d/50-pwmaxsequence.conf
```

Run the following script to remove setting `maxsequence` on the `pam_pwquality.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+maxsequence\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`maxsequence` is not set; the default is `0` (disabled).

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

3. pwquality.conf(5)

4. pam_pwquality(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-2-6"></a>

### 5.3.3.2.6 Ensure password dictionary check is enabled (Automated)

*PDF pages 699-700*

#### Profile Applicability

- Level 1 - Server

#### Description

The `pwquality dictcheck` option sets whether to check for the words from the `cracklib` dictionary.

#### Rationale

Passwords based on dictionary words are among the first candidates attempted by password-cracking tools. Checking a new password against the cracklib dictionary and rejecting dictionary-based passwords defeats dictionary attacks and reduces the likelihood of a password being successfully guessed.

#### Audit

Run the following command to verify that the `dictcheck` option is not set to `0` (disabled) in a pwquality configuration file:

```
# grep -Psi -- '^\h*dictcheck\h*=\h*0\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Nothing should be returned.

Run the following command to verify that the `dictcheck` option is not set to `0` (disabled) as a module argument in a PAM file:

```
# grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?dictcheck\h*=\h*0\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

Edit any file ending in `.conf` in the `/etc/security/pwquality.conf.d/` directory and/or the file `/etc/security/pwquality.conf` and comment out or remove any instance of `dictcheck = 0`:

Example:

```
# sed -ri 's/^\s*dictcheck\s*=/# &/' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Run the following script to remove setting `dictcheck` on the `pam_pwquality.so` module in the PAM files:

```
#!/usr/bin/env bash

{
   for l_pam_file in system-auth password-auth; do
     l_authselect_file="/etc/authselect/$(head -1 /etc/authselect/authselect.conf | grep 'custom/')/$l_pam_file"
     sed -ri 's/(^\s*password\s+(requisite|required|sufficient)\s+pam_pwquality\.so.*)(\s+dictcheck\s*=\s*\S+)(.*$)/\1\4/' "$l_authselect_file"
   done
   authselect apply-changes
}
```

#### Default Value

`dictcheck` is not set; the default is `1` (enabled).

#### References

1. NIST SP 800-53:rev5:IA-5

2. NIST CSF 2.0: PR.AA-03

3. pwquality.conf(5)

4. pam_pwquality(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-2-7"></a>

### 5.3.3.2.7 Ensure password quality is enforced for the root user (Automated)

*PDF pages 701-702*

#### Profile Applicability

- Level 1 - Server

#### Description

If the `pwquality enforce_for_root` option is enabled, the module will return error on failed check even if the user changing the password is root.

This option is off by default which means that just the message about the failed check is printed but root can change the password anyway.

#### Rationale

By default the pam_pwquality checks are not enforced when the root user sets a password: a failed quality check produces only a warning and the password is still accepted. Because the root account is the highest-value target on the system, allowing its password to be set without meeting the quality requirements applied to every other account leaves a significant gap. Enforcing password quality for root closes that gap.

#### Audit

Run the following command to verify that the `enforce_for_root` option is enabled in a pwquality configuration file:

```
# grep -Psi -- '^\h*enforce_for_root\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

Example output:

```
/etc/security/pwquality.conf.d/50-pwroot.conf:enforce_for_root
```

#### Remediation

Edit or add the following line in a `*.conf` file in `/etc/security/pwquality.conf.d` or in `/etc/security/pwquality.conf`:

Example:

```
# printf '%s\n' "" "enforce_for_root" >> /etc/security/pwquality.conf.d/50-pwroot.conf
```

#### Default Value

`enforce_for_root` is not set (disabled).

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

3. pwquality.conf(5)

4. pam_pwquality(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

**Note:** The root user is not asked for an old password, so the checks that compare the old and new password are not performed for the root user.

## 5.3.3.3 Configure pam_pwhistory module

The Recommendations in this subsection configure the `pam_pwhistory` module's password-history requirements: how many previous passwords are remembered, whether the history check applies to the root account, and that the module reuses the new password token from the PAM stack.

`pam_pwhistory` is a PAM module that remembers the last passwords set for each user in order to enforce password-change history and keep users from alternating between the same passwords too frequently. The previous password hashes are saved in the `/etc/security/opasswd` file.

**Note:** `pam_pwhistory` does not work together with Kerberos. In general it does not make much sense to use this module in conjunction with NIS or LDAP, since the old passwords are stored on the local machine and are not available on another machine for password-history checking. These settings apply only to accounts configured on the local system.

The options relevant to this section are:

- `remember=<N>`: the number of previous passwords saved for each user and checked against on a password change.

- `enforce_for_root`: if set, the history check is enforced for the root user as well.

- `use_authtok`: when changing a password, use the new password already provided by a previously stacked password module rather than prompting again.

The options are described in the `pam_pwhistory(8)` manual page.

**Enablement and durability (authselect)**

`pam_pwhistory` is enabled through the active authselect profile (see the Configure authselect section). Running `authselect apply-changes` regenerates the PAM configuration files (`/etc/pam.d/system-auth` and `/etc/pam.d/password-auth`) from the active profile, so arguments placed inline on the `pam_pwhistory.so` lines are not durable unless they are part of the profile.

The `pam_pwhistory` module shipped with Amazon Linux 2023 (`pam` 1.5.1) does not read `/etc/security/pwhistory.conf`; a value set in that file has no effect. `remember`, `enforce_for_root` and `use_authtok` are all module-line arguments, so their durable home is the active custom authselect profile's `system-auth` and `password-auth` templates. authselect 1.2.5 has no `with-pwhistory` feature, so the `pam_pwhistory.so` line itself is also added to those templates. Add or edit the line there and run `authselect apply-changes`.

An example `pam_pwhistory.so` line:

```
password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
```

<a id="rec-5-3-3-3-1"></a>

### 5.3.3.3.1 Ensure password history remember is configured (Automated)

*PDF pages 705-706*

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/security/opasswd` file stores users' old passwords and can be checked to ensure that users are not recycling recent passwords. The number of passwords remembered is set by the `remember` argument of the `pam_pwhistory` module.

- `remember=<N>`: `<N>` is the number of old passwords to remember.

#### Rationale

Remembering a number of previously used passwords and checking new passwords against them prevents users from cycling back to a recently used (and possibly compromised or expired) password. This defeats password reuse and makes it less likely that an attacker can reuse or guess a password the account has used before.

#### Audit

Run the following command to verify that the `remember` argument is set to `24` or more on the `pam_pwhistory.so` lines in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth`, and meets local site policy:

```
# grep -Pi -- '^\h*password\h+(requisite|required)\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?remember=(2[4-9]|[3-9][0-9]|[1-9][0-9]{2,})\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

A line should be returned for both files.

Example output:

```
/etc/pam.d/system-auth:password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
/etc/pam.d/password-auth:password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
```

**Note:** The `pam_pwhistory` module shipped with Amazon Linux 2023 (`pam` 1.5.1) does not read `/etc/security/pwhistory.conf`; `remember` must be set as an argument on the module line. On an authselect-managed system, set it in the active custom profile's `system-auth` and `password-``auth` templates so that it persists across `authselect apply-changes`.

#### Remediation

Edit the `pam_pwhistory.so` line in the password stack of the active custom profile's `system-auth` and `password-auth` templates in `/etc/authselect/custom/<profile>/` so that it includes `remember=24` or more:

```
password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
```

Run the following script to set `remember=24` on the `pam_pwhistory.so` line in the active custom profile and apply the change:

```
#!/usr/bin/env bash

{
   l_profile="$(head -1 /etc/authselect/authselect.conf | grep 'custom/')"
   for l_pam_file in system-auth password-auth; do
      sed -ri '/pam_pwhistory\.so/ { s/\s+remember=\S+//; s/(pam_pwhistory\.so)/\1 remember=24/ }' "/etc/authselect/$l_profile/$l_pam_file"
   done
   authselect apply-changes
}
```

If the `pam_pwhistory.so` line is not present, add it as described in the recommendation to ensure the `pam_pwhistory` module is enabled.

#### Default Value

`pam_pwhistory` is not configured in `/etc/pam.d/system-auth` or `/etc/pam.d/password-auth`. When the module is used without `remember`, it remembers 10 passwords.

#### References

1. NIST SP 800-53:rev5:IA-5 f

2. NIST CSF 2.0: PR.AA-01

3. pam_pwhistory(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-3-2"></a>

### 5.3.3.3.2 Ensure password history is enforced for the root user (Automated)

*PDF pages 707-708*

#### Profile Applicability

- Level 1 - Server

#### Description

If the `pwhistory enforce_for_root` option is enabled, the module will enforce password history for the root user as well.

#### Rationale

By default the password-history check does not apply to the root account, so root can be changed back to a recently used password even when history enforcement is configured for other users. Enabling `enforce_for_root` subjects root's password changes to the same history check. Because the root account is a high-value target, preventing reuse of a recent (and possibly compromised) root password closes that gap.

#### Audit

Run the following command to verify that the `enforce_for_root` argument is set on the `pam_pwhistory.so` lines in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth`:

```
# grep -Pi -- '^\h*password\h+(requisite|required)\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?enforce_for_root\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

A line should be returned for both files.

Example output:

```
/etc/pam.d/system-auth:password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
/etc/pam.d/password-auth:password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
```

**Note:** The `pam_pwhistory` module shipped with Amazon Linux 2023 (`pam` 1.5.1) does not read `/etc/security/pwhistory.conf`; `enforce_for_root` must be set as an argument on the module line. On an authselect-managed system, set it in the active custom profile's `system-``auth` and `password-auth` templates so that it persists across `authselect apply-changes`.

#### Remediation

Edit the `pam_pwhistory.so` line in the password stack of the active custom profile's `system-auth` and `password-auth` templates in `/etc/authselect/custom/<profile>/` so that it includes `enforce_for_root`:

```
password    requisite    pam_pwhistory.so remember=24 enforce_for_root use_authtok
```

Run the following script to add `enforce_for_root` to the `pam_pwhistory.so` line in the active custom profile and apply the change:

```
#!/usr/bin/env bash

{
   l_profile="$(head -1 /etc/authselect/authselect.conf | grep 'custom/')"
   for l_pam_file in system-auth password-auth; do
      sed -ri '/pam_pwhistory\.so/ { /enforce_for_root/! s/(pam_pwhistory\.so)/\1 enforce_for_root/ }' "/etc/authselect/$l_profile/$l_pam_file"
   done
   authselect apply-changes
}
```

If the `pam_pwhistory.so` line is not present, add it as described in the recommendation to ensure the `pam_pwhistory` module is enabled.

#### Default Value

`pam_pwhistory` is not configured, so `enforce_for_root` is not set.

#### References

1. NIST SP 800-53:rev5:IA-5

2. NIST CSF 2.0: PR.AA-01

3. pam_pwhistory(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-3-3"></a>

### 5.3.3.3.3 Ensure pam_pwhistory includes use_authtok (Automated)

*PDF pages 709-710*

#### Profile Applicability

- Level 1 - Server

#### Description

`use_authtok`: when changing a password, set the new password to the one provided by a previously stacked password module.

#### Rationale

`use_authtok` directs `pam_pwhistory` to use the new password token already supplied by an earlier module in the password stack instead of prompting for it again. This ensures the password actually being set is the one checked against the password history. Without it, the history check may be applied to a different value or skipped, weakening enforcement and allowing a reused password to slip through.

#### Audit

Run the following command to verify that `use_authtok` is set on the `pam_pwhistory.so` module lines in the password stack:

```
# grep -P -- '^\h*password\h+([^#\n\r]+)\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?use_authtok\b' /etc/pam.d/{password,system}-auth
```

Output should be similar to:

```
/etc/pam.d/password-auth:password   required   pam_pwhistory.so use_authtok

/etc/pam.d/system-auth:password   required   pam_pwhistory.so use_authtok
```

Verify that the lines include `use_authtok`.

#### Remediation

On an authselect-managed system, `use_authtok` is a module-line argument and must be present on the `pam_pwhistory.so` line in the active profile's password stack. Set it in the active custom profile's templates so that it persists across `authselect apply-``changes`.

Edit the active custom profile's `system-auth` and `password-auth` templates under `/etc/authselect/custom/<profile>/` so that the `pam_pwhistory.so` line in the password stack includes `use_authtok`:

```
password    requisite    pam_pwhistory.so    use_authtok
```

Apply the changes to regenerate the PAM configuration:

```
# authselect apply-changes
```

**Note:** If the system is not yet using a custom authselect profile, first create one from the active base profile and select it, then edit its templates as above and apply:

```
# authselect create-profile <profile> -b <current-base>
# authselect select custom/<profile> <features>
```

See the section overview for the authselect profile mechanics.

#### Default Value

`pam_pwhistory` is not configured in `/etc/pam.d/system-auth` or `/etc/pam.d/password-auth`.

#### References

1. NIST SP 800-53:rev5:IA-5

2. NIST CSF 2.0: PR.AA-03

3. pam_pwhistory(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.3.3.4 Configure pam_unix module

The Recommendations in this subsection cover the arguments on the pam_unix module: preventing blank-password authentication (`nullok`), keeping password-history handling off `pam_unix` (`remember`), the password hashing algorithm, and reuse of the validated password token (`use_authtok`).

The pam_unix.so module is the standard Unix authentication module. It uses the standard system libraries to retrieve and set account information and to authenticate users, typically against `/etc/passwd` and, where shadow passwords are enabled, `/etc/shadow`.

Unlike the other PAM modules configured in this section, pam_unix has no configuration file. Every one of these settings is an argument on the pam_unix.so line in the PAM stack. pam_unix is enabled through the active authselect profile, and running `authselect apply-changes` regenerates `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` from that profile. As a result, arguments edited directly in the `/etc/pam.d` files are not durable; they are removed the next time the profile is applied. The durable source is the active custom authselect profile template, so a change made only by editing `/etc/pam.d/*` directly will be reverted and will not pass the audit. Editing a pam_unix module-line argument requires a custom profile, because the stock profiles under `/usr/share/authselect/` are package-owned and must not be edited.

1. Determine the active profile:

```
# authselect current
```

2. If the active profile is a stock profile (for example `minimal` or `sssd`), create a custom profile from it and select it, including any features the system already had enabled (`authselect current` lists them):

```
# authselect create-profile custom-profile -b minimal
# authselect select custom/custom-profile with-faillock without-nullok
```

3. Set the pam_unix arguments on the pam_unix.so lines in the custom profile's `system-auth` and `password-auth` templates under `/etc/authselect/custom/<profile>/`, then apply the change so the `/etc/pam.d` files are regenerated:

```
# authselect apply-changes
```

Feature toggles such as `without-nullok` are enabled with `authselect enable-``feature` and do not require a custom profile.

The password hashing algorithm is also a pam_unix.so argument. yescrypt is recommended (the authselect `minimal` profile sets it) and sha512 is also acceptable; both provide a strong one-way hash for stored passwords. Amazon Linux 2023 ships `sha512` on the `pam_unix.so` password lines.

**Note:** These settings apply only to accounts configured on the local system.

<a id="rec-5-3-3-4-1"></a>

### 5.3.3.4.1 Ensure pam_unix does not include nullok (Automated)

*PDF pages 713-714*

#### Profile Applicability

- Level 1 - Server

#### Description

The `nullok` argument overrides the default action of `pam_unix.so` to not permit the user access to a service if their official password is blank.

#### Rationale

The nullok argument permits authentication for a local account that has a blank or empty password, allowing access to a pam_unix backed service with no password. Removing nullok ensures every account must present a real password to authenticate.

#### Audit

Run the following command to verify the nullok argument is not present on any pam_unix.so line in the effective PAM configuration:

```
# grep -Pi -- '^\h*(auth|account|password|session)\h+(requisite|required|sufficient)\h+pam_unix\.so\h+([^#\n\r]+\h+)?nullok\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

`without-nullok` is provided as an authselect feature, so it is enabled on the active profile directly and does not require a custom profile (see the section overview for the authselect profile model).

Enable the feature on the active profile:

```
# authselect enable-feature without-nullok
```

Apply the change so that `/etc/pam.d/system-auth` and `/etc/pam.d/password-``auth` are regenerated without the nullok argument:

```
# authselect apply-changes
```

#### Default Value

`nullok` is set on the `pam_unix.so` auth and password lines in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` (files shipped by the `pam` package).

#### References

1. NIST SP 800-53:rev5:IA-5 c

2. NIST CSF 2.0: PR.AA-03

3. pam_unix(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-3-3-4-2"></a>

### 5.3.3.4.2 Ensure pam_unix does not include remember (Automated)

*PDF pages 715-716*

#### Profile Applicability

- Level 1 - Server

#### Description

The `remember=n` argument saves the last n passwords for each user in `/etc/security/opasswd` in order to force password change history and keep the user from alternating between the same password too frequently. The MD5 password hash algorithm is used for storing the old passwords. Instead of this option the `pam_pwhistory` module should be used. The `pam_pwhistory` module saves the last n passwords for each user in `/etc/security/opasswd` using the password hash algorithm set on the `pam_unix` module. This allows for the `sha512` hash algorithm to be used.

#### Rationale

Password history is enforced through the pam_pwhistory module, which records prior passwords using the strong hash configured on pam_unix. The remember argument on pam_unix is the legacy mechanism: it stores prior passwords in `/etc/security/opasswd` using the weak MD5 hash. It should not be set on pam_unix so that password history relies on the stronger pam_pwhistory implementation.

#### Audit

Run the following command to verify the remember argument is not present on any pam_unix.so line in the effective PAM configuration:

```
# grep -Pi -- '^\h*password\h+([^#\n\r]+\h+)?pam_unix\.so\h+([^#\n\r]+\h+)?remember=' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

Nothing should be returned.

#### Remediation

The pam_unix arguments are set on the pam_unix.so module lines in the active authselect profile; editing `/etc/pam.d/system-auth` or `/etc/pam.d/password-``auth` directly is not durable, because authselect regenerates those files (see the section overview for the authselect profile model).

Remove the remember argument so password history is handled by pam_pwhistory rather than pam_unix:

1. Ensure the system is using a custom authselect profile. If it is still on a stock profile, create and select one first, as described in the section overview.

2. On the pam_unix.so lines in the active custom profile templates (`/etc/authselect/custom/<profile>/system-auth` and `/etc/authselect/custom/<profile>/password-auth`), remove any remember=N argument. A compliant line reads:

```
password    sufficient    pam_unix.so yescrypt shadow use_authtok
```

3. Apply the change so that `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are regenerated without the remember argument:

```
# authselect apply-changes
```

#### Default Value

`remember` is not set on the `pam_unix.so` lines in `/etc/pam.d/system-auth` or `/etc/pam.d/password-auth`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.DS-01

3. pam_unix(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

<a id="rec-5-3-3-4-3"></a>

### 5.3.3.4.3 Ensure pam_unix includes a strong password hashing algorithm (Automated)

*PDF pages 717-719*

#### Profile Applicability

- Level 1 - Server

#### Description

A cryptographic hash function converts an arbitrary-length input into a fixed length output. Password hashing performs a one-way transformation of a password, turning the password into another string, called the hashed password.

#### Rationale

Weak or legacy password hashing algorithms such as md5 and DES are fast to compute, so an attacker who obtains the stored password hashes can crack them offline at high speed. A strong algorithm (yescrypt or SHA-512) is deliberately expensive to compute, greatly increasing the effort required to recover local user passwords from the stored hashes.

#### Audit

Run the following command to verify a strong password hashing algorithm (sha512 or yescrypt) is set on the pam_unix.so password lines in the effective PAM configuration:

```
# grep -Pi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_unix\.so(\h+[^#\n\r]+)?\h+(sha512|yescrypt)\b' /etc/pam.d/system-auth /etc/pam.d/password-auth
```

A line should be returned for both files, each including either sha512 or yescrypt.

Example output:

```
/etc/pam.d/password-auth:password sufficient pam_unix.so yescrypt shadow use_authtok
/etc/pam.d/system-auth:password sufficient pam_unix.so yescrypt shadow use_authtok
```

#### Remediation

The pam_unix arguments are configured through the active authselect profile so that the change is durable; editing `/etc/pam.d/system-auth` or `/etc/pam.d/password-auth` directly is not durable, because authselect regenerates those files (see the section overview for the authselect profile model).

Set yescrypt, the recommended algorithm (the authselect `minimal` profile sets it):

1. Ensure the system is using a custom authselect profile. If it is still on a stock profile, create and select one first, as described in the section overview.

2. On the pam_unix.so line in the password stack of the active custom profile templates (`/etc/authselect/custom/<profile>/system-auth` and `/etc/authselect/custom/<profile>/password-auth`), ensure the hashing algorithm is set to yescrypt and remove any other algorithm such as md5, sha256, bigcrypt, or blowfish. A compliant line reads:

```
password    sufficient    pam_unix.so yescrypt shadow use_authtok
```

3. Apply the change so that `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are regenerated with the strong hashing algorithm:

```
# authselect apply-changes
```

**Note:** The hashing algorithm applies to passwords set after the change; existing password hashes remain in place until each account's password is next changed.

**Systems with a FIPS 140 requirement:**

yescrypt is not a FIPS-approved algorithm and must not be used where FIPS compliance is mandated. Use sha512 instead, which is also a strong algorithm, by specifying sha512 in place of yescrypt in step 2 and then applying the change. Such environments additionally enable system-wide FIPS mode, which aligns the system crypto policy with the FIPS-approved algorithm:

```
# fips-mode-setup --enable
```

#### Default Value

`sha512` is set on the `pam_unix.so` password lines in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` (files shipped by the `pam` package), and `ENCRYPT_METHOD` in `/etc/login.defs` is `YESCRYPT`. The authselect `minimal` profile sets `yescrypt`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.DS-01

3. pam_unix(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

Additional module options may be set; this recommendation only covers those listed here.

The following command may be used to expire all non-system user IDs immediately and force them to change their passwords at next login. Any system accounts that need to be expired should be carefully done separately by the system administrator to prevent any potential problems. On Amazon EC2, `ec2-user` normally has no password (it logs in with an SSH key); expiring it forces a password change at its next login, so set a password for it first or exclude it.

```
# awk -F: -v m="$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)" '$3 >= m && $1 != "nobody" { print $1 }' /etc/passwd | xargs -n 1 chage -d 0
```

<a id="rec-5-3-3-4-4"></a>

### 5.3.3.4.4 Ensure pam_unix includes use_authtok (Automated)

*PDF pages 720-721*

#### Profile Applicability

- Level 1 - Server

#### Description

The use_authtok argument tells pam_unix, during a password change, to use the new password token already supplied by an earlier module in the password stack rather than prompting for a new one.

#### Rationale

With use_authtok, pam_unix commits the password that was already validated by earlier modules in the password stack, such as the quality and history checks, so the password that passed those checks is the one that is stored. Without use_authtok, pam_unix may prompt for and store a different password, bypassing the preceding validation.

#### Audit

Run the following command to verify that `use_authtok` is set on the `pam_unix.so` module lines in the password stack:

```
# grep -P -- '^\h*password\h+([^#\n\r]+)\h+pam_unix\.so\h+([^#\n\r]+\h+)?use_authtok\b' /etc/pam.d/{password,system}-auth
```

Output should be similar to:

```
/etc/pam.d/password-auth:password   sufficient   pam_unix.so sha512 shadow use_authtok

/etc/pam.d/system-auth:password   sufficient   pam_unix.so sha512 shadow use_authtok
```

Verify that the lines include `use_authtok`

#### Remediation

The pam_unix arguments are set on the pam_unix.so module lines in the active authselect profile; editing `/etc/pam.d/system-auth` or `/etc/pam.d/password-``auth` directly is not durable, because authselect regenerates those files (see the section overview for the authselect profile model).

Add the use_authtok argument so pam_unix uses the password already validated by the preceding modules:

1. Ensure the system is using a custom authselect profile. If it is still on a stock profile, create and select one first, as described in the section overview.

2. On the pam_unix.so line in the password stack of the active custom profile templates (`/etc/authselect/custom/<profile>/system-auth` and `/etc/authselect/custom/<profile>/password-auth`), add use_authtok. A compliant line reads:

```
password    sufficient    pam_unix.so yescrypt shadow use_authtok
```

3. Apply the change so that `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth` are regenerated with the use_authtok argument:

```
# authselect apply-changes
```

#### Default Value

`use_authtok` is set on the `pam_unix.so` password lines in `/etc/pam.d/system-``auth` and `/etc/pam.d/password-auth` (files shipped by the `pam` package).

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-03

3. pam_unix(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.4 User Accounts and Environment

The Recommendations in this subsection cover the configuration of user accounts and their runtime environment, across three areas: the shadow password suite parameters that govern password aging and account inactivity; the integrity of the root and system accounts (their unique privileged identifiers, controlled access, and hardened environment); and the default environment applied to interactive users, including login shells, idle timeout, and file-creation mode.

Together these reduce the risk of stale or long-lived credentials, of privileged and service accounts being silently duplicated or misused, and of interactive sessions starting from an insecure default. These are host-level account controls and apply across all deployment types, including cloud/CSP images.

## 5.4.1 Configure shadow password suite parameters

The Recommendations in this subsection cover the shadow password suite parameters that govern the local password lifecycle: password expiration (maximum age), the minimum number of days between password changes, the expiration warning period, the password hashing algorithm, inactive-account lockout, and detection of accounts whose last password-change date is in the future.

While most password controls have moved to PAM, these remain in the shadow password suite and exist at two layers: the system-wide defaults (`/etc/login.defs`, plus `/etc/default/useradd` for the inactivity lockout), which seed accounts created afterward, and the per-user values in `/etc/shadow`, which govern existing accounts. Both layers are checked when assessing these controls; existing accounts are updated with the `chage` command (or `usermod` where applicable).

On Amazon Linux 2023, `/etc/login.defs` sets `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7` and `ENCRYPT_METHOD YESCRYPT`, and `/etc/default/useradd` sets `INACTIVE=-1`.

<a id="rec-5-4-1-1"></a>

### 5.4.1.1 Ensure password expiration is configured (Automated)

*PDF pages 723-725*

#### Profile Applicability

- Level 1 - Server

#### Description

The `PASS_MAX_DAYS` parameter in `/etc/login.defs` allows an administrator to force passwords to expire once they reach a defined age.

`PASS_MAX_DAYS` <N>: the maximum number of days a password may be used. If the password is older than this, a password change will be forced. If not specified, `-1` is assumed (which disables the restriction).

#### Rationale

The window of opportunity for an attacker to leverage compromised credentials or successfully compromise credentials via an online brute force attack is limited by the age of the password. Therefore, reducing the maximum age of a password also reduces an attacker's window of opportunity.

We recommend a yearly password change. This is primarily because for all their good intentions users will share credentials across accounts. Therefore, even if a breach is publicly identified, the user may not see this notification, or forget they have an account on that site. This could leave a shared credential vulnerable indefinitely. Having an organizational policy of a 1-year (annual) password expiration is a reasonable compromise to mitigate this with minimal user burden.

#### Impact

The password expiration must be greater than the minimum days between password changes or users will be unable to change their password.

Excessive password expiration requirements do more harm than good, because these requirements make users select predictable passwords, composed of sequential words and numbers that are closely related to each other. In these cases, the next password can be predicted based on the previous one (incrementing a number used in the password for example). Also, password expiration requirements offer no containment benefits because attackers will often use credentials as soon as they compromise them. Instead, immediate password changes should be based on key events including, but not limited to:

- Indication of compromise

- Change of user roles

- When a user leaves the organization.

Not only does changing passwords every few weeks or months frustrate the user, but it's also been suggested that it does more harm than good, because it could lead to bad practices by the user such as adding a character to the end of their existing password.

#### Audit

Run the following command and verify `PASS_MAX_DAYS` is set to a value greater than 0, no greater than 365, and conforms to local site policy:

```
# grep -Pi -- '^\h*PASS_MAX_DAYS\h+\d+\b' /etc/login.defs
```

Example output:

```
PASS_MAX_DAYS 365
```

Run the following command to verify that, for every account with a password in `/etc/shadow`, `PASS_MAX_DAYS`:

- is greater than `0` days

- is less than or equal to `365` days

- conforms to local site policy

```
# awk -F: '($2~/^\$.+\$/) {if($5 > 365 || $5 < 1)print "User: " $1 " PASS_MAX_DAYS: " $5}' /etc/shadow
```

Nothing should be returned.

#### Remediation

Edit `/etc/login.defs` and set `PASS_MAX_DAYS` to a value greater than `0` and no greater than `365` that follows local site policy:

Example:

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

**Warning:** If a password has been set at system install or kickstart, the `last` `change date` field is not set. In this case, setting `PASS_MAX_DAYS` will immediately expire the password. One possible solution is to populate the `last change date` field through a command like `chage -d "$(date` `+%Y-%m-%d)" root`.

#### Default Value

`PASS_MAX_DAYS` is `99999` in `/etc/login.defs`.

#### References

1. NIST SP 800-53:rev5:IA-5 f

2. NIST CSF 2.0: PR.AA-01

3. CIS Password Policy Guide

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

A value of `-1` disables password expiration.

<a id="rec-5-4-1-2"></a>

### 5.4.1.2 Ensure minimum password days is configured (Manual)

*PDF pages 726-728*

#### Profile Applicability

- Level 2 - Server

#### Description

`PASS_MIN_DAYS` <N>: the minimum number of days allowed between password changes. Any password changes attempted sooner than this will be rejected. If not specified, `0` is assumed (which disables the restriction).

#### Rationale

Users may have favorite passwords that they like to use because they are easy to remember and they believe that their password choice is secure from compromise. Unfortunately, passwords are compromised and if an attacker is targeting a specific individual user account, with foreknowledge of data about that user, reuse of old, potentially compromised passwords, may cause a security breach.

By restricting the frequency of password changes, an administrator can prevent users from repeatedly changing their password in an attempt to circumvent password reuse controls.

#### Impact

If a user's password is set by other personnel as a procedure in dealing with a lost or expired password, the user should be forced to update this "set" password with their own password, for example by forcing "change at next logon".

If it is not possible to have a user set their own password immediately, and this recommendation or local site procedure may cause a user to continue using a third party generated password, `PASS_MIN_DAYS` for the affected user should be temporarily changed to `0` via `chage --mindays 0 <user>`, to allow a user to change their password immediately.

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

Nothing should be returned.

#### Remediation

Edit `/etc/login.defs` and set `PASS_MIN_DAYS` to a value greater than `0` that follows local site policy:

Example:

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

`PASS_MIN_DAYS` is `0` in `/etc/login.defs`.

#### References

1. NIST SP 800-53:rev5:IA-5 f

2. NIST CSF 2.0: PR.AA-01

3. CIS Password Policy Guide

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-4-1-3"></a>

### 5.4.1.3 Ensure password expiration warning days is configured (Automated)

*PDF pages 729-730*

#### Profile Applicability

- Level 1 - Server

#### Description

The `PASS_WARN_AGE` parameter in `/etc/login.defs` allows an administrator to notify users that their password will expire in a defined number of days.

`PASS_WARN_AGE` <N>: the number of days of warning given before a password expires. A zero means warning is given only upon the day of expiration, a negative value means no warning is given. If not specified, no warning will be provided.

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

Nothing should be returned.

#### Remediation

Edit `/etc/login.defs` and set `PASS_WARN_AGE` to a value of `7` or more that follows local site policy:

Example:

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

`PASS_WARN_AGE` is `7` in `/etc/login.defs`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.AA-01

3. CIS Password Policy Guide

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-4-1-4"></a>

### 5.4.1.4 Ensure strong password hashing algorithm is configured (Automated)

*PDF pages 731-733*

#### Profile Applicability

- Level 1 - Server

#### Description

A cryptographic hash function converts an arbitrary-length input into a fixed length output. Password hashing performs a one-way transformation of a password, turning the password into another string, called the hashed password.

`ENCRYPT_METHOD` (string): this defines the system default encryption algorithm for encrypting passwords (if no algorithm is specified on the command line). It can take one of these values:

- `MD5`: MD5-based algorithm will be used for encrypting passwords

- `SHA256`: SHA256-based algorithm will be used for encrypting passwords

- `SHA512`: SHA512-based algorithm will be used for encrypting passwords

- `BCRYPT`: BCRYPT-based algorithm will be used for encrypting passwords

- `YESCRYPT`: YESCRYPT-based algorithm will be used for encrypting passwords

- `DES`: DES-based algorithm will be used for encrypting passwords (used only if `ENCRYPT_METHOD` is unset)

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
# grep -Pi -- '^\h*ENCRYPT_METHOD\h+(SHA512|YESCRYPT)\b' /etc/login.defs
```

Example output:

```
ENCRYPT_METHOD SHA512
```

**- OR -**

```
ENCRYPT_METHOD YESCRYPT
```

#### Remediation

Edit `/etc/login.defs` and set the `ENCRYPT_METHOD` to `SHA512` or `YESCRYPT`:

```
ENCRYPT_METHOD <HASHING_ALGORITHM>
```

Example:

```
ENCRYPT_METHOD SHA512
```

**Note:**

- This only affects local group passwords created after updating the file to use `sha512` or `yescrypt`.

- If it is determined that the password algorithm being used is not `sha512` or `yescrypt`, once it is changed, it is recommended that all group passwords be updated to use the stronger hashing algorithm.

- It is recommended that the chosen hashing algorithm is consistent across `/etc/login.defs` and the PAM configuration.

#### Default Value

`ENCRYPT_METHOD` is `YESCRYPT` in `/etc/login.defs`.

#### References

1. NIST SP 800-53:rev5:IA-5 (1)

2. NIST CSF 2.0: PR.DS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 18.5 Use Only Standardized and Extensively Reviewed Encryption Algorithms<br>Use only standardized and extensively reviewed encryption algorithms. |  | ● | ● |

#### Additional Information

**Note:** Under FIPS 140 mode (enabled with `fips-mode-setup --``enable`), `ENCRYPT_METHOD` must be `SHA512`; yescrypt is not FIPS-approved. Keep consistent with the pam_unix hashing configuration.

<a id="rec-5-4-1-5"></a>

### 5.4.1.5 Ensure inactive password lock is configured (Automated)

*PDF pages 734-735*

#### Profile Applicability

- Level 1 - Server

#### Description

User accounts that have been inactive for over a given period of time can be automatically disabled.

`INACTIVE`: defines the number of days after the password exceeded its maximum age where the user is expected to replace this password.

The value is stored in the shadow password file. An input of `0` will disable an expired password with no delay. An input of `-1` will blank the respective field in the shadow password file.

#### Rationale

Inactive accounts pose a threat to system security since the users are not logging in to notice failed login attempts or other anomalies.

#### Audit

Run the following command and verify `INACTIVE` conforms to site policy (no more than 45 days):

```
# useradd -D | grep INACTIVE
```

Example output:

```
INACTIVE=45
```

Verify that every user with a password has a password inactivity period of no more than 45 days after the password expires. Run the following command and review the list of users and `INACTIVE` to verify that all users' `INACTIVE` conforms to site policy (no more than 45 days):

```
# awk -F: '($2~/^\$.+\$/) {if($7 == "" || $7 > 45 || $7 < 0)print "User: " $1 " INACTIVE: " $7 " days"}' /etc/shadow
```

Nothing should be returned.

#### Remediation

Run the following command to set the default password inactivity period to 45 days or less that meets local site policy:

```
# useradd -D -f <N>
```

Example:

```
# useradd -D -f 45
```

Run the following command to modify user parameters for all users with a password set to an inactive age of `45` days or less that follows local site policy:

```
# chage --inactive <N> <user>
```

Example:

```
# awk -F: '($2~/^\$.+\$/) {if($7 > 45 || $7 < 0)system ("chage --inactive 45 " $1)}' /etc/shadow
```

#### Default Value

`INACTIVE=-1` (disabled) in `/etc/default/useradd`; existing accounts have an empty inactive field in `/etc/shadow`.

#### References

1. NIST SP 800-53:rev5:AC-2 (3)

2. NIST CSF 2.0: PR.AA-01

3. CIS Password Policy Guide

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.3 Disable Dormant Accounts<br>Delete or disable any dormant accounts after a period of 45 days of inactivity, where supported. | ● | ● | ● |
| v7 | 16.9 Disable Dormant Accounts<br>Automatically disable dormant accounts after a set period of inactivity. | ● | ● | ● |

#### Additional Information

A value of `-1` disables this setting.

<a id="rec-5-4-1-6"></a>

### 5.4.1.6 Ensure all users last password change date is in the past (Automated)

*PDF pages 736-737*

#### Profile Applicability

- Level 1 - Server

#### Description

All users should have a password change date in the past.

#### Rationale

If a user's recorded password change date is in the future, then they could bypass any set password expiration. The shadow password suite calculates password expiry relative to the last password change date, so an account with a far-future last-change date can permanently bypass password expiration policies: the password never expires regardless of `PASS_MAX_DAYS`.

#### Impact

Correcting a user's last password change date to a valid past date may immediately subject the account to the configured `PASS_MAX_DAYS` expiration. If the corrected date already exceeds the maximum password age, the user may be forced to change the password at next login.

#### Audit

Run the following command and verify nothing is returned:

```
# awk -F: -v l_today="$(( $(date +%s) / 86400 ))" '($2~/^\$.+\$/ && $3 > l_today)
{print "User: \"" $1 "\" last password change is " $3 - l_today " day(s) in the future"}' /etc/shadow
```

**Note:** The third field of `/etc/shadow` is the date of the last password change, in days since January 1, 1970. Comparing it with the current day avoids parsing the locale-dependent dates that `chage --list` prints.

#### Remediation

Investigate any users with a password change date in the future and correct them. Locking the account, expiring the password, or resetting the password manually may be appropriate.

Examples:

Reset the last change date to today for a single user:

```
# chage -d "$(date +%Y-%m-%d)" <user>
```

Force a password change at next login (recommended companion):

```
# chage -d 0 <user>
```

#### Default Value

Not applicable

#### References

1. NIST SP 800-53:rev5:IA-5 f

2. NIST CSF 2.0: PR.AA-01

3. CIS Password Policy Guide

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.4.2 Configure root and system accounts and environment

The Recommendations in this subsection cover the accounts and environment that carry unrestricted privilege on the system: the uniqueness of the root identity (the sole account with UID 0, the sole account with primary GID 0, and root as the sole group with GID 0), how direct access to the root account is controlled, the integrity of root's `PATH` and default file-creation mask (`umask`), and the disposition of the non-login system accounts that own system files and run services.

Two sets of default accounts are expected and are treated as exemptions rather than findings. When verifying that no unexpected account holds primary GID 0, the default system accounts `sync`, `shutdown`, `halt`, and `operator` are permitted. When verifying that system accounts have no valid login shell, the `root`, `halt`, `sync`, `shutdown`, and `nfsnobody` accounts are excluded. The individual recommendations reference this shared exemption set rather than each redefining it.

Some of these controls distinguish a value that is configured in a file from the value that is actually in effect at login. A umask or PATH set in one initialization file can be overridden by a later file or by the login environment, so it is root's effective file-creation mask and effective PATH that determine compliance, not merely the presence of a value in a single startup file.

These are host-level account controls and apply to every deployment type, including physical hosts, virtual machines, and cloud service provider (CSP) images. A hardened base image should already satisfy them, but they must still be assessed on running instances, because provisioning and configuration management can introduce additional privileged or non-login accounts after the image is built.

On Amazon Linux 2023, the `root` account is locked by default (`*LOCK*` in `/etc/shadow`); root's `PATH` includes `/root/.local/bin` and `/root/bin`, which `/root/.bashrc` adds but which do not exist on a stock system; root's effective `umask` is `0022`; and there is no `nfsnobody` account (`nobody`, UID 65534, uses `/sbin/nologin`).

<a id="rec-5-4-2-1"></a>

### 5.4.2.1 Ensure root is the only UID 0 account (Automated)

*PDF pages 739-740*

#### Profile Applicability

- Level 1 - Server

#### Description

On a Linux system, the user ID (UID) `0` is the superuser identity: the kernel grants any account assigned UID `0` complete, unrestricted control of the host, regardless of the account's name. The `root` account holds UID `0` by default.

#### Rationale

Limiting UID `0` to the single default `root` account ensures privileged access is accountable and cannot be silently obtained through a second, easily overlooked superuser identity. Administrative access should be performed through an unprivileged account using an approved escalation mechanism, as described in the recommendation covering restriction of the `su` command.

#### Audit

Run the following command to verify that root is the only account with UID 0:

```
# awk -F: '($3 == 0) { print $1 }' /etc/passwd
```

Only `root` should be returned.

#### Remediation

1. Run the following command to reassign any account other than root that has UID 0 to a new, unused UID (and update ownership of that account's files):

```
# usermod -u <NEW_UID> <username>
```

Example:

```
# usermod -u 1234 bsmith
```

2. If the root account's UID is not 0, run the following command to reset it:

```
# usermod -u 0 root
```

#### Default Value

Only `root` has UID `0`.

#### References

1. NIST SP 800-53:rev5:AC-6 (5)

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.1 Maintain Inventory of Administrative Accounts<br>Use automated tools to inventory all administrative accounts, including domain and local accounts, to ensure that only authorized individuals have elevated privileges. |  | ● | ● |

<a id="rec-5-4-2-2"></a>

### 5.4.2.2 Ensure root is the only GID 0 account (Automated)

*PDF pages 741-742*

#### Profile Applicability

- Level 1 - Server

#### Description

An account's primary group is identified by the group ID (GID) in its `/etc/passwd` entry. GID `0` is the `root` group, which the `root` account uses as its primary group by default.

#### Rationale

Using GID 0 for the `root` account helps prevent `root`-owned files from accidentally becoming accessible to non-privileged users.

#### Audit

Run the following command to verify that only root and the default system accounts have primary GID 0:

```
# awk -F: '($4 == 0) { print $1 }' /etc/passwd
```

`root` should be returned; the default system accounts `sync`, `shutdown`, `halt`, and `operator` may also be returned.

#### Remediation

Run the following command to reassign any account other than root that has primary GID 0 to an appropriate group:

```
# usermod -g <NEW_GID> <username>
```

Example:

```
# usermod -g 100 bsmith
```

If the root account's primary GID is not 0, run the following command to reset it:

```
# usermod -g 0 root
```

#### Default Value

`root`, `sync`, `shutdown`, `halt` and `operator` have primary GID `0`.

#### References

1. NIST SP 800-53:rev5:AC-6

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-4-2-3"></a>

### 5.4.2.3 Ensure group root is the only GID 0 group (Automated)

*PDF pages 743-744*

#### Profile Applicability

- Level 1 - Server

#### Description

Groups are defined in `/etc/group`, each identified by a group ID (GID). GID `0` is reserved for the `root` group, the privileged group associated with the superuser.

#### Rationale

If a group other than `root` is assigned GID `0`, it silently shares the privileges of the `root` group. Such a duplicate is easy to overlook and undermines accountability for access granted through the root group.

#### Audit

Run the following command to verify that root is the only group with GID 0:

```
# awk -F: '($3 == 0) { print $1 }' /etc/group
```

Only `root` should be returned.

#### Remediation

Run the following command to reassign any group other than root that has GID 0 to an unused GID:

```
# groupmod -g <NEW_GID> <groupname>
```

Example:

```
# groupmod -g 200 legacyadmins
```

If the root group's GID is not 0, run the following command to reset it:

```
# groupmod -g 0 root
```

#### Default Value

Only the `root` group has GID `0`.

#### References

1. NIST SP 800-53:rev5:IA-4

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-4-2-4"></a>

### 5.4.2.4 Ensure root account access is controlled (Automated)

*PDF pages 745-747*

#### Profile Applicability

- Level 1 - Server

#### Description

There are several ways to gain access to the `root` account directly: authenticating at the console or a login prompt, switching to it with the `su` command, or opening a `root` shell through `sudo`. Direct access to the root account is governed by its authentication state: whether a password is set and whether the account is locked.

#### Rationale

If the `root` account has no password set and is not locked, any user who can reach a `root` login prompt or otherwise select the `root` account can gain access without authenticating, and thus gain control over the entire system. Ensuring that the `root` password is set, or that the `root` account is locked so that direct authentication is disabled in favor of an auditable escalation path such as `sudo`, prevents an unauthenticated user from taking control of the system.

#### Impact

If there are any automated processes that rely on access to the root account without authentication, they will fail after remediation.

**Note:** Locking the root account can prevent emergency or rescue (single-user) login. Before locking root, ensure an alternative means to obtain privilege (for example, a sudo-capable administrative account) is in place.

#### Audit

Run the following command to verify that either the root user's password is set or the root user's account is locked:

```
# passwd -S root | awk '$2 ~ /^(P|L)/ {print "User: \"" $1 "\" Password is status: " $2}'
```

Verify the output is either:

```
User: "root" Password is status: PS
```

**- OR -**

```
User: "root" Password is status: LK
```

**Note:**

- `PS`: the password is set

- `LK`: the password is locked

#### Remediation

Run the following command to set a password for the `root` user:

```
# passwd root
```

**- OR -**

Run the following command to lock the `root` user account:

```
# usermod -L root
```

#### Default Value

The `root` account is locked: its `/etc/shadow` password field is `*LOCK*`, and `passwd` `-S root` reports `LK`.

#### References

1. NIST SP 800-53:rev5:IA-2

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |
| v7 | 4.2 Change Default Passwords<br>Before deploying any new asset, change all default passwords to have values consistent with administrative level accounts. | ● | ● | ● |

<a id="rec-5-4-2-5"></a>

### 5.4.2.5 Ensure root path integrity (Automated)

*PDF pages 748-751*

#### Profile Applicability

- Level 1 - Server

#### Description

The `PATH` variable for the `root` user determines the directories the shell searches for executables when `root` runs a command that is not given as an absolute path. Its integrity depends on the ownership, permissions, and composition of the directories it lists.

#### Rationale

Including the current working directory (.) or other writable directory in `root`'s executable path makes it likely that an attacker can gain superuser access by forcing an administrator operating as `root` to execute a Trojan horse program.

#### Audit

Run the following script to review root's PATH; it reports any empty (::), trailing (:), or current-working-directory (.) entry, any PATH directory that is not owned by root or is writable by group or other, and any PATH entry that does not exist and could be created by a user other than root:

```
#!/usr/bin/env bash

{
   l_pmask="0022"
   l_root_path="$(su - root -c 'printf "%s" "$PATH"')"
   grep -q  -- "::" <<< "$l_root_path" && echo " - root's PATH contains an empty directory (::)"
   grep -Pq -- ":\h*$" <<< "$l_root_path" && echo " - root's PATH ends with a trailing colon (:)"
   grep -Pq -- '(^\h*|:)\.(:|\h*$)' <<< "$l_root_path" && echo " - root's PATH contains the current working directory (.)"
   IFS=":" read -ra a_path_loc <<< "$l_root_path"
   for l_path in "${a_path_loc[@]}"; do
      [ -z "$l_path" ] && continue
      if [ -d "$l_path" ]; then
         while IFS=: read -r l_fmode l_fown; do
            [ "$l_fown" != "root" ] && echo " - Directory \"$l_path\" is owned by \"$l_fown\" (should be owned by root)"
            [ $(( l_fmode & l_pmask )) -gt 0 ] && echo " - Directory \"$l_path\" is mode \"$l_fmode\" (should be 0755 or more restrictive)"
         done <<< "$(stat -Lc '%#a:%U' "$l_path")"
      elif [[ "$l_path" != /* ]]; then
         echo " - \"$l_path\" is a relative entry that does not exist"
      else
         l_anc="$(dirname "$(readlink -m "$l_path")")"
         while :; do
            if [ -e "$l_anc" ]; then
               while IFS=: read -r l_fmode l_fown; do
                  if [ "$l_fown" != "root" ] || [ $(( l_fmode & l_pmask )) -gt 0 ]; then
                     echo " - \"$l_path\" does not exist and could be created by a user other than root (\"$l_anc\" is owned by \"$l_fown\", mode \"$l_fmode\")"
                  fi
               done <<< "$(stat -Lc '%#a:%U' "$l_anc")"
            fi
            [ "$l_anc" = "/" ] && break
            l_anc="$(dirname "$l_anc")"
         done
      fi
   done
}
```

Nothing should be returned.

**Note:** A PATH entry that does not exist is not a finding when only root could create it, that is, when every existing directory above it is owned by root and is not writable by group or other. On Amazon Linux 2023, `/root/.bashrc` adds `/root/.local/bin` and `/root/bin`, which do not exist by default; `/root` is owned by root, so these entries are not a finding.

#### Remediation

For each non-compliant item identified by the audit, correct root's PATH as follows.

Edit the shell initialization file that sets root's PATH (for example `/root/.bash_profile`, `/root/.bashrc`, or the relevant file under `/etc/profile.d/`) and remove any current-working-directory (.) entry, any empty entry (::), and any trailing colon (:).

For each directory in root's PATH that is not owned by root, run the following command to set its owner to root:

```
# chown root <directory>
```

For each directory in root's PATH that is writable by group or other, run the following command to remove those permissions so the mode is 0755 or more restrictive:

```
# chmod 0755 <directory>
```

For each PATH entry that does not exist and could be created by a user other than root, either remove it from root's PATH, or correct the ownership and mode of the directory above it that the audit names (owned by root, mode 0755 or more restrictive), or run the following command to create the entry with root ownership and an appropriate mode:

```
# mkdir -p <directory> && chown root <directory> && chmod 0755 <directory>
```

After making these changes, re-run the audit to confirm root's PATH contains only root-owned directories that are not writable by group or other, and entries that do not exist only where no user other than root could create them, with no empty, trailing, or . entries.

#### Default Value

root's `PATH` is `/root/.local/bin:/root/bin:/usr/local/sbin:/usr/local/bin:/usr/s``bin:/usr/bin`. `/root/.local/bin` and `/root/bin` are added by `/root/.bashrc` and do not exist. Only root can create them, because `/root` is owned by root, so they are not a finding.

#### References

1. NIST SP 800-53:rev5:CM-5 (6)

2. NIST CSF 2.0: PR.PS-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-4-2-6"></a>

### 5.4.2.6 Ensure root user umask is configured (Automated)

*PDF pages 752-753*

#### Profile Applicability

- Level 1 - Server

#### Description

The user file-creation mode mask (`umask`) determines the permissions applied to newly created files and directories. On Linux the default permissions are `0777` (rwxrwxrwx) for a new directory and `0666` (rw-rw-rw-) for a new file; the `umask` restricts (masks) these defaults bitwise: bits set in the `umask` are cleared in the resulting mode.

A `umask` can be expressed as an octal or a symbolic value:

- Octal (numeric) value: three or four digits, for example `umask 0027` or `umask` `027`. When four digits are given the leading digit is ignored; the remaining three set the masking for user, group, and other respectively.

- Symbolic value: a comma-separated list of the permissions to keep for user (`u`), group (`g`), and other (`o`). For example, `umask u=rwx,g=rx,o=` is equivalent to the octal `umask 027`, producing a new directory of `drwxr-x---` and a new file of `rw-r-----`.

root's effective `umask` is the value in force after every source that sets it (the system defaults and root's own shell initialization files) has been applied in order of precedence.

#### Rationale

A permissive `umask` value could result in directories or files with excessive permissions that can be read and/or written to by unauthorized users.

#### Audit

Run the following command to display the `root` user's effective login `umask` (the value in force after the system defaults and root's shell initialization files have been applied):

```
# su - root -c 'umask'
```

The value returned should be `0027` (or the equivalent `027`) or more restrictive; that is, every permission bit denied by `0027` is also denied by the effective `umask`. A returned value of `0027`, `0077`, or any value at least as restrictive is compliant; a less restrictive value such as `0022` is not.

#### Remediation

Add the following line at the end of `/root/.bashrc` (after the line that sources `/etc/bashrc`), or modify an existing `umask` line there, to set root's `umask` to `0027` or more restrictive. `/root/.bash_profile` sources `/root/.bashrc`, so the setting applies to both login and non-login root shells:

```
umask 027
```

After making the change, verify that root's effective login `umask` resolves to `0027` or more restrictive, since a `umask` set in a system-wide location (for example `/etc/profile`, `/etc/bashrc` or a file under `/etc/profile.d/`) can override the value set in root's shell initialization files. On Amazon Linux 2023, `/etc/bashrc` sets `umask 022` for root in non-login shells, so a `umask` line placed before `/root/.bashrc` sources `/etc/bashrc` is overridden.

**Note:** The recommendation "Ensure default user umask is configured" includes guidance to set the default umask.

#### Default Value

`0022`. On Amazon Linux 2023, `/etc/bashrc` sets `umask 022` in non-login shells for accounts with a UID below 200, `UMASK` in `/etc/login.defs` is `022`, and neither `/root/.bash_profile` nor `/root/.bashrc` sets a `umask`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-4-2-7"></a>

### 5.4.2.7 Ensure system accounts do not have a valid login shell (Automated)

*PDF pages 754-755*

#### Profile Applicability

- Level 1 - Server

#### Description

There are a number of accounts provided with most distributions that are used to manage applications and are not intended to provide an interactive shell. Furthermore, a user may add special accounts that are not intended to provide an interactive shell.

#### Rationale

A system account that retains a valid login shell provides an interactive foothold for anyone who obtains its credentials. Removing the login shell from accounts that do not need interactive access eliminates that foothold.

#### Audit

Run the following script to verify that system accounts, except for `root`, `halt`, `sync`, `shutdown` or `nfsnobody`, do not have a valid login shell:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($(awk -F/ '($NF != "nologin" && $NF != "false") {print}' /etc/shells | paste -s -d '|' -))$"
   awk -v pat="$l_valid_shells" -F: '($1!~/^(root|halt|sync|shutdown|nfsnobody)$/ && ($3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' || $3 == 65534) && $(NF) ~ pat) {print "Service account: \"" $1 "\" has a valid shell: " $7}' /etc/passwd
}
```

Nothing should be returned.

#### Remediation

Run the following command to set the shell for any service accounts returned by the audit to `nologin`:

```
# usermod -s $(command -v nologin) <user>
```

Example script:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($(awk -F/ '($NF != "nologin" && $NF != "false") {print}' /etc/shells | paste -s -d '|' -))$"
   awk -v pat="$l_valid_shells" -F: '($1!~/^(root|halt|sync|shutdown|nfsnobody)$/ && ($3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' || $3 == 65534) && $(NF) ~ pat) {system ("usermod -s '"$(command -v nologin)"' " $1)}' /etc/passwd
}
```

#### Default Value

Only `root` and the regular user accounts have a valid login shell; every system account uses `/sbin/nologin` or another non-login shell.

#### References

1. NIST SP 800-53:rev5:AC-6

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

The `root`, `halt`, `sync`, `shutdown`, and `nfsnobody` users are exempted from requiring a non-login shell.

<a id="rec-5-4-2-8"></a>

### 5.4.2.8 Ensure accounts without a valid login shell are locked (Automated)

*PDF pages 756-757*

#### Profile Applicability

- Level 1 - Server

#### Description

There are a number of accounts provided with most distributions that are used to manage applications. Additionally, an administrator may add special accounts that are not intended for interactive use.

#### Rationale

An account without a valid login shell can still be used for authentication unless it is locked. Locking such accounts closes that residual authentication path.

#### Audit

Run the following script to verify all non-root accounts without a valid login shell are locked:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($(awk -F/ '($NF != "nologin" && $NF != "false") {print}' /etc/shells | paste -s -d '|' -))$"
   while IFS= read -r l_user; do
      passwd -S "$l_user" | awk '$2 !~ /^L/ {print "Account: \"" $1 "\" does not have a valid login shell and is not locked"}'
   done < <(awk -v pat="$l_valid_shells" -F: '($1 != "root" && $(NF) !~ pat) {print $1}' /etc/passwd)
}
```

Nothing should be returned.

#### Remediation

Run the following command to lock any non-root accounts without a valid login shell returned by the audit:

```
# usermod -L <user>
```

Example script:

```
#!/usr/bin/env bash

{
   l_valid_shells="^($(awk -F/ '($NF != "nologin" && $NF != "false") {print}' /etc/shells | paste -s -d '|' -))$"
   while IFS= read -r l_user; do
      passwd -S "$l_user" | awk '$2 !~ /^L/ {system ("usermod -L " $1)}'
   done < <(awk -v pat="$l_valid_shells" -F: '($1 != "root" && $(NF) !~ pat) {print $1}' /etc/passwd)
}
```

#### Default Value

All accounts without a valid login shell are locked (`!!`, `*` or `!*` in `/etc/shadow`).

#### References

1. NIST SP 800-53:rev5:AC-2 f

2. NIST CSF 2.0: PR.AA-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 5.4.3 Configure user default environment

The Recommendations in this subsection cover settings that shape a user's default runtime environment on the system: the login shells permitted in `/etc/shells`, the interactive shell idle timeout (`TMOUT`), and the default file-creation mode mask (`umask`).

Several of these are governed by the system-wide shell-initialization files, which a login shell sources in order after the PAM session is established: `/etc/profile`, then the files under `/etc/profile.d/` (including `/etc/profile.d/sh.local`, which `/etc/profile` sources but which does not match a `*.sh` glob), then `/etc/bashrc`. A setting applied later in this sequence overrides an earlier one. These recommendations address the bash and sh shell-initialization files; if other login shells are supported on the system, their equivalent configuration should be reviewed as well, as it is not covered here.

The default user umask is addressed by two complementary recommendations: one verifies the `UMASK` baseline in `/etc/login.defs` (the value `pam_umask` applies before the shell starts, and the default for sessions that never source the shell-initialization files), and the other verifies that no shell-initialization file relaxes that baseline below the required floor. Together they ensure the effective `umask` a user receives (interactive or not) is `0027` or more restrictive. A default umask is a baseline rather than a hard limit: a user can apply a more permissive umask for their own session (for example through `~/.bashrc`, the `umask` command, or `chmod` on individual files), so any other mechanism that sets a umask should be reviewed as well.

These are host-level account-environment settings and apply across all deployment types, including cloud/CSP images.

On Amazon Linux 2023, `/etc/login.defs` sets `UMASK 022`, which `pam_umask` in `/etc/pam.d/postlogin` applies at login; `/etc/bashrc`, which is sourced from `~/.bashrc`, sets `umask 002` or `umask 022` for non-login shells only; and `TMOUT` is not set.

<a id="rec-5-4-3-1"></a>

### 5.4.3.1 Ensure nologin is not listed in /etc/shells (Automated)

*PDF pages 759-760*

#### Profile Applicability

- Level 2 - Server

#### Description

`/etc/shells` is a text file which contains the full pathnames of valid login shells. This file is consulted by `chsh` and available to be queried by other programs.

Be aware that there are programs which consult this file to find out if a user is a normal user; for example, FTP daemons traditionally disallow access to users with shells not included in this file.

#### Rationale

A user can use `chsh` to change their configured shell.

If a user has a shell configured that isn't in `/etc/shells`, then the system assumes that they're somehow restricted. In the case of `chsh` it means that the user cannot change that value.

Other programs might query that list and apply similar restrictions.

By putting `nologin` in `/etc/shells`, any user that has `nologin` as its shell is considered a full, unrestricted user. This is not the expected behavior for `nologin`.

#### Audit

Run the following command to verify that `nologin` is not listed in the `/etc/shells` file:

```
# grep -Ps '^\h*([^#\n\r]+)?\/nologin\b' /etc/shells
```

Nothing should be returned.

#### Remediation

Edit `/etc/shells` and remove any lines that include `nologin`.

#### Default Value

`/etc/shells` does not list `nologin`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

3. shells(5)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.7 Manage Default Accounts on Enterprise Assets and Software<br>Manage default accounts on enterprise assets and software, such as root, administrator, and other pre-configured vendor accounts. Example implementations can include: disabling default accounts or making them unusable. | ● | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-5-4-3-2"></a>

### 5.4.3.2 Ensure default user shell timeout is configured (Automated)

*PDF pages 761-763*

#### Profile Applicability

- Level 1 - Server

#### Description

`TMOUT` is a shell environment variable that sets an interactive shell's idle timeout, in seconds: after `TMOUT` seconds with no input, the shell exits. `TMOUT=<n>` sets the timeout to n seconds (a value of `0` disables it); marking the variable `readonly` prevents a user from overriding it during the session, and `export`ing it applies it to the user's shell environment.

#### Rationale

Setting a timeout value reduces the window of opportunity for unauthorized user access to another user's shell session that has been left unattended. It also ends the inactive session and releases the resources associated with that session.

#### Audit

Run the following script to verify that `TMOUT` is set to a value greater than 0 and no larger than 900 seconds, and is marked readonly and exported, in each shell initialization file that configures it:

```
#!/usr/bin/env bash
{
   l_max=900
   a_files=()
   while IFS= read -r l_file; do a_files+=("$l_file"); done < <(grep -Pls -- '^([^#\n\r]+)?\bTMOUT\b' \
      /etc/*bashrc /etc/profile /etc/profile.d/*.sh /etc/profile.d/sh.local \
      /usr/etc/profile.d/*.sh /usr/etc/profile.d/sh.local 2>/dev/null)
   l_set=0
   for l_file in "${a_files[@]}"; do
      l_val="$(grep -Po -- '^([^#\n\r]+)?\bTMOUT=\d+\b' "$l_file" | awk -F= '{v=$2} END{if (NR>0) print v}')"
      [ -z "$l_val" ] && continue
      l_set=1
      l_ro="$(grep -P -- '^\h*(typeset\h\-xr\hTMOUT=\d+|([^#\n\r]+)?\breadonly\h+TMOUT\b)' "$l_file")"
      l_exp="$(grep -P -- '^\h*(typeset\h\-xr\hTMOUT=\d+|([^#\n\r]+)?\bexport\b([^#\n\r]+\b)?TMOUT\b)' "$l_file")"
      [ "$l_val" -gt 0 ] && [ "$l_val" -le "$l_max" ] || echo "$l_file: TMOUT=$l_val is out of range (must be >0 and <=$l_max)"
      [ -n "$l_ro" ]  || echo "$l_file: TMOUT is not marked readonly"
      [ -n "$l_exp" ] || echo "$l_file: TMOUT is not exported"
   done
   [ "$l_set" -eq 0 ] && echo "TMOUT is not set in any shell initialization file"
}
```

Nothing should be returned.

#### Remediation

Configure `TMOUT` in a single file. Because best practice marks `TMOUT` readonly, a second assignment from a later-sourced file produces a "TMOUT: readonly variable" error at every login, so it must be set exactly once.

1. Run the following command to locate any existing `TMOUT` assignments in the shell initialization files:

```
# grep -PHrs -- '\bTMOUT\b' /etc/profile /etc/profile.d/ /etc/bashrc /etc/*bashrc
```

2. In each file returned in step one, remove or comment out the `TMOUT` lines so `TMOUT` is no longer set in more than one location.

3. Create a single drop-in file in `/etc/profile.d/` that sets, marks readonly, and exports `TMOUT` in one statement, using a value greater than 0 and no greater than 900 seconds in line with local site policy.

Example:

```
# printf '%s\n' "# Set a 900 second interactive shell timeout" "typeset -xr TMOUT=900" > /etc/profile.d/50-tmout.sh
```

#### Default Value

`TMOUT` is not set.

#### References

1. NIST SP 800-53:rev5:AC-12

2. NIST CSF 2.0: PR.AA-03

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. | ● | ● | ● |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-5-4-3-3"></a>

### 5.4.3.3 Ensure default user umask is configured in /etc/login.defs (Automated)

*PDF pages 764-765*

#### Profile Applicability

- Level 1 - Server

#### Description

`/etc/login.defs` sets system-wide account defaults. Its `UMASK` value is the umask baseline that `pam_umask` applies to a login session before any shell-initialization file runs, and that `useradd` uses when creating a home directory. It governs the umask for sessions that do not source the interactive shell-initialization files.

#### Rationale

If the `/etc/login.defs UMASK` is missing or less restrictive than `0027`, sessions that never run the shell-initialization files, and files created during account setup, receive permissions readable or writable by other users. A restrictive baseline here ensures a safe default even where shell-level umask settings do not apply.

#### Audit

Run the following command to verify the `UMASK` value in `/etc/login.defs` is `0027` or more restrictive:

```
# grep -Pi -- '^\h*UMASK\h+\H+' /etc/login.defs
```

A `UMASK` value of `0027` (or `027`) or more restrictive with `UMASK` being uppercase should be returned.

Example output:

```
UMASK 0027
```

#### Remediation

Edit `/etc/login.defs` and set the `UMASK` line to `0027` or more restrictive:

```
UMASK 027
```

#### Default Value

`UMASK` is `022` in `/etc/login.defs`. `pam_umask` in `/etc/pam.d/postlogin` (included by `sshd`, `login` and `su`) applies it at login.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-5-4-3-4"></a>

### 5.4.3.4 Ensure default user umask is configured (Automated)

*PDF pages 766-770*

#### Profile Applicability

- Level 1 - Server

#### Description

The user file-creation mode mask (`umask`) determines the permissions withheld from newly created files and directories. A user's effective `umask` is the value in force after login; the shell-initialization files `/etc/profile`, files under `/etc/profile.d/`, and `/etc/bashrc` can set it and can override the system baseline. This recommendation covers those shell-initialization sources; the baseline value in `/etc/login.defs` is covered by the separate recommendation Ensure default user umask is configured in /etc/login.defs.

#### Rationale

A `umask` less restrictive than `0027` causes new files and directories to be readable or writable by users other than the owner. A shell-initialization file that sets a permissive `umask` overrides a restrictive baseline for every interactive login, extending those group- or other-accessible defaults to every file created in that session.

#### Audit

Run the following script to verify that none of the shell-initialization sources (`/etc/profile`, the files ending in `.sh` under `/etc/profile.d/`, `/etc/profile.d/sh.local`, `/etc/bashrc` and `/etc/bash.bashrc`) set a `umask` less restrictive than `0027`. Both octal and symbolic umask statements are evaluated:

```
#!/usr/bin/env bash
{
   l_floor=$(( 8#0027 ))

   # Convert a umask argument (octal "0027" or symbolic "u=rwx,g=rx,o=") to its
   # decimal deny-bits value; prints "INVALID" for a form that cannot be
   # evaluated statically (relative +/- operators or unknown tokens).
   f_umask_to_dec() {
      local l_arg="$1" l_u=0 l_g=0 l_o=0 l_clause l_who l_perms l_bits l_deny
      if [[ "$l_arg" =~ ^[0-7]{3,4}$ ]]; then
         printf '%d' "$(( 8#$l_arg ))"; return 0
      fi
      local IFS=','
      local -a a_clauses=( $l_arg )
      for l_clause in "${a_clauses[@]}"; do
         if [[ "$l_clause" =~ ^([augo]+)=([rwx]*)$ ]]; then
            l_who="${BASH_REMATCH[1]}"; l_perms="${BASH_REMATCH[2]}"; l_bits=0
            [[ "$l_perms" == *r* ]] && l_bits=$(( l_bits | 4 ))
            [[ "$l_perms" == *w* ]] && l_bits=$(( l_bits | 2 ))
            [[ "$l_perms" == *x* ]] && l_bits=$(( l_bits | 1 ))
            l_deny=$(( 7 - l_bits ))
            [[ "$l_who" == *a* ]] && { l_u=$l_deny; l_g=$l_deny; l_o=$l_deny; }
            [[ "$l_who" == *u* ]] && l_u=$l_deny
            [[ "$l_who" == *g* ]] && l_g=$l_deny
            [[ "$l_who" == *o* ]] && l_o=$l_deny
         else
            printf 'INVALID'; return 0
         fi
      done
      printf '%d' "$(( l_u * 64 + l_g * 8 + l_o ))"
   }

   a_files=(/etc/profile /etc/bashrc /etc/bash.bashrc /etc/profile.d/sh.local)
   while IFS= read -r -d '' l_file; do
      a_files+=("$l_file")
   done < <(find /etc/profile.d/ -type f -name '*.sh' -print0 2>/dev/null)

   for l_file in "${a_files[@]}"; do
      [ -r "$l_file" ] || continue
      grep -Psi -- '^\h*umask\h+\S' "$l_file" 2>/dev/null | while IFS= read -r l_line; do
         l_arg="$(printf '%s' "$l_line" | grep -Poi -- '^\h*umask\h+\K[^[:space:]#]+')"
         [ -n "$l_arg" ] || continue
         l_dec="$(f_umask_to_dec "$l_arg")"
         { [ "$l_dec" = "INVALID" ] || [ "$(( l_dec & l_floor ))" -ne
"$l_floor" ]; } && printf '%s: %s\n' "$l_file" "$l_line"
      done
   done
}
```

Nothing should be returned.

#### Remediation

Identify any shell-initialization `umask` statement less restrictive than `0027`, and tighten or remove it. When no shell-initialization source sets a `umask`, the `/etc/login.defs` baseline (a separate recommendation) governs the default.

1. Locate the `umask` statements in the shell-initialization files:

```
# grep -PHrsi -- '^\h*umask\b' /etc/profile /etc/profile.d/ /etc/bashrc /etc/bash.bashrc
```

2. For each statement returned that is less restrictive than `0027`, edit the file to set a compliant value:

```
umask 027
```

or remove the statement so the `/etc/login.defs` baseline governs the default.

**Note:** On Amazon Linux 2023, `/etc/bashrc` sets `umask 002` (for accounts with a UID above 199 whose primary group has the same name as the account) or `umask 022` in its non-login shell branch. Both lines must be changed or removed. `/etc/bashrc` is a configuration file of the `setup` package and is preserved across package updates.

#### Default Value

`/etc/bashrc` sets `umask 002` or `umask 022` for non-login shells; `/etc/profile` and `/etc/profile.d/` set no `umask`.

#### References

1. NIST SP 800-53:rev5:AC-6

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |
