# CIS Ubuntu Linux 18.04 LTS Benchmark v2.0.1

[Back to index](../README.md)

## 3 Network Configuration

This section provides guidance on for securing the network configuration of the system through kernel parameters, access list control, and firewall settings.

## 3.1 Network Parameters (Host Only)

The following network parameters are intended for use if the system is to act as a host only. A system is considered host only if the system has a single interface, or has multiple interfaces but will not be configured as a router.

<a id="rec-3-1-1"></a>

### 3.1.1 Ensure packet redirect sending is disabled (Scored)

*PDF pages 190-191*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.send_redirects=0 net.ipv4.conf.default.send_redirects=0 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

ICMP Redirects are used to send routing information to other hosts. As a host itself does not act as a router (in a host only configuration), there is no need to send redirects.

#### Rationale

An attacker could use a compromised host to send invalid ICMP redirects to other router devices in an attempt to corrupt routing and have users access a system set up by the attacker as opposed to a valid system.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.send_redirects
net.ipv4.conf.all.send_redirects = 0
```

```
# sysctl net.ipv4.conf.default.send_redirects net.ipv4.conf.default.send_redirects = 0
```

```
# grep "net\.ipv4\.conf\.all\.send_redirects" /etc/sysctl.conf /etc/sysctl.d/*
net.ipv4.conf.all.send_redirects = 0
```

```
# grep "net\.ipv4\.conf\.default\.send_redirects" /etc/sysctl.conf /etc/sysctl.d/*
net.ipv4.conf.default.send_redirects= 0
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.conf.all.send_redirects = 0
net.ipv4.conf.default.send_redirects = 0
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.conf.all.send_redirects=0
# sysctl -w net.ipv4.conf.default.send_redirects=0
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-1-2"></a>

### 3.1.2 Ensure IP forwarding is disabled (Scored)

*PDF pages 192-193*

> **Derived for automation** (not CIS text): sysctl net.ipv4.ip_forward=0\|0; net.ipv6.conf.all.forwarding=0\|0;

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `net.ipv4.ip_forward` and `net.ipv6.conf.all.forwarding` flags are used to tell the system whether it can forward packets or not.

#### Rationale

Setting the flags to 0 ensures that a system with multiple interfaces (for example, a hard proxy), will never be able to forward packets, and therefore, never serve as a router.

#### Audit

Run the following command and verify output matches:

```
# sysctl net.ipv4.ip_forward

net.ipv4.ip_forward = 0
```

```
# grep -E -s "^\s*net\.ipv4\.ip_forward\s*=\s*1" /etc/sysctl.conf /etc/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf /run/sysctl.d/*.conf

No value should be returned
```

```
# sysctl net.ipv6.conf.all.forwarding

net.ipv6.conf.all.forwarding = 0
```

```
# grep -E -s "^\s*net\.ipv6\.conf\.all\.forwarding\s*=\s*1" /etc/sysctl.conf /etc/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf /run/sysctl.d/*.conf

No value should be returned
```

#### Remediation

Run the following commands to restore the default parameters and set the active kernel parameters:

```
# grep -Els "^\s*net\.ipv4\.ip_forward\s*=\s*1" /etc/sysctl.conf /etc/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf /run/sysctl.d/*.conf | while read filename; do sed -ri "s/^\s*(net\.ipv4\.ip_forward\s*)(=)(\s*\S+\b).*$/# *REMOVED* \1/" $filename; done; sysctl -w net.ipv4.ip_forward=0; sysctl -w net.ipv4.route.flush=1
```

```
# grep -Els "^\s*net\.ipv6\.conf\.all\.forwarding\s*=\s*1" /etc/sysctl.conf /etc/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf /run/sysctl.d/*.conf | while read filename; do sed -ri "s/^\s*(net\.ipv6\.conf\.all\.forwarding\s*)(=)(\s*\S+\b).*$/# *REMOVED* \1/" $filename; done; sysctl -w net.ipv6.conf.all.forwarding=0; sysctl -w net.ipv6.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

## 3.2 Network Parameters (Host and Router)

The following network parameters are intended for use on both host only and router systems. A system acts as a router if it has at least two interfaces and is configured to perform routing functions.

<a id="rec-3-2-1"></a>

### 3.2.1 Ensure source routed packets are not accepted (Scored)

*PDF pages 195-197*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.accept_source_route=0 net.ipv4.conf.default.accept_source_route=0 net.ipv6.conf.all.accept_source_route=0 net.ipv6.conf.default.accept_source_route=0 net.ipv4.route.flush=1 net.ipv6.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# sysctl net.ipv4.conf.all.accept_source_route

net.ipv4.conf.all.accept_source_route = 0
```

```
# sysctl net.ipv4.conf.default.accept_source_route

net.ipv4.conf.default.accept_source_route = 0
```

```
# grep "net\.ipv4\.conf\.all\.accept_source_route" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.all.accept_source_route= 0
```

```
# grep "net\.ipv4\.conf\.default\.accept_source_route" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.default.accept_source_route= 0
```

```
# sysctl net.ipv6.conf.all.accept_source_route

net.ipv6.conf.all.accept_source_route = 0
```

```
# sysctl net.ipv6.conf.default.accept_source_route

net.ipv6.conf.default.accept_source_route = 0
```

```
# grep "net\.ipv6\.conf\.all\.accept_source_route" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.all.accept_source_route= 0
```

```
# grep "net\.ipv6\.conf\.default\.accept_source_route" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv6.conf.default.accept_source_route= 0
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.conf.all.accept_source_route = 0 net.ipv4.conf.default.accept_source_route = 0 net.ipv6.conf.all.accept_source_route = 0 net.ipv6.conf.default.accept_source_route = 0
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.conf.all.accept_source_route=0
# sysctl -w net.ipv4.conf.default.accept_source_route=0
# sysctl -w net.ipv6.conf.all.accept_source_route=0
# sysctl -w net.ipv6.conf.default.accept_source_route=0
# sysctl -w net.ipv4.route.flush=1
# sysctl -w net.ipv6.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-2-2"></a>

### 3.2.2 Ensure ICMP redirects are not accepted (Scored)

*PDF pages 198-200*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.accept_redirects=0 net.ipv4.conf.default.accept_redirects=0 net.ipv6.conf.all.accept_redirects=0 net.ipv6.conf.default.accept_redirects=0 net.ipv4.route.flush=1 net.ipv6.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

ICMP redirect messages are packets that convey routing information and tell your host (acting as a router) to send packets via an alternate path. It is a way of allowing an outside routing device to update your system routing tables. By setting `net.ipv4.conf.all.accept_redirects` and `net.ipv6.conf.all.accept_redirects` to 0, the system will not accept any ICMP redirect messages, and therefore, won't allow outsiders to update the system's routing tables.

#### Rationale

Attackers could use bogus ICMP redirect messages to maliciously alter the system routing tables and get them to send packets to incorrect networks and allow your system packets to be captured.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.accept_redirects

net.ipv4.conf.all.accept_redirects = 0
```

```
# sysctl net.ipv4.conf.default.accept_redirects

net.ipv4.conf.default.accept_redirects = 0
```

```
# grep "net\.ipv4\.conf\.all\.accept_redirects" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.all.accept_redirects= 0
```

```
# grep "net\.ipv4\.conf\.default\.accept_redirects" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.default.accept_redirects= 0
```

```
# sysctl net.ipv6.conf.all.accept_redirects

net.ipv6.conf.all.accept_redirects = 0
```

```
# sysctl net.ipv6.conf.default.accept_redirects

net.ipv6.conf.default.accept_redirects = 0
```

```
# grep "net\.ipv6\.conf\.all\.accept_redirects" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv6.conf.all.accept_redirects= 0
```

```
# grep "net\.ipv6\.conf\.default\.accept_redirects" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv6.conf.default.accept_redirects= 0
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.default.accept_redirects = 0
net.ipv6.conf.all.accept_redirects = 0
net.ipv6.conf.default.accept_redirects = 0
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.conf.all.accept_redirects=0
# sysctl -w net.ipv4.conf.default.accept_redirects=0
# sysctl -w net.ipv6.conf.all.accept_redirects=0
# sysctl -w net.ipv6.conf.default.accept_redirects=0
# sysctl -w net.ipv4.route.flush=1
# sysctl -w net.ipv6.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-2-3"></a>

### 3.2.3 Ensure secure ICMP redirects are not accepted (Scored)

*PDF pages 201-202*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.secure_redirects=0 net.ipv4.conf.default.secure_redirects=0 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Secure ICMP redirects are the same as ICMP redirects, except they come from gateways listed on the default gateway list. It is assumed that these gateways are known to your system, and that they are likely to be secure.

#### Rationale

It is still possible for even known gateways to be compromised. Setting `net.ipv4.conf.all.secure_redirects` to 0 protects the system from routing table updates by possibly compromised known gateways.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.secure_redirects

net.ipv4.conf.all.secure_redirects = 0
```

```
# sysctl net.ipv4.conf.default.secure_redirects

net.ipv4.conf.default.secure_redirects = 0
```

```
# grep "net\.ipv4\.conf\.all\.secure_redirects" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.all.secure_redirects= 0
```

```
# grep "net\.ipv4\.conf\.default\.secure_redirects" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.default.secure_redirects= 0
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.conf.all.secure_redirects = 0
net.ipv4.conf.default.secure_redirects = 0
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.conf.all.secure_redirects=0
# sysctl -w net.ipv4.conf.default.secure_redirects=0
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-2-4"></a>

### 3.2.4 Ensure suspicious packets are logged (Scored)

*PDF pages 203-204*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.log_martians=1 net.ipv4.conf.default.log_martians=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

When enabled, this feature logs packets with un-routable source addresses to the kernel log.

#### Rationale

Enabling this feature and logging these packets allows an administrator to investigate the possibility that an attacker is sending spoofed packets to their system.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.log_martians

net.ipv4.conf.all.log_martians = 1
```

```
# sysctl net.ipv4.conf.default.log_martians

net.ipv4.conf.default.log_martians = 1
```

```
# grep "net\.ipv4\.conf\.all\.log_martians" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.all.log_martians = 1
```

```
# grep "net\.ipv4\.conf\.default\.log_martians" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.default.log_martians = 1
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.conf.all.log_martians = 1
net.ipv4.conf.default.log_martians = 1
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.conf.all.log_martians=1
# sysctl -w net.ipv4.conf.default.log_martians=1
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. |  |  |  |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  |  |  |

<a id="rec-3-2-5"></a>

### 3.2.5 Ensure broadcast ICMP requests are ignored (Scored)

*PDF pages 205-206*

> **Derived for automation** (not CIS text): sysctl net.ipv4.icmp_echo_ignore_broadcasts=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Setting `net.ipv4.icmp_echo_ignore_broadcasts` to 1 will cause the system to ignore all ICMP echo and timestamp requests to broadcast and multicast addresses.

#### Rationale

Accepting ICMP echo and timestamp requests with broadcast or multicast destinations for your network could be used to trick your host into starting (or participating) in a Smurf attack. A Smurf attack relies on an attacker sending large amounts of ICMP broadcast messages with a spoofed source address. All hosts receiving this message and responding would send echo-reply messages back to the spoofed address, which is probably not routable. If many hosts respond to the packets, the amount of traffic on the network could be significantly multiplied.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.icmp_echo_ignore_broadcasts

net.ipv4.icmp_echo_ignore_broadcasts = 1
```

```
# grep "net\.ipv4\.icmp_echo_ignore_broadcasts" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.icmp_echo_ignore_broadcasts = 1
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.icmp_echo_ignore_broadcasts = 1
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.icmp_echo_ignore_broadcasts=1
```

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-2-6"></a>

### 3.2.6 Ensure bogus ICMP responses are ignored (Scored)

*PDF pages 207-208*

> **Derived for automation** (not CIS text): sysctl net.ipv4.icmp_ignore_bogus_error_responses=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Setting `icmp_ignore_bogus_error_responses` to 1 prevents the kernel from logging bogus responses (RFC-1122 non-compliant) from broadcast reframes, keeping file systems from filling up with useless log messages.

#### Rationale

Some routers (and some attackers) will send responses that violate RFC-1122 and attempt to fill up a log file system with many useless error messages.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.icmp_ignore_bogus_error_responses

net.ipv4.icmp_ignore_bogus_error_responses = 1
```

```
# grep "net.ipv4.icmp_ignore_bogus_error_responses" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.icmp_ignore_bogus_error_responses = 1
```

#### Remediation

Set the following parameter in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.icmp_ignore_bogus_error_responses = 1
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.icmp_ignore_bogus_error_responses=1
```

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-2-7"></a>

### 3.2.7 Ensure Reverse Path Filtering is enabled (Scored)

*PDF pages 209-210*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.rp_filter=1 net.ipv4.conf.default.rp_filter=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Setting `net.ipv4.conf.all.rp_filter` and `net.ipv4.conf.default.rp_filter` to 1 forces the Linux kernel to utilize reverse path filtering on a received packet to determine if the packet was valid. Essentially, with reverse path filtering, if the return packet does not go out the same interface that the corresponding source packet came from, the packet is dropped (and logged if `log_martians` is set).

#### Rationale

Setting these flags is a good way to deter attackers from sending your system bogus packets that cannot be responded to. One instance where this feature breaks down is if asymmetrical routing is employed. This would occur when using dynamic routing protocols (bgp, ospf, etc) on your system. If you are using asymmetrical routing on your system, you will not be able to enable this feature without breaking the routing.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.conf.all.rp_filter

net.ipv4.conf.all.rp_filter = 1
```

```
# sysctl net.ipv4.conf.default.rp_filter

net.ipv4.conf.default.rp_filter = 1
```

```
# grep "net\.ipv4\.conf\.all\.rp_filter" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.all.rp_filter = 1
```

```
# grep "net\.ipv4\.conf\.default\.rp_filter" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.conf.default.rp_filter = 1
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.default.rp_filter = 1
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.conf.all.rp_filter=1
```

```
# sysctl -w net.ipv4.conf.default.rp_filter=1
```

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-2-8"></a>

### 3.2.8 Ensure TCP SYN Cookies is enabled (Scored)

*PDF pages 211-212*

> **Derived for automation** (not CIS text): sysctl net.ipv4.tcp_syncookies=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

When `tcp_syncookies` is set, the kernel will handle TCP SYN packets normally until the half-open connection queue is full, at which time, the SYN cookie functionality kicks in. SYN cookies work by not using the SYN queue at all. Instead, the kernel simply replies to the SYN with a SYN|ACK, but will include a specially crafted TCP sequence number that encodes the source and destination IP address and port number and the time the packet was sent. A legitimate connection would send the ACK packet of the three way handshake with the specially crafted sequence number. This allows the system to verify that it has received a valid response to a SYN cookie and allow the connection, even though there is no corresponding SYN in the queue.

#### Rationale

Attackers use SYN flood attacks to perform a denial of service attacked on a system by sending many SYN packets without completing the three way handshake. This will quickly use up slots in the kernel's half-open connection queue and prevent legitimate connections from succeeding. SYN cookies allow the system to keep accepting valid connections, even if under a denial of service attack.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv4.tcp_syncookies

net.ipv4.tcp_syncookies = 1
```

```
# grep "net\.ipv4\.tcp_syncookies" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv4.tcp_syncookies = 1
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv4.tcp_syncookies = 1
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv4.tcp_syncookies=1
```

```
# sysctl -w net.ipv4.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-2-9"></a>

### 3.2.9 Ensure IPv6 router advertisements are not accepted (Scored)

*PDF pages 213-214*

> **Derived for automation** (not CIS text): sysctl net.ipv6.conf.all.accept_ra=0 net.ipv6.conf.default.accept_ra=0 net.ipv6.route.flush=1

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

This setting disables the system's ability to accept IPv6 router advertisements.

#### Rationale

It is recommended that systems do not accept router advertisements as they could be tricked into routing traffic to compromised machines. Setting hard routes within the system (usually a single default route to a trusted router) protects the system from bad routes.

#### Audit

Run the following commands and verify output matches:

```
# sysctl net.ipv6.conf.all.accept_ra

net.ipv6.conf.all.accept_ra = 0
```

```
# sysctl net.ipv6.conf.default.accept_ra

net.ipv6.conf.default.accept_ra = 0
```

```
# grep "net\.ipv6\.conf\.all\.accept_ra" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv6.conf.all.accept_ra = 0
```

```
# grep "net\.ipv6\.conf\.default\.accept_ra" /etc/sysctl.conf /etc/sysctl.d/*

net.ipv6.conf.default.accept_ra = 0
```

#### Remediation

Set the following parameters in `/etc/sysctl.conf` or a `/etc/sysctl.d/*` file:

```
net.ipv6.conf.all.accept_ra = 0
net.ipv6.conf.default.accept_ra = 0
```

Run the following commands to set the active kernel parameters:

```
# sysctl -w net.ipv6.conf.all.accept_ra=0
```

```
# sysctl -w net.ipv6.conf.default.accept_ra=0
```

```
# sysctl -w net.ipv6.route.flush=1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

## 3.3 TCP Wrappers

<a id="rec-3-3-1"></a>

### 3.3.1 Ensure TCP Wrappers is installed (Not Scored)

*PDF pages 216-217*

> **Derived for automation** (not CIS text): packages query: tcpd; packages install: tcpd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Many Linux distributions provide value-added firewall solutions which provide easy, advanced management of network traffic into and out of the local system. When these solutions are available and appropriate for an environment they should be used.

In cases where a value-added firewall is not provided by a distribution, TCP Wrappers provides a simple access list and standardized logging method for services capable of supporting it. Services that are called from `inetd` and `xinetd` support the use of TCP wrappers. Any service that can support TCP wrappers will have the `libwrap.so` library attached to it.

#### Rationale

TCP Wrappers provide a good simple access list mechanism to services that may not have that support built in. It is recommended that all services that can support TCP Wrappers, use it.

#### Impact

Some Linux distributions have deprecated the use of TCP Wrappers in favor of value-added firewall solutions. In these cases the provided firewall solution should be used.

**Notes:**

To verify if a service supports TCP Wrappers, run the following command:

```
# ldd <path-to-daemon> | grep libwrap.so
```

If there is any output, then the service supports TCP Wrappers.

#### Audit

Run the following command and verify TCP Wrappers is installed:

```
# dpkg -s tcpd
```

#### Remediation

Run the following command to install TCP Wrappers:

```
# apt install tcpd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-3-2"></a>

### 3.3.2 Ensure /etc/hosts.allow is configured (Not Scored)

*PDF pages 218-218*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/hosts.allow` file specifies which IP addresses are permitted to connect to the host. It is intended to be used in conjunction with the `/etc/hosts.deny` file.

#### Rationale

The `/etc/hosts.allow` file supports access control by IP and helps ensure that only authorized systems can connect to the system.

#### Audit

Run the following command and verify the contents of the `/etc/hosts.allow` file:

```
# cat /etc/hosts.allow
```

#### Remediation

Run the following command to create `/etc/hosts.allow`:

```
# echo "ALL: <net>/<mask>, <net>/<mask>, ..." >/etc/hosts.allow
```

where each `<net>/<mask>` combination (for example, "192.168.1.0/255.255.255.0") represents one network block in use by your organization that requires access to this system.

**Notes:**

Contents of the `/etc/hosts.allow` file will vary depending on your network configuration.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-3-3"></a>

### 3.3.3 Ensure /etc/hosts.deny is configured (Not Scored)

*PDF pages 219-219*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/hosts.deny` file specifies which IP addresses are **not** permitted to connect to the host. It is intended to be used in conjunction with the `/etc/hosts.allow` file.

#### Rationale

The `/etc/hosts.deny` file serves as a failsafe so that any host not specified in `/etc/hosts.allow` is denied access to the system.

#### Audit

Run the following command and verify the contents of the `/etc/hosts.deny` file:

```
# cat /etc/hosts.deny
ALL: ALL
```

#### Remediation

Run the following command to create `/etc/hosts.deny`:

```
# echo "ALL: ALL" >> /etc/hosts.deny
```

**Notes:**

Contents of the `/etc/hosts.deny` file may include additional options depending on your network configuration.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-3-4"></a>

### 3.3.4 Ensure permissions on /etc/hosts.allow are configured (Scored)

*PDF pages 220-220*

> **Derived for automation** (not CIS text): /etc/hosts.allow owner=root group=root; /etc/hosts.allow mode=644

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/hosts.allow` file contains networking information that is used by many applications and therefore must be readable for these applications to operate.

#### Rationale

It is critical to ensure that the `/etc/hosts.allow` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644`:

```
# stat /etc/hosts.allow
Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/hosts.allow`:

```
# chown root:root /etc/hosts.allow
# chmod 644 /etc/hosts.allow
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

<a id="rec-3-3-5"></a>

### 3.3.5 Ensure permissions on /etc/hosts.deny are configured (Scored)

*PDF pages 221-221*

> **Derived for automation** (not CIS text): /etc/hosts.deny owner=root group=root; /etc/hosts.deny mode=644

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `/etc/hosts.deny` file contains network information that is used by many system applications and therefore must be readable for these applications to operate.

#### Rationale

It is critical to ensure that the `/etc/hosts.deny` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` is `644` :

```
# stat /etc/hosts.deny

Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
```

#### Remediation

Run the following commands to set permissions on `/etc/hosts.deny` :

```
# chown root:root /etc/hosts.deny
# chmod 644 /etc/hosts.deny
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. |  |  |  |

## 3.4 Uncommon Network Protocols

The Linux kernel modules support several network protocols that are not commonly used. If these protocols are not needed, it is recommended that they be disabled in the kernel.

**Note:** This should not be considered a comprehensive list of uncommon network protocols, you may wish to consider additions to those listed here for your environment.

<a id="rec-3-4-1"></a>

### 3.4.1 Ensure DCCP is disabled (Scored)

*PDF pages 223-224*

> **Derived for automation** (not CIS text): kernel modules: dccp

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The Datagram Congestion Control Protocol (DCCP) is a transport layer protocol that supports streaming media and telephony. DCCP provides a way to gain access to congestion control, without having to do it at the application layer, but does not provide in-sequence delivery.

#### Rationale

If the protocol is not required, it is recommended that the drivers not be installed to reduce the potential attack surface.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v dccp

install /bin/true
```

```
# lsmod | grep dccp

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/dccp.conf` and add the following line:

```
install dccp /bin/true
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-3-4-2"></a>

### 3.4.2 Ensure SCTP is disabled (Scored)

*PDF pages 225-226*

> **Derived for automation** (not CIS text): kernel modules: sctp

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The Stream Control Transmission Protocol (SCTP) is a transport layer protocol used to support message oriented communication, with several streams of messages in one connection. It serves a similar function as TCP and UDP, incorporating features of both. It is message-oriented like UDP, and ensures reliable in-sequence transport of messages with congestion control like TCP.

#### Rationale

If the protocol is not being used, it is recommended that kernel module not be loaded, disabling the service to reduce the potential attack surface.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v sctp

install /bin/true
```

```
# lsmod | grep sctp

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/sctp.conf` and add the following line:

```
install sctp /bin/true
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-3-4-3"></a>

### 3.4.3 Ensure RDS is disabled (Scored)

*PDF pages 227-227*

> **Derived for automation** (not CIS text): kernel modules: rds

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The Reliable Datagram Sockets (RDS) protocol is a transport layer protocol designed to provide low-latency, high-bandwidth communications between cluster nodes. It was developed by the Oracle Corporation.

#### Rationale

If the protocol is not being used, it is recommended that kernel module not be loaded, disabling the service to reduce the potential attack surface.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v rds

install /bin/true
```

```
# lsmod | grep rds

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/rds.conf` and add the following line:

```
install rds /bin/true
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-3-4-4"></a>

### 3.4.4 Ensure TIPC is disabled (Scored)

*PDF pages 228-228*

> **Derived for automation** (not CIS text): kernel modules: tipc

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

The Transparent Inter-Process Communication (TIPC) protocol is designed to provide communication between cluster nodes.

#### Rationale

If the protocol is not being used, it is recommended that kernel module not be loaded, disabling the service to reduce the potential attack surface.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v tipc

install /bin/true
```

```
# lsmod | grep tipc

<No output>
```

#### Remediation

Edit or create a file in the `/etc/modprobe.d/` directory ending in .conf Example: `vi /etc/modprobe.d/tipc.conf` and add the following line:

```
install tipc /bin/true
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

## 3.5 Firewall Configuration

A Host based firewall Provides defense against external and internal threats by refusing unauthorized connections, to stop intrusion and provide a strong method of access control policy.

this section is intended only to ensure the resulting firewall rules are in place, not how they are configured

## 3.5.1 Ensure Firewall software is installed

In order to configure Firewall protection for you system, a Firewall software package needs to be installed

<a id="rec-3-5-1-1"></a>

### 3.5.1.1 Ensure a Firewall package is installed (Scored)

*PDF pages 231-232*

> **Derived for automation** (not CIS text): packages query: ufw nftables iptables; packages install: ufw nftables iptables

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

A Firewall package should be selected. Most firewall configuration utilities operate as a front end to nftables or iptables.

#### Rationale

A Firewall package is required for firewall management and configuration.

#### Audit

Run **one** of the following commands to verify that a Firewall package is installed that follows local site policy: To verify that `Uncomplicated Firewall` (`UFW`) is installed, run the following command:

```
# dpkg -s ufw | grep -i status

Status: install ok installed
```

To verify that `nftables` is installed, run the following command:

```
# dpkg -s nftables | grep -i status

Status: install ok installed
```

To verify that `iptables` is installed, run the following command:

```
# dpkg -s iptables | grep -i status

Status: install ok installed
```

#### Remediation

Run **one** of the following commands to install the Firewall package that follows local site policy: To install `UFW`, run the following command:

```
# apt install ufw
```

To install `nftables`, run the following command:

```
# apt install nftables
```

To install `iptables`, run the following command:

```
# apt install iptables
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

## 3.5.2 Configure UncomplicatedFirewall

UncomplicatedFirewall (ufw) is a frontend for iptables. ufw provides a framework for managing netfilter, as well as a command-line interface for manipulating the firewall.

<a id="rec-3-5-2-1"></a>

### 3.5.2.1 Ensure ufw service is enabled (Scored)

*PDF pages 234-235*

> **Derived for automation** (not CIS text): systemctl is-enabled: ufw

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

UncomplicatedFirewall (ufw) is a frontend for iptables. ufw provides a framework for managing netfilter, as well as a command-line and available graphical user interface for manipulating the firewall.

Ensure that the ufw service is enabled to protect your system.

#### Rationale

The ufw service must be enabled and running in order for ufw to protect the system

#### Impact

Changing firewall settings while connected over network can result in being locked out of the system.

#### Audit

Run the following command to verify that ufw is enabled:

```
# systemctl is-enabled ufw

enabled
```

Run the following command to verify that ufw is running:

```
# ufw status | grep Status

Status: active
```

#### Remediation

Run the following command to enable ufw:

```
# ufw enable
```

#### References

1. http://manpages.ubuntu.com/manpages/precise/en/man8/ufw.8.html

**Notes:**

When running ufw enable or starting ufw via its initscript, ufw will flush its chains. This is required so ufw can maintain a consistent state, but it may drop existing connections (eg ssh). ufw does support adding rules before enabling the firewall.

Run the following command before running `ufw enable`.

```
# ufw allow proto tcp from any to any port 22
```

The rules will still be flushed, but the ssh port will be open after enabling the firewall. Please note that once ufw is 'enabled', ufw will not flush the chains when adding or removing rules (but will when modifying a rule or changing the default policy).

**By default, ufw will prompt when enabling the firewall while running under ssh. This** **can be disabled by using** `ufw --force enable`**.**

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-2-2"></a>

### 3.5.2.2 Ensure default deny firewall policy (Scored)

*PDF pages 236-236*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

A default deny policy on connections ensures that any unconfigured network usage will be rejected.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to white list acceptable usage than to black list unacceptable usage.

#### Audit

Run the following command and verify that the default policy for **incoming** , **outgoing** , and **routed** directions is **deny** or **reject**:

```
# ufw status verbose
```

#### Remediation

Run the following commands to implement a default deny policy:

```
# ufw default deny incoming
```

```
# ufw default deny outgoing
```

```
# ufw default deny routed
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-2-3"></a>

### 3.5.2.3 Ensure loopback traffic is configured (Scored)

*PDF pages 237-238*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (127.0.0.0/8 for IPv4 and ::1/128 for IPv6).

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network (127.0.0.0/8 for IPv4 and ::1/128 for IPv6) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following commands and verify output includes the listed rules in order:

```
# ufw status verbose
```

```
To                         Action      From
--                         ------      ----
Anywhere on lo             ALLOW IN    Anywhere
Anywhere                   DENY IN     127.0.0.0/8
Anywhere (v6) on lo        ALLOW IN    Anywhere (v6)
Anywhere (v6)              DENY IN     ::1

Anywhere                   ALLOW OUT   Anywhere on lo
Anywhere (v6)              ALLOW OUT   Anywhere (v6) on lo
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# ufw allow in on lo
```

```
# ufw deny in from 127.0.0.0/8
```

```
# ufw deny in from ::1
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-2-4"></a>

### 3.5.2.4 Ensure outbound connections are configured (Not Scored)

*PDF pages 239-240*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound connections.

#### Rationale

If rules are not in place for new outbound connections all packets will be dropped by the default policy preventing network usage.

#### Impact

**To enable connection to patch repositories, the following outbound needs to be** **enabled:**

 DNS port (53) `ufw allow out to any port 53`  HTTP port (80) `ufw allow out to any port 80`  HTTPS port (443) `ufw allow out to any port 443`

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system. Unlike iptables, when a new outbound rule is added, ufw automatically takes care of associated established connections, so no rules for the latter kind are required.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-2-5"></a>

### 3.5.2.5 Ensure firewall rules exist for all open ports (Not Scored)

*PDF pages 241-243*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Any ports that have been opened on non-loopback addresses need firewall rules to govern traffic.

#### Rationale

Without a firewall rule configured for open ports default firewall policy will drop all packets to these ports.

#### Audit

Run the following command to determine open ports:

```
# ss -4tuln
```

```
Netid                State                  Recv-Q                 Send-Q Local Address:Port                                   Peer Address:Port udp                  UNCONN                 0                      0 127.0.0.53%lo:53                                          0.0.0.0:* udp                  UNCONN                 0                      0 10.105.106.117%enp1s0:68                                          0.0.0.0:* tcp                  LISTEN                 0                      128 127.0.0.53%lo:53                                          0.0.0.0:* tcp                  LISTEN                 0                      128 0.0.0.0:22                                          0.0.0.0:*
```

Run the following command to determine firewall rules:

```
# ufw status
```

```
Status: active

     To                         Action      From
     --                         ------      ----
[ 1] Anywhere on lo             ALLOW IN    Anywhere
[ 2] Anywhere                   ALLOW OUT   Anywhere on lo             (out) [ 3] Anywhere                   DENY IN     127.0.0.0/8
[ 4] 22/tcp                     ALLOW IN    Anywhere
[ 5] Anywhere                   ALLOW OUT   Anywhere on enp1s0         (out) [ 6] Anywhere                   ALLOW OUT   Anywhere on all            (out) [ 7] Anywhere (v6) on lo        ALLOW IN    Anywhere (v6)
[ 8] Anywhere (v6)              ALLOW OUT   Anywhere (v6) on lo        (out) [ 9] Anywhere (v6)              DENY IN     ::1
[10] 22/tcp (v6)                ALLOW IN    Anywhere (v6)
[11] Anywhere (v6)              ALLOW OUT   Anywhere (v6) on all       (out)
```

Verify all open ports listening on non-localhost addresses have at least one firewall rule. Lines identified by indexes 4 and 10 are firewall rules for new connections on tcp port 22.

#### Remediation

For each port identified in the audit which does not have a firewall rule establish a proper rule for accepting inbound connections:

```
# ufw allow in <port>/<tcp or udp protocol>
```

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

The remediation command opens up the port to traffic from all sources. Consult ufw documentation and set any restrictions in compliance with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

## 3.5.3 Configure nftables

nftables is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames and is the successor to iptables. The biggest change with the successor nftables is its simplicity. With iptables, we have to configure every single rule and use the syntax which can be compared with normal commands. With nftables, the simpler syntax, much like BPF (Berkely Packet Filter) means shorter lines and less repetition. Support for nftables should also be compiled into the kernel, together with the related nftables modules. Please ensure that your kernel supports nf_tables before choosing this option.

Note: This section broadly assumes starting with an empty nftables firewall ruleset (established by flushing the rules with nft flush ruleset). Remediation steps included onlyaffect the live system, you will also need to configure your default firewall configuration to apply on boot. Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

The following will implement the firewall rules of this section and open ICMP, IGMP, and port 22(ssh) from anywhere. Opening the ports for ICMP, IGMP, and port 22(ssh) needs to be updated in accordence with local site policy. Allow port 22(ssh) needs to be updated to only allow systems requiring ssh connectivity to connect, as per site policy.

Save the script bellow as `/etc/nftables/nftables.rules`

```
#!/sbin/nft -f
```

```
# This nftables.rules config should be saved as /etc/nftables/nftables.rules
```

```
# flush nftables rulesset
```

```
flush ruleset
```

```
# Load nftables ruleset
```

```
# nftables config with inet table named filter
```

```
table inet filter {
```

```
        # Base chain for input hook named input (Filters inbound network packets)
```

```
        chain input {
```

```
                type filter hook input priority 0; policy drop;
```

```
                # Ensure loopback traffic is configured
```

```
                iif "lo" accept
```

```
                ip saddr 127.0.0.0/8 counter packets 0 bytes 0 drop
```

```
                ip6 saddr ::1 counter packets 0 bytes 0 drop
```

```
                # Ensure established connections are configured
```

```
                ip protocol tcp ct state established accept
```

```
                ip protocol udp ct state established accept
```

```
                ip protocol icmp ct state established accept
```

```
                # Accept port 22(SSH) traffic from anywhere
```

```
                tcp dport ssh accept
```

```
                # Accept ICMP and IGMP from anywhere
```

```
                icmpv6 type { destination-unreachable, packet-too-big, time-exceeded, parameter-problem, mld-listener-query, mld-listener-report, mld-listener-done, nd-
```

```
router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert, ind-neighbor-solicit, ind-neighbor-advert, mld2-listener-report } accept
```

```
                icmp type { destination-unreachable, router-advertisement, router-solicitation, time-exceeded, parameter-problem } accept
```

```
                ip protocol igmp accept
        }
```

```
        # Base chain for hook forward named forward (Filters forwarded network packets)
```

```
        chain forward {
```

```
                type filter hook forward priority 0; policy drop;
```

```
        }
```

```
        # Base chain for hook output named output (Filters outbount network packets)
```

```
        chain output {
```

```
                type filter hook output priority 0; policy drop;
```

```
                # Ensure outbound and established connections are configured
```

```
                ip protocol tcp ct state established,related,new accept
```

```
                ip protocol udp ct state established,related,new accept
```

```
                ip protocol icmp ct state established,related,new accept
```

```
        }
```

```
}
```

Run the following command to load the file into nftables

```
# nft -f /etc/nftables/nftables.rules
```

All changes in the nftables subsections are temporary.

To make these changes permanent:

Run the following command to create the nftables.rules file

```
nft list ruleset > /etc/nftables/nftables.rules
```

Add the following line to `/etc/sysconfig/nftables.conf`

```
include "/etc/nftables/nftables.rules"
```

<a id="rec-3-5-3-1"></a>

### 3.5.3.1 Ensure iptables are flushed (Not Scored)

*PDF pages 247-248*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

nftables is a replacement for iptables, ip6tables, ebtables and arptables

#### Rationale

It is possible to mix iptables and nftables. However, this increases complexity and also the chance to introduce errors. For simplicity flush out all iptables rules, and ensure it is not loaded

#### Audit

Run the following commands to ensure no iptables rules exist For iptables:

```
# iptables -L
```

No rules shoulb be returned For ip6tables:

```
# ip6tables -L
```

No rules should be returned

#### Remediation

Run the following commands to flush iptables: For iptables:

```
# iptables -F
```

For ip6tables

```
# ip6tables -F
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-3-2"></a>

### 3.5.3.2 Ensure a table exists (Scored)

*PDF pages 249-250*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Tables hold chains. Each table only has one address family and only applies to packets of this family. Tables can have one of five families.

#### Rationale

nftables doesn't have any default tables. Without a table being build, nftables will not filter network traffic.

#### Impact

Adding rules to a running nftables can cause loss of connectivity to the system

#### Audit

Run the following command to verify that a nftables table exists:

```
# nft list tables
```

Return should include a list of nftables: example:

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-3-3"></a>

### 3.5.3.3 Ensure base chains exist (Scored)

*PDF pages 251-252*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Chains are containers for rules. They exist in two kinds, base chains and regular chains. A base chain is an entry point for packets from the networking stack, a regular chain may be used as jump target and is used for better rule organization.

#### Rationale

If a base chain doesn't exist with a hook for input, forward, and delete, packets that would flow through those chains will not be touched by nftables.

#### Impact

if configuring nftables over ssh, `creating` a `base chain` with a policy of `drop` will cause loss of connectivity.

Ensure that a rule allowing ssh has been added to the base chain prior to setting the base chain's policy to drop

#### Audit

Run the following commands and verify that base chains exist for `INPUT`, `FORWARD`, and `OUTPUT`.

```
# nft list ruleset | grep 'hook input'

type filter hook input priority 0;
```

```
# nft list ruleset | grep 'hook forward'

type filter hook forward priority 0;
```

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

# nft create chain inet filter output { type filter hook output priority 0 \;
}
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-3-4"></a>

### 3.5.3.4 Ensure loopback traffic is configured (Scored)

*PDF pages 253-254*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network

#### Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.

#### Audit

Run the following commands to verify that the loopback interface is configured:

```
# nft list ruleset | awk '/hook input/,/}/' | grep 'iif "lo" accept'

iif "lo" accept
```

```
# nft list ruleset | awk '/hook input/,/}/' | grep 'ip sddr'

ip saddr 127.0.0.0/8 counter packets 0 bytes 0 drop
```

```
# nft list ruleset | awk '/hook input/,/}/' | grep 'ip6 saddr'

ip6 saddr ::1 counter packets 0 bytes 0 drop
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# nft add rule inet filter input iif lo accept
```

```
# nft create rule inet filter input ip saddr 127.0.0.0/8 counter drop
```

```
# nft add rule inet filter input ip6 saddr ::1 counter drop
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-3-5"></a>

### 3.5.3.5 Ensure outbound and established connections are configured (Not Scored)

*PDF pages 255-256*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound, and established connections

#### Rationale

If rules are not in place for new outbound, and established connections all packets will be dropped by the default policy preventing network usage.

#### Audit

Run the following commands and verify all rules for established incoming connections match site policy: site policy:

```
# nft list ruleset | awk '/hook input/,/}/' | grep -E 'ip protocol (tcp|udp|icmp) ct state'
```

Output should be similar to:

```
ip protocol tcp ct state established accept
ip protocol udp ct state established accept
ip protocol icmp ct state established accept
```

Run the folllowing command and verify all rules for new and established outbound connections match site policy

```
# nft list ruleset | awk '/hook output/,/}/' | grep -E 'ip protocol (tcp|udp|icmp) ct state'
```

Output should be similar to:

```
ip protocol tcp ct state established,related,new accept
ip protocol udp ct state established,related,new accept
ip protocol icmp ct state established,related,new accept
```

#### Remediation

Configure nftables in accordance with site policy. The following commands will implement a policy to allow all outbound connections and all established connections:

```
# nft add rule inet filter input ip protocol tcp ct state established accept

# nft add rule inet filter input ip protocol udp ct state established accept

# nft add rule inet filter input ip protocol icmp ct state established accept

# nft add rule inet filter output ip protocol tcp ct state new,related,established accept

# nft add rule inet filter output ip protocol udp ct state new,related,established accept

# nft add rule inet filter output ip protocol icmp ct state new,related,established accept
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-3-6"></a>

### 3.5.3.6 Ensure default deny firewall policy (Scored)

*PDF pages 257-258*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Base chain policy is the default verdict that will be applied to packets reaching the end of the chain.

#### Rationale

There are two policies: accept (Default) and drop. If the policy is set to `accept`, the firewall will accept any packet that is not configured to be denied and the packet will continue transversing the network stack.

It is easier to white list acceptable usage than to black list unacceptable usage.

#### Impact

if configuring nftables over ssh, creating a base chain with a policy of drop will cause loss of connectivity.

Ensure that a rule allowing ssh has been added to the base chain prior to setting the base chain's policy to drop

#### Audit

Run the following commands and verify that base chains contain a policy of `DROP`.

```
# nft list ruleset | grep 'hook input'

type filter hook input priority 0; policy drop;
```

```
# nft list ruleset | grep 'hook forward'

type filter hook forward priority 0; policy drop;
```

```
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

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-3-7"></a>

### 3.5.3.7 Ensure nftables service is enabled (Scored)

*PDF pages 259-259*

> **Derived for automation** (not CIS text): systemctl is-enabled: nftables; systemctl enable: nftables

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The nftables service allows for the loading of nftables rulesets during boot, or starting on the nftables service

#### Rationale

The nftables service restores the nftables rules from the rules files referenced in the `/etc/sysconfig/nftables.conf` file durring boot or the starting of the nftables service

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-3-8"></a>

### 3.5.3.8 Ensure nftables rules are permanent (Scored)

*PDF pages 260-262*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

nftables is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames.

The nftables service reads the `/etc/sysconfig/nftables.conf` file for a nftables file or files to include in the nftables ruleset.

A nftables ruleset containing the input, forward, and output base chains allow network traffic to be filtered.

#### Rationale

Changes made to nftables ruleset only affect the live system, you will also need to configure the nftables ruleset to apply on boot

#### Audit

Run the following commands to verify that input, forward, and output base chains are configured to be applied to a nftables ruleset on boot: Run the following command to verify the input base chain:

```
# awk '/hook input/,/}/' $(awk '$1 ~ /^\s*include/ { gsub("\"","",$2);print $2 }' /etc/sysconfig/nftables.conf)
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
                ip protocol icmp ct state established accept

                # Accept port 22(SSH) traffic from anywhere
                tcp dport ssh accept

                # Accept ICMP and IGMP from anywhere
                icmpv6 type { destination-unreachable, packet-too-big, time-exceeded, parameter-problem, mld-listener-query, mld-listener-report, mld-listener-done, nd-router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert, ind-neighbor-solicit, ind-neighbor-advert, mld2-listener-report } accept
```

Note: Review the input base chain to ensure that it follows local site policy Run the following command to verify the forward base chain:

```
# awk '/hook forward/,/}/' $(awk '$1 ~ /^\s*include/ { gsub("\"","",$2);print $2 }' /etc/sysconfig/nftables.conf)
```

Output should be similar to:

```
        # Base chain for hook forward named forward (Filters forwarded network packets)
        chain forward {
                type filter hook forward priority 0; policy drop;
        }
```

Note: Review the forward base chain to ensure that it follows local site policy.

Run the following command to verify the forward base chain:

```
# awk '/hook output/,/}/' $(awk '$1 ~ /^\s*include/ { gsub("\"","",$2);print $2 }' /etc/sysconfig/nftables.conf)
```

Output should be similar to:

```
        # Base chain for hook output named output (Filters outbound network packets)
        chain output {
                type filter hook output priority 0; policy drop;
                # Ensure outbound and established connections are configured
                ip protocol tcp ct state established,related,new accept
                ip protocol tcp ct state established,related,new accept
                ip protocol udp ct state established,related,new accept
                ip protocol icmp ct state established,related,new accept
        }
```

Note: Review the output base chain to ensure that it follows local site policy.

#### Remediation

Edit the `/etc/sysconfig/nftables.conf` file and un-comment or add a line with `include` `<Absolute path to nftables rules file>` for each nftables file you want included in the nftables ruleset on boot example:

```
# vi /etc/sysconfig/nftables.conf
```

Add the line:

```
include "/etc/nftables/nftables.rules"
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

## 3.5.4 Configure iptables

IPtables is an application that allows a system administrator to configure the IPv4 and IPv6 tables, chains and rules provided by the Linux kernel firewall. While several methods of configuration exist this section is intended only to ensure the resulting IPtables rules are in place, not how they are configured. If IPv6 is in use in your environment, similar settings should be applied to the IP6tables as well.

## 3.5.4.1 Configure IPv4 iptables

Iptables is used to set up, maintain, and inspect the tables of IP packet filter rules in the Linux kernel. Several different tables may be defined. Each table contains a number of built-in chains and may also contain user-defined chains.

Each chain is a list of rules which can match a set of packets. Each rule specifies what to do with a packet that matches. This is called a 'target', which may be a jump to a user-defined chain in the same table.

Note: This section broadly assumes starting with an empty IPtables firewall ruleset (established by flushing the rules with iptables -F). Remediation steps included only affect the live system, you will also need to configure your default firewall configuration to apply on boot. Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot. The following script will implement the firewall rules of this section and open port 22(ssh) from anywhere:

```
#!/bin/bash
```

```
# Flush IPtables rules
```

```
iptables -F
```

```
# Ensure default deny firewall policy
```

```
iptables -P INPUT DROP
```

```
iptables -P OUTPUT DROP
```

```
iptables -P FORWARD DROP
```

```
# Ensure loopback traffic is configured
```

```
iptables -A INPUT -i lo -j ACCEPT
```

```
iptables -A OUTPUT -o lo -j ACCEPT
```

```
iptables -A INPUT -s 127.0.0.0/8 -j DROP
```

```
# Ensure outbound and established connections are configured
```

```
iptables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT
```

```
iptables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT
```

```
iptables -A OUTPUT -p icmp -m state --state NEW,ESTABLISHED -j ACCEPT
```

```
iptables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
```

```
iptables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
```

```
iptables -A INPUT -p icmp -m state --state ESTABLISHED -j ACCEPT
```

```
# Open inbound ssh(tcp port 22) connections
```

```
iptables -A INPUT -p tcp --dport 22 -m state --state NEW -j ACCEPT
```

<a id="rec-3-5-4-1-1"></a>

### 3.5.4.1.1 Ensure default deny firewall policy (Scored)

*PDF pages 266-267*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

A default deny all policy on connections ensures that any unconfigured network usage will be rejected.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to white list acceptable usage than to black list unacceptable usage.

#### Audit

Run the following command and verify that the policy for the `INPUT` , `OUTPUT` , and `FORWARD` chains is `DROP` or `REJECT` :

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

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-4-1-2"></a>

### 3.5.4.1.2 Ensure loopback traffic is configured (Scored)

*PDF pages 268-269*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-4-1-3"></a>

### 3.5.4.1.3 Ensure outbound and established connections are configured (Not Scored)

*PDF pages 270-271*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-4-1-4"></a>

### 3.5.4.1.4 Ensure firewall rules exist for all open ports (Scored)

*PDF pages 272-273*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Any ports that have been opened on non-loopback addresses need firewall rules to govern traffic.

#### Rationale

Without a firewall rule configured for open ports default firewall policy will drop all packets to these ports.

#### Audit

Run the following command to determine open ports:

```
# ss -4tuln

Netid  State      Recv-Q Send-Q    Local Address:Port                   Peer Address:Port
udp    UNCONN     0      0                     *:68 *:*
udp    UNCONN     0      0                     *:123 *:*
tcp    LISTEN     0      128                   *:22 *:*
```

Run the following command to determine firewall rules:

```
# iptables -L INPUT -v -n
Chain INPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source destination
    0     0 ACCEPT     all  --  lo     *       0.0.0.0/0            0.0.0.0/0
    0     0 DROP       all  --  *      *       127.0.0.0/8          0.0.0.0/0
    0     0 ACCEPT     tcp  --  *      *       0.0.0.0/0            0.0.0.0/0 tcp dpt:22 state NEW
```

Verify all open ports listening on non-localhost addresses have at least one firewall rule. The last line identified by the "tcp dpt:22 state NEW" identifies it as a firewall rule for new connections on tcp port 22.

#### Remediation

For each port identified in the audit which does not have a firewall rule establish a proper rule for accepting inbound connections:

```
# iptables -A INPUT -p <protocol> --dport <port> -m state --state NEW -j ACCEPT
```

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

The remediation command opens up the port to traffic from all sources. Consult iptables documentation and set any restrictions in compliance with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

## 3.5.4.2 Configure IPv6 ip6tables

Ip6tables is used to set up, maintain, and inspect the tables of IPv6 packet filter rules in the Linux kernel. Several different tables may be defined. Each table contains a number of built-in chains and may also contain user-defined chains. Each chain is a list of rules which can match a set of packets. Each rule specifies what to do with a packet that matches. This is called a `target', which may be a jump to a user-defined chain in the same table.

If IPv6 in enabled on the system, the ip6tables should be configured.

Note: This section broadly assumes starting with an empty ip6tables firewall ruleset (established by flushing the rules with ip6tables -F). Remediation steps included only affect the live system, you will also need to configure your default firewall configuration to apply on boot. Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot. The following script will implement the firewall rules of this section and open port 22(ssh) from anywhere:

```
#!/bin/bash
```

```
# Flush ip6tables rules
```

```
ip6tables -F
```

```
# Ensure default deny firewall policy
```

```
ip6tables -P INPUT DROP
```

```
ip6tables -P OUTPUT DROP
```

```
ip6tables -P FORWARD DROP
```

```
# Ensure loopback traffic is configured
```

```
ip6tables -A INPUT -i lo -j ACCEPT
```

```
ip6tables -A OUTPUT -o lo -j ACCEPT
```

```
ip6tables -A INPUT -s ::1 -j DROP
```

```
# Ensure outbound and established connections are configured
```

```
ip6tables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT
```

```
ip6tables -A OUTPUT -p udp -m state --state NEW,ESTABLISHED -j ACCEPT
```

```
ip6tables -A OUTPUT -p icmp -m state --state NEW,ESTABLISHED -j ACCEPT
```

```
ip6tables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT
```

```
ip6tables -A INPUT -p udp -m state --state ESTABLISHED -j ACCEPT
```

```
ip6tables -A INPUT -p icmp -m state --state ESTABLISHED -j ACCEPT
```

```
# Open inbound ssh(tcp port 22) connections
```

```
ip6tables -A INPUT -p tcp --dport 22 -m state --state NEW -j ACCEPT
```

<a id="rec-3-5-4-2-1"></a>

### 3.5.4.2.1 Ensure IPv6 default deny firewall policy (Scored)

*PDF pages 276-277*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

A default deny all policy on connections ensures that any unconfigured network usage will be rejected.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to white list acceptable usage than to black list unacceptable usage.

#### Audit

Run the following command and verify that the policy for the INPUT, OUTPUT, and FORWARD chains is DROP or REJECT:

```
# ip6tables -L
Chain INPUT (policy DROP)
Chain FORWARD (policy DROP)
Chain OUTPUT (policy DROP)
```

OR If IPv6 is disabled: Run the following command and verify that no lines are returned.

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v ipv6.disable=1
```

OR

```
# grep "^\s*linux" /boot/grub/grub.cfg | grep -v ipv6.disable=1
```

#### Remediation

Run the following commands to implement a default DROP policy:

```
# ip6tables -P INPUT DROP
# ip6tables -P OUTPUT DROP
# ip6tables -P FORWARD DROP
```

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-4-2-2"></a>

### 3.5.4.2.2 Ensure IPv6 loopback traffic is configured (Scored)

*PDF pages 278-280*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

OR If IPv6 is disabled: Run the following command and verify that no lines are returned.

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v ipv6.disable=1
```

OR

```
# grep "^\s*linux" /boot/grub/grub.cfg | grep -v ipv6.disable=1
```

#### Remediation

Run the following commands to implement the loopback rules:

```
# ip6tables -A INPUT -i lo -j ACCEPT
# ip6tables -A OUTPUT -o lo -j ACCEPT
# ip6tables -A INPUT -s ::1 -j DROP
```

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-4-2-3"></a>

### 3.5.4.2.3 Ensure IPv6 outbound and established connections are configured (Not Scored)

*PDF pages 281-282*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Configure the firewall rules for new outbound, and established IPv6 connections.

#### Rationale

If rules are not in place for new outbound, and established connections all packets will be dropped by the default policy preventing network usage.

#### Audit

Run the following command and verify all rules for new outbound, and established connections match site policy:

```
# ip6tables -L -v -n
```

OR If IPv6 is disabled: Run the following command and verify that no lines are returned.

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v ipv6.disable=1
```

OR

```
# grep "^\s*linux" /boot/grub/grub.cfg | grep -v ipv6.disable=1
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

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-5-4-2-4"></a>

### 3.5.4.2.4 Ensure IPv6 firewall rules exist for all open ports (Not Scored)

*PDF pages 283-285*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Any ports that have been opened on non-loopback addresses need firewall rules to govern traffic.

#### Rationale

Without a firewall rule configured for open ports default firewall policy will drop all packets to these ports.

#### Audit

Run the following command to determine open ports:

```
# ss -6tuln

Netid  State      Recv-Q Send-Q    Local Address:Port                   Peer Address:Port
udp    UNCONN     0      0                   ::1:123 :::*
udp    UNCONN     0      0                    :::123 :::*
tcp    LISTEN     0      128                  :::22 :::*
tcp    LISTEN     0      20                  ::1:25 :::*
```

Run the following command to determine firewall rules:

```
# ip6tables -L INPUT -v -n

Chain INPUT (policy DROP 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source destination
    0     0 ACCEPT     all      lo     *       ::/0                 ::/0
    0     0 DROP       all      *      *       ::1                  ::/0
    0     0 ACCEPT     tcp      *      *       ::/0                 ::/0 tcp dpt:22 state NEW
```

Verify all open ports listening on non-localhost addresses have at least one firewall rule. The last line identified by the "tcp dpt:22 state NEW" identifies it as a firewall rule for new connections on tcp port 22. OR If IPv6 is disabled: Run the following command and verify that no lines are returned.

```
# grep "^\s*linux" /boot/grub2/grub.cfg | grep -v ipv6.disable=1
```

OR

```
# grep "^\s*linux" /boot/grub/grub.cfg | grep -v ipv6.disable=1
```

#### Remediation

For each port identified in the audit which does not have a firewall rule establish a proper rule for accepting inbound connections:

```
# ip6tables -A INPUT -p <protocol> --dport <port> -m state --state NEW -j ACCEPT
```

**Notes:**

Changing firewall settings while connected over network can result in being locked out of the system.

Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.

The remediation command opens up the port to traffic from all sources. Consult iptables documentation and set any restrictions in compliance with site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |

<a id="rec-3-6"></a>

### 3.6 Ensure wireless interfaces are disabled (Scored)

*PDF pages 286-287*

#### Profile Applicability

  Level 1 - Server

  Level 2 - Workstation

#### Description

Wireless networking is used when wired networks are unavailable. Ubuntu contains a wireless tool kit to allow system administrators to configure and use wireless networks.

#### Rationale

If wireless is not to be used, wireless devices can be disabled to reduce the potential attack surface.

#### Impact

Many if not all laptop workstations and some desktop workstations will connect via wireless requiring these interfaces be enabled.

#### Audit

Run the following command to verify no wireless interfaces are active on the system:

```
#  nmcli radio all
```

Output should be similar to:

```
WIFI-HW  WIFI      WWAN-HW  WWAN
enabled  disabled  enabled  disabled
```

#### Remediation

Run the following command to disable any wireless interfaces:

```
# nmcli radio all off
```

Disable any wireless interfaces in your network configuration.less interfaces in your network configuration.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 15.4 Disable Wireless Access on Devices if Not Required<br>Disable wireless access on devices that do not have a business purpose for wireless access. |  |  |  |
| v7 | 15.5 Limit Wireless Access on Client Devices<br>Configure wireless access on client machines that do have an essential wireless business purpose, to allow access only to authorized wireless networks and to restrict access to other wireless networks. |  |  |  |

<a id="rec-3-7"></a>

### 3.7 Disable IPv6 (Not Scored)

*PDF pages 288-289*

#### Profile Applicability

  Level 2 - Server

  Level 2 - Workstation

#### Description

Although IPv6 has many advantages over IPv4, not all organizations have IPv6 or dual stack configurations implemented.

#### Rationale

If IPv6 or dual stack is not to be used, it is recommended that IPv6 be disabled to reduce the attack surface of the system.

#### Audit

Depending or your distribution, run the appropriate following command and verify no lines should be returned.

```
# grep "^\s*linux" /boot/grub/grub.cfg | grep -v "ipv6.disable=1"
```

#### Remediation

Edit `/etc/default/grub` and add `ipv6.disable=1` to the `GRUB_CMDLINE_LINUX` parameters:

```
GRUB_CMDLINE_LINUX="ipv6.disable=1"
```

Run the following command to update the `grub2` configuration:

```
# update-grub
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v6 | 3 Secure Configurations for Hardware and Software on Mobile Devices, Laptops,<br>Workstations, and Servers Secure Configurations for Hardware and Software on Mobile Devices, Laptops, Workstations, and Servers |  |  |  |
| v6 | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |
| v6 | 11 Secure Configurations for Network Devices such as Firewalls, Routers and switches<br>Secure Configurations for Network Devices such as Firewalls, Routers and switches |  |  |  |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. |  |  |  |
