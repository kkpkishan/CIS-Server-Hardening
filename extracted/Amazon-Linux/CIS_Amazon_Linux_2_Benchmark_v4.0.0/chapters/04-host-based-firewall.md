# CIS Amazon Linux 2 Benchmark v4.0.0

[Back to index](../README.md)

## 4 Host Based Firewall

A Host Based Firewall, on a Linux system, is a set of rules. When a data packet moves into or out of a protected network space, its contents (in particular, information about its origin, target, and the protocol it plans to use) are tested against the firewall rules to see if it should be allowed through

To provide a Host Based Firewall, the Linux kernel includes support for NFTables.

NFTables is subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames. NFTables replaces parts of Netfilter, while keeping and reusing most of it. NFTables utilizes the building blocks of the Netfilter infrastructure, such as the existing hooks into the networking stack, connection tracking system, userspace queueing component, and logging subsystem.

In order to configure firewall rules for NFTables, a firewall utility needs to be installed. Guidance has been included for firewalld which provides firewall features by acting as a front-end for the Linux kernel's netfilter framework via the NFTables backend. firewalld acts as a front-end for the Linux kernel's netfilter framework via the NFTables userspace utility, acting as an alternative to the `nft` command line program. firewalld supports both IPv4 and IPv6 networks and can administer separate firewall zones with varying degrees of trust as defined in zone profiles.

This Benchmark includes guidance for configuring NFTables though the firewalld front end utility. If your organization is using a different Host Based Firewall, or a different utility to configure the Host Based Firewall, we recommend verifying that your site's configuration meets the Recommendations in this section, otherwise this section may be skipped.

**Note:**

- Only **one** method should be used to configure a firewall on the system. Use of more than one method could produce unexpected results.

- If NFTables or IPTables are being used to configure a firewall on the system, this section may be skipped. It is highly recommended that vendor documentation be referenced and rules be created similar to the rules provided in this section's guidance.

- This section is intended only to ensure the resulting firewall rules are in place.

## 4.1 Configure firewalld

In order to configure firewall rules for Netfilter or nftables, a firewall utility needs to be installed. firewalld is the recommended utility and is the only guidance provided in this recommendation.

`firewalld` uses the concepts of zones and services, that simplify the traffic management. Zones are predefined sets of rules that cover all necessary settings to allow or deny incoming traffic for a specific service and zone. It provides these features by acting as a front-end for the Linux kernel's netfilter framework via the nftables userspace utility, acting as an alternative to the nft command line program. firewalld supports both IPv4 and IPv6 networks and can administer separate firewall zones with varying degrees of trust as defined in zone profiles.

**Important:** Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

**Warning: Only one method should be used to configure a firewall on** **the system. Use of more than one method could produce unexpected** **results.**

<a id="rec-4-1-1"></a>

### 4.1.1 Ensure firewalld is installed

*PDF pages 399-400*

> **Derived for automation** (not CIS text): packages query: firewalld; packages install: firewalld

#### Profile Applicability

- Level 2 - Server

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

firewalld-<version>
```

#### Remediation

Run the following command to install `firewalld`

```
# yum install firewalld
```

#### References

1. NIST SP 800-53 Rev. 5: CA-9

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-2"></a>

### 4.1.2 Ensure firewalld.service state is configured

*PDF pages 401-402*

> **Derived for automation** (not CIS text): systemctl is-enabled: firewalld.service; systemctl is-active: firewalld.service; systemctl unmask: firewalld.service; systemctl enable --now: firewalld.service

#### Profile Applicability

- Level 2 - Server

#### Description

`firewalld.service` is a firewall service daemon that provides a dynamic, customizable firewall with a D-Bus interface.

#### Rationale

`firewalld.service` must be active to enforce rules configured through FirewallD. `firewalld.service` must be enabled to start automatically after a system reboot.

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

**Note:** On some systems SELinux may need to be placed into `permissive` mode to start `firewalld.service`. On these systems, SELinux should be placed in `permissive` mode, start `firewalld.service` and then put SELinux back into `enforcing` more.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-3"></a>

### 4.1.3 Ensure network interface zone is configured

*PDF pages 403-404*

#### Profile Applicability

- Level 2 - Server

#### Description

firewalld zones represent a concept to manage incoming traffic more transparently. The zones are connected to networking interfaces or assigned a range of source addresses. You manage firewall rules for each zone independently, which enables you to define complex firewall settings and apply them to the traffic

#### Rationale

Assigning a network interface to a firewalld zone is crucial for applying specific, tailored security policies based on the trust level of the network (e.g., public, home, work). This practice controls traffic flow by determining which rules, services, and ports are allowed or blocked, preventing uncontrolled access.

#### Audit

1. Generate a list of all non-loopback network interfaces on the system.

Run the following command to list all non-loopback network interfaces:

```
# ip a | awk -F: '($1~/[1-9][0-9]*$/ && $2!~/lo$/ && $2~/^.+$/){print $2}'
```

Example output:

```
eth0
```

2. Ensure all non-loopback network interfaces are assigned to a firewalld zone.

Run the following command for each interface listed in the first step:

```
# firewall-cmd --get-zone-of-interface={INTERFACE}
```

Example:

```
# firewall-cmd --get-zone-of-interface=eth0
```

Verify no interface includes the following output:

```
no zone
```

#### Remediation

Run the following command to add the network interface(s) to a firewalld zone:

```
# firewall-cmd --permanent --zone={ZONE_NAME} --add-interface={INTERFACE}
```

Example:

```
# firewall-cmd --zone=public --add-interface=eth0 --permanent
```

**Note:** The zone assignment in the example is the zone `public`. Interfaces should be assigned to the appropriate zone following local site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

**Persistent Changes:** Using `--permanent` ensures the configuration survives reboots.

**Existing Zones:** If an interface is already assigned to a zone, and you want to change the zone it's assigned (bound) to, use `--change-interface` instead of `--add-``interface` to reassign it.

<a id="rec-4-1-4"></a>

### 4.1.4 Ensure firewalld active zone target is configured

*PDF pages 405-407*

#### Profile Applicability

- Level 2 - Server

#### Description

FirewallD zones are a network or firewall zone that defines the trust level of the interface used for a connection. There are several pre-defined zones provided by firewalld.

A zone target may be set to `ACCEPT`, `%%REJECT%%`, or `DROP`. This can be used to accept, reject, or drop every packet that doesn't match any rule (port, service, etc). The `ACCEPT` target is used in the `trusted` zone to accept every packet not matching any rule, e.g. accept all. The `%%REJECT%%` target is used in the `block` zone to reject, with default firewall reject type, every packet not matching any rule. The `DROP` target is used in the `drop` zone to drop every packet not matching any rule. If the target is not specified, every packet not matching and rule will be rejected.

**Note:** The target may also be set to `default`. The `default` target provides a convenient way to implement a "deny by default, allow by exception" policy within a firewalld zone, while still allowing essential ICMP traffic.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Audit

Run the following command to verify the active zone `target` is not set to `ACCEPT`:

Run the following script to verify:

- active zone `target` for interfaces that are not loopback or virtual is not set to `ACCEPT`.

- an active zone is configured.

- active zone target is written as a permanent firewall rule.

```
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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-5"></a>

### 4.1.5 Ensure firewalld loopback traffic is configured

*PDF pages 408-409*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-6"></a>

### 4.1.6 Ensure firewalld loopback source address traffic is configured

*PDF pages 410-412*

#### Profile Applicability

- Level 2 - Server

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
  while IFS= read -r l_int;do
    while IFS= read -r l_zone; do
      printf '%s\n' "" " - Interface: \"${l_int// /}\" Zone: \"${l_zone// /}\""
      firewall-cmd --zone="${l_zone// /}" --list-rich-rules | \
      grep -P -- '(::1|127\.0\.0\.1)\b'
    done < <(firewall-cmd --get-zone-of-interface="${l_int// /}")
  done < <(ip a|awk -F: '($1~/[1-9][0-9]*$/ && $2!~/lo$/ && $2~/^.+$/){print $2}')
}
```

Verify the output includes:

- The interface name and zone for all non-loopback network interfaces

- The rule: `rule family="ipv4" source address="127.0.0.1" destination` `NOT address="127.0.0.1" drop`

- The rule: `rule family="ipv6" source address="::1" destination NOT` `address="::1" drop`

Example output:

```
 - Interface: "eth0" Zone: "public"
rule family="ipv4" source address="127.0.0.1" destination not address="127.0.0.1" drop
rule family="ipv6" source address="::1" destination not address="::1" drop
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
  while IFS= read -r l_int;do
    while IFS= read -r l_zone; do
      firewall-cmd --permanent --zone="${l_zone// /}" --add-rich-rule='rule family=ipv4 source address="127.0.0.1" destination not address="127.0.0.1" drop'
      firewall-cmd --permanent --zone="${l_zone// /}" --add-rich-rule='rule family=ipv6 source address="::1" destination not address="::1" drop'
    done < <(firewall-cmd --get-zone-of-interface="${l_int// /}")
  done < <(ip a|awk -F: '($1~/[1-9][0-9]*$/ && $2!~/lo$/ && $2~/^.+$/){print $2}')
}
```

Run the following command to load the updated firewalld rules:

```
# firewall-cmd --reload
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-7"></a>

### 4.1.7 Ensure firewalld services and ports are configured

*PDF pages 413-414*

#### Profile Applicability

- Level 2 - Server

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
# firewall-cmd --list-all --zone="$(firewall-cmd --list-all | awk '/\(active\)/ { print $1 }')" | grep -P -- '^\h*(services:|ports:)'
```

**Note:** The command `firewall-cmd --get-services | tr ' ' '\n' | column` can be used to produce a list of services firewalld can be configured to address as services.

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

1. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_firewalls_and_packet_filters/index

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-8"></a>

### 4.1.8 Configure firewall to drop all traffic

*PDF pages 415-416*

#### Profile Applicability

- Level 2 - Server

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
