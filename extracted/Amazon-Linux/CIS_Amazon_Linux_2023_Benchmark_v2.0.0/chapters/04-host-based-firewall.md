# CIS Amazon Linux 2023 Benchmark v2.0.0

[Back to index](../README.md)

## 4 Host Based Firewall

The Recommendations in this section cover configuring a host-based firewall.

A Host Based Firewall, on a Linux system, is a set of rules. When a data packet moves into or out of a protected network space, its contents (in particular, information about its origin, target, and the protocol it plans to use) are tested against the firewall rules to see if it should be allowed through.

To provide a Host Based Firewall, the Linux kernel includes support for nftables.

nftables is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames. nftables replaces parts of Netfilter, while keeping and reusing most of it. nftables utilizes the building blocks of the Netfilter infrastructure, such as the existing hooks into the networking stack, connection tracking system, userspace queueing component, and logging subsystem.

In order to configure firewall rules for nftables, a firewall utility needs to be installed. `firewalld` is the default and most commonly used host-based firewall on the platforms this Benchmark targets, and is the utility for which guidance is provided in this section. It provides firewall features by acting as a front-end for the Linux kernel's netfilter framework via the nftables backend, as an alternative to the `nft` command-line program. `firewalld` supports both IPv4 and IPv6 networks and can administer separate firewall zones with varying degrees of trust as defined in zone profiles.

This Benchmark includes guidance for configuring nftables through the `firewalld` front-end utility. If your organization is using a different Host Based Firewall, or a different utility to configure the Host Based Firewall, we recommend verifying that your site's configuration meets the Recommendations in this section, otherwise this section may be skipped.

**Note:**

- Only **one** method should be used to configure a firewall on the system. Use of more than one method could produce unexpected results.

- nftables is the default packet filtering framework. Though IPTables is still supported, this support is done indirectly through firewalld's ability to translate IPTables commands to nftables.

- This section is intended only to ensure the resulting firewall rules are in place.

- The `ipset` and `iptables-nft` packages are deprecated. This includes deprecation of nft-variants such as `iptables`, `ip6tables`, `arptables`, and `ebtables` utilities. If you are using any of these tools, for example, because you upgraded from an earlier version, we recommend migrating to using the nftables package for backend services.

## 4.1 Configure firewalld

The Recommendations in this subsection configure the `firewalld` host-based firewall: installing it and enabling its service, selecting its backend, setting zone targets and a default-drop zone, protecting loopback traffic, permitting only required services and ports, logging denied packets, blocking ICMP timestamp requests, and ensuring no conflicting firewall utilities are in use.

`firewalld` uses the concepts of **zones** and **services** to simplify traffic management. A zone defines the trust level applied to the interfaces and source addresses assigned to it and controls which incoming traffic is allowed. A service is a named set of ports and protocols (for example `ssh`) that can be permitted within a zone.

**Important:** Configuration of a live system's firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

The following example will create a `firewalld` zone called `securezone` to implement the firewall rules of this section leveraging the firewalld utility included with the firewalld package. This example will open port 22 (ssh) from anywhere. Opening service `SSH` should be updated in accordance with local site policy. If another name for the zone is preferred, replace `securezone` with the name to be used.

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
  <icmp-block name="neighbor-advertisement"/>
  <icmp-block name="neighbor-solicitation"/>
  <icmp-block name="router-advertisement"/>
  <icmp-block name="router-solicitation"/>
  <rule family="ipv4">
    <source address="127.0.0.0/8"/>
    <destination address="127.0.0.0/8" invert="True"/>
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

Applicability on Amazon Linux 2023 (cloud): On AL2023 (Amazon EC2), the primary network perimeter firewall is provided by AWS Security Groups, a stateful, instance-level virtual firewall that filters inbound and outbound traffic before it reaches the operating system, and which every instance has by default. A host-based firewall (firewalld) is therefore a defense-in-depth layer on AL2023 rather than the primary network control, and AWS positions it as an option to use in addition to Security Groups. For this reason the firewalld recommendations in this section are assigned Level 2 (defense in depth) on AL2023 rather than Level 1. Configure host firewalld rules in coordination with your Security Group rules. Operational caution for cloud instances: enabling firewalld with a restrictive default zone (for example a drop or deny target) before permitting the SSH management service will block your SSH session and can lock you out of a headless instance; ensure the ssh service or management port is allowed (or pre-stage the zone configuration file) before the firewalld service is enabled or reloaded. Recovery from a lockout requires the EC2 Serial Console or Security-Group-side access.

On Amazon Linux 2023, `systemd-networkd` manages the network interfaces and does not assign them to `firewalld` zones. After `firewalld` is enabled, `firewall-``cmd --get-active-zones` returns nothing until each interface is assigned to a zone, for example with `firewall-cmd --permanent --zone=<zone> --change-``interface=<interface>`.

<a id="rec-4-1-1"></a>

### 4.1.1 Ensure firewalld is installed (Automated)

*PDF pages 533-534*

> **Derived for automation** (not CIS text): packages query: firewalld; packages install: firewalld

#### Profile Applicability

- Level 2 - Server

#### Description

`firewalld` is a high-level firewall rules management frontend utility. It does not directly handle packet filtering itself but relies on the `nftables` subsystem within the Linux kernel.

#### Rationale

`firewalld` is a dynamic, user friendly, firewall manager that can protect against threats originating from within a corporate network including malicious mobile code and poorly configured software on a host.

#### Impact

Installing the `firewalld` package alone does not change firewall behavior; rules take effect only after the service is enabled and a zone/policy is configured.

#### Audit

Run the following command to verify that `firewalld` is installed:

```
# rpm -q firewalld
```

Example output:

```
firewalld-<version>
```

#### Remediation

Run the following command to install `firewalld`:

```
# dnf install firewalld
```

#### Default Value

`firewalld` is not installed. It is available in the Amazon Linux 2023 repositories (version 1.2.3). Installing it also installs `nftables`, `iptables-nft`, and `ipset`, and enables `firewalld.service` through the systemd preset without starting it.

#### References

1. NIST SP 800-53:rev5:SC-7 (12)

2. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-2"></a>

### 4.1.2 Ensure firewalld backend is configured (Automated)

*PDF pages 535-536*

#### Profile Applicability

- Level 2 - Server

#### Description

The `FirewallBackend` option selects the firewall backend implementation.

Choices are:

- nftables (default)

- iptables (iptables, ip6tables, ebtables and ipset)

#### Rationale

The `iptables` backend is deprecated in favor of `nftables`, the modern default packet-filtering framework that `firewalld` uses.

#### Impact

On a system already using the default `nftables` backend, no change occurs. Changing the backend from `iptables` requires a `firewalld` reload and rebuilds the active ruleset using nftables.

#### Audit

`nftables` is the default `firewalld` backend, so no explicit configuration is required. The backend is only non-compliant when it is explicitly set to `iptables`.

Run the following command to verify the backend is not set to `iptables`:

```
# grep -Pi -- '^\h*FirewallBackend\h*=\h*iptables\b' /etc/firewalld/firewalld.conf
```

Nothing should be returned.

#### Remediation

Edit the file `/etc/firewalld/firewalld.conf` and add or modify the following line:

```
FirewallBackend=nftables
```

#### Default Value

`FirewallBackend=nftables`, set explicitly in `/etc/firewalld/firewalld.conf` (a symbolic link to `firewalld-``standard.conf`) when `firewalld` is installed.

#### References

1. NIST SP 800-53:rev5:CM-6

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-4-1-3"></a>

### 4.1.3 Ensure firewalld.service is configured (Automated)

*PDF pages 537-538*

> **Derived for automation** (not CIS text): systemctl is-enabled: firewalld.service; systemctl is-active: firewalld.service; systemctl unmask: firewalld.service; systemctl enable --now: firewalld.service

#### Profile Applicability

- Level 2 - Server

#### Description

`firewalld.service` is a firewall service daemon that provides a dynamic, customizable firewall with a D-Bus interface.

#### Rationale

`firewalld.service` must be active to enforce rules configured through FirewallD. `firewalld.service` must be enabled to start automatically after a system reboot.

#### Impact

Enabling and starting `firewalld.service` activates host-based packet filtering: from that point, incoming traffic is evaluated against the applicable zone and any traffic that is not permitted is blocked. Ensure the services and ports required for the system's role, including remote administration such as SSH, are allowed, or connectivity to the system can be affected.

#### Audit

Run the following command to verify `firewalld.service` is enabled:

```
# systemctl is-enabled firewalld.service
```

Verify the output is:

```
enabled
```

Run the following command to verify `firewalld.service` is active:

```
# systemctl is-active firewalld.service
```

Verify the output is:

```
active
```

#### Remediation

Run the following commands to unmask, enable, and start `firewalld.service`:

```
# systemctl unmask firewalld.service
# systemctl --now enable firewalld.service
```

On a cloud or Amazon EC2 instance, before enabling or reloading `firewalld` with a restrictive default zone, ensure the SSH management path is permitted in the active zone, or the session will be terminated and a headless instance may become unreachable. For example, add the `ssh` service to the zone first:

```
# firewall-cmd --permanent --zone=<active-zone> --add-service=ssh
# firewall-cmd --reload
```

Alternatively, pre-stage the zone's XML configuration before starting `firewalld`. Recovery from a lockout requires the EC2 Serial Console or a change to the instance Security Group.

#### Default Value

`firewalld.service` is enabled by the systemd preset (`/usr/lib/systemd/system-preset/90-default.preset`) when the `firewalld` package is installed, but it is not started until the next boot or a `systemctl` `start`. `firewalld` is not installed by default.

#### References

1. NIST SP 800-53:rev5:SC-7 (12)

2. NIST CSF 2.0: PR.IR-01

3. AWS EC2 Security Groups - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html

4. firewalld documentation - https://firewalld.org/documentation/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-4"></a>

### 4.1.4 Ensure firewalld active zone target is configured (Automated)

*PDF pages 539-542*

#### Profile Applicability

- Level 2 - Server

#### Description

FirewallD zones are a network or firewall zone that defines the trust level of the interface used for a connection. There are several pre-defined zones provided by firewalld.

A zone target may be set to `ACCEPT`, `REJECT`, or `DROP`. This can be used to accept, reject, or drop every packet that doesn't match any rule (port, service, etc). The `ACCEPT` target is used in the `trusted` zone to accept every packet not matching any rule, e.g. accept all. The `REJECT` target is used in the `block` zone to reject, with default firewall reject type, every packet not matching any rule. The `DROP` target is used in the `drop` zone to drop every packet not matching any rule. If the target is not specified, every packet not matching any rule will be rejected.

**Note:** The target may also be set to `default`. The `default` target provides a convenient way to implement a "deny by default, allow by exception" policy within a firewalld zone, while still allowing essential ICMP traffic.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Impact

Setting an active zone's target to `DROP` or `REJECT` causes traffic that does not match an explicit allow rule to be dropped or rejected. Ensure the services and ports required for the system's role, including remote administration such as SSH, are permitted, or connectivity to the system can be lost.

#### Audit

Run the following script to verify:

- active zone `target` for interfaces that are not loopback or virtual is not set to `ACCEPT`.

- an active zone is configured.

- active zone target is written as a permanent firewall rule.

```
#!/usr/bin/env bash

{
   a_output=() a_output2=()
   while IFS= read -r l_zone; do
      l_zone="$(awk -F'(' '{print $1}' <<< "${l_zone// /}")"
      l_interfaces="$(firewall-cmd --zone="$l_zone" --list-interfaces)"
      if ! grep -Psq -- '^(lo|virbr[^\h]+)\h*$' <<< "${l_interfaces/ /}"; then
         l_ptarget="$(firewall-cmd --permanent --zone="$l_zone" --get-target)"
         l_target="$(cut -d: -f2 <<< "$(grep -Pso -- '^\h*target:\h+\H+\b' \
         <<< "$(firewall-cmd --list-all --zone="$l_zone")")" | xargs)"
         if [ -z "$l_target" ] || [ "${l_target,,}" = "accept" ]; then
            a_output2+=(" - Active zone: \"$l_zone\"" \
            "    Target is: \"$l_target\" for interfaces: \"$l_interfaces\"")
         elif [ ! "${l_target,,}" = "${l_ptarget,,}" ]; then
            a_output2+=(" - Active zone: \"$l_zone\"" \
            "   Target is: \"$l_target\" is not a permanent firewall rule")
         else
            a_output+=(" - Active zone: \"$l_zone\"" \
            "    Target is: \"$l_target\""
            "    for interfaces: \"$l_interfaces\"")
         fi
      fi
   done < <(firewall-cmd --get-active-zones | awk '$1!~/(interface|source)/{print}')
   printf '%s\n' "" "${a_output2[@]}" "" "${a_output[@]}" ""
}
```

Review the script output. The audit passes when all of the following are true:

- at least one active zone (excluding the loopback and virtual interfaces) is reported (empty output means no active zone is configured and does not meet this Recommendation);

- no reported zone has a `target` of `ACCEPT`; and

- each reported zone's `target` is also written as a permanent firewall rule.

The script lists any non-compliant zones first (a `target` of `ACCEPT`, or a `target` that is not written as a permanent rule); no such entries should be present.

**Note:** On Amazon Linux 2023, network interfaces are managed by `systemd-networkd`, which does not assign them to `firewalld` zones. Until each interface is assigned to a zone (see the Remediation), `firewall-cmd --get-active-zones` returns nothing, so no active zone is reported and this recommendation is not met.

#### Remediation

On Amazon Linux 2023, first assign each network interface to the zone (interfaces managed by `systemd-networkd` are not assigned to a zone):

```
# firewall-cmd --permanent --zone={ACTIVE_ZONE} --change-interface={INTERFACE}
```

Run the following command to update an active zone target and write a permanent firewalld rule:

```
# firewall-cmd --zone={ACTIVE_ZONE} --set-target={TARGET} --permanent
```

Example:

```
# firewall-cmd --zone=public --set-target=DROP --permanent
```

Run the following command to reload firewalld so the runtime target matches the permanent rule:

```
# firewall-cmd --reload
```

**Note:** `--set-target=default` is also acceptable.

#### Default Value

No zone is active: `systemd-networkd` does not assign interfaces to `firewalld` zones, so `firewall-cmd --get-active-zones` returns nothing. The default zone, `public`, has the target `default`.

#### References

1. NIST SP 800-53:rev5:SC-7 (5)

2. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-5"></a>

### 4.1.5 Ensure firewalld loopback traffic is configured (Manual)

*PDF pages 543-544*

#### Profile Applicability

- Level 2 - Server

#### Description

Every device with networking capabilities has a loopback interface.

Loopback traffic refers to network communication where a device sends data to itself, essentially routing the traffic back to its own network interface.

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Verify the loopback interface accepts all incoming traffic.

1. Run the following command to verify the currently configured zone for the loopback interface:

```
# firewall-cmd --get-zone-of-interface=lo
```

Example output:

```
trusted
```

Verify the output is not `no zone`. If the output is `no zone`, the second audit is also automatically considered to be failed.

2. Run the following command to verify the configured zone for the loopback interface `target` is set to `ACCEPT`:

```
# firewall-cmd --list-all --zone="$(firewall-cmd --get-zone-of-interface=lo | xargs)" | \
grep -Psi -- '^\h*target:\h+\H+'
```

Verify output is:

```
  target: ACCEPT
```

**Note:** The commands above query the runtime `firewalld` configuration. Ensure the setting is also written as a permanent rule (the Remediation uses `--permanent`); a runtime-only change will not persist across a `firewall-``cmd --reload` or a reboot.

#### Remediation

1. Run one of the following commands to add the `lo` interface to the trusted zone.

If the `lo` interface is not currently assigned to a zone:

```
# firewall-cmd --permanent --zone=trusted --add-interface=lo
```

**- OR -** if the `lo` interface is currently assigned to a zone:

```
# firewall-cmd --permanent --zone=trusted --change-interface=lo
```

2. Run the following command to reload firewalld:

```
# firewall-cmd --reload
```

#### Default Value

The `lo` interface is not assigned to a zone (`firewall-cmd --get-zone-of-``interface=lo` returns `no zone`).

#### References

1. NIST SP 800-53:rev5:SC-7 (12)

2. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-6"></a>

### 4.1.6 Ensure firewalld loopback source address traffic is configured (Manual)

*PDF pages 545-547*

#### Profile Applicability

- Level 2 - Server

#### Description

Every device with networking capabilities has a loopback interface.

Loopback traffic refers to network communication where a device sends data to itself, essentially routing the traffic back to its own network interface.

#### Rationale

The loopback interface is the only place that loopback network traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following script to verify active zones include dropping traffic with a loopback address as the source address and not also the destination address:

```
#!/usr/bin/env bash

{
   while IFS= read -r l_zone; do
      echo " - Zone: $l_zone"
      firewall-cmd --zone=$l_zone --list-rich-rules | \
      grep -P -- '(::1|127\.0\.0\.0/8)\b'
   done < <(firewall-cmd --get-zone-of-interface=lo | xargs)
}
```

Verify the output includes:

- A zone.

- The rule: `rule family="ipv4" source address="127.0.0.0/8"` `destination NOT address="127.0.0.0/8" drop`

- The rule: `rule family="ipv6" source address="::1" destination` `NOT address="::1" drop`

Example output:

```
 - Zone: trusted
rule family="ipv4" source address="127.0.0.0/8" destination NOT address="127.0.0.0/8" drop
rule family="ipv6" source address="::1" destination NOT address="::1" drop
```

**Note:** The command above queries the runtime `firewalld` configuration. Ensure the rich rules are also written as permanent rules (the Remediation uses `--permanent`); runtime-only rules will not persist across a `firewall-``cmd --reload` or a reboot.

#### Remediation

Add the appropriate rich rules by running the following commands:

```
# firewall-cmd --permanent --zone={ZONE_NAME} --add-rich-rule='rule family=ipv4 source address="127.0.0.0/8" destination not address="127.0.0.0/8" drop'

# firewall-cmd --permanent --zone={ZONE_NAME} --add-rich-rule='rule family=ipv6 source address="::1" destination not address="::1" drop'
```

Example script:

```
#!/usr/bin/env bash

{
   while IFS= read -r l_zone; do
      firewall-cmd --permanent --zone="$l_zone" --add-rich-rule='rule family=ipv4 source address="127.0.0.0/8" destination not address="127.0.0.0/8" drop'
      firewall-cmd --permanent --zone="$l_zone" --add-rich-rule='rule family=ipv6 source address="::1" destination not address="::1" drop'
   done < <(firewall-cmd --get-zone-of-interface=lo | xargs)
}
```

Run the following command to load the updated firewalld rules:

```
# firewall-cmd --reload
```

#### Default Value

No rich rules are configured, and the `lo` interface is not assigned to a zone.

#### References

1. NIST SP 800-53:rev5:SC-7 (11)

2. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-7"></a>

### 4.1.7 Ensure firewalld services and ports are configured (Manual)

*PDF pages 548-549*

#### Profile Applicability

- Level 2 - Server

#### Description

`firewalld` controls which traffic a zone allows by permitting named **services** (predefined protocol/port groups such as `ssh` or `dhcpv6-client`) and individual **ports**. Traffic that is not matched by an allowed service or port is handled by the zone's target (accept, reject, or drop). Only the services and ports required for the system's role should be permitted, keeping the exposed attack surface to a minimum.

#### Rationale

To reduce the attack surface of a system, all services and ports should be blocked unless required.

#### Impact

Removing a service or port that is required for the system's role will break access to it. Confirm each permitted service and port against site policy before removing, and validate that remote access (such as SSH) is retained.

#### Audit

Run the following command and review output to ensure that listed services and ports follow site policy:

```
# firewall-cmd --list-all --zone="$(firewall-cmd --list-all | awk '/\(active\)/
{ print $1 }')" | grep -P -- '^\h*(services:|ports:)'
```

**Note:** The command `firewall-cmd --get-services | tr ' ' '\n'` `| column` can be used to produce a list of services firewalld can be configured to address as services.

#### Remediation

Run the following command to remove an unnecessary service:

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

#### Default Value

The default zone, `public`, permits the `dhcpv6-client`, `mdns`, and `ssh` services and no ports.

#### References

1. NIST SP 800-53:rev5:SC-7 (5)

2. NIST CSF 2.0: PR.IR-01

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_firewalls_and_packet_filters/index

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-8"></a>

### 4.1.8 Ensure firewalld default zone is set to drop (Manual)

*PDF pages 550-551*

#### Profile Applicability

- Level 2 - Server

#### Description

`firewalld` should be set to deny all traffic by default.

#### Rationale

A deny-all default reduces the host attack surface. With the default zone set to `drop`, incoming traffic on any interface not assigned to another zone is dropped unless it is explicitly permitted, so only intended services are reachable.

#### Impact

Setting the default zone to `drop` causes incoming traffic on interfaces not assigned to another zone to be dropped unless explicitly allowed; required services (including remote administration such as SSH) must be permitted or connectivity can be lost. Outbound traffic is not affected by the default zone.

**Note:** Configuration of a live system's firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

#### Audit

Run the following command to verify the default zone is set to `drop`:

```
# firewall-cmd --get-default-zone
```

`drop` should be returned.

#### Remediation

Run the following command to set the `drop` zone as the default:

```
# firewall-cmd --set-default-zone=drop
```

Run the following command to reload firewalld for the change to take effect:

```
# firewall-cmd --reload
```

On a cloud or Amazon EC2 instance, before enabling or reloading `firewalld` with a restrictive default zone, ensure the SSH management path is permitted in the active zone, or the session will be terminated and a headless instance may become unreachable. For example, add the `ssh` service to the zone first:

```
# firewall-cmd --permanent --zone=<active-zone> --add-service=ssh
# firewall-cmd --reload
```

Alternatively, pre-stage the zone's XML configuration before starting `firewalld`. Recovery from a lockout requires the EC2 Serial Console or a change to the instance Security Group.

#### Default Value

`public` (`DefaultZone=public` in `/etc/firewalld/firewalld.conf`).

#### References

1. NIST SP 800-53:rev5:SC-7 (5)

2. NIST CSF 2.0: PR.IR-01

3. AWS EC2 Security Groups - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html

4. firewalld documentation - https://firewalld.org/documentation/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-9"></a>

### 4.1.9 Ensure conflicting firewall utilities are not in use with firewalld (Automated)

*PDF pages 552-554*

> **Derived for automation** (not CIS text): packages query: iptables-services ufw; packages remove: iptables-services ufw; systemctl is-enabled: nftables.service; systemctl is-active: nftables.service; systemctl stop: nftables.service; systemctl disable --now: nftables.service; systemctl mask: nftables.service

#### Profile Applicability

- Level 2 - Server

#### Description

Running more than one host-based firewall manager on a system can produce conflicting or unpredictable rule sets. `firewalld` manages the Linux kernel's netfilter framework through the NFTables backend; a separately managed `nftables` ruleset (via `nftables.service`), the legacy `iptables-services` saved rules, or `ufw` running alongside `firewalld` can override or conflict with the firewalld-managed rules. Only a single host-based firewall utility should be active on the system.

#### Rationale

When multiple firewall management utilities are active, the effective rule set becomes ambiguous and difficult to audit, and one utility can silently override the protective rules configured in another, weakening or negating the host firewall. Ensuring `firewalld` is the only active firewall manager keeps the enforced policy deterministic and auditable.

#### Impact

If a conflicting utility is currently providing required firewall rules, disabling or removing it without first migrating those rules into `firewalld` could remove needed access controls. Migrate any required rules into firewalld before disabling other firewall managers.

#### Audit

Run the following checks to verify that no conflicting firewall manager is in use alongside `firewalld`.

1. Verify the standalone `nftables.service` is not enabled or active (firewalld programs the NFTables backend directly and does not use this service):

```
# systemctl is-enabled nftables.service
# systemctl is-active nftables.service
```

Neither command should return `enabled` or `active` (`disabled`, `masked`, `inactive`, or a not-found result is expected).

2. Verify the legacy `iptables-services` package is not installed:

```
# rpm -q iptables-services
```

`package iptables-services is not installed` should be returned.

3. Verify `ufw` is not installed:

```
# rpm -q ufw
```

`package ufw is not installed` should be returned.

#### Remediation

For any conflicting firewall manager found in the Audit, migrate any required rules into `firewalld` first, then disable or remove it.

Stop, disable, and mask a standalone `nftables.service`:

```
# systemctl stop nftables.service
# systemctl --now disable nftables.service
# systemctl mask nftables.service
```

Remove the `iptables-services` package if installed:

```
# dnf remove iptables-services
```

Remove the `ufw` package if installed:

```
# dnf remove ufw
```

Reload firewalld to apply the firewalld-managed ruleset:

```
# firewall-cmd --reload
```

#### Default Value

`firewalld` uses the NFTables backend directly; `nftables.service` is not enabled by default, and `iptables-services` and `ufw` are not installed by default. Installing `firewalld` installs the `nftables` package, but `nftables.service` stays disabled, and `firewalld.service` declares `Conflicts=nftables.service`. `ufw` is not available in the Amazon Linux 2023 repositories.

#### References

1. NIST SP 800-53:rev5:SC-7 (12)

2. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-10"></a>

### 4.1.10 Ensure firewalld logs denied packets (Automated)

*PDF pages 555-556*

#### Profile Applicability

- Level 2 - Server

#### Description

The `LogDenied` option in `/etc/firewalld/firewalld.conf` controls logging of packets denied (dropped or rejected) by `firewalld`. Supported values are `off` (default), `all`, `unicast`, `broadcast`, and `multicast`. When enabled, firewalld adds kernel logging rules for denied packets immediately before the applicable reject/drop rules.

#### Rationale

Logging denied packets provides visibility into blocked and attempted connections, supporting detection of firewall misconfigurations and malicious activity, and providing evidence for incident investigation.

#### Impact

Enabling `LogDenied` increases the volume of kernel/firewall log messages; ensure log rotation and storage are sized appropriately, as high-traffic or heavily-probed hosts can generate a large number of entries.

#### Audit

Run the following command to verify `firewalld` is logging denied packets:

```
# firewall-cmd --get-log-denied
```

The value returned should be one of `all`, `unicast`, `broadcast`, or `multicast` (any value other than `off`), in accordance with local site policy.

#### Remediation

Run the following command to enable logging of denied packets (replace `all` with the value that meets local site policy):

```
# firewall-cmd --set-log-denied=all
```

Run the following command to reload firewalld:

```
# firewall-cmd --reload
```

#### Default Value

`LogDenied=off`

#### References

1. NIST SP 800-53:rev5:AU-2 c

2. NIST CSF 2.0: PR.PS-04

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

<a id="rec-4-1-11"></a>

### 4.1.11 Ensure firewalld blocks ICMP timestamp requests and replies (Automated)

*PDF pages 557-559*

#### Profile Applicability

- Level 2 - Server

#### Description

ICMP timestamp messages (`timestamp-request`, ICMP type 13, and `timestamp-``reply`, ICMP type 14) allow a remote host to query the system clock. `firewalld` can block these message types, per zone, so the host does not respond to timestamp requests.

#### Rationale

Answering ICMP timestamp requests discloses the host's system clock, which can help an attacker fingerprint the host, correlate activity across hosts, or attack time-dependent protocols. Vulnerability scanners commonly flag hosts that respond to ICMP timestamp requests. Blocking these ICMP types removes the disclosure.

#### Impact

ICMP timestamp messages are rarely used by legitimate applications, so blocking them typically has no operational effect. Diagnostic tools that rely on ICMP timestamp (uncommon) will no longer function.

#### Audit

ICMP timestamp blocking applies to `firewalld` zones that filter network traffic. A zone whose target is `ACCEPT` (such as the built-in `trusted` zone) does not filter traffic and is not applicable; a zone whose target is `DROP` or `REJECT` already discards these messages. Only a zone whose target is `default` needs the explicit block.

**Note:** On Amazon Linux 2023, network interfaces are managed by `systemd-networkd`, which does not assign them to `firewalld` zones. Until each interface is assigned to a zone (see "Ensure firewalld active zone target is configured"), `firewall-cmd --get-active-zones` returns nothing, so no zone is checked and this recommendation is not met.

1. Run the following command to list the active zones:

```
# firewall-cmd --get-active-zones
```

2. Run the following command to determine each active zone's target:

```
# firewall-cmd --permanent --zone=<ZONE> --get-target
```

3. For each active zone whose target is `default`, check the ICMP block inversion setting and list the zone's ICMP blocks:

```
# firewall-cmd --permanent --zone=<ZONE> --query-icmp-block-inversion
# firewall-cmd --permanent --zone=<ZONE> --list-icmp-blocks
```

If inversion is not enabled (`no`), the icmp-block list is a block-list: `timestamp-request` and `timestamp-reply` should be listed. If inversion is enabled (`yes`), the icmp-block list is an allow-list: `timestamp-request` and `timestamp-reply` should not be listed (any type not listed is blocked).

Example (target `default`, inversion disabled):

```
# firewall-cmd --permanent --zone=public --get-target
default
# firewall-cmd --permanent --zone=public --list-icmp-blocks
timestamp-reply timestamp-request
```

#### Remediation

Block the ICMP timestamp message types on each active zone that filters network traffic (target `default`). A zone whose target is `ACCEPT` (such as `trusted`) or `DROP`/`REJECT` already handles these messages and needs no change.

1. For each such zone, block both message types:

```
# firewall-cmd --permanent --zone=<ZONE> --add-icmp-block=timestamp-request
# firewall-cmd --permanent --zone=<ZONE> --add-icmp-block=timestamp-reply
```

2. Reload firewalld to apply the change:

```
# firewall-cmd --reload
```

Example (blocking on the `public` zone):

```
# firewall-cmd --permanent --zone=public --add-icmp-block=timestamp-request
# firewall-cmd --permanent --zone=public --add-icmp-block=timestamp-reply
# firewall-cmd --reload
```

#### Default Value

By default, `firewalld` does not block ICMP timestamp messages; the host answers `timestamp-request` messages.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
