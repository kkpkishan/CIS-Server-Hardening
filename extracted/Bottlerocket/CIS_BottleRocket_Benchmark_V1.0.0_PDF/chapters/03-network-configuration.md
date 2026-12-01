# CIS Bottlerocket Benchmark v1.0.0

[Back to index](../README.md)

## 3 Network Configuration

This section provides guidance on for securing the network configuration of the system through kernel parameters, access list control, and firewall settings.

## 3.1 Network Parameters (Host Only)

The following network parameters are intended for use if the system is to act as a host only. A system is considered host only if the system has a single interface, or has multiple interfaces but will not be configured as a router.

<a id="rec-3-1-1"></a>

### 3.1.1 Ensure packet redirect sending is disabled (Automated)

*PDF pages 39-40*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.send_redirects=0 net.ipv4.route.flush=1

#### Profile Applicability

- Level 2 - Server

#### Description

ICMP Redirects are used to send routing information to other hosts. As a host itself does not act as a router (in a host only configuration), there is no need to send redirects.

#### Rationale

An attacker could use a compromised host to send invalid ICMP redirects to other router devices in an attempt to corrupt routing and have users access a system set up by the attacker as opposed to a valid system.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.send_redirects
net.ipv4.conf.all.send_redirects = 0
# sysctl net.ipv4.conf.default.send_redirects net.ipv4.conf.default.send_redirects = 0
```

#### Remediation

Run the following command to set the active kernel parameters and persist the settings:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.conf.all.send_redirects" = "0" "net.ipv4.conf.default.send_redirects" = "0"
EOF
```

Run the following command to flush the routing cache:

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 3.2 Network Parameters (Host and Router)

The following network parameters are intended for use on both host only and router systems. A system acts as a router if it has at least two interfaces and is configured to perform routing functions.

<a id="rec-3-2-1"></a>

### 3.2.1 Ensure source routed packets are not accepted (Automated)

*PDF pages 42-43*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.accept_source_route= net.ipv4.conf.default.accept_source_route= net.ipv6.conf.all.accept_source_route= net.ipv6.conf.default.accept_source_route= net.ipv4.route.flush=1 net.ipv6.route.flush=1

#### Profile Applicability

- Level 2 - Server

#### Description

In networking, source routing allows a sender to partially or fully specify the route packets take through a network. In contrast, non-source routed packets travel a path determined by routers in the network. In some cases, systems may not be routable or reachable from some locations (e.g. private addresses vs. Internet routable), and so source routed packets would need to be used.

#### Rationale

Setting `net.ipv4.conf.all.accept_source_route,`

```
net.ipv4.conf.default.accept_source_route, net.ipv6.conf.all.accept_source_route and
```

`net.ipv6.conf.default.accept_source_route` to 0 disables the system from accepting source routed packets. Assume this system was capable of routing packets to Internet routable addresses on one interface and private addresses on another interface. Assume that the private addresses were not routable to the Internet routable addresses and vice versa. Under normal routing circumstances, an attacker from the Internet routable addresses could not use the system as a way to reach the private address systems. If, however, source routed packets were allowed, they could be used to gain access to the private address systems as the route could be specified, rather than rely on routing protocols that did not allow this routing.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.accept_source_route net.ipv4.conf.all.accept_source_route = 0
# sysctl net.ipv4.conf.default.accept_source_route net.ipv4.conf.default.accept_source_route = 0
# sysctl net.ipv6.conf.all.accept_source_route net.ipv6.conf.all.accept_source_route = 0
# sysctl net.ipv6.conf.default.accept_source_route net.ipv6.conf.default.accept_source_route = 0
```

#### Remediation

Run the following command to set the active kernel parameters and persist the settings:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.conf.all.accept_source_route" = "0" "net.ipv4.conf.default.accept_source_route" = "0" "net.ipv6.conf.all.accept_source_route" = "0" "net.ipv6.conf.default.accept_source_route" = "0"
EOF
```

Run the following command to flush the routing caches:

```
# sysctl -w net.ipv4.route.flush=1
# sysctl -w net.ipv6.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-3-2-2"></a>

### 3.2.2 Ensure ICMP redirects are not accepted (Automated)

*PDF pages 44-45*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.accept_redirects= net.ipv4.conf.default.accept_redirects= net.ipv6.conf.all.accept_redirects= net.ipv6.conf.default.accept_redirects= net.ipv4.route.flush=1 net.ipv6.route.flush=1

#### Profile Applicability

- Level 2 - Server

#### Description

ICMP redirect messages are packets that convey routing information and tell your host (acting as a router) to send packets via an alternate path. It is a way of allowing an outside routing device to update your system routing tables. By setting `net.ipv4.conf.all.accept_redirects` and `net.ipv6.conf.all.accept_redirects` to 0, the system will not accept any ICMP redirect messages, and therefore, won't allow outsiders to update the system's routing tables.

#### Rationale

Attackers could use bogus ICMP redirect messages to maliciously alter the system routing tables and get them to send packets to incorrect networks and allow your system packets to be captured.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.accept_redirects net.ipv4.conf.all.accept_redirects = 0
# sysctl net.ipv4.conf.default.accept_redirects net.ipv4.conf.default.accept_redirects = 0
# sysctl net.ipv6.conf.all.accept_redirects net.ipv6.conf.all.accept_redirects = 0
# sysctl net.ipv6.conf.default.accept_redirects net.ipv6.conf.default.accept_redirects = 0
```

#### Remediation

Run the following command to set the active kernel parameters and persist the settings:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.conf.all.accept_redirects" = "0" "net.ipv4.conf.default.accept_redirects" = "0" "net.ipv6.conf.all.accept_redirects" = "0" "net.ipv6.conf.default.accept_redirects" = "0"
EOF
```

Run the following commands to flush the routing caches:

```
# sysctl -w net.ipv4.route.flush=1
# sysctl -w net.ipv6.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-3-2-3"></a>

### 3.2.3 Ensure secure ICMP redirects are not accepted (Automated)

*PDF pages 46-47*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.secure_redirects= net.ipv4.conf.default.secure_redirects= net.ipv4.route.flush=1

#### Profile Applicability

- Level 2 - Server

#### Description

Secure ICMP redirects are the same as ICMP redirects, except they come from gateways listed on the default gateway list. It is assumed that these gateways are known to your system, and that they are likely to be secure.

#### Rationale

It is still possible for even known gateways to be compromised. Setting `net.ipv4.conf.all.secure_redirects` to 0 protects the system from routing table updates by possibly compromised known gateways.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.secure_redirects net.ipv4.conf.all.secure_redirects = 0
# sysctl net.ipv4.conf.default.secure_redirects net.ipv4.conf.default.secure_redirects = 0
```

#### Remediation

Run the following command to set the active kernel parameters and persist the settings:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.conf.all.secure_redirects" = "0" "net.ipv4.conf.default.secure_redirects" = "0"
EOF
```

Run the following command to flush the routing cache:

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-3-2-4"></a>

### 3.2.4 Ensure suspicious packets are logged (Automated)

*PDF pages 48-49*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.log_martians=1 net.ipv4.route.flush=1

#### Profile Applicability

- Level 2 - Server

#### Description

When enabled, this feature logs packets with un-routable source addresses to the kernel log.

#### Rationale

Enabling this feature and logging these packets allows an administrator to investigate the possibility that an attacker is sending spoofed packets to their system.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.log_martians
net.ipv4.conf.all.log_martians = 1
# sysctl net.ipv4.conf.default.log_martians net.ipv4.conf.default.log_martians = 1
```

#### Remediation

Run the following command to set the active kernel parameters and persist the settings:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.conf.all.log_martians" = "1"
"net.ipv4.conf.default.log_martians" = "1"
EOF
```

Run the following command to flush the routing cache:

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

<a id="rec-3-2-5"></a>

### 3.2.5 Ensure broadcast ICMP requests are ignored (Automated)

*PDF pages 50-51*

> **Derived for automation** (not CIS text): sysctl net.ipv4.icmp_echo_ignore_broadcasts= net.ipv4.route.flush=1

#### Profile Applicability

- Level 1 - Server

#### Description

Setting `net.ipv4.icmp_echo_ignore_broadcasts` to 1 will cause the system to ignore all ICMP echo and timestamp requests to broadcast and multicast addresses.

#### Rationale

Accepting ICMP echo and timestamp requests with broadcast or multicast destinations for your network could be used to trick your host into starting (or participating) in a Smurf attack. A Smurf attack relies on an attacker sending large amounts of ICMP broadcast messages with a spoofed source address. All hosts receiving this message and responding would send echo-reply messages back to the spoofed address, which is probably not routable. If many hosts respond to the packets, the amount of traffic on the network could be significantly multiplied.

#### Audit

Run the following command and verify output matches:

```
# sysctl net.ipv4.icmp_echo_ignore_broadcasts net.ipv4.icmp_echo_ignore_broadcasts = 1
```

#### Remediation

Run the following command to set the active kernel parameter and persist the setting:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.icmp_echo_ignore_broadcasts" = "1"
EOF
```

Run the following command to flush the routing cache:

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-3-2-6"></a>

### 3.2.6 Ensure bogus ICMP responses are ignored (Automated)

*PDF pages 52-52*

> **Derived for automation** (not CIS text): sysctl net.ipv4.icmp_ignore_bogus_error_responses= net.ipv4.route.flush=1

#### Profile Applicability

- Level 1 - Server

#### Description

Setting `icmp_ignore_bogus_error_responses` to 1 prevents the kernel from logging bogus responses (RFC-1122 non-compliant) from broadcast reframes, keeping file systems from filling up with useless log messages.

#### Rationale

Some routers (and some attackers) will send responses that violate RFC-1122 and attempt to fill up a log file system with many useless error messages.

#### Audit

Run the following command and verify output matches:

```
# sysctl net.ipv4.icmp_ignore_bogus_error_responses net.ipv4.icmp_ignore_bogus_error_responses = 1
```

#### Remediation

Run the following command to set the active kernel parameter and persist the setting:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.icmp_ignore_bogus_error_responses" = "1"
EOF
```

Run the following command to flush the routing cache:

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-3-2-7"></a>

### 3.2.7 Ensure TCP SYN Cookies is enabled (Automated)

*PDF pages 54-55*

> **Derived for automation** (not CIS text): sysctl net.ipv4.tcp_syncookies=1 net.ipv4.route.flush=1

#### Profile Applicability

- Level 1 - Server

#### Description

When `tcp_syncookies` is set, the kernel will handle TCP SYN packets normally until the half-open connection queue is full, at which time, the SYN cookie functionality kicks in. SYN cookies work by not using the SYN queue at all. Instead, the kernel simply replies to the SYN with a SYN|ACK, but will include a specially crafted TCP sequence number that encodes the source and destination IP address and port number and the time the packet was sent. A legitimate connection would send the ACK packet of the three way handshake with the specially crafted sequence number. This allows the system to verify that it has received a valid response to a SYN cookie and allow the connection, even though there is no corresponding SYN in the queue.

#### Rationale

Attackers use SYN flood attacks to perform a denial of service attacked on a system by sending many SYN packets without completing the three way handshake. This will quickly use up slots in the kernel's half-open connection queue and prevent legitimate connections from succeeding. SYN cookies allow the system to keep accepting valid connections, even if under a denial of service attack.

#### Audit

Run the following command and verify output matches:

```
# sysctl net.ipv4.tcp_syncookies
net.ipv4.tcp_syncookies = 1
```

#### Remediation

Run the following command to set the active kernel parameter and persist the setting:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"net.ipv4.tcp_syncookies" = "1"
EOF
```

Run the following command to flush the routing cache:

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 3.3 Uncommon Network Protocols

The Linux kernel modules support several network protocols that are not commonly used. If these protocols are not needed, it is recommended that they be disabled in the kernel.

**Note:** This should not be considered a comprehensive list of uncommon network protocols, you may wish to consider additions to those listed here for your environment.

<a id="rec-3-3-1"></a>

### 3.3.1 Ensure SCTP is disabled (Automated)

*PDF pages 57-58*

#### Profile Applicability

- Level 2 - Server

#### Description

The Stream Control Transmission Protocol (SCTP) is a transport layer protocol used to support message oriented communication, with several streams of messages in one connection. It serves a similar function as TCP and UDP, incorporating features of both. It is message-oriented like UDP, and ensures reliable in-sequence transport of messages with congestion control like TCP.

#### Rationale

If the protocol is not being used, it is recommended that kernel module not be loaded, disabling the service to reduce the potential attack surface.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v sctp
install /bin/true

# grep -w sctp /proc/modules
<No output>
```

#### Remediation

Run the following command to disable the `sctp` module:

```
# apiclient set kernel.modules.sctp.allowed=false
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 3.4 Firewall Configuration

IPtables is an application that allows a system administrator to configure the IPv4 tables, IPv6 tables, chains and rules provided by the Linux kernel firewall. While several methods of configuration exist this section is intended only to ensure the resulting IPtables and rules are in place, not how they are configured. If IPv6 is in use in your environment, similar settings should be applied to the IP6tables as well.

## 3.4.1 Configure IPv4 iptables

Iptables is used to set up, maintain, and inspect the tables of IP packet filter rules in the Linux kernel. Several different tables may be defined. Each table contains a number of built-in chains and may also contain user-defined chains.

Each chain is a list of rules which can match a set of packets. Each rule specifies what to do with a packet that matches. This is called a `target', which may be a jump to a user-defined chain in the same table.

Note: This section broadly assumes starting with an empty iptables firewall ruleset (established by flushing the rules with iptables -F). Remediation steps included only affect the live system. You will also need to configure your default firewall configuration to apply on boot. Configuring the firewall of a live system directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

The following script will implement the firewall rules of this section:

```
#!/bin/bash

# Flush iptables rules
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
iptables -A OUTPUT -p icmp -m state --state NEW,ESTABLISHED -j ACCEPT iptables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
iptables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
iptables -A INPUT -p icmp -m state --state ESTABLISHED -j ACCEPT
```

The above script can be deployed through a bootstrap container, which is the mechanism that Bottlerocket provides for running custom code during the boot process.

<a id="rec-3-4-1-1"></a>

### 3.4.1.1 Ensure IPv4 default deny firewall policy (Automated)

*PDF pages 60-61*

#### Profile Applicability

- Level 2 - Server

#### Description

A default deny all policy on connections ensures that any unconfigured network usage will be rejected.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Audit

Run the following command and verify that the policy for the `INPUT`, `OUTPUT`, and `FORWARD` chains is `DROP` or `REJECT` :

```
# iptables -L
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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

<a id="rec-3-4-1-2"></a>

### 3.4.1.2 Ensure IPv4 loopback traffic is configured (Automated)

*PDF pages 62-63*

#### Profile Applicability

- Level 2 - Server

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (127.0.0.0/8).

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network (127.0.0.0/8) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following commands and verify output includes the listed rules in order (packet and byte counts may differ):

```
# iptables -L INPUT -v -n
Chain INPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source destination
    0     0 ACCEPT     all  --  lo     *       0.0.0.0/0            0.0.0.0/0
    0     0 DROP       all  --  *      *       127.0.0.0/8          0.0.0.0/0

 # iptables -L OUTPUT -v -n
Chain OUTPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source destination
    0     0 ACCEPT     all  --  *      lo      0.0.0.0/0            0.0.0.0/0
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# iptables -A INPUT -i lo -j ACCEPT
# iptables -A OUTPUT -o lo -j ACCEPT
# iptables -A INPUT -s 127.0.0.0/8 -j DROP
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

<a id="rec-3-4-1-3"></a>

### 3.4.1.3 Ensure IPv4 outbound and established connections are configured (Manual)

*PDF pages 64-65*

#### Profile Applicability

- Level 2 - Server

#### Description

Configure the firewall rules for new outbound, and established connections.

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
# iptables -A OUTPUT -p icmp -m state --state NEW,ESTABLISHED -j ACCEPT
# iptables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
# iptables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
# iptables -A INPUT -p icmp -m state --state ESTABLISHED -j ACCEPT
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

## 3.4.2 Configure IPv6 ip6tables

Ip6tables is used to set up, maintain, and inspect the tables of IPv6 packet filter rules in the Linux kernel. Several different tables may be defined. Each table contains a number of built-in chains and may also contain user-defined chains.

Each chain is a list of rules which can match a set of packets. Each rule specifies what to do with a packet that matches. This is called a `target', which may be a jump to a user-defined chain in the same table.

Note: This section broadly assumes starting with an empty ip6tables firewall ruleset (established by flushing the rules with ip6tables -F). Remediation steps included only affect the live system. You will also need to configure your default firewall configuration to apply on boot. Configuring the firewall of a live system directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

The following script will implement the firewall rules of this section:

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
ip6tables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT ip6tables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT ip6tables -A OUTPUT -p icmp -m state --state NEW,ESTABLISHED -j ACCEPT ip6tables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
ip6tables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
ip6tables -A INPUT -p icmp -m state --state ESTABLISHED -j ACCEPT
```

The above script can be deployed through a bootstrap container, which is the mechanism that Bottlerocket provides for running custom code during the boot process.

<a id="rec-3-4-2-1"></a>

### 3.4.2.1 Ensure IPv6 default deny firewall policy (Automated)

*PDF pages 67-68*

#### Profile Applicability

- Level 2 - Server

#### Description

A default deny all policy on connections ensures that any unconfigured network usage will be rejected.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Audit

Run the following command and verify that the policy for the `INPUT`, `OUTPUT`, and `FORWARD` chains is `DROP` or `REJECT`:

```
# ip6tables -L
Chain INPUT (policy DROP)
Chain FORWARD (policy DROP)
Chain OUTPUT (policy DROP)
```

#### Remediation

Run the following commands to implement a default DROP policy:

```
# ip6tables -P INPUT DROP
# ip6tables -P OUTPUT DROP
# ip6tables -P FORWARD DROP
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

<a id="rec-3-4-2-2"></a>

### 3.4.2.2 Ensure IPv6 loopback traffic is configured (Automated)

*PDF pages 69-70*

#### Profile Applicability

- Level 2 - Server

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (::1).

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network (::1) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following commands and verify output includes the listed rules in order (packet and byte counts may differ):

```
# ip6tables -L INPUT -v -n
Chain INPUT (policy DROP 0 packets, 0 bytes)
pkts bytes target     prot opt in     out     source destination
    0     0 ACCEPT     all      lo     *       ::/0                 ::/0
    0     0 DROP       all      *      *       ::1                  ::/0


# ip6tables -L OUTPUT -v -n
Chain OUTPUT (policy DROP 0 packets, 0 bytes)
pkts bytes target     prot opt in     out     source destination
    0     0 ACCEPT     all      *      lo      ::/0                 ::/0
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# ip6tables -A INPUT -i lo -j ACCEPT
# ip6tables -A OUTPUT -o lo -j ACCEPT
# ip6tables -A INPUT -s ::1 -j DROP
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

<a id="rec-3-4-2-3"></a>

### 3.4.2.3 Ensure IPv6 outbound and established connections are configured (Manual)

*PDF pages 71-72*

#### Profile Applicability

- Level 2 - Server

#### Description

Configure the firewall rules for new outbound, and established IPv6 connections.

#### Rationale

If rules are not in place for new outbound, and established connections all packets will be dropped by the default policy preventing network usage.

#### Audit

Run the following command and verify all rules for new outbound, and established connections match site policy:

```
# ip6tables -L -v -n
```

#### Remediation

Configure iptables in accordance with site policy. The following commands will implement a policy to allow all outbound connections and all established connections:

```
# ip6tables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT
# ip6tables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT
# ip6tables -A OUTPUT -p icmp -m state --state NEW,ESTABLISHED -j ACCEPT
# ip6tables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
# ip6tables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
# ip6tables -A INPUT -p icmp -m state --state ESTABLISHED -j ACCEPT
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

#### Additional Information

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.
