# CIS Ubuntu Linux 20.04 LTS Benchmark v3.0.0

[Back to index](../README.md)

## 4 Host Based Firewall

A firewall is a set of rules. When a data packet moves into or out of a protected network space, its contents (in particular, information about its origin, target, and the protocol it plans to use) are tested against the firewall rules to see if it should be allowed through

To provide a Host Based Firewall, the Linux kernel includes support for:

- `Netfilter` - A set of hooks inside the Linux kernel that allows kernel modules to register callback functions with the network stack. A registered callback function is then called back for every packet that traverses the respective hook within the network stack. Includes the ip_tables, ip6_tables, arp_tables, and ebtables kernel modules. These modules are some of the significant parts of the Netfilter hook system.

- `nftables` - A subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames. nftables is supposed to replace certain parts of Netfilter, while keeping and reusing most of it. nftables utilizes the building blocks of the Netfilter infrastructure, such as the existing hooks into the networking stack, connection tracking system, userspace queueing component, and logging subsystem. **Is available in Linux kernels 3.13 and newer**.

In order to configure firewall rules for Netfilter or nftables, a firewall utility needs to be installed. Guidance has been included for the following firewall utilities:

- UncomplicatedFirewall (`ufw`) - Provides firewall features by acting as a front-end for the Linux kernel's netfilter framework via the iptables backend. `ufw` supports both IPv4 and IPv6 networks

- `nftables` - Includes the nft utility for configuration of the nftables subsystem of the Linux kernel

- `iptables` - Includes the iptables, ip6tables, arptables and ebtables utilities for configuration Netfilter and the ip_tables, ip6_tables, arp_tables, and ebtables kernel modules.

**Notes:**

- Only **one** method should be used to configure a firewall on the system. Use of more than one method could produce unexpected results

- This section is intended only to ensure the resulting firewall rules are in place, not how they are configured

## 4.1 Configure a single firewall utility

Only one method should be used to configure a firewall on the system. Use of more than one method could produce unexpected results.

This section ensures that only one firewall is in use on the system and provides guidance to the subsequent subsection that should be followed for a single firewall utility configuration.

<a id="rec-4-1-1"></a>

### 4.1.1 Ensure a single firewall configuration utility is in use (Automated)

*PDF pages 416-418*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

In Linux security, employing a single, effective firewall configuration utility ensures that only legitimate traffic gets processed, reducing the system’s exposure to potential threats. The choice between `ufw`, `nftables`, and `iptables` depends on organizational needs.

**Note:** `iptables` is being phased out, and support for `iptables` will be reduced over time. It is recommended to transition towards either `nftables` or `ufw` as the default firewall management tool.

#### Rationale

Proper configuration of a single firewall utility minimizes cyber threats and protects services and data, while avoiding vulnerabilities like open ports or exposed services. Standardizing on a single tool simplifies management, reduces errors, and fortifies security across Linux systems.

#### Impact

The use of more than one firewall utility may produce unexpected results.

#### Audit

Run the following script to verify that a single firewall utility is in use on the system:

```
#!/usr/bin/env bash

{
   active_firewall=() firewalls=("ufw" "nftables" "iptables")
   # Determine which firewall is in use
   for firewall in "${firewalls[@]}"; do
      case $firewall in
         nftables)
            cmd="nft" ;;
         *)
            cmd=$firewall ;;
      esac
      if command -v $cmd &> /dev/null && systemctl is-enabled --quiet $firewall && systemctl is-active --quiet $firewall; then
         active_firewall+=("$firewall")
      fi
   done
   # Display audit results
   if [ ${#active_firewall[@]} -eq 1 ]; then
      printf '%s\n' "" "Audit Results:" " ** PASS **" " - A single firewall is in use follow the recommendation in ${active_firewall[0]} subsection ONLY"
   elif [ ${#active_firewall[@]} -eq 0 ]; then
      printf '%s\n' "" " Audit Results:" " ** FAIL **" "- No firewall in use or unable to determine firewall status"
   else
      printf '%s\n' "" " Audit Results:" " ** FAIL **" " - Multiple firewalls are in use: ${active_firewall[*]}"
   fi
}
```

#### Remediation

Remediating to a single firewall configuration is a complex process and involves several steps. The following provides the basic steps to follow for a single firewall configuration:

1. Determine which firewall utility best fits organizational needs

2. Follow the recommendations in the subsequent subsection for the single firewall to be used **Note:** Review the firewall subsection overview for the selected firewall to be used, it contains a script to simplify this process.

3. Return to this recommendation to ensure a single firewall configuration utility is in use

#### References

1. https://wiki.debian.org/DebianFirewall

2. https://wiki.ubuntu.com/UncomplicatedFirewall

3. https://assets.ubuntu.com/v1/544d9904-ubuntu-server-guide-2024-01-22.pdf

4. https://www.debian.org/doc/manuals/debian-reference/debian-reference.en.pdf

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

## 4.2 Configure UncomplicatedFirewall

**If nftables or iptables are being used in your environment, please follow the** **guidance in their respective section and pass-over the guidance in this section.**

Uncomplicated Firewall (UFW) is a program for managing a netfilter firewall designed to be easy to use.

- Uses a command-line interface consisting of a small number of simple commands

- Uses iptables for configuration

- Rules are processed until first matching rule. The first matching rule will be applied.

**Notes:**

- Configuration of a live system's firewall directly over a remote connection will often result in being locked out

- Rules should be ordered so that `ALLOW` rules come before `DENY` rules.

<a id="rec-4-2-1"></a>

### 4.2.1 Ensure ufw is installed (Automated)

*PDF pages 420-421*

> **Derived for automation** (not CIS text): packages query: ufw; packages install: ufw

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Uncomplicated Firewall (ufw) is a frontend for iptables and is particularly well-suited for host-based firewalls. ufw provides a framework for managing netfilter, as well as a command-line interface for manipulating the firewall

#### Rationale

A firewall utility is required to configure the Linux kernel's netfilter framework via the iptables or nftables back-end.

The Linux kernel's netfilter framework host-based firewall can protect against threats originating from within a corporate network to include malicious mobile code and poorly configured software on a host.

**Note:** Only one firewall utility should be installed and configured. `UFW` is dependent on the iptables package

#### Audit

Run the following command to verify that Uncomplicated Firewall (UFW) is installed:

```
# dpkg-query -s ufw &>/dev/null && echo "ufw is installed"

ufw is installed
```

#### Remediation

Run the following command to install Uncomplicated Firewall (UFW):

```
# apt install ufw
```

#### References

1. NIST SP 800-53 Rev. 5: SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-2-2"></a>

### 4.2.2 Ensure nftables is not in use with ufw (Automated)

*PDF pages 422-423*

> **Derived for automation** (not CIS text): packages query: nftables; packages remove: nftables; systemctl is-enabled: nftables.service; systemctl is-active: nftables.service; systemctl stop: nftables.service; systemctl mask: nftables.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`nftables` is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames and is the successor to iptables.

#### Rationale

Running both `ufw` and `nftables` may lead to conflict.

#### Audit

Run the following commend to verify that `nftables` is not installed:

```
# dpkg-query -s nftables &>/dev/null && echo "nftables is installed"
```

Nothing should be returned

**- OR -** Run the following command to verify `nftables.service` is not enabled:

```
# systemctl is-enabled nftables.service 2>/dev/null | grep '^enabled'
```

Nothing should be returned Run the following command to verify `nftables.service` is not active:

```
# systemctl is-active nftables.service 2>/dev/null | grep '^active'
```

Nothing should be returned

#### Remediation

Run the following command to remove `nftables`:

```
# apt purge nftables
```

**- OR -** Run the following commands to stop and mask `nftables.service`:

```
# systemctl stop nftables.service
# systemctl mask nftables.service
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011

<a id="rec-4-2-3"></a>

### 4.2.3 Ensure iptables-persistent is not installed with ufw (Automated)

*PDF pages 424-425*

> **Derived for automation** (not CIS text): packages query: iptables-persistent; packages remove: iptables-persistent

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `iptables-persistent` is a boot-time loader for netfilter rules, iptables plugin

#### Rationale

Running both `ufw` and the services included in the iptables-persistent package may lead to conflict

#### Audit

Run the following command to verify that the `iptables-persistent` package is not installed:

```
# dpkg-query -s iptables-persistent &>/dev/null && echo "iptables-persistent is installed"
```

Nothing should be returned

#### Remediation

Run the following command to remove the `iptables-persistent` package:

```
# apt purge iptables-persistent
```

#### References

1. NIST SP 800-53 Rev. 5: SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0005 M1033

<a id="rec-4-2-4"></a>

### 4.2.4 Ensure ufw service is enabled (Automated)

*PDF pages 426-428*

> **Derived for automation** (not CIS text): systemctl is-enabled: ufw.service; systemctl is-active: ufw; systemctl unmask: ufw.service; systemctl enable --now: ufw.service; STIG UBTU-20-010434

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

UncomplicatedFirewall (ufw) is a frontend for iptables. ufw provides a framework for managing netfilter, as well as a command-line and available graphical user interface for manipulating the firewall.

**Note:**

- When running ufw enable or starting ufw via its initscript, ufw will flush its chains. This is required so ufw can maintain a consistent state, but it may drop existing connections (eg ssh). ufw does support adding rules before enabling the firewall.

- Run the following command before running `ufw enable`.

```
# ufw allow proto tcp from any to any port 22
```

- The rules will still be flushed, but the ssh port will be open after enabling the firewall. Please note that once ufw is 'enabled', ufw will not flush the chains when adding or removing rules (but will when modifying a rule or changing the default policy)

- By default, ufw will prompt when enabling the firewall while running under ssh. This can be disabled by using `ufw --force enable`

#### Rationale

The ufw service must be enabled and running in order for ufw to protect the system

#### Impact

Changing firewall settings while connected over network can result in being locked out of the system.

#### Audit

Run the following command to verify that the `ufw` daemon is enabled:

```
# systemctl is-enabled ufw.service

enabled
```

Run the following command to verify that the `ufw` daemon is active:

```
# systemctl is-active ufw

active
```

Run the following command to verify ufw is active

```
# ufw status

Status: active
```

#### Remediation

Run the following command to unmask the `ufw` daemon:

```
# systemctl unmask ufw.service
```

Run the following command to enable and start the `ufw` daemon:

```
# systemctl --now enable ufw.service

active
```

Run the following command to enable ufw:

```
# ufw enable
```

#### References

1. http://manpages.ubuntu.com/manpages/precise/en/man8/ufw.8.html

2. NIST SP 800-53 Rev. 5: SC-7

3. STIG ID: UBTU-20-010434 | Rule ID: SV-238355r958672 | CAT II

4. STIG ID: UBTU-22-251015 | Rule ID: SV-260515r958672 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0005 M1018

<a id="rec-4-2-5"></a>

### 4.2.5 Ensure ufw loopback traffic is configured (Automated)

*PDF pages 429-430*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (127.0.0.0/8 for IPv4 and ::1/128 for IPv6).

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network (127.0.0.0/8 for IPv4 and ::1/128 for IPv6) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following command and verify loopback interface to accept traffic:

```
# grep -P -- 'lo|127.0.0.0' /etc/ufw/before.rules
```

Output includes:

```
# allow all on loopback
-A ufw-before-input -i lo -j ACCEPT
-A ufw-before-output -o lo -j ACCEPT
```

Run the following command and verify all other interfaces deny traffic to the loopback network (127.0.0.0/8 for IPv4 and ::1/128 for IPv6)

```
# ufw status verbose

To                         Action      From
--                         ------      ----
Anywhere                   DENY IN     127.0.0.0/8
Anywhere (v6)              DENY IN     ::1
```

**Note:** `ufw status` only shows rules added with `ufw` and not the rules found in the `/etc/ufw` rules files where allow all on loopback is configured by default.

#### Remediation

Run the following commands to configure the loopback interface to accept traffic:

```
# ufw allow in on lo
# ufw allow out on lo
```

Run the following commands to configure all other interfaces to deny traffic to the loopback network:

```
# ufw deny in from 127.0.0.0/8
# ufw deny in from ::1
```

#### Default Value

```
# allow all on loopback
-A ufw-before-input -i lo -j ACCEPT
-A ufw-before-output -o lo -j ACCEPT
```

#### References

1. NIST SP 800-53 Rev. 5: SC-7

2. https://manpages.ubuntu.com/manpages/jammy/en/man8/ufw-framework.8.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-2-6"></a>

### 4.2.6 Ensure ufw outbound connections are configured (Manual)

*PDF pages 431-432*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound connections.

**Note:**

- Changing firewall settings while connected over network can result in being locked out of the system.

- Unlike iptables, when a new outbound rule is added, ufw automatically takes care of associated established connections, so no rules for the latter kind are required.

#### Rationale

If rules are not in place for new outbound connections all packets will be dropped by the default policy preventing network usage.

#### Audit

Run the following command and verify all rules for new outbound connections match site policy:

```
# ufw status numbered
```

#### Remediation

Configure ufw in accordance with site policy. The following commands will implement a policy to allow all outbound connections on all interfaces:

```
# ufw allow out on all
```

#### References

1. NIST SP 800-53 Rev. 5: SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-2-7"></a>

### 4.2.7 Ensure ufw firewall rules exist for all open ports (Automated)

*PDF pages 433-435*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Services and ports can be accepted or explicitly rejected.

**Note:**

- Changing firewall settings while connected over network can result in being locked out of the system

- The remediation command opens up the port to traffic from all sources. Consult ufw documentation and set any restrictions in compliance with site policy

#### Rationale

To reduce the attack surface of a system, all services and ports should be blocked unless required.

- Any ports that have been opened on non-loopback addresses need firewall rules to govern traffic.

- Without a firewall rule configured for open ports, the default firewall policy will drop all packets to these ports.

- Required ports should have a firewall rule created to allow approved connections in accordance with local site policy.

- Unapproved ports should have an explicit deny rule created.

#### Audit

Run the following script to verify a firewall rule exists for all open ports:

```
#!/usr/bin/env bash

{
  unset a_ufwout
  unset a_openports

  # Read UFW Ports
  while read -r l_ufwport; do
    [ -n "$l_ufwport" ] && a_ufwout+=("$l_ufwport")
  done < <(ufw show raw 2>&1 |grep -Po 'dpt:\K\d+' |sort -u)

    # Read Multiport Rules
  while read -r l_multiport; do
    for port in $(echo "$l_multiport" | awk -F'--dports ' '{print $2}' | awk -F' ' '{print $1}' | tr ',' '\n'); do
      if [[ "$port" == *:* ]]; then
        IFS=':' read -r start_port end_port <<< "$port"
        for ((i=start_port; i<=end_port; i++)); do
          a_ufwout+=("$i")
        done
      else
      a_ufwout+=("$port")
      fi
    done
  done < /etc/ufw/user.rules

  # Read Open Ports
  while read -r l_openport; do
    [ -n "$l_openport" ] && a_openports+=("$l_openport")
  done < <(ss -tuln | awk '($5!~/%lo:/ && $5!~/^127\./ && $5!~/\[?::1\]?:/) {split($5, a, ":"); print a[2]}' | sort -u)

  # Find Differences
  a_diff=("$(printf '%s\n' "${a_openports[@]}" "${a_ufwout[@]}" "${a_ufwout[@]}" | sort | uniq -u)")

  # Conditional Check and Output
  if [[ -n "${a_diff[*]}" ]]; then
    echo -e "\n- Audit Result:\n ** FAIL **\n- The following port(s) don't have a rule in UFW: $(printf '%s\n' \\n"${a_diff[*]}")\n- End List"
  else
    echo -e "\n - Audit Passed -\n- All open ports have a rule in UFW\n"
  fi
}
```

#### Remediation

For each port identified in the audit which does not have a firewall rule, evaluate the service listening on the port and add a rule for accepting or denying inbound connections in accordance with local site policy: Examples:

```
# ufw allow in <port>/<tcp or udp protocol>

# ufw deny in <port>/<tcp or udp protocol>
```

**Note:** Examples create rules for from any, to any. More specific rules should be concentered when allowing inbound traffic e.g only traffic from this network. Example to allow traffic on port 443 using the tcp protocol from the 192.168.1.0 network:

```
ufw allow from 192.168.1.0/24 to any proto tcp port 443
```

#### References

1. NIST SP 800-53 Rev. 5: SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-2-8"></a>

### 4.2.8 Ensure ufw default deny firewall policy (Automated)

*PDF pages 436-437*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A default deny policy on connections ensures that any unconfigured network usage will be rejected.

**Note:** Any port or protocol without a explicit allow before the default deny will be blocked

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Impact

Any port and protocol not explicitly allowed will be blocked. The following rules should be considered before applying the default deny.

```
ufw allow out http
ufw allow out https
ufw allow out ntp # Network Time Protocol
ufw allow out to any port 53 # DNS
ufw allow out to any port 853 # DNS over TLS
ufw logging on
```

#### Audit

Run the following command and verify that the default policy for **incoming** , **outgoing** , and **routed** directions is **deny** , **reject** , or **disabled**:

```
# ufw status verbose | grep Default:
```

Example output:

```
Default: deny (incoming), deny (outgoing), disabled (routed)
```

#### Remediation

Run the following commands to implement a default deny policy:

```
# ufw default deny incoming
# ufw default deny outgoing
# ufw default deny routed
```

#### References

1. NIST SP 800-53 Rev. 5: SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

## 4.3 Configure nftables

**If Uncomplicated Firewall (UFW) or iptables are being used in your environment,** **please follow the guidance in their respective section and pass-over the guidance** **in this section.**

`nftables` is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames and is the successor to iptables. The biggest change with the successor `nftables` is its simplicity. With iptables, we have to configure every single rule and use the syntax which can be compared with normal commands. With `nftables`, the simpler syntax, much like BPF (Berkely Packet Filter) means shorter lines and less repetition. Support for `nftables` should also be compiled into the kernel, together with the related `nftables` modules. Please ensure that your kernel supports nf_tables before choosing this option.

**Notes:**

- This section broadly assumes starting with an empty `nftables` firewall ruleset (established by flushing the rules with nft flush ruleset).

- Remediation steps included only affect the live system, you will also need to configure your default firewall configuration to apply on boot.

- Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

The following script will implement the firewall rules of this section and open port 22(ssh) from anywhere. Opening the ports for port 22(ssh) needs to be updated in accordance with local site policy. **Allow port 22(ssh) needs to be updated to only** **allow systems requiring ssh connectivity to connect, as per site policy**.

Save the script below as `/etc/nftables.rules`

```
#!/sbin/nft -f

# This nftables.rules config should be saved as /etc/nftables.rules
# flush nftables rulesset
flush ruleset
# Load nftables ruleset
# nftables config with inet table named filter
table inet filter {
        # Base chain for input hook named input (Filters inbound network packets)
        chain input {
                type filter hook input priority 0; policy drop;

                # Ensure loopback traffic is configured
                iif "lo" accept
                ip saddr 127.0.0.0/8 counter packets 0 bytes 0 drop
                # If IPv6 is enabled on the system ensure IPv6 loopback traffic is configured
                ip6 saddr ::1 counter packets 0 bytes 0 drop

                # Ensure established connections are configured
                ip protocol tcp ct state established accept
                ip protocol udp ct state established accept

                # Accept port 22(SSH) traffic from anywhere
                tcp dport ssh accept
        }

        # Base chain for hook forward named forward (Filters forwarded network packets)
        chain forward {
                type filter hook forward priority 0; policy drop;
        }

        # Base chain for hook output named output (Filters outbount network packets)
        chain output {
                type filter hook output priority 0; policy drop;
                # Ensure outbound and established connections are configured
                ip protocol tcp ct state established,related,new accept
                ip protocol udp ct state established,related,new accept
        }
}
```

Run the following command to load the file into nftables

```
# nft -f /etc/nftables.rules
```

All changes in the nftables subsections are temporary.

To make these changes permanent:

Run the following command to create the nftables.rules file

```
nft list ruleset > /etc/nftables.rules
```

Add the following line to `/etc/nftables.conf`

```
include "/etc/nftables.rules"
```

<a id="rec-4-3-1"></a>

### 4.3.1 Ensure nftables is installed (Automated)

*PDF pages 440-441*

> **Derived for automation** (not CIS text): packages query: nftables; packages install: nftables

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

nftables provides a new in-kernel packet classification framework that is based on a network-specific Virtual Machine (VM) and a new nft userspace command line tool. nftables reuses the existing Netfilter subsystems such as the existing hook infrastructure, the connection tracking system, NAT, userspace queuing and logging subsystem.

**Notes:**

- nftables is available in Linux kernel 3.13 and newer

- Only one firewall utility should be installed and configured

- Changing firewall settings while connected over the network can result in being locked out of the system

#### Rationale

nftables is a subsystem of the Linux kernel that can protect against threats originating from within a corporate network to include malicious mobile code and poorly configured software on a host.

#### Audit

Run the following command to verify that `nftables` is installed:

```
# dpkg-query -s nftables &>/dev/null && echo "nftables is installed"

nftables is installed
```

#### Remediation

Run the following command to install `nftables`:

```
# apt install nftables
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-3-2"></a>

### 4.3.2 Ensure ufw is uninstalled or disabled with nftables (Automated)

*PDF pages 442-443*

> **Derived for automation** (not CIS text): packages query: ufw; packages remove: ufw; systemctl stop: ufw.service; systemctl mask: ufw.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Uncomplicated Firewall (UFW) is a program for managing a netfilter firewall designed to be easy to use.

#### Rationale

Running both the `nftables` service and `ufw` may lead to conflict and unexpected results.

#### Audit

Run the following commands to verify that `ufw` is **either** not installed or inactive. Only one of the following needs to pass. Run the following command to verify that `ufw` is not installed:

```
# dpkg-query -s ufw &>/dev/null && echo "ufw is installed"
```

Nothing should be returned **-OR-** Run the following commands to verify `ufw` is disabled and `ufw.service` is not enabled:

```
# ufw status

Status: inactive
# systemctl is-enabled ufw.service

masked
```

#### Remediation

Run **one** of the following to either remove `ufw` **or** disable `ufw` and mask `ufw.service`: Run the following command to remove `ufw`:

```
# apt purge ufw
```

**-OR-** Run the following commands to disable `ufw` and mask `ufw.service`:

```
# ufw disable
# systemctl stop ufw.service
# systemctl mask ufw.service
```

**Note:** `ufw disable` needs to be run before `systemctl mask ufw.service` in order to correctly disable `UFW`

#### References

1. NIST SP 800-53 Rev. 5: SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0005 M1033

<a id="rec-4-3-3"></a>

### 4.3.3 Ensure iptables are flushed with nftables (Manual)

*PDF pages 444-445*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

nftables is a replacement for iptables, ip6tables, ebtables and arptables

#### Rationale

It is possible to mix iptables and nftables. However, this increases complexity and also the chance to introduce errors. For simplicity flush out all iptables rules, and ensure it is not loaded

#### Audit

Run the following commands to ensure no iptables rules exist For iptables:

```
# iptables -L
```

No rules should be returned For ip6tables:

```
# ip6tables -L
```

No rules should be returned

#### Remediation

Run the following commands to flush iptables: For iptables:

```
# iptables -F
```

For ip6tables:

```
# ip6tables -F
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0005

<a id="rec-4-3-4"></a>

### 4.3.4 Ensure a nftables table exists (Automated)

*PDF pages 446-447*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Tables hold chains. Each table only has one address family and only applies to packets of this family. Tables can have one of five families.

#### Rationale

nftables doesn't have any default tables. Without a table being built, nftables will not filter network traffic.

#### Impact

Adding rules to a running nftables can cause loss of connectivity to the system

#### Audit

Run the following command to verify that a nftables table exists:

```
# nft list tables
```

Return should include a list of nftables: Example:

```
table inet filter
```

#### Remediation

Run the following command to create a table in nftables

```
# nft create table inet <table name>
```

Example:

```
# nft create table inet filter
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1047

<a id="rec-4-3-5"></a>

### 4.3.5 Ensure nftables base chains exist (Automated)

*PDF pages 448-449*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Chains are containers for rules. They exist in two kinds, base chains and regular chains. A base chain is an entry point for packets from the networking stack, a regular chain may be used as jump target and is used for better rule organization.

#### Rationale

If a base chain doesn't exist with a hook for input, forward, and delete, packets that would flow through those chains will not be touched by nftables.

#### Impact

If configuring nftables over ssh, `creating` a `base chain` with a policy of `drop` will cause loss of connectivity.

Ensure that a rule allowing ssh has been added to the base chain prior to setting the base chain's policy to drop

#### Audit

Run the following commands and verify that base chains exist for `INPUT`.

```
# nft list ruleset | grep 'hook input'

type filter hook input priority 0;
```

Run the following commands and verify that base chains exist for `FORWARD`.

```
# nft list ruleset | grep 'hook forward'

type filter hook forward priority 0;
```

Run the following commands and verify that base chains exist for `OUTPUT`.

```
# nft list ruleset | grep 'hook output'

type filter hook output priority 0;
```

#### Remediation

Run the following command to create the base chains:

```
# nft create chain inet <table name> <base chain name> { type filter hook <(input|forward|output)> priority 0 \; }
```

Example:

```
# nft create chain inet filter input { type filter hook input priority 0 \; }

# nft create chain inet filter forward { type filter hook forward priority 0 \; }

# nft create chain inet filter output { type filter hook output priority 0 \; }
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0005 M1047

<a id="rec-4-3-6"></a>

### 4.3.6 Ensure nftables loopback traffic is configured (Automated)

*PDF pages 450-451*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to the operation of the system. The loopback interface is the only place that loopback network traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following commands to verify that the loopback interface is configured: Run the following command to verify the loopback interface is configured to accept network traffic:

```
# nft list ruleset | awk '/hook input/,/}/' | grep 'iif "lo" accept'
```

Example output:

```
iif "lo" accept
```

Run the following command to verify network traffic from an iPv4 loopback interface is configured to drop:

```
# nft list ruleset | awk '/hook input/,/}/' | grep 'ip saddr'
```

Example output:

```
ip saddr 127.0.0.0/8 counter packets 0 bytes 0 drop
```

**- IF -** IPv6 is enabled on the system: Run the following command to verify network traffic from an iPv6 loopback interface is configured to drop:

```
# nft list ruleset | awk '/hook input/,/}/' | grep 'ip6 saddr'
```

Example output:

```
ip6 saddr ::1 counter packets 0 bytes 0 drop
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# nft add rule inet filter input iif lo accept
# nft add rule inet filter input ip saddr 127.0.0.0/8 counter drop
```

**- IF -** IPv6 is enabled on the system: Run the following command to implement the IPv6 loopback rule:

```
# nft add rule inet filter input ip6 saddr ::1 counter drop
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0005

<a id="rec-4-3-7"></a>

### 4.3.7 Ensure nftables outbound and established connections are configured (Manual)

*PDF pages 452-453*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound, and established connections

#### Rationale

If rules are not in place for new outbound, and established connections all packets will be dropped by the default policy preventing network usage.

#### Audit

Run the following commands and verify all rules for established incoming connections match site policy: site policy:

```
# nft list ruleset | awk '/hook input/,/}/' | grep -E 'ip protocol (tcp|udp) ct state'
```

Output should be similar to:

```
ip protocol tcp ct state established accept
ip protocol udp ct state established accept
```

Run the folllowing command and verify all rules for new and established outbound connections match site policy

```
# nft list ruleset | awk '/hook output/,/}/' | grep -E 'ip protocol (tcp|udp) ct state'
```

Output should be similar to:

```
ip protocol tcp ct state established,related,new accept
ip protocol udp ct state established,related,new accept
```

#### Remediation

Configure nftables in accordance with site policy. The following commands will implement a policy to allow all outbound connections and all established connections:

```
# nft add rule inet filter input ip protocol tcp ct state established accept

# nft add rule inet filter input ip protocol udp ct state established accept

# nft add rule inet filter output ip protocol tcp ct state new,related,established accept

# nft add rule inet filter output ip protocol udp ct state new,related,established accept
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562 TA0011 M1031, M1037

<a id="rec-4-3-8"></a>

### 4.3.8 Ensure nftables default deny firewall policy (Automated)

*PDF pages 454-455*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Base chain policy is the default verdict that will be applied to packets reaching the end of the chain.

#### Rationale

There are two policies: accept (Default) and drop. If the policy is set to `accept`, the firewall will accept any packet that is not configured to be denied and the packet will continue transversing the network stack.

It is easier to allow list acceptable usage than to deny list unacceptable usage.

**Note:**

- Allow port 22(ssh) needs to be updated to only allow systems requiring ssh connectivity to connect, as per site policy.

- Changing firewall settings while connected over network can result in being locked out of the system.

#### Impact

If configuring nftables over ssh, creating a base chain with a policy of drop will cause loss of connectivity.

Ensure that a rule allowing ssh has been added to the base chain prior to setting the base chain's policy to drop

#### Audit

Run the following commands and verify that base chains contain a policy of `DROP`.

```
# nft list ruleset | grep 'hook input'

type filter hook input priority 0; policy drop;
# nft list ruleset | grep 'hook forward'

type filter hook forward priority 0; policy drop;
# nft list ruleset | grep 'hook output'

type filter hook output priority 0; policy drop;
```

#### Remediation

Run the following command for the base chains with the input, forward, and output hooks to implement a default DROP policy:

```
# nft chain <table family> <table name> <chain name> { policy drop \; }
```

Example:

```
# nft chain inet filter input { policy drop \; }

# nft chain inet filter forward { policy drop \; }

# nft chain inet filter output { policy drop \; }
```

#### Default Value

accept

#### References

1. Manual Page nft

2. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-3-9"></a>

### 4.3.9 Ensure nftables service is enabled (Automated)

*PDF pages 456-457*

> **Derived for automation** (not CIS text): systemctl is-enabled: nftables; systemctl enable: nftables

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The nftables service allows for the loading of nftables rulesets during boot, or starting on the nftables service

#### Rationale

The nftables service restores the nftables rules from the rules files referenced in the `/etc/nftables.conf` file during boot or the starting of the nftables service

#### Audit

Run the following command and verify that the nftables service is enabled:

```
# systemctl is-enabled nftables

enabled
```

#### Remediation

Run the following command to enable the nftables service:

```
# systemctl enable nftables
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-3-10"></a>

### 4.3.10 Ensure nftables rules are permanent (Automated)

*PDF pages 458-460*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

nftables is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames.

The nftables service reads the `/etc/nftables.conf` file for a nftables file or files to include in the nftables ruleset.

A nftables ruleset containing the input, forward, and output base chains allow network traffic to be filtered.

**Note:** Saving the script and following the instruction in the Configure nftables section overview will implement the rules in the configure nftable section, open port 22(ssh) from anywhere, and applies nftables ruleset on boot.

#### Rationale

Changes made to nftables ruleset only affect the live system, you will also need to configure the nftables ruleset to apply on boot

#### Audit

Run the following commands to verify that input, forward, and output base chains are configured to be applied to a nftables ruleset on boot: Run the following command to verify the input base chain:

```
# [ -n "$(grep -E '^\s*include' /etc/nftables.conf)" ] && awk '/hook input/,/}/' $(awk '$1 ~ /^\s*include/ { gsub("\"","",$2);print $2 }' /etc/nftables.conf)
```

Output should be similar to:

```
                type filter hook input priority 0; policy drop;

                # Ensure loopback traffic is configured
                iif "lo" accept
                ip saddr 127.0.0.0/8 counter packets 0 bytes 0 drop
                ip6 saddr ::1 counter packets 0 bytes 0 drop

                # Ensure established connections are configured
                ip protocol tcp ct state established accept
                ip protocol udp ct state established accept

                # Accept port 22(SSH) traffic from anywhere
                tcp dport ssh accept
```

Review the input base chain to ensure that it follows local site policy Run the following command to verify the forward base chain:

```
# [ -n "$(grep -E '^\s*include' /etc/nftables.conf)" ] && awk '/hook forward/,/}/' $(awk '$1 ~ /^\s*include/ { gsub("\"","",$2);print $2 }' /etc/nftables.conf)
```

Output should be similar to:

```
        # Base chain for hook forward named forward (Filters forwarded network packets)
        chain forward {
                type filter hook forward priority 0; policy drop;
        }
```

Review the forward base chain to ensure that it follows local site policy. Run the following command to verify the forward base chain:

```
# [ -n "$(grep -E '^\s*include' /etc/nftables.conf)" ] && awk '/hook output/,/}/' $(awk '$1 ~ /^\s*include/ { gsub("\"","",$2);print $2 }' /etc/nftables.conf)
```

Output should be similar to:

```
        # Base chain for hook output named output (Filters outbound network packets)
        chain output {
                type filter hook output priority 0; policy drop;
                # Ensure outbound and established connections are configured
                ip protocol tcp ct state established,related,new accept
                ip protocol udp ct state established,related,new accept

        }
```

Review the output base chain to ensure that it follows local site policy.

#### Remediation

Edit the `/etc/nftables.conf` file and un-comment or add a line with `include` `<Absolute path to nftables rules file>` for each nftables file you want included in the nftables ruleset on boot Example:

```
# vi /etc/nftables.conf
```

Add the line:

```
include "/etc/nftables.rules"
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031

## 4.4 Configure iptables

**If Uncomplicated Firewall (UFW) or nftables are being used in your environment,** **please follow the guidance in their respective section and pass-over the guidance** **in this section.**

IPtables is an application that allows a system administrator to configure the IPv4 and IPv6 tables, chains and rules provided by the Linux kernel firewall. While several methods of configuration exist this section is intended only to ensure the resulting IPtables rules are in place, not how they are configured. If IPv6 is in use in your environment, similar settings should be applied to the IP6tables as well.

**Note:**

- Configuration of a live system's firewall directly over a remote connection will often result in being locked out.

- `iptables` is being phased out, and support for `iptables` will be reduced over time. It is recommended to transition towards either `nftables` or `ufw` as the default firewall management tool.

## 4.4.1 Configure iptables software

This section provides guidance for installing, enabling, removing, and disabling software packages necessary for using IPTables as the method for configuring and maintaining a Host Based Firewall on the system.

**Note:** Using more than one method to configure and maintain a Host Based Firewall can cause unexpected results. If Uncomplicated Firewall (UFW) or NFTables are being used for configuration and maintenance, this section should be skipped and the guidance in their respective section followed.

<a id="rec-4-4-1-1"></a>

### 4.4.1.1 Ensure iptables packages are installed (Automated)

*PDF pages 463-464*

> **Derived for automation** (not CIS text): packages query: iptables iptables-persistent; packages install: iptables iptables-persistent

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`iptables` is a utility program that allows a system administrator to configure the tables provided by the Linux kernel firewall, implemented as different Netfilter modules, and the chains and rules it stores. Different kernel modules and programs are used for different protocols; `iptables` applies to IPv4, ip6tables to IPv6, arptables to ARP, and ebtables to Ethernet frames.

#### Rationale

A method of configuring and maintaining firewall rules is necessary to configure a Host Based Firewall.

#### Audit

Run the following command to verify that `iptables` is installed:

```
# dpkg-query -s iptables &>/dev/null && echo "iptables is installed"

iptables is installed
```

Run the following command to verify that `iptables-persistent` is installed:

```
# dpkg-query -s iptables-persistent &>/dev/null && echo "iptables-persistent is installed"

iptables-persistent is installed
```

#### Remediation

Run the following command to install `iptables` and `iptables-persistent`:

```
# apt install iptables iptables-persistent
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-4-1-2"></a>

### 4.4.1.2 Ensure nftables is not in use with iptables (Automated)

*PDF pages 465-466*

> **Derived for automation** (not CIS text): packages query: nftables; packages remove: nftables; systemctl is-enabled: nftables.service; systemctl is-active: nftables.service; systemctl stop: nftables.service; systemctl mask: nftables.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`nftables` is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames and is the successor to iptables.

#### Rationale

Running both `iptables` and `nftables` may lead to conflict.

#### Audit

Run the following commend to verify that `nftables` is not installed:

```
# dpkg-query -s nftables &>/dev/null && echo "nftables is installed"
```

Nothing should be returned

**- OR -** Run the following command to verify `nftables.service` is not enabled:

```
# systemctl is-enabled nftables.service 2>/dev/null | grep '^enabled'
```

Nothing should be returned Run the following command to verify `nftables.service` is not active:

```
# systemctl is-active nftables.service 2>/dev/null | grep '^active'
```

Nothing should be returned

#### Remediation

Run the following command to remove `nftables`:

```
# apt purge nftables
```

**- OR -** Run the following commands to stop and mask `nftables.service`:

```
# systemctl stop nftables.service
# systemctl mask nftables.service
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011

<a id="rec-4-4-1-3"></a>

### 4.4.1.3 Ensure ufw is not in use with iptables (Automated)

*PDF pages 467-468*

> **Derived for automation** (not CIS text): packages query: ufw; packages remove: ufw; systemctl is-enabled: ufw; systemctl is-active: ufw.service; systemctl stop: ufw.service; systemctl mask: ufw.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Uncomplicated Firewall (UFW) is a program for managing a netfilter firewall designed to be easy to use.

- Uses a command-line interface consisting of a small number of simple commands

- Uses iptables for configuration

#### Rationale

Running `iptables.persistent` with `ufw` enabled may lead to conflict and unexpected results.

#### Audit

Run the following commands to verify that `ufw` is **either** not installed or disabled. **Only** **one of the following needs to pass**. Run the following command to verify that `ufw` is not installed:

```
# dpkg-query -s ufw &>/dev/null && echo "ufw is installed"
```

Nothing should be returned.

**- OR -** Run the following command to verify ufw is disabled:

```
# ufw status

Status: inactive
```

Run the following commands to verify that the `ufw.service` is not enabled:

```
# systemctl is-enabled ufw 2>dev/null | grep '^enabled'
```

Nothing should be returned Run the following command to verify `ufw.service` is not active:

```
# systemctl is-active ufw.service 2>/dev/null | grep '^active'
```

Nothing should be returned

#### Remediation

Run the following command to remove `ufw`:

```
# apt purge ufw
```

**- OR -** Run the following commands to disable ufw, and stop and mask `ufw.service`:

```
# ufw disable
# systemctl stop ufw.service
# systemctl mask ufw.service
```

**Note:** `ufw disable` needs to be run before `systemctl mask ufw.service` in order to correctly disable `UFW`

#### References

1. NIST SP 800-53 Rev. 5: CA-9, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011

## 4.4.2 Configure IPv4 iptables

`iptables` is used to set up, maintain, and inspect the tables of IP packet filter rules in the Linux kernel. Several different tables may be defined. Each table contains a number of built-in chains and may also contain user-defined chains.

Each chain is a list of rules which can match a set of packets. Each rule specifies what to do with a packet that matches. This is called a 'target', which may be a jump to a user-defined chain in the same table.

**Note:** This section broadly assumes starting with an empty `iptables` firewall ruleset (established by flushing the rules with `iptables -F`). Remediation steps included only affect the live system, you will also need to configure your default firewall configuration to apply on boot. Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot. The following script will implement the firewall rules of this section and open port 22(ssh) from anywhere:

```
#!/bin/bash

# Flush IPtables rules
iptables -F

# Ensure default deny firewall policy
iptables -P INPUT DROP
iptables -P OUTPUT DROP
iptables -P FORWARD DROP

# Ensure loopback traffic is configured
iptables -A INPUT -i lo -j ACCEPT
iptables -A OUTPUT -o lo -j ACCEPT
iptables -A INPUT -s 127.0.0.0/8 -j DROP

# Ensure outbound and established connections are configured
iptables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT
iptables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT
iptables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
iptables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT

# Open inbound ssh(tcp port 22) connections
iptables -A INPUT -p tcp --dport 22 -m state --state NEW -j ACCEPT
```

<a id="rec-4-4-2-1"></a>

### 4.4.2.1 Ensure iptables default deny firewall policy (Automated)

*PDF pages 470-471*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A default deny all policy on connections ensures that any unconfigured network usage will be rejected.

**Notes:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Audit

Run the following command and verify that the policy for the `INPUT` , `OUTPUT` , and `FORWARD` chains is `DROP` or `REJECT` :

```
# iptables -L -n
Chain INPUT (policy DROP)
Chain FORWARD (policy DROP)
Chain OUTPUT (policy DROP)
```

#### Remediation

Run the following commands to implement a default DROP policy:

```
# iptables -P INPUT DROP
# iptables -P OUTPUT DROP
# iptables -P FORWARD DROP
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-4-2-2"></a>

### 4.4.2.2 Ensure iptables loopback traffic is configured (Automated)

*PDF pages 472-473*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (127.0.0.0/8).

**Note:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to the operation of the system. The loopback interface is the only place that loopback network (127.0.0.0/8) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following commands and verify output includes the listed rules in order (`pkts` and `bytes` counts may differ, `prot` may be `all` or `0`):

```
# iptables -L INPUT -v -n
Chain INPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 ACCEPT     all  --  lo     *       0.0.0.0/0            0.0.0.0/0
    0     0 DROP       all  --  *      *       127.0.0.0/8          0.0.0.0/0

 # iptables -L OUTPUT -v -n
Chain OUTPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 ACCEPT     all  --  *      lo      0.0.0.0/0            0.0.0.0/0
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# iptables -A INPUT -i lo -j ACCEPT
# iptables -A OUTPUT -o lo -j ACCEPT
# iptables -A INPUT -s 127.0.0.0/8 -j DROP
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-4-2-3"></a>

### 4.4.2.3 Ensure iptables outbound and established connections are configured (Manual)

*PDF pages 474-475*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound, and established connections.

**Note:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

#### Rationale

If rules are not in place for new outbound, and established connections all packets will be dropped by the default policy preventing network usage.

#### Audit

Run the following command and verify all rules for new outbound, and established connections match site policy:

```
# iptables -L -v -n
```

#### Remediation

Configure iptables in accordance with site policy. The following commands will implement a policy to allow all outbound connections and all established connections:

```
# iptables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT
# iptables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT
# iptables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
# iptables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-4-2-4"></a>

### 4.4.2.4 Ensure iptables firewall rules exist for all open ports (Automated)

*PDF pages 476-477*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Any ports that have been opened on non-loopback addresses need firewall rules to govern traffic.

**Notes:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

- The remediation command opens up the port to traffic from all sources. Consult iptables documentation and set any restrictions in compliance with site policy

#### Rationale

Without a firewall rule configured for open ports default firewall policy will drop all packets to these ports.

#### Audit

Run the following command to determine open ports:

```
# ss -4tuln

Netid  State      Recv-Q Send-Q    Local Address:Port                   Peer Address:Port
udp    UNCONN     0      0                     *:68                                *:*
udp    UNCONN     0      0                     *:123                               *:*
tcp    LISTEN     0      128                   *:22                                *:*
```

Run the following command to determine firewall rules:

```
# iptables -L INPUT -v -n
Chain INPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 ACCEPT     all  --  lo     *       0.0.0.0/0            0.0.0.0/0
    0     0 DROP       all  --  *      *       127.0.0.0/8          0.0.0.0/0
    0     0 ACCEPT     tcp  --  *      *       0.0.0.0/0            0.0.0.0/0            tcp dpt:22 state NEW
```

Verify all open ports listening on non-localhost addresses have at least one firewall rule. The last line identified by the `tcp dpt:22 state NEW` identifies it as a firewall rule for new connections on tcp port 22.

#### Remediation

For each port identified in the audit which does not have a firewall rule establish a proper rule for accepting inbound connections:

```
# iptables -A INPUT -p <protocol> --dport <port> -m state --state NEW -j ACCEPT
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

## 4.4.3 Configure IPv6 ip6tables

Ip6tables is used to set up, maintain, and inspect the tables of IPv6 packet filter rules in the Linux kernel. Several different tables may be defined. Each table contains a number of built-in chains and may also contain user-defined chains. Each chain is a list of rules which can match a set of packets. Each rule specifies what to do with a packet that matches. This is called a `target', which may be a jump to a user-defined chain in the same table.

If IPv6 in enabled on the system, the ip6tables should be configured.

**Note:** This section broadly assumes starting with an empty ip6tables firewall ruleset (established by flushing the rules with ip6tables -F). Remediation steps included only affect the live system, you will also need to configure your default firewall configuration to apply on boot. Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

The following script will implement the firewall rules of this section and open port 22(ssh) from anywhere:

```
#!/bin/bash

# Flush ip6tables rules
ip6tables -F

# Ensure default deny firewall policy
ip6tables -P INPUT DROP
ip6tables -P OUTPUT DROP
ip6tables -P FORWARD DROP

# Ensure loopback traffic is configured
ip6tables -A INPUT -i lo -j ACCEPT
ip6tables -A OUTPUT -o lo -j ACCEPT
ip6tables -A INPUT -s ::1 -j DROP

# Ensure outbound and established connections are configured
ip6tables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT
ip6tables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT
ip6tables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
ip6tables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT


# Open inbound ssh(tcp port 22) connections
ip6tables -A INPUT -p tcp --dport 22 -m state --state NEW -j ACCEPT
```

<a id="rec-4-4-3-1"></a>

### 4.4.3.1 Ensure ip6tables default deny firewall policy (Automated)

*PDF pages 479-481*

> **Derived for automation** (not CIS text): sysctl net.ipv6.conf.all.disable_ipv6=

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A default deny all policy on connections ensures that any unconfigured network usage will be rejected.

**Note:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Audit

Run the following command and verify that the policy for the INPUT, OUTPUT, and FORWARD chains is DROP or REJECT:

```
# ip6tables -L -n
Chain INPUT (policy DROP)
Chain FORWARD (policy DROP)
Chain OUTPUT (policy DROP)
```

**- OR -** Verify IPv6 is disabled: Run the following script. Output will confirm if IPv6 is enabled on the system.

```
#!/usr/bin/env bash

{
   l_ipv6_enabled="is"
   ! grep -Pqs -- '^\h*0\b' /sys/module/ipv6/parameters/disable && l_ipv6_enabled="is not"
   if sysctl net.ipv6.conf.all.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.all\.disable_ipv6\h*=\h*1\b" && \
      sysctl net.ipv6.conf.default.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.default\.disable_ipv6\h*=\h*1\b"; then
      l_ipv6_enabled="is not"
   fi
   echo -e " - IPv6 $l_ipv6_enabled enabled on the system"
}
```

#### Remediation

**- IF -** IPv6 is enabled on your system: Run the following commands to implement a default DROP policy:

```
# ip6tables -P INPUT DROP
# ip6tables -P OUTPUT DROP
# ip6tables -P FORWARD DROP
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-4-3-2"></a>

### 4.4.3.2 Ensure ip6tables loopback traffic is configured (Automated)

*PDF pages 482-484*

> **Derived for automation** (not CIS text): sysctl net.ipv6.conf.all.disable_ipv6=

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (::1).

**Note:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network (::1) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following commands and verify output includes the listed rules in order (packet and byte counts may differ):

```
# ip6tables -L INPUT -v -n
Chain INPUT (policy DROP 0 packets, 0 bytes)
pkts bytes target     prot opt in     out     source               destination
    0     0 ACCEPT     all      lo     *       ::/0                 ::/0
    0     0 DROP       all      *      *       ::1                  ::/0


# ip6tables -L OUTPUT -v -n
Chain OUTPUT (policy DROP 0 packets, 0 bytes)
pkts bytes target     prot opt in     out     source               destination
    0     0 ACCEPT     all      *      lo      ::/0                 ::/0
```

**- OR -** Verify IPv6 is disabled: Run the following script. Output will confirm if IPv6 is enabled on the system.

```
#!/usr/bin/env bash

{
   l_ipv6_enabled="is"
   ! grep -Pqs -- '^\h*0\b' /sys/module/ipv6/parameters/disable && l_ipv6_enabled="is not"
   if sysctl net.ipv6.conf.all.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.all\.disable_ipv6\h*=\h*1\b" && \
      sysctl net.ipv6.conf.default.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.default\.disable_ipv6\h*=\h*1\b"; then
      l_ipv6_enabled="is not"
   fi
   echo -e " - IPv6 $l_ipv6_enabled enabled on the system"
}
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# ip6tables -A INPUT -i lo -j ACCEPT
# ip6tables -A OUTPUT -o lo -j ACCEPT
# ip6tables -A INPUT -s ::1 -j DROP
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-4-3-3"></a>

### 4.4.3.3 Ensure ip6tables outbound and established connections are configured (Manual)

*PDF pages 485-486*

> **Derived for automation** (not CIS text): sysctl net.ipv6.conf.all.disable_ipv6=

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound, and established IPv6 connections.

**Note:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

#### Rationale

If rules are not in place for new outbound, and established connections all packets will be dropped by the default policy preventing network usage.

#### Audit

Run the following command and verify all rules for new outbound, and established connections match site policy:

```
# ip6tables -L -v -n
```

**- OR -** Verify IPv6 is disabled: Run the following script. Output will confirm if IPv6 is enabled on the system.

```
#!/usr/bin/env bash

{
   l_ipv6_enabled="is"
   ! grep -Pqs -- '^\h*0\b' /sys/module/ipv6/parameters/disable && l_ipv6_enabled="is not"
   if sysctl net.ipv6.conf.all.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.all\.disable_ipv6\h*=\h*1\b" && \
      sysctl net.ipv6.conf.default.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.default\.disable_ipv6\h*=\h*1\b"; then
      l_ipv6_enabled="is not"
   fi
   echo -e " - IPv6 $l_ipv6_enabled enabled on the system"
}
```

#### Remediation

Configure iptables in accordance with site policy. The following commands will implement a policy to allow all outbound connections and all established connections:

```
# ip6tables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT
# ip6tables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT
# ip6tables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
# ip6tables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-4-3-4"></a>

### 4.4.3.4 Ensure ip6tables firewall rules exist for all open ports (Automated)

*PDF pages 487-489*

> **Derived for automation** (not CIS text): sysctl net.ipv6.conf.all.disable_ipv6=

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Any ports that have been opened on non-loopback addresses need firewall rules to govern traffic.

**Notes:**

- Changing firewall settings while connected over network can result in being locked out of the system

- Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well

- The remediation command opens up the port to traffic from all sources. Consult iptables documentation and set any restrictions in compliance with site policy

#### Rationale

Without a firewall rule configured for open ports default firewall policy will drop all packets to these ports.

#### Audit

Run the following command to determine open ports:

```
# ss -6tuln

Netid  State      Recv-Q Send-Q    Local Address:Port                   Peer Address:Port
udp    UNCONN     0      0                   ::1:123                              :::*
udp    UNCONN     0      0                    :::123                              :::*
tcp    LISTEN     0      128                  :::22                               :::*
tcp    LISTEN     0      20                  ::1:25                               :::*
```

Run the following command to determine firewall rules:

```
# ip6tables -L INPUT -v -n

Chain INPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 ACCEPT     all      lo     *       ::/0                 ::/0
    0     0 DROP       all      *      *       ::1                  ::/0
    0     0 ACCEPT     tcp      *      *       ::/0                 ::/0                 tcp dpt:22 state NEW
```

Verify all open ports listening on non-localhost addresses have at least one firewall rule. The last line identified by the "tcp dpt:22 state NEW" identifies it as a firewall rule for new connections on tcp port 22.

**- OR -** verify IPv6 is not enabled: Run the following script. Output will confirm if IPv6 is enabled on the system:

```
#!/usr/bin/env bash

{
   l_ipv6_enabled="is"
   ! grep -Pqs -- '^\h*0\b' /sys/module/ipv6/parameters/disable && l_ipv6_enabled="is not"
   if sysctl net.ipv6.conf.all.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.all\.disable_ipv6\h*=\h*1\b" && \
      sysctl net.ipv6.conf.default.disable_ipv6 | grep -Pqs -- "^\h*net\.ipv6\.conf\.default\.disable_ipv6\h*=\h*1\b"; then
      l_ipv6_enabled="is not"
   fi
   echo -e " - IPv6 $l_ipv6_enabled enabled on the system"
}
```

#### Remediation

For each port identified in the audit which does not have a firewall rule establish a proper rule for accepting inbound connections:

```
# ip6tables -A INPUT -p <protocol> --dport <port> -m state --state NEW -j ACCEPT
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9, SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037
