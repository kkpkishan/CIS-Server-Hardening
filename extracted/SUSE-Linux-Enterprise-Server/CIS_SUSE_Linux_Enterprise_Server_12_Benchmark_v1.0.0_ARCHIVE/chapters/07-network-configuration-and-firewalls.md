# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 7 Network Configuration and Firewalls

This section provides guidance for secure network and firewall configuration.

## 7.1 Modify Network Parameters (Host Only)

The following network parameters determine if the system is to act as a host only. A system is considered host only if the system has a single interface, or has multiple interfaces but will not be configured as a router.

<a id="rec-7-1-1"></a>

### 7.1.1 Disable IP Forwarding (Scored)

*PDF pages 62-62*

> **Derived for automation** (not CIS text): sysctl net.ipv4.ip_forward=0 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

The `net.ipv4.ip_forward` flag is used to tell the server whether it can forward packets or not. If the server is not to be used as a router, set the flag to 0.

#### Rationale

Setting the flag to 0 ensures that a server with multiple interfaces (for example, a hard proxy), will never be able to forward packets, and therefore, never serve as a router.

#### Audit

Perform the following to determine if `net.ipv4.ip_forward` is enabled on the system.

```
# /sbin/sysctl net.ipv4.ip_forward
net.ipv4.ip_forward = 0
```

#### Remediation

Set the `net.ipv4.ip_forward parameter` to `0` in `/etc/sysctl.conf`:

```
net.ipv4.ip_forward=0
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.ip_forward=0
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-1-2"></a>

### 7.1.2 Disable Send Packet Redirects (Scored)

*PDF pages 62-63*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.send_redirects=0 net.ipv4.conf.default.send_redirects=0 net.ipv4.default.all.send_redirects=0 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

ICMP Redirects are used to send routing information to other hosts. As a host itself does not act as a router (in a host only configuration), there is no need to send redirects.

#### Rationale

An attacker could use a compromised host to send invalid ICMP redirects to other router devices in an attempt to corrupt routing and have users access a system set up by the attacker as opposed to a valid system.

#### Audit

Perform the following to determine if send packet redirects is disabled.

```
# /sbin/sysctl net.ipv4.conf.all.send_redirects
net.ipv4.conf.all.send_redirects = 0
# /sbin/sysctl net.ipv4.conf.default.send_redirects net.ipv4.conf.default.send_redirects = 0
```

#### Remediation

Set the `net.ipv4.conf.all.send_redirects` and `net.ipv4.conf.default.send_redirects` parameters to `0` in `/etc/sysctl.conf`:

```
net.ipv4.conf.all.send_redirects=0
net.ipv4.conf.default.send_redirects=0
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.conf.all.send_redirects=0
# /sbin/sysctl -w net.ipv4.default.all.send_redirects=0
# /sbin/sysctl -w net.ipv4.route.flush=1
```

## 7.2 Modify Network Parameters (Host and Router)

The following network parameters determine if the system is to act as a router. A system acts as a router if it has at least two interfaces and is configured to perform routing functions.

<a id="rec-7-2-1"></a>

### 7.2.1 Disable Source Routed Packet Acceptance (Scored)

*PDF pages 64-65*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.accept_source_route=0 net.ipv4.conf.default.accept_source_route=0 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

In networking, source routing allows a sender to partially or fully specify the route packets take through a network. In contrast, non-source routed packets travel a path determined by routers in the network. In some cases, systems may not be routable or reachable from some locations (e.g. private addresses vs. Internet routable), and so source routed packets would need to be used.

#### Rationale

Setting `net.ipv4.conf.all.accept_source_route` and `net.ipv4.conf.default.accept_source_route` to 0 disables the system from accepting source routed packets. Assume this server was capable of routing packets to Internet routable addresses on one interface and private addresses on another interface. Assume that the private addresses were not routable to the Internet routable addresses and vice versa. Under normal routing circumstances, an attacker from the Internet routable addresses could not use the server as a way to reach the private address servers. If, however, source routed packets were allowed, they could be used to gain access to the private address systems as the route could be specified, rather than rely on routing protocols that did not allow this routing.

#### Audit

Perform the following to determine if accepting source routed packets is disabled.

```
# /sbin/sysctl net.ipv4.conf.all.accept_source_route net.ipv4.conf.all.accept_source_route = 0
# /sbin/sysctl net.ipv4.conf.default.accept_source_route net.ipv4.conf.default.accept_source_route = 0
```

#### Remediation

Set the `net.ipv4.conf.all.accept_source_route` and `net.ipv4.conf.default.accept_source_route` parameters to `0` in `/etc/sysctl.conf`:

```
net.ipv4.conf.all.accept_source_route=0 net.ipv4.conf.default.accept_source_route=0
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.conf.all.accept_source_route=0
# /sbin/sysctl -w net.ipv4.conf.default.accept_source_route=0
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-2-2"></a>

### 7.2.2 Disable ICMP Redirect Acceptance (Scored)

*PDF pages 65-66*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.accept_redirects=0 net.ipv4.conf.default.accept_redirects=0 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

ICMP redirect messages are packets that convey routing information and tell your host (acting as a router) to send packets via an alternate path. It is a way of allowing an outside routing device to update your system routing tables. By setting `net.ipv4.conf.all.accept_redirects` to 0, the system will not accept any ICMP redirect messages, and therefore, won't allow outsiders to update the system's routing tables.

#### Rationale

Attackers could use bogus ICMP redirect messages to maliciously alter the system routing tables and get them to send packets to incorrect networks and allow your system packets to be captured.

#### Audit

Perform the following to determine if ICMP redirect messages will be rejected.

```
# /sbin/sysctl net.ipv4.conf.all.accept_redirects
net.ipv4.conf.all.accept_redirects = 0
# /sbin/sysctl net.ipv4.conf.default.accept_redirects net.ipv4.conf.default.accept_redirects = 0
```

#### Remediation

Set the `net.ipv4.conf.all.accept_redirects` and `net.ipv4.conf.default.accept_redirects` parameters to `0` in `/etc/sysctl.conf`:

```
net.ipv4.conf.all.accept_redirects=0
net.ipv4.conf.default.accept_redirects=0
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.conf.all.accept_redirects=0
# /sbin/sysctl -w net.ipv4.conf.default.accept_redirects=0
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-2-3"></a>

### 7.2.3 Disable Secure ICMP Redirect Acceptance (Scored)

*PDF pages 66-66*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.secure_redirects=0 net.ipv4.conf.default.secure_redirects=0 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

Secure ICMP redirects are the same as ICMP redirects, except they come from gateways listed on the default gateway list. It is assumed that these gateways are known to your system, and that they are likely to be secure.

#### Rationale

It is still possible for even known gateways to be compromised. Setting `net.ipv4.conf.all.secure_redirects` to 0 protects the system from routing table updates by possibly compromised known gateways.

#### Audit

Perform the following to determine if ICMP redirect messages will be rejected from known gateways.

```
# /sbin/sysctl net.ipv4.conf.all.secure_redirects
net.ipv4.conf.all.secure_redirects = 0
# /sbin/sysctl net.ipv4.conf.default.secure_redirects net.ipv4.conf.default.secure_redirects = 0
```

#### Remediation

Set the `net.ipv4.conf.all.secure_redirects` and `net.ipv4.conf.default.secure_redirects` parameters to `0` in `/etc/sysctl.conf`:

```
net.ipv4.conf.all.secure_redirects=0
net.ipv4.conf.default.secure_redirects=0
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.conf.all.secure_redirects=0
# /sbin/sysctl -w net.ipv4.conf.default.secure_redirects=0
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-2-4"></a>

### 7.2.4 Log Suspicious Packets (Scored)

*PDF pages 66-67*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.log_martians=1 net.ipv4.conf.default.log_martians=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

When enabled, this feature logs packets with un-routable source addresses to the kernel log.

#### Rationale

Enabling this feature and logging these packets allows an administrator to investigate the possibility that an attacker is sending spoofed packets to their server.

#### Audit

Perform the following to determine if suspicious packets are logged.

```
# /sbin/sysctl net.ipv4.conf.all.log_martians
net.ipv4.conf.all.log_martians = 1
# /sbin/sysctl net.ipv4.conf.default.log_martians
net.ipv4.conf.default.log_martians = 1
```

#### Remediation

Set the `net.ipv4.conf.all.log_martians` and `net.ipv4.conf.default.log_martians` parameters to `1` in `/etc/sysctl.conf`:

```
net.ipv4.conf.all.log_martians=1
net.ipv4.conf.default.log_martians=1
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.conf.all.log_martians=1
# /sbin/sysctl -w net.ipv4.conf.default.log_martians=1
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-2-5"></a>

### 7.2.5 Enable Ignore Broadcast Requests (Scored)

*PDF pages 67-68*

> **Derived for automation** (not CIS text): sysctl net.ipv4.icmp_echo_ignore_broadcasts=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

Setting `net.ipv4.icmp_echo_ignore_broadcasts` to 1 will cause the system to ignore all ICMP echo and timestamp requests to broadcast and multicast addresses.

#### Rationale

Accepting ICMP echo and timestamp requests with broadcast or multicast destinations for your network could be used to trick your host into starting (or participating) in a Smurf attack. A Smurf attack relies on an attacker sending large amounts of ICMP broadcast messages with a spoofed source address. All hosts receiving this message and responding would send echo-reply messages back to the spoofed address, which is probably not routable. If many hosts respond to the packets, the amount of traffic on the network could be significantly multiplied.

#### Audit

Perform the following to determine if all ICMP echo and timestamp requests to broadcast and multicast addresses will be ignored.

```
# /sbin/sysctl net.ipv4.icmp_echo_ignore_broadcasts net.ipv4.icmp_echo_ignore_broadcasts = 1
```

#### Remediation

Set the `net.ipv4.icmp_echo_ignore_broadcasts` parameter to `1` in `/etc/sysctl.conf`:

```
net.ipv4.icmp_echo_ignore_broadcasts=1
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.icmp_echo_ignore_broadcasts=1
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-2-6"></a>

### 7.2.6 Enable Bad Error Message Protection (Scored)

*PDF pages 68-69*

> **Derived for automation** (not CIS text): sysctl net.ipv4.icmp_ignore_bogus_error_responses=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

Setting `icmp_ignore_bogus_error_responses` to 1 prevents the the kernel from logging bogus responses (RFC-1122 non-compliant) from broadcast reframes, keeping file systems from filling up with useless log messages.

#### Rationale

Some routers (and some attackers) will send responses that violate RFC-1122 and attempt to fill up a log file system with many useless error messages.

#### Audit

Perform the following to determine if bogus messages will be ignored.

```
# /sbin/sysctl net.ipv4.icmp_ignore_bogus_error_responses net.ipv4.icmp_ignore_bogus_error_responses = 1
```

#### Remediation

Set the `net.ipv4.icmp_ignore_bogus_error_responses` parameter to `1` in `/etc/sysctl.conf`:

```
net.ipv4.icmp_ignore_bogus_error_responses=1
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.icmp_ignore_bogus_error_responses=1
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-2-7"></a>

### 7.2.7 Enable RFC-recommended Source Route Validation (Scored)

*PDF pages 69-70*

> **Derived for automation** (not CIS text): sysctl net.ipv4.conf.all.rp_filter=1 net.ipv4.conf.default.rp_filter=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

Setting `net.ipv4.conf.all.rp_filter` and `net.ipv4.conf.default.rp_filter` to 1 forces the Linux kernel to utilize reverse path filtering on a received packet to determine if the packet was valid. Essentially, with reverse path filtering, if the return packet does not go out the same interface that the corresponding source packet came from, the packet is dropped (and logged if `log_martians` is set).

#### Rationale

Setting these flags is a good way to deter attackers from sending your server bogus packets that cannot be responded to. One instance where this feature breaks down is if asymmetrical routing is employed. This is would occur when using dynamic routing protocols (bgp, ospf, etc) on your system. If you are using asymmetrical routing on your server, you will not be able to enable this feature without breaking the routing.

#### Audit

Perform the following to determine if RFC-recommended source route validation is enabled.

```
# /sbin/sysctl net.ipv4.conf.all.rp_filter
net.ipv4.conf.all.rp_filter = 1
# /sbin/sysctl net.ipv4.conf.default.rp_filter
net.ipv4.conf.default.rp_filter = 1
```

#### Remediation

Set the `net.ipv4.conf.all.rp_filter` and `net.ipv4.conf.default.rp_filter` parameters to `1` in `/etc/sysctl.conf`:

```
net.ipv4.conf.all.rp_filter=1
net.ipv4.conf.default.rp_filter=1
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.conf.all.rp_filter=1
# /sbin/sysctl -w net.ipv4.conf.default.rp_filter=1
# /sbin/sysctl -w net.ipv4.route.flush=1
```

<a id="rec-7-2-8"></a>

### 7.2.8 Enable TCP SYN Cookies (Scored)

*PDF pages 70-71*

> **Derived for automation** (not CIS text): sysctl net.ipv4.tcp_syncookies=1 net.ipv4.route.flush=1

#### Profile Applicability

  Level 1

#### Description

When `tcp_syncookies` is set, the kernel will handle TCP SYN packets normally until the half-open connection queue is full, at which time, the SYN cookie functionality kicks in. SYN cookies work by not using the SYN queue at all. Instead, the kernel simply replies to the SYN with a SYN|ACK, but will include a specially crafted TCP sequence number that encodes the source and destination IP address and port number and the time the packet was sent. A legitimate connection would send the ACK packet of the three way handshake with the specially crafted sequence number. This allows the server to verify that it has received a valid response to a SYN cookie and allow the connection, even though there is no corresponding SYN in the queue.

#### Rationale

Attackers use SYN flood attacks to perform a denial of service attacked on a server by sending many SYN packets without completing the three way handshake. This will quickly use up slots in the kernel's half-open connection queue and prevent legitimate connections from succeeding. SYN cookies allow the server to keep accepting valid connections, even if under a denial of service attack.

#### Audit

Perform the following to determine if TCP SYN Cookies is enabled.

```
# /sbin/sysctl net.ipv4.tcp_syncookies
net.ipv4.tcp_syncookies = 1
```

#### Remediation

Set the `net.ipv4.tcp_syncookies` parameter to 1 in `/etc/sysctl.conf`:

```
net.ipv4.tcp_syncookies=1
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv4.tcp_syncookies=1
# /sbin/sysctl -w net.ipv4.route.flush=1
```

## 7.3 Configure IPv6

IPv6 is a networking protocol that supersedes IPv4. It has more routable addresses and has built in security.  If IPv6 is to be used, follow this section of the benchmark to configure IPv6, otherwise disable IPv6.

<a id="rec-7-3-1"></a>

### 7.3.1 Disable IPv6 Router Advertisements (Not Scored)

*PDF pages 72-72*

> **Derived for automation** (not CIS text): sysctl net.ipv6.conf.all.accept_ra=0 net.ipv6.conf.default.accept_ra=0 net.ipv6.route.flush=1

#### Profile Applicability

  Level 1

#### Description

This setting disables the systems ability to accept router advertisements

#### Rationale

It is recommended that systems not accept router advertisements as they could be tricked into routing traffic to compromised machines. Setting hard routes within the system (usually a single default route to a trusted router) protects the system from bad routes.

#### Audit

Perform the following to determine if the system is disabled from accepting router advertisements:

```
# /sbin/sysctl net.ipv6.conf.all.accept_ra
net.ipv4. net.ipv6.conf.all.accept_ra = 0
# /sbin/sysctl net.ipv6.conf.default.accept_ra
net.ipv4. net.ipv6.conf.default.accept_ra = 0
```

#### Remediation

Set the `net.ipv6.conf.all.accept_ra` and `net.ipv6.conf.default.accept_ra` parameter to `0` in `/etc/sysctl.conf`:

```
net.ipv6.conf.all.accept_ra=0
net.ipv6.conf.default.accept_ra=0
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv6.conf.all.accept_ra=0
# /sbin/sysctl -w net.ipv6.conf.default.accept_ra=0
# /sbin/sysctl -w net.ipv6.route.flush=1
```

<a id="rec-7-3-2"></a>

### 7.3.2 Disable IPv6 Redirect Acceptance (Not Scored)

*PDF pages 72-73*

> **Derived for automation** (not CIS text): sysctl net.ipv6.conf.all.accept_redirects=0 net.ipv6.conf.default.accept_redirects=0 net.ipv6.route.flush=1

#### Profile Applicability

  Level 1

#### Description

This setting prevents the system from accepting ICMP redirects. ICMP redirects tell the system about alternate routes for sending traffic.

#### Rationale

It is recommended that systems not accept ICMP redirects as they could be tricked into routing traffic to compromised machines. Setting hard routes within the system (usually a single default route to a trusted router) protects the system from bad routes.

#### Audit

Perform the following to determine if IPv6 redirects are disabled.

```
# /sbin/sysctl net.ipv6.conf.all.accept_redirects
net.ipv4. net.ipv6.conf.all.accept_redirect = 0
# /sbin/sysctl net.ipv6.conf.default.accept_redirects
net.ipv4. net.ipv6.conf.default.accept_redirect = 0
```

#### Remediation

Set the `net.ipv6.conf.all.accept_redirects` and `net.ipv6.conf.default.accept_redirects` parameters to `0` in `/etc/sysctl.conf`:

```
net.ipv6.conf.all.accept_redirects=0
net.ipv6.conf.default.accept_redirects=0
```

Modify active kernel parameters to match:

```
# /sbin/sysctl -w net.ipv6.conf.all.accept_redirects=0
# /sbin/sysctl -w net.ipv6.conf.default.accept_redirects=0
# /sbin/sysctl -w net.ipv6.route.flush=1
```

<a id="rec-7-3-3"></a>

### 7.3.3 Disable IPv6 (Not Scored)

*PDF pages 73-74*

#### Profile Applicability

  Level 1

#### Description

Although IPv6 has many advantages over IPv4, few organizations have implemented IPv6.

#### Rationale

If IPv6 is not to be used, it is recommended that it be disabled to reduce the attack surface of the system.

#### Audit

Perform the following to determine if IPv6 is enabled

```
# grep ipv6 /etc/modprobe.d/ipv6.conf
options ipv6 disable=1
```

#### Remediation

Create the file `/etc/modprobe.d/ipv6.conf` and add the following lines:

```
options ipv6 disable=1
```

Perform the following command to turn ip6tables off:

```
# /sbin/chkconfig ip6tables off
```

## 7.4 Install TCP Wrappers

<a id="rec-7-4-1"></a>

### 7.4.1 Install TCP Wrappers (Scored)

*PDF pages 76-76*

> **Derived for automation** (not CIS text): packages query: tcpd; packages install: tcpd

#### Profile Applicability

  Level 1

#### Description

TCP Wrappers provides a simple access list and standardized logging method for services capable of supporting it. In the past, services that were called from `inetd` and `xinetd` supported the use of tcp wrappers. As `inetd` and `xinetd` have been falling in disuse, any service that can support tcp wrappers will have the `libwrap.so` library attached to it.

#### Rationale

TCP Wrappers provide a good simple access list mechanism to services that may not have that support built in. It is recommended that all services that can support TCP Wrappers, use it.

#### Audit

```
# rpm -q tcpd
tcpd-<version>
```

#### Remediation

```
# zypper install tcpd
```

To verify if a service supports TCP Wrappers, run the following command:

```
# ldd <path-to-daemon> | grep libwrap.so
```

If there is any output, then the service supports TCP Wrappers.

<a id="rec-7-4-2"></a>

### 7.4.2 Create /etc/hosts.allow (Not Scored)

*PDF pages 76-77*

#### Profile Applicability

  Level 1

#### Description

The `/etc/hosts.allow` file specifies which IP addresses are permitted to connect to the host. It is intended to be used in conjunction with the `/etc/hosts.deny` file.

#### Rationale

The `/etc/hosts.allow` file supports access control by IP and helps ensure that only authorized systems can connect to the server.

#### Audit

Run the following command to verify the contents of the `/etc/hosts.allow` file.

```
# cat /etc/hosts.allow
[contents will vary, depending on your network configuration]
```

#### Remediation

Create /etc/hosts.allow:

```
# echo "ALL: <net>/<mask>, <net>/<mask>, …" >/etc/hosts.allow
```

where each <net>/<mask> combination  (for example, "192.168.1.0/255.255.255.0") represents one network block in use by your organization that requires access to this system.

<a id="rec-7-4-3"></a>

### 7.4.3 Verify Permissions on /etc/hosts.allow (Scored)

*PDF pages 77-78*

> **Derived for automation** (not CIS text): /etc/hosts.allow mode=644

#### Profile Applicability

  Level 1

#### Description

The `/etc/hosts.allow` file contains networking information that is used by many applications and therefore must be readable for these applications to operate.

#### Rationale

It is critical to ensure that the `/etc/hosts.allow` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to determine the permissions on the `/etc/hosts.allow` file.

```
# /bin/ls -l /etc/hosts.allow
-rw-r--r-- 1 root root 2055 Jan 30 16:30 /etc/hosts.allow
```

#### Remediation

If the permissions of the `/etc/hosts.allow` file are incorrect, run the following command to correct them:

```
# /bin/chmod 644 /etc/hosts.allow
```

<a id="rec-7-4-4"></a>

### 7.4.4 Create /etc/hosts.deny (Not Scored)

*PDF pages 78-78*

#### Profile Applicability

  Level 1

#### Description

The `/etc/hosts.deny` file specifies which IP addresses are **not** permitted to connect to the host. It is intended to be used in conjunction with the `/etc/hosts.allow` file.

#### Rationale

The `/etc/hosts.deny` file serves as a failsafe so that any host not specified in `/etc/hosts.allow` is denied access to the server.

#### Audit

Verify that `/etc/hosts.deny` exists and is configured to deny all hosts not explicitly listed in `/etc/hosts.allow`:

```
# grep "ALL: ALL" /etc/hosts.deny
ALL: ALL
```

#### Remediation

Create `/etc/hosts.deny`:

```
# echo "ALL: ALL" >> /etc/hosts.deny
```

<a id="rec-7-4-5"></a>

### 7.4.5 Verify Permissions on /etc/hosts.deny (Scored)

*PDF pages 78-79*

> **Derived for automation** (not CIS text): /etc/hosts.deny mode=644

#### Profile Applicability

  Level 1

#### Description

The `/etc/hosts.deny` file contains network information that is used by many system applications and therefore must be readable for these applications to operate.

#### Rationale

It is critical to ensure that the `/etc/hosts.deny` file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.

#### Audit

Run the following command to determine the permissions on the `/etc/hosts.deny` file.

```
# /bin/ls -l /etc/hosts.deny
-rw-r--r-- 1 root root 2055 Jan 30 16:30 /etc/hosts.deny
```

#### Remediation

If the permissions of the `/etc/hosts.deny` file are incorrect, run the following command to correct them:

```
# /bin/chmod 644 /etc/hosts.deny
```

## 7.5 Uncommon Network Protocols

The Linux kernel modules support several network protocols that are not commonly used. If these protocols are not needed, it is recommended that they be disabled in the kernel.

<a id="rec-7-5-1"></a>

### 7.5.1 Disable DCCP (Not Scored)

*PDF pages 80-80*

#### Profile Applicability

  Level 1

#### Description

The Datagram Congestion Control Protocol (DCCP) is a transport layer protocol that supports streaming media and telephony. DCCP provides a way to gain access to congestion control, without having to do it at the application layer, but does not provide in-sequence delivery.

#### Rationale

If the protocol is not required, it is recommended that the drivers not be installed to reduce the potential attack surface.

#### Audit

Perform the following to determine if DCCP is disabled.

```
# grep "install dccp /bin/true" /etc/modprobe.d/CIS.conf
install dccp /bin/true
```

#### Remediation

```
# echo "install dccp /bin/true" >> /etc/modprobe.d/CIS.conf
```

<a id="rec-7-5-2"></a>

### 7.5.2 Disable SCTP (Not Scored)

*PDF pages 80-81*

#### Profile Applicability

  Level 1

#### Description

The Stream Control Transmission Protocol (SCTP) is a transport layer protocol used to support message oriented communication, with several streams of messages in one connection. It serves a similar function as TCP and UDP, incorporating features of both. It is message-oriented like UDP, and ensures reliable in-sequence transport of messages with congestion control like TCP.

#### Rationale

If the protocol is not being used, it is recommended that kernel module not be loaded, disabling the service to reduce the potential attack surface.

#### Audit

Perform the following to determine if SCTP is disabled.

```
# grep "install sctp /bin/true" /etc/modprobe.d/CIS.conf
install sctp /bin/true
```

#### Remediation

```
# echo "install sctp /bin/true" >> /etc/modprobe.d/CIS.conf
```

<a id="rec-7-5-3"></a>

### 7.5.3 Disable RDS (Not Scored)

*PDF pages 81-81*

#### Profile Applicability

  Level 1

#### Description

The Reliable Datagram Sockets (RDS) protocol is a transport layer protocol designed to provide low-latency, high-bandwidth communications between cluster nodes. It was developed by the Oracle Corporation.

#### Rationale

If the protocol is not being used, it is recommended that kernel module not be loaded, disabling the service to reduce the potential attack surface.

#### Audit

Perform the following to determine if RDS is disabled.

```
# grep "install rds /bin/true" /etc/modprobe.d/CIS.conf
install rds /bin/true
```

#### Remediation

```
# echo "install rds /bin/true" >> /etc/modprobe.d/CIS.conf
```

<a id="rec-7-5-4"></a>

### 7.5.4 Disable TIPC (Not Scored)

*PDF pages 82-82*

#### Profile Applicability

  Level 1

#### Description

The Transparent Inter-Process Communication (TIPC) protocol is designed to provide communication between cluster nodes.

#### Rationale

If the protocol is not being used, it is recommended that kernel module not be loaded, disabling the service to reduce the potential attack surface.

#### Audit

Perform the following to determine if TIPC is disabled.

```
# grep "install tipc /bin/true" /etc/modprobe.d/CIS.conf
install tipc /bin/true
```

#### Remediation

```
# echo "install tipc /bin/true" >> /etc/modprobe.d/CIS.conf
```

<a id="rec-7-6"></a>

### 7.6 Deactivate Wireless Interfaces (Not Scored)

*PDF pages 82-83*

#### Profile Applicability

  Level 1

#### Description

Wireless networking is used when wired networks are unavailable. Most distributions contains a wireless tool kit to allow system administrators to configure and use wireless networks.

#### Rationale

If wireless is not to be used, wireless devices can be disabled to reduce the potential attack surface.

#### Audit

Perform the following to determine if wireless interfaces are active.

```
# ifconfig -a
Validate that all interfaces using wireless are down.
```

#### Remediation

Use the following commands to list all interfaces and identify devices with wireless interfaces. Once identified, shutdown the interface and disable it.

```
# ifconfig -a
# iwconfig
# ifdown interface
```

Set `STARTMODE` to `off` in the matching `/etc/sysconfig/network/ifcfg-*` file:

```
STARTMODE="off"
```

<a id="rec-7-7"></a>

### 7.7 SuSEfirewall2 is active (Scored)

*PDF pages 83-84*

> **Derived for automation** (not CIS text): systemctl is-enabled: SuSEfirewall2 SuSEfirewall2_init; systemctl enable: SuSEfirewall2 SuSEfirewall2_init

#### Profile Applicability

  Level 1

#### Description

SuSEfirewall2 is a script that generates IPtables rules from configuration stored in the /etc/sysconfig/SuSEfirewall2 file.  IPtables is an application that allows a system administrator to configure the IPv4 tables, chains and rules provided by the Linux kernel firewall.

#### Rationale

IPtables provides extra protection for the Linux system by limiting communications in and out of the box to specific IPv4 addresses and ports.  SuSEfirewall2 is the default interface for SuSE systems and provides configuration through YaST in addition to standard configuration files.

Note: SuSEFirewall2 has limited support for ipv6, if ipv6 is in use in your environment consider configuring IPtables and IP6tables directly.

#### Audit

Perform the following to determine if SuSEfirewall2 is enabled.

```
# systemctl is-enabled SuSEfirewall2
# systemctl is-enabled SuSEfirewall2_init
```

Ensure result of both commands is enabled.

#### Remediation

```
# systemctl enable SuSEfirewall2
# systemctl enable SuSEfirewall2_init
```

Ensure that any needed ports, such as ssh access, are configured prior to starting SuSEfirewall2.

#### References

1. http://en.opensuse.org/SuSEfirewall2

<a id="rec-7-8"></a>

### 7.8 Limit access to trusted networks (Not Scored)

*PDF pages 84-84*

#### Profile Applicability

  Level 1

#### Description

Use the standard system firewall configuration facility (SuSEfirewall2) to define networks to be trusted.

#### Rationale

The  `'FW_TRUSTED_NETS'` setting in the `'/etc/sysconfig/SuSEfirewall2'` file provides a way to set trusted hosts/networks and the ICMP/TCP/UDP services the host is allowed to accept as valid incoming traffic.  As blocking unnecessary ports and/or protocols can increase the level of host security against network-based attacks, this service and its value(s) should be implemented according to the needs of the organization.

#### Audit

```
grep "^FW_TRUSTED_NETS" /etc/sysconfig/SuSEfirewall2
```

Ensure the returned trusted networks are appropriate for your environment.

#### Remediation

Add trusted networks to the `FW_TRUSTED_NETS` variable in section 10 of the firewall configuration file `/etc/sysconfig/SuSEfirewall2`.
