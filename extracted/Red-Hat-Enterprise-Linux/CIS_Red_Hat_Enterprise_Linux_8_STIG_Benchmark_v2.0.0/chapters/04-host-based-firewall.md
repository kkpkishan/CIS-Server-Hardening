# CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 4 Host Based Firewall

A Host Based Firewall, on a Linux system, is a set of rules. When a data packet moves into or out of a protected network space, its contents (in particular, information about its origin, target, and the protocol it plans to use) are tested against the firewall rules to see if it should be allowed through

To provide a Host Based Firewall, the Linux kernel includes support for nftables.

- `nftables` - A subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames. nftables is supposed to replace certain parts of Netfilter, while keeping and reusing most of it. nftables utilizes the building blocks of the Netfilter infrastructure, such as the existing hooks into the networking stack, connection tracking system, userspace queueing component, and logging subsystem.

In order to configure firewall rules for nftables, a firewall utility needs to be installed. Guidance has been included for the following firewall utilities:

- `FirewallD` - Provides firewall features by acting as a front-end for the Linux kernel's netfilter framework via the nftables backend. Starting in v0.6.0, FirewallD added support for acting as a front-end for the Linux kernel's netfilter framework via the nftables userspace utility, acting as an alternative to the nft command line program. firewalld supports both IPv4 and IPv6 networks and can administer separate firewall zones with varying degrees of trust as defined in zone profiles.

**Notes:**

- Only **one** method should be used to configure a firewall on the system. Use of more than one method could produce unexpected results.

- This section is intended only to ensure the resulting firewall rules are in place, not how they are configured.

- The `ipset` and `iptables-nft` packages have been deprecated in Fedora 34 based Linux distributions. This includes deprecation of nft-variants such as `iptables`, `ip6tables`, `arptables`, and `ebtables` utilities. If you are using any of these tools, for example, because you upgraded from an earlier version, we recommend migrating to the nft command line tool provided by the nftables package.

## 4.1 Configure a firewall utility

In order to configure firewall rules for Netfilter or nftables, a firewall utility needs to be installed. Guidance has been included for the following firewall utilities:

- `FirewallD:` `o` Provides firewall features by acting as a front-end for the Linux kernel's netfilter framework via the nftables userspace utility, acting as an alternative to the nft command line program. firewalld supports both IPv4 and IPv6 networks and can administer separate firewall zones with varying degrees of trust as defined in zone profiles. `o` Use the firewalld utility for simple firewall use cases. The utility is easy to use and covers the typical use cases for these scenarios.

- `NFTables:` `o` Includes the nft utility for configuration of the nftables subsystem of the Linux kernel `o` Use the nftables utility to set up complex and performance critical firewalls, such as for a whole network.

**Notes:**

- Only **one** method should be used to configure a firewall on the system. Use of more than one method could produce unexpected results.

- IPTables are deprecated in this release, and not covered in this Benchmark. The iptables utility on Fedora 28/CentOS 8 stream-based Linux distributions uses the nf_tables kernel API instead of the legacy back end. The nf_tables API provides backward compatibility so that scripts that use iptables commands still work on Fedora 28 based Linux distributions. For new firewall scripts, it is recommended to use nftables.

## 4.1.1 Configure firewall rules

nftables is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames and is the successor to iptables.

**Important:** Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

**Note: Only one method should be used to configure a firewall on the system. Use** **of more than one method could produce unexpected results.**

**FirewallD**

The following example will create a FirewallD Zone called `securezone` to implement the firewall rules of this section leveraging the firewalld utility included with the firewalld package. This example will open port 22(ssh) from anywhere. Opening service `SSH` should be updated in accordance with local site policy. If another name for the zone is preferred, replace `securezone` with the name to be used.

Sample securezone zone xml file

```
<?xml version="1.0" encoding="utf-8"?>
<zone target="DROP">
  <description>For use with CIS Linux Benchmark. You do not trust the other computers on networks to not harm your computer. Only selected incoming connections are accepted.</description>
  <service name="ssh"/>
  <service name="dhcpv6-client"/>
  <icmp-block name="destination-unreachable"/>
  <icmp-block name="packet-too-big"/>
  <icmp-block name="time-exceeded"/>
  <icmp-block name="parameter-problem"/>
  <icmp-block name="neighbour-advertisement"/>
  <icmp-block name="neighbour-solicitation"/>
  <icmp-block name="router-advertisement"/>
  <icmp-block name="router-solicitation"/>
  <rule family="ipv4">
    <source address="127.0.0.1"/>
    <destination address="127.0.0.1" invert="True"/>
    <drop/>
  </rule>
  <rule family="ipv6">
    <source address="::1"/>
    <destination address="::1" invert="True"/>
    <drop/>
  </rule>
  <icmp-block-inversion/>
</zone>
```

**Note:** To use this zone, save this as `/etc/firewalld/zones/securezone.xml` and run the following commands:

```
# firewall-cmd --reload
# firewall-cmd --permanent --zone=securezone --change-interface={NAME OF NETWORK INTERFACE}
```

**NFTables Utility:**

The following will implement the firewall rules of this section leveraging the nftables utility included with the nftables package. This example will open ICMP, IGMP, and port 22(ssh) from anywhere. Opening the ports for ICMP, IGMP, and port 22(ssh) needs to be updated in accordance with local site policy. Allow port 22(ssh) should to be updated to only allow systems requiring ssh connectivity to connect, as per site policy.

Save the script below as `/etc/nftables/nftables.rules`

```
# This nftables.rules config should be saved as /etc/nftables/nftables.rules

# flush nftables rulesset
flush ruleset

# Load nftables ruleset
# nftables config with inet table named filter

table inet filter {
    chain input {
        type filter hook input priority 0; policy drop;

        # early drop invalid packets
        ct state invalid drop

        # allow loopback if not forged
        iif lo accept
        iif != lo ip daddr 127.0.0.1/8 drop
        iif != lo ip6 daddr ::1/128 drop

        # allow connections made by ourselves
        ip protocol tcp ct state established accept
        ip protocol udp ct state established accept

        # allow from anywhere
        ip protocol igmp accept
        tcp dport ssh accept

        # allow some icmp
        icmpv6 type { destination-unreachable, packet-too-big, time-exceeded, parameter-problem, mld-listener-query, mld-listener-report, mld-listener-done, nd-router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert, ind-neighbor-solicit, ind-neighbor-advert, mld2-listener-report } accept
        icmp type { destination-unreachable, router-advertisement, router-solicitation, time-exceeded, parameter-problem } accept
    }

    chain forward {
        # drop all forward
        type filter hook forward priority 0; policy drop;
    }

    chain output {
        # can omit this as its accept by default
        type filter hook output priority 0; policy accept;
    }
}
```

Run the following command to load the file into nftables

```
# nft -f /etc/nftables/nftables.rules
```

**Note:** All changes in the nftables subsections are temporary

To make these changes permanent:

Run the following command to create the nftables.rules file

```
nft list ruleset > /etc/nftables/nftables.rules
```

Add the following line to `/etc/sysconfig/nftables.conf`

```
include "/etc/nftables/nftables.rules"
```

<a id="rec-4-1-1-1"></a>

### 4.1.1.1 Ensure nftables base chains exist (Automated)

*PDF pages 769-771*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Chains are containers for rules. They exist in two kinds, base chains and regular chains. A base chain is an entry point for packets from the networking stack, a regular chain may be used as jump target and is used for better rule organization.

**Note: - IF -** `Firewalld` is in use, this recommendation can be skipped.

#### Rationale

If a base chain doesn't exist with a hook for input, forward, and delete, packets that would flow through those chains will not be touched by nftables.

#### Impact

If configuring over ssh, `creating` a `base chain` with a policy of `drop` will cause loss of connectivity.

Ensure that a rule allowing ssh has been added to the base chain prior to setting the base chain's policy to drop

#### Audit

**- IF not using FirewallD -** Run the following command to verify that base chains exist for the `INPUT` filter hook:

```
# nft list ruleset | grep 'hook input'
```

Output should include:

```
type filter hook input
```

Run the following command to verify that base chains exist for the `FORWARD` filter hook:

```
# nft list ruleset | grep 'hook forward'
```

Output should include:

```
type filter hook forward
```

Run the following command to verify that base chains exist for the `OUTPUT` filter hook:

```
# nft list ruleset | grep 'hook output'
```

Output should include:

```
type filter hook output
```

**Note:** When using FirewallD the base chains are installed by default

#### Remediation

**- IF not using FirewallD -** Run the following command to create the base chains:

```
# nft create chain inet <table name> <base chain name> { type filter hook <(input|forward|output)> priority 0 \; }
```

Example:

```
# nft create chain inet filter input { type filter hook input priority 0 \; }
# nft create chain inet filter forward { type filter hook forward priority 0 \; }
# nft create chain inet filter output { type filter hook output priority 0 \;
}
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-1-2"></a>

### 4.1.1.2 Ensure host based firewall loopback traffic is configured (Automated)

*PDF pages 772-775*

> **Derived for automation** (not CIS text): systemctl is-enabled: firewalld.service nftables.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following script to verify that the loopback interface is configured:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   if nft list ruleset | awk '/hook\s+input\s+/,/\}\s*(#.*)?$/' | grep -Pq -- '\H+\h+"lo"\h+accept'; then
      l_output="$l_output\n - Network traffic to the loopback address is correctly set to accept"
   else
      l_output2="$l_output2\n - Network traffic to the loopback address is not set to accept"
   fi
   l_ipsaddr="$(nft list ruleset | awk '/filter_IN_public_deny|hook\s+input\s+/,/\}\s*(#.*)?$/' | grep -P -- 'ip\h+saddr')"
   if grep -Pq -- 'ip\h+saddr\h+127\.0\.0\.0\/8\h+(counter\h+packets\h+\d+\h+bytes\h+\d+\h+)?drop' <<< "$l_ipsaddr" || grep -Pq -- 'ip\h+daddr\h+\!\=\h+127\.0\.0\.1\h+ip\h+saddr\h+127\.0\.0\.1\h+drop' <<< "$l_ipsaddr"; then
      l_output="$l_output\n - IPv4 network traffic from loopback address correctly set to drop"
   else
      l_output2="$l_output2\n - IPv4 network traffic from loopback address not set to drop"
   fi
   if grep -Pq -- '^\h*0\h*$' /sys/module/ipv6/parameters/disable; then
      l_ip6saddr="$(nft list ruleset | awk '/filter_IN_public_deny|hook input/,/}/' | grep 'ip6 saddr')"
      if grep -Pq 'ip6\h+saddr\h+::1\h+(counter\h+packets\h+\d+\h+bytes\h+\d+\h+)?drop' <<< "$l_ip6saddr" || grep -Pq -- 'ip6\h+daddr\h+\!=\h+::1\h+ip6\h+saddr\h+::1\h+drop' <<< "$l_ip6saddr"; then
         l_output="$l_output\n - IPv6 network traffic from loopback address correctly set to drop"
      else
         l_output2="$l_output2\n - IPv6 network traffic from loopback address not set to drop"
      fi
   fi
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  *** PASS ***\n$l_output"
   else
      echo -e "\n- Audit Result:\n  *** FAIL ***\n$l_output2\n\n  - Correctly set:\n$l_output"
   fi
}
```

#### Remediation

Run the following script to implement the loopback rules:

```
#!/usr/bin/env bash

{
   l_hbfw=""
   if systemctl is-enabled firewalld.service | grep -q 'enabled' && systemctl is-enabled nftables.service | grep -q 'enabled'; then
      echo -e "\n - Error - Both FirewallD and NFTables are enabled\n - Please follow recommendation: \"Ensure a single firewall configuration utility is in use\""
   elif ! systemctl is-enabled firewalld.service | grep -q 'enabled' && ! systemctl is-enabled nftables.service | grep -q 'enabled'; then
      echo -e "\n - Error - Neither FirewallD or NFTables is enabled\n - Please follow recommendation: \"Ensure a single firewall configuration utility is in use\""
   else
      if systemctl is-enabled firewalld.service | grep -q 'enabled' && ! systemctl is-enabled nftables.service | grep -q 'enabled'; then
         echo -e "\n - FirewallD is in use on the system" && l_hbfw="fwd"
      elif ! systemctl is-enabled firewalld.service | grep -q 'enabled' && systemctl is-enabled nftables.service | grep -q 'enabled'; then
         echo -e "\n - NFTables is in use on the system" && l_hbfw="nft"
      fi
      l_ipsaddr="$(nft list ruleset | awk '/filter_IN_public_deny|hook\s+input\s+/,/\}\s*(#.*)?$/' | grep -P -- 'ip\h+saddr')"
      if ! nft list ruleset | awk '/hook\s+input\s+/,/\}\s*(#.*)?$/' | grep -Pq -- '\H+\h+"lo"\h+accept'; then
         echo -e "\n - Enabling input to accept for loopback address"
         if [ "$l_hbfw" = "fwd" ]; then
            firewall-cmd --permanent --zone=trusted --add-interface=lo
            firewall-cmd --reload
         elif [ "$l_hbfw" = "nft" ]; then
            nft add rule inet filter input iif lo accept
         fi
      fi
      if ! grep -Pq -- 'ip\h+saddr\h+127\.0\.0\.0\/8\h+(counter\h+packets\h+\d+\h+bytes\h+\d+\h+)?drop' <<< "$l_ipsaddr" && ! grep -Pq -- 'ip\h+daddr\h+\!\=\h+127\.0\.0\.1\h+ip\h+saddr\h+127\.0\.0\.1\h+drop' <<< "$l_ipsaddr"; then
         echo -e "\n - Setting IPv4 network traffic from loopback address to drop"
         if [ "$l_hbfw" = "fwd" ]; then
            firewall-cmd --permanent --add-rich-rule='rule family=ipv4 source address="127.0.0.1" destination not address="127.0.0.1" drop'
            firewall-cmd --permanent --zone=trusted --add-rich-rule='rule family=ipv4 source address="127.0.0.1" destination not address="127.0.0.1" drop'
            firewall-cmd --reload
         elif [ "$l_hbfw" = "nft" ]; then
            nft add rule inet filter input ip saddr 127.0.0.0/8 counter drop
         fi
      fi
      if grep -Pq -- '^\h*0\h*$' /sys/module/ipv6/parameters/disable; then
         l_ip6saddr="$(nft list ruleset | awk '/filter_IN_public_deny|hook input/,/}/' | grep 'ip6 saddr')"
         if ! grep -Pq 'ip6\h+saddr\h+::1\h+(counter\h+packets\h+\d+\h+bytes\h+\d+\h+)?drop' <<< "$l_ip6saddr" && ! grep -Pq -- 'ip6\h+daddr\h+\!=\h+::1\h+ip6\h+saddr\h+::1\h+drop' <<< "$l_ip6saddr"; then
            echo -e "\n - Setting IPv6 network traffic from loopback address to drop"
            if [ "$l_hbfw" = "fwd" ]; then
               firewall-cmd --permanent --add-rich-rule='rule family=ipv6 source address="::1" destination not address="::1" drop'
               firewall-cmd --permanent --zone=trusted --add-rich-rule='rule family=ipv6 source address="::1" destination not address="::1" drop'
               firewall-cmd --reload
            elif [ "$l_hbfw" = "nft" ]; then
               nft add rule inet filter input ip6 saddr ::1 counter drop
            fi
         fi
      fi
   fi
}
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0005

<a id="rec-4-1-1-3"></a>

### 4.1.1.3 Ensure firewalld drops unnecessary services and ports (Manual)

*PDF pages 776-777*

> **Derived for automation** (not CIS text): systemctl is-enabled: firewalld.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Services and ports can be accepted or explicitly rejected or dropped by a zone.

For every zone, you can set a default behavior that handles incoming traffic that is not further specified. Such behavior is defined by setting the target of the zone. There are three options - default, ACCEPT, REJECT, and DROP.

- ACCEPT - you accept all incoming packets except those disabled by a specific rule.

- REJECT - you disable all incoming packets except those that you have allowed in specific rules and the source machine is informed about the rejection.

- DROP - you disable all incoming packets except those that you have allowed in specific rules and no information sent to the source machine.

**Note: - IF -** `NFTables` is being used, this recommendation can be skipped.

#### Rationale

To reduce the attack surface of a system, all services and ports should be blocked unless required

#### Audit

Run the following command and review output to ensure that listed services and ports follow site policy.

```
# systemctl is-enabled firewalld.service | grep -q 'enabled' && firewall-cmd --list-all --zone="$(firewall-cmd --list-all | awk '/\(active\)/ { print $1
}')" | grep -P -- '^\h*(services:|ports:)'
```

#### Remediation

If Firewalld is in use on the system: Run the following command to remove an unnecessary service:

```
# firewall-cmd --remove-service=<service>
```

Example:

```
# firewall-cmd --remove-service=cockpit
```

Run the following command to remove an unnecessary port:

```
# firewall-cmd --remove-port=<port-number>/<port-type>
```

Example:

```
# firewall-cmd --remove-port=25/tcp
```

Run the following command to make new settings persistent:

```
# firewall-cmd --runtime-to-permanent
```

#### References

1. firewalld.service(5)

2. NIST SP 800-53 Rev. 5: CA-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-1-4"></a>

### 4.1.1.4 Ensure nftables established connections are configured (Manual)

*PDF pages 778-779*

> **Derived for automation** (not CIS text): systemctl is-enabled: nftables.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound and established connections

#### Rationale

If rules are not in place for established connections, all packets will be dropped by the default policy preventing network usage.

#### Audit

If NFTables utility is in use on your system: Run the following commands and verify all rules for established incoming connections match site policy:

```
# systemctl is-enabled nftables.service | grep -q 'enabled' && nft list ruleset | awk '/hook input/,/}/' | grep 'ct state'
```

Output should be similar to:

```
ip protocol tcp ct state established accept
ip protocol udp ct state established accept
ip protocol icmp ct state established accept
```

#### Remediation

If NFTables utility is in use on your system: Configure nftables in accordance with site policy. The following commands will implement a policy to allow all established connections:

```
# systemctl is-enabled nftables.service | grep -q 'enabled' && nft add rule inet filter input ip protocol tcp ct state established accept
# systemctl is-enabled nftables.service | grep -q 'enabled' && nft add rule inet filter input ip protocol udp ct state established accept
# systemctl is-enabled nftables.service | grep -q 'enabled' && nft add rule inet filter input ip protocol icmp ct state established accept
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-1-5"></a>

### 4.1.1.5 Ensure nftables default deny firewall policy (Automated)

*PDF pages 780-781*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Base chain policy is the default verdict that will be applied to packets reaching the end of the chain.

#### Rationale

There are two policies: accept (Default) and drop. If the policy is set to `accept`, the firewall will accept any packet that is not configured to be denied and the packet will continue traversing the network stack.

It is easier to explicitly permit acceptable usage than to deny unacceptable usage.

**Note:** Changing firewall settings while connected over the network can result in being locked out of the system.

#### Impact

If configuring nftables over ssh, creating a base chain with a policy of drop will cause loss of connectivity.

Ensure that a rule allowing `ssh` has been added to the base chain prior to setting the base chain's policy to drop

#### Audit

If NFTables utility is in use on your system: Run the following commands and verify that base chains contain a policy of `DROP`.

```
# systemctl --quiet is-enabled nftables.service && nft list ruleset | grep 'hook input' | grep -v 'policy drop'

Nothing should be returned

# systemctl --quiet is-enabled nftables.service && nft list ruleset | grep 'hook forward' | grep -v 'policy drop'

Nothing should be returned
```

#### Remediation

If NFTables utility is in use on your system: Run the following command for the base chains with the input, forward, and output hooks to implement a default DROP policy:

```
# nft chain <table family> <table name> <chain name> { policy drop \; }
```

Example:

```
# nft chain inet filter input { policy drop \; }
# nft chain inet filter forward { policy drop \; }
```

#### Default Value

accept

#### References

1. Manual Page nft

2. NIST SP 800-53 Rev. 5: CA-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-2"></a>

### 4.1.2 Ensure the firewall is configured to remove unnecessary use of functions, ports, protocols, and/or services (Manual)

*PDF pages 782-784*

> **Derived for automation** (not CIS text): STIG RHEL-08-040030

#### Profile Applicability

- STIG

#### Description

The operating system must be configured to prohibit or restrict the use of functions, ports, protocols, and/or services, as defined in the Ports, Protocols, and Services Management (PPSM) Category Assignments List (CAL) and vulnerability assessments.

#### Rationale

To prevent unauthorized connection of devices, unauthorized transfer of information, or unauthorized tunneling (i.e., embedding of data types within data types), organizations must disable or restrict unused or unnecessary physical and logical ports/protocols on information systems.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services provided by default may not be necessary to support essential organizational operations. Additionally, it is sometimes convenient to provide multiple services from a single component (e.g., VPN and IPS); however, doing so increases risk over limiting the services provided by any one component.

To support the requirements and principles of least functionality, the operating system must support the organizational requirements, providing only essential capabilities and limiting the use of ports, protocols, and/or services to only those required, authorized, and approved to conduct official business or to address authorized quality-of-life issues.

#### Audit

Inspect the firewall configuration and running services to verify it is configured to prohibit or restrict the use of functions, ports, protocols, and/or services that are unnecessary or prohibited. Check which services are currently active with the following command:

```
# firewall-cmd --list-all-zones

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

Ask the System Administrator for the site or program Ports, Protocols, and Services Management Component Local Service Assessment (PPSM CLSA). Verify the services allowed by the firewall match the PPSM CLSA. If there are additional ports, protocols, or services that are not in the PPSM CLSA, or there are ports, protocols, or services that are prohibited by the PPSM Category Assurance List (CAL), this is a finding.

#### Remediation

Update the host's firewall settings and/or running services to comply with the PPSM Component Local Service Assessment (CLSA) for the site or program and the PPSM CAL.

#### References

1. NIST SP 800-53 :: CM-7

2. NIST SP 800-53A :: CM-7.1 (iii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230500
Rule ID: SV-230500r627750
STIG ID: RHEL-08-040030
Severity: CAT II
```

<a id="rec-4-1-3"></a>

### 4.1.3 Ensure firewalld service is enabled and running (Automated)

*PDF pages 785-786*

> **Derived for automation** (not CIS text): systemctl is-enabled: firewalld; systemctl enable --now: firewalld; STIG RHEL-08-040101

#### Profile Applicability

- STIG

#### Description

Ensure that the firewalld service is enabled to protect your system

#### Rationale

firewalld (Dynamic Firewall Manager) tool provides a dynamically managed firewall. The tool enables network/firewall zones to define the trust level of network connections and/or interfaces. It has support both for IPv4 and IPv6 firewall settings. Also, it supports Ethernet bridges and allow you to separate between runtime and permanent configuration options. Finally, it supports an interface for services or applications to add firewall rules directly

#### Impact

Changing firewall settings while connected over network can result in being locked out of the system.

#### Audit

Run the following command to verify that firewalld is enabled:

```
# systemctl is-enabled firewalld

enabled
```

Run the following command to verify that firewalld is running

```
# firewall-cmd --state

running
```

#### Remediation

Run the following command to enable and start firewalld

```
# systemctl --now enable firewalld
```

#### References

1. NIST SP 800-53 Revision 5 :: AC-17 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244544
Rule ID: SV-244544r854073
STIG ID: RHEL-08-040101
Severity: CAT II
```

<a id="rec-4-1-4"></a>

### 4.1.4 Ensure nftables is installed (Automated)

*PDF pages 787-788*

> **Derived for automation** (not CIS text): packages query: nftables; packages install: nftables

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

nftables provides a new in-kernel packet classification framework that is based on a network-specific Virtual Machine (VM) and a new nft userspace command line tool.

nftables reuses the existing Netfilter subsystems such as the existing hook infrastructure, the connection tracking system, NAT, userspace queuing and logging subsystem.

#### Rationale

nftables is a subsystem of the Linux kernel that can protect against threats originating from within a corporate network to include malicious mobile code and poorly configured software on a host.

#### Impact

Changing firewall settings while connected over the network can result in being locked out of the system.

#### Audit

Run the following command to verify that `nftables` is installed:

```
# rpm -q nftables

nftables-<version>
```

#### Remediation

Run the following command to install `nftables`

```
# dnf install nftables
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-1-5"></a>

### 4.1.5 Ensure a single firewall configuration utility is in use (Automated)

*PDF pages 789-792*

> **Derived for automation** (not CIS text): packages query: firewalld nftables; packages install: nftables; systemctl stop: nftables firewalld; systemctl mask --now: nftables firewalld

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

In Linux security, employing a single, effective firewall configuration utility is crucial. Firewalls act as digital gatekeepers by filtering network traffic based on rules. Proper firewall configurations ensure that only legitimate traffic gets processed, reducing the system’s exposure to potential threats. The choice between FirewallD and NFTables depends on organizational specific needs:

`FirewallD` - Is a firewall service daemon that provides a dynamic customizable host-based firewall with a D-Bus interface. Being dynamic, it enables creating, changing, and deleting the rules without the necessity to restart the firewall daemon each time the rules are changed.

`NFTables` - Includes the nft utility for configuration of the nftables subsystem of the Linux kernel.

**Notes:**

- firewalld with nftables backend does not support passing custom nftables rules to firewalld, using the `--direct` option.

- In order to configure firewall rules for nftables, a firewall utility needs to be installed and active of the system. The use of more than one firewall utility may produce unexpected results.

#### Rationale

Proper configuration of a single firewall utility minimizes cyber threats and protects services and data, while avoiding vulnerabilities like open ports or exposed services. Standardizing on a single tool simplifies management, reduces errors, and fortifies security across Linux systems.

#### Audit

Run the following script to verify that a single firewall utility is in use on the system:

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_fwd_status="" l_nft_status="" l_fwutil_status=""
   # Determine FirewallD utility Status
   rpm -q firewalld > /dev/null 2>&1 && l_fwd_status="$(systemctl is-enabled firewalld.service):$(systemctl is-active firewalld.service)"
   # Determine NFTables utility Status
   rpm -q nftables > /dev/null 2>&1 && l_nft_status="$(systemctl is-enabled nftables.service):$(systemctl is-active nftables.service)"
   l_fwutil_status="$l_fwd_status:$l_nft_status"
   case $l_fwutil_status in
      enabled:active:masked:inactive|enabled:active:disabled:inactive)
         l_output="\n - FirewallD utility is in use, enabled and active\n - NFTables utility is correctly disabled or masked and inactive" ;;
      masked:inactive:enabled:active|disabled:inactive:enabled:active)
         l_output="\n - NFTables utility is in use, enabled and active\n - FirewallD utility is correctly disabled or masked and inactive" ;;
      enabled:active:enabled:active)
         l_output2="\n - Both FirewallD and NFTables utilities are enabled and active" ;;
      enabled:*:enabled:*)
         l_output2="\n - Both FirewallD and NFTables utilities are enabled" ;;
      *:active:*:active)
         l_output2="\n - Both FirewallD and NFTables utilities are enabled" ;;
      :enabled:active)
         l_output="\n - NFTables utility is in use, enabled, and active\n - FirewallD package is not installed" ;;
      :)
         l_output2="\n - Neither FirewallD or NFTables is installed." ;;
      *:*:)
         l_output2="\n - NFTables package is not installed on the system" ;;
      *)
         l_output2="\n - Unable to determine firewall state" ;;
   esac
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Results:\n ** Pass **\n$l_output\n"
   else
      echo -e "\n- Audit Results:\n ** Fail **\n$l_output2\n"
   fi
}
```

#### Remediation

Run the following script to ensure that a single firewall utility is in use on the system:

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_fwd_status="" l_nft_status="" l_fwutil_status=""
   # Determine FirewallD utility Status
   rpm -q firewalld > /dev/null 2>&1 && l_fwd_status="$(systemctl is-enabled firewalld.service):$(systemctl is-active firewalld.service)"
   # Determine NFTables utility Status
   rpm -q nftables > /dev/null 2>&1 && l_nft_status="$(systemctl is-enabled nftables.service):$(systemctl is-active nftables.service)"
   l_fwutil_status="$l_fwd_status:$l_nft_status"
   case $l_fwutil_status in
      enabled:active:masked:inactive|enabled:active:disabled:inactive)
         echo -e "\n - FirewallD utility is in use, enabled and active\n - NFTables utility is correctly disabled or masked and inactive\n - no remediation required" ;;
      masked:inactive:enabled:active|disabled:inactive:enabled:active)
         echo -e "\n - NFTables utility is in use, enabled and active\n - FirewallD utility is correctly disabled or masked and inactive\n - no remediation required" ;;
      enabled:active:enabled:active)
         echo -e "\n - Both FirewallD and NFTables utilities are enabled and active\n - stopping and masking NFTables utility"
         systemctl stop nftables && systemctl --now mask nftables ;;
      enabled:*:enabled:*)
         echo -e "\n - Both FirewallD and NFTables utilities are enabled\n - remediating"
         if [ "$(awk -F: '{print $2}' <<< "$l_fwutil_status")" = "active" ] && [ "$(awk -F: '{print $4}' <<< "$l_fwutil_status")" = "inactive" ]; then
            echo " - masking NFTables utility"
            systemctl stop nftables && systemctl --now mask nftables
         elif [ "$(awk -F: '{print $4}' <<< "$l_fwutil_status")" = "active" ] && [ "$(awk -F: '{print $2}' <<< "$l_fwutil_status")" = "inactive" ]; then
            echo " - masking FirewallD utility"
            systemctl stop firewalld && systemctl --now mask firewalld
         fi ;;
      *:active:*:active)
         echo -e "\n - Both FirewallD and NFTables utilities are active\n - remediating"
         if [ "$(awk -F: '{print $1}' <<< "$l_fwutil_status")" = "enabled" ] && [ "$(awk -F: '{print $3}' <<< "$l_fwutil_status")" != "enabled" ]; then
            echo " - stopping and masking NFTables utility"
            systemctl stop nftables && systemctl --now mask nftables
         elif [ "$(awk -F: '{print $3}' <<< "$l_fwutil_status")" = "enabled" ] && [ "$(awk -F: '{print $1}' <<< "$l_fwutil_status")" != "enabled" ]; then
            echo " - stopping and masking FirewallD utility"
            systemctl stop firewalld && systemctl --now mask firewalld
         fi ;;
      :enabled:active)
         echo -e "\n - NFTables utility is in use, enabled, and active\n - FirewallD package is not installed\n - no remediation required" ;;
      :)
         echo -e "\n - Neither FirewallD or NFTables is installed.\n - remediating\n - installing NFTables"
         dnf -q install nftables ;;
      *:*:)
         echo -e "\n - NFTables package is not installed on the system\n - remediating\n - installing NFTables"
         dnf -q install nftables ;;
      *)
         echo -e "\n - Unable to determine firewall state" ;;
   esac
}
```

#### References

1. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_firewalls_and_packet_filters/index

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.004 TA0011 M1031, M1037

<a id="rec-4-1-6"></a>

### 4.1.6 Ensure "nftables" is configured to allow rate limits on any connection to the system (Automated)

*PDF pages 793-794*

> **Derived for automation** (not CIS text): STIG RHEL-08-040150

#### Profile Applicability

- STIG

#### Description

A firewall must be able to protect against or limit the effects of Denial of Service (DoS) attacks by ensuring the operating system can implement rate-limiting measures on impacted network interfaces.

#### Rationale

DoS is a condition when a resource is not available for legitimate users. When this occurs, the organization either cannot accomplish its mission or must operate at degraded capacity.

This requirement addresses the configuration of the operating system to mitigate the impact of DoS attacks that have occurred or are ongoing on system availability. For each system, known and potential DoS attacks must be identified and solutions for each type implemented. A variety of technologies exists to limit or, in some cases, eliminate the effects of DoS attacks (e.g., limiting processes or establishing memory partitions). Employing increased capacity and bandwidth, combined with service redundancy, may reduce the susceptibility to some DoS attacks.

Since version 0.6.0, "firewalld" has incorporated "nftables" as its backend support. Utilizing the limit statement in "nftables" can help to mitigate DoS attacks.

#### Audit

Verify "nftables" is configured to allow rate limits on any connection to the system with the following command: Verify "firewalld" has "nftables" set as the default backend:

```
# grep -i firewallbackend /etc/firewalld/firewalld.conf

# FirewallBackend
FirewallBackend=nftables
```

If the "nftables" is not set as the "firewallbackend" default, this is a finding.

#### Remediation

Configure "nftables" to be the default "firewallbackend" for "firewalld" by adding or editing the following line in "etc/firewalld/firewalld.conf":

```
FirewallBackend=nftables
```

Establish rate-limiting rules based on organization-defined types of DoS attacks on impacted network interfaces.

#### References

1. NIST SP 800-53 Revision 5 :: SC-5 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230525
Rule ID: SV-230525r902735
STIG ID: RHEL-08-040150
Severity: CAT II
```

<a id="rec-4-1-7"></a>

### 4.1.7 Ensure "firewalld" is installed (Automated)

*PDF pages 795-796*

> **Derived for automation** (not CIS text): packages install: firewalld.noarch; STIG RHEL-08-040100

#### Profile Applicability

- STIG

#### Description

A firewall must be installed on the operating system.

#### Rationale

"Firewalld" provides an easy and effective way to block/limit remote access to the system via ports, services, and protocols.

Remote access services, such as those providing remote access to network devices and information systems, which lack automated control capabilities, increase risk and make remote user access management difficult at best.

Remote access is access to DoD nonpublic information systems by an authorized user (or an information system) communicating through an external, non-organization-controlled network. Remote access methods include, for example, dial-up, broadband, and wireless.

The operating system's functionality (e.g., RDP) must be capable of taking enforcement action if the audit reveals unauthorized activity. Automated control of remote access sessions allows organizations to ensure ongoing compliance with remote access policies by enforcing connection rules of remote access applications on a variety of information system components (e.g., servers, workstations, notebook computers, smartphones, and tablets).

#### Audit

Verify that "firewalld" is installed with the following commands:

```
# dnf list installed firewalld
```

Example output:

```
firewalld.noarch 0.9.11-8.el8_10
```

If the "firewalld" package is not installed, ask the System Administrator if another firewall is installed. If no firewall is installed this is a finding.

#### Remediation

Install "firewalld" with the following command:

```
# dnf install firewalld.noarch
```

#### References

1. NIST SP 800-53 Revision 5 :: AC-17 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230505
Rule ID: SV-230505r854048
STIG ID: RHEL-08-040100
Severity: CAT II
```

<a id="rec-4-1-8"></a>

### 4.1.8 Ensure "firewalld" is configured to employ a deny-all, allow- by-exception policy for allowing connections to other systems (Manual)

*PDF pages 797-798*

> **Derived for automation** (not CIS text): STIG RHEL-08-040090

#### Profile Applicability

- STIG

#### Description

The firewall must employ a deny-all, allow-by-exception policy for allowing connections to other systems.

#### Rationale

Failure to restrict network connectivity only to authorized systems permits inbound connections from malicious systems. It also permits outbound connections that may facilitate exfiltration of DoD data.

The operating system incorporates the "firewalld" daemon, which allows for many different configurations. One of these configurations is zones. Zones can be utilized to a deny-all, allow-by-exception approach. The default "drop" zone will drop all incoming network packets unless it is explicitly allowed by the configuration file or is related to an outgoing network connection.

#### Audit

Verify "firewalld" is configured to employ a deny-all, allow-by-exception policy for allowing connections to other systems with the following commands:

```
# firewall-cmd --state

running
# firewall-cmd --get-active-zones

[custom]
interfaces: ens33
# firewall-cmd --info-zone=[custom] | grep target

target: DROP
```

If no zones are active on the operating system's interfaces or if the target is set to a different option other than "DROP", this is a finding.

#### Remediation

Configure the "firewalld" daemon to employ a deny-all, allow-by-exception with the following commands:

```
# firewall-cmd --permanent --new-zone=[custom]

# cp /usr/lib/firewalld/zones/drop.xml /etc/firewalld/zones/[custom].xml
```

This will provide a clean configuration file to work with that employs a deny-all approach. Next, add the exceptions that are required for mission functionality. **Note:** Add the exceptions that are required for mission functionality and update the short title in the xml file to match the [custom] zone name. Reload the firewall rules to make the new [custom] zone available to load:

```
# firewall-cmd --reload
```

Set the default zone to the new [custom] zone:

```
# firewall-cmd --set-default-zone=[custom]
```

**Note:** This is a runtime and permanent change.

#### References

1. NIST SP 800-53 Revision 5 :: AC-17 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230504
Rule ID: SV-230504r942942
STIG ID: RHEL-08-040090
Severity: CAT II
```
