# CIS SUSE Linux Enterprise 15 Benchmark v3.0.0

[Back to index](../README.md)

## 4 Host Based Firewall

A Host Based Firewall, on a Linux system, is a set of rules. When a data packet moves into or out of a protected network space, its contents (in particular, information about its origin, target, and the protocol it plans to use) are tested against the firewall rules to see if it should be allowed through

## 4.1 Configure firewalld

`firewalld` uses the concepts of zones and services, that simplify the traffic management. Zones are predefined sets of rules that cover all necessary settings to allow or deny incoming traffic for a specific service and zone. It provides these features by acting as a front-end for the Linux kernel's netfilter framework via the nftables userspace utility, acting as an alternative to the nft command line program. firewalld supports both IPv4 and IPv6 networks and can administer separate firewall zones with varying degrees of trust as defined in zone profiles.

**Important:** Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

**Note:** If another host-based firewall is being used this subsection may be skipped.

**Warning: Only one method should be used to configure a firewall on the system.** **Use of more than one method could produce unexpected results.**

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

<a id="rec-4-1-1"></a>

### 4.1.1 Ensure firewalld is installed (Automated)

*PDF pages 533-534*

> **Derived for automation** (not CIS text): packages query: firewalld; packages install: firewalld

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`firewalld` is a high-level firewall rules management frontend utility. It does not directly handle packet filtering itself but relies on the `nftables` subsystem within the Linux kernel.

#### Rationale

`firewalld` is a dynamic, user friendly, firewall manager that can protect against threats originating from within a corporate network to include malicious mobile code and poorly configured software on a host.

#### Impact

Changing firewall settings while connected over the network can result in being locked out of the system.

#### Audit

Run the following command to verify that `firewalld` is installed:

```
# rpm -q firewalld
```

Verify the output matches:

```
firewalld-<version>
```

#### Remediation

Run the following command to install `firewalld`

```
# zypper install firewalld
```

#### References

1. GRID: NIX-00000174

2. NIST SP 800-53:rev5:SC-7 (12)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-2"></a>

### 4.1.2 Ensure firewalld backend is configured (Automated)

*PDF pages 535-536*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `FirewallBackend` option selects the firewall backend implementation.

Choices are:

- nftables (default)

- iptables (iptables, ip6tables, ebtables and ipset)

#### Rationale

IPTables are deprecated.

#### Impact

Verifying the proper backend configuration ensures the critical functionality of the firewall.

#### Audit

Run the following command to verify `NFTables` is set as the backend for `firewalld`:

```
# grep -Psi -- '^\h*FirewallBackend\h*=\h*nftables\b' /etc/firewalld/firewalld.conf

FirewallBackend=nftables
```

#### Remediation

Edit the file `/etc/firewalld/firewalld.conf` and add or modify the following line:

```
FirewallBackend=nftables
```

Run the following command to reload firewalld:

```
# firewall-cmd --reload
```

#### Default Value

FirewallBackend=nftables

#### References

1. GRID: NIX-00000175

2. NIST SP 800-53:rev5:CM-7

3. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-4-1-3"></a>

### 4.1.3 Ensure firewalld active zone target is configured (Automated)

*PDF pages 537-539*

#### Profile Applicability

- Level 2 - Server

#### Description

FirewallD zones are a network or firewall zone that defines the trust level of the interface used for a connection. There are several pre-defined zones provided by firewalld.

A zone target may be set to `ACCEPT`, `%%REJECT%%`, or `DROP`. This can be used to accept, reject, or drop every packet that doesn't match any rule (port, service, etc). The `ACCEPT` target is used in the `trusted` zone to accept every packet not matching any rule, e.g. accept all. The `%%REJECT%%` target is used in the `block` zone to reject, with default firewall reject type, every packet not matching any rule. The `DROP` target is used in the `drop` zone to drop every packet not matching any rule. If the target is not specified, every packet not matching and rule will be rejected.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Impact

**WARNING Changing the default docker zone from** `ACCEPT` **to** `DROP` **or** `%%REJECT%%` **will result in loss of container network connectivity.**

#### Audit

Run the following command to verify the active zone `target` is not set to `ACCEPT`:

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
   done < <(firewall-cmd --get-active-zones | awk '$1!~/interface/{print}')
   printf '%s\n' "" "${a_output2[@]}" "" "${a_output[@]}" ""
}
```

Review the script output. Verify output does not include:

- No output.

- A zone with a target set to `ACCEPT`.

- A zone that has a target that is not a permanent firewall rule.

#### Remediation

Run the following command to update an active zone target and write a permanent firewalld rule:

```
# firewall-cmd --zone={ACTIVE_ZONE} --set-target={TARGET} --permanent
```

Example:

```
# firewall-cmd --zone=public --set-target=DROP --permanent
```

**Note:** `--set-target=default` is also acceptable.

**- OR -**

Create a new zone file in `/etc/firewalld/zones/` directory:

Example `/etc/firewalld/zones/docker.xml`

```
<?xml version="1.0" encoding="utf-8"?>
<zone target="DROP">
  <short>docker</short>
  <description>All network connections are dropped.</description>
  <interface name="docker0"/>
</zone>
```

Run the following command to reload firewalld:

```
# firewall-cmd --reload
```

#### References

1. GRID: NIX-00000177

2. NIST SP 800-53:rev5:SC-7 (5)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-4"></a>

### 4.1.4 Ensure firewalld loopback traffic is configured (Manual)

*PDF pages 540-541*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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

Verify the output is not `no zone`. If the output is `no zone` the second audit is also automatically considered to be failed.

2. Run the following command to verify the configured zone for the loopback interface `target` is set to `ACCEPT`:

```
# firewall-cmd --list-all --zone="$(firewall-cmd --get-zone-of-interface=lo | xargs)" | \
grep -Psi -- '^\h*target:\h+\H+'
```

Verify output is:

```
  target: ACCEPT
```

#### Remediation

1. Run one of the following commands to add the `lo` interface to the trusted zone.

If the `lo` interface is not currently assigned to a zone:

```
# firewall-cmd --permanent --zone=trusted --add-interface=lo
```

**- OR -** if the `lo` interface is currently assigned to a zone:

```
# firewall-cmd --zone=public --change-interface=lo
```

2. Run the following command to reload firewalld:

```
# firewall-cmd --reload
```

#### References

1. GRID: NIX-00000178

2. NIST SP 800-53:rev5:SC-7 (12)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-5"></a>

### 4.1.5 Ensure firewalld loopback source address traffic is configured (Manual)

*PDF pages 542-544*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Every device with networking capabilities has a loopback interface.

Loopback traffic refers to network communication where a device sends data to itself, essentially routing the traffic back to its own network interface.

Outbound traffic is data sent from a device to another device or network.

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
      grep -P -- '(::1|127\.0\.0\.1)\b'
   done < <(firewall-cmd --get-zone-of-interface=lo | xargs)
}
```

Verify the output includes:

- A zone.

- The rule: `rule family="ipv4" source address="127.0.0.1"` `destination NOT address="127.0.0.1" drop`

- The rule: `rule family="ipv6" source address="::1" destination` `NOT address="::1" drop`

Example output:

```
 - Zone: trusted
rule family="ipv4" source address="127.0.0.1" destination NOT address="127.0.0.1" drop
rule family="ipv6" source address="::1" destination NOT address="::1" drop
```

#### Remediation

Add the appropriate rich rules by running the following commands:

```
# firewall-cmd --permanent --zone={ZONE_NAME} --add-rich-rule='rule family=ipv4 source address="127.0.0.1" destination not address="127.0.0.1" drop'

# firewall-cmd --permanent --zone={ZONE_NAME} --add-rich-rule='rule family=ipv6 source address="::1" destination not address="::1" drop'
```

Example script:

```
#!/usr/bin/env bash

{
   while IFS= read -r l_zone; do
      firewall-cmd --permanent --zone="$l_zone" --add-rich-rule='rule family=ipv4 source address="127.0.0.1" destination not address="127.0.0.1" drop'
      firewall-cmd --permanent --zone="$l_zone" --add-rich-rule='rule family=ipv6 source address="::1" destination not address="::1" drop'
   done < <(firewall-cmd --get-zone-of-interface=lo | xargs)
}
```

Run the following command to load the updated firewalld rules:

```
# firewall-cmd --reload
```

#### References

1. GRID: NIX-00000179

2. NIST SP 800-53:rev5:SC-7 (11)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-6"></a>

### 4.1.6 Ensure firewalld services and ports are configured (Manual)

*PDF pages 545-546*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Services and ports can be accepted, explicitly rejected, or dropped by a zone.

For every zone, you can set a default behavior that handles incoming traffic that is not further specified. Such behavior is defined by setting the target of the zone. There are three options - `ACCEPT`, `REJECT`, and `DROP`.

- `ACCEPT` - you accept all incoming packets except those disabled by a specific rule.

- `REJECT` - you disable all incoming packets except those that you have allowed in specific rules and the source machine is informed about the rejection.

- `DROP` - you disable all incoming packets except those that you have allowed in specific rules and no information sent to the source machine.

**Note:** The target may also be set to a fourth option, `default`. The `default` target provides a convenient way to implement a "deny by default, allow by exception" policy within a firewalld zone, while still allowing essential ICMP traffic.

#### Rationale

To reduce the attack surface of a system, all services and ports should be blocked unless required

#### Audit

Run the following command and review output to ensure that listed services and ports follow site policy:

```
# firewall-cmd --list-all --zone="$(firewall-cmd --list-all | awk '/\(active\)/
{ print $1 }')" | grep -P -- '^\h*(services:|ports:)'
```

**Note:** The command `firewall-cmd --get-services | tr ' ' '\n' |` `column` can be used to produce a list of services firewalld can be configured to address as services.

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

#### References

1. GRID: NIX-00000180

2. NIST SP 800-53:rev5:SC-7 (5)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-7"></a>

### 4.1.7 Configure firewall to drop all traffic (Manual)

*PDF pages 547-548*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`firewalld` should be set to deny all traffic by default.

#### Rationale

A deny all policy is used to achieve a strong security posture by reducing attack surface by blocking any incoming or outgoing traffic not explicitly permitted.

#### Impact

Configuring firewalld to utilize a default policy of denying all traffic will effectively halt all communication not explicitly allowed.

**Note:** Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

#### Audit

Determine the currently used zone by running the following command:

```
# firewall-cmd --get-default-zone

drop
```

If the result is anything other than "drop", then follow remediation to achieve a deny-all posture.

#### Remediation

Run the following to set the drop zone as the default.

```
# firewall-cmd --set-default-zone=drop
```

Reload firewalld for changes to take effect

```
# firewall-cmd --reload
```

#### References

1. GRID: NIX-00000181

2. NIST SP 800-53:rev5:SC-7 (5)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-8"></a>

### 4.1.8 Ensure firewalld.service is configured (Automated)

*PDF pages 549-550*

> **Derived for automation** (not CIS text): systemctl is-enabled: firewalld.service; systemctl is-active: firewalld.service; systemctl unmask: firewalld.service; systemctl enable --now: firewalld.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`firewalld.service` is a firewall service daemon that provides a dynamic, customizable firewall with a D-Bus interface.

#### Rationale

`firewalld.service` must be active to enforce rules configured through FirewallD. `firewalld.service` must be enabled to start automatically after a system reboot.

#### Impact

When firewalld starts, it enforces its default zone and drops all traffic that is not already permitted there. Any service, port, or protocol that has not been added to the applied zone will be blocked. This can sever active remote sessions (such as SSH) and interrupt running workloads, and on a remotely managed host it can prevent reconnection. Before enabling firewalld, add every required service and port to the appropriate zone and keep console or out-of-band access available.

#### Audit

Run the following command to verify `firewalld.service` is enabled:

```
# systemctl is-enabled firewalld.service

enabled
```

Run the following command to verify `firewalld.service` is active:

```
# systemctl is-active firewalld.service

active
```

#### Remediation

Run the following commands to unmask, enable, and start `firewalld.service`:

```
# systemctl unmask firewalld.service
# systemctl --now enable firewalld.service
```

#### References

1. GRID: NIX-00000176

2. NIST SP 800-53:rev5:SC-7 (12)

3. NIST CSF 2.0: PR.IR-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third-party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
