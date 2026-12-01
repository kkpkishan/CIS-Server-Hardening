# CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0

[Back to index](../README.md)

## 4 Host Based Firewall

A firewall is a set of rules. When a data packet moves into or out of a protected network space, its contents (in particular, information about its origin, target, and the protocol it plans to use) are tested against the firewall rules to see if it should be allowed through.

To provide a Host Based Firewall, the Linux kernel includes support for NFTables.

NFTables is subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames. NFTables replaces parts of Netfilter, while keeping and reusing most of it. NFTables utilizes the building blocks of the Netfilter infrastructure, such as the existing hooks into the networking stack, connection tracking system, userspace queueing component, and logging subsystem.

In order to configure firewall rules for NFTables, a firewall utility needs to be installed. Guidance has been included for Uncomplicated Firewall (UFW) which provides firewall features by acting as a front-end for the Linux kernel's netfilter framework via the NFTables backend, acting as an alternative to the `nft` command line program. UFW supports both IPv4 and IPv6 networks.

**Important:** This Benchmark includes guidance for configuring `NFTables` though the `UFW` front end utility. **If your organization is using a different Host Based Firewall, or a** **different utility to configure the Host Based Firewall**, we recommend verifying that your site's configuration meets the Recommendations in this section, otherwise **this** **section may be skipped**.

**Note:**

- Only **one** method should be used to configure a firewall on the system. Use of more than one method could produce unexpected results.

- NFTables is the default packet filtering framework. Though IPTables is still supported, this support is done indirectly through UFW's ability to translate IPTables commands to NFTables.

- This section is intended only to ensure the resulting firewall rules are in place.

## 4.1 Configure Uncomplicated Firewall

In order to configure durable firewall rules a firewall utility needs to be installed. Uncomplicated Firewall (UFW) is the recommended utility and is used in guidance provided in the following recommendations.

`UFW` is a user-friendly frontend firewall utility. It uses configurable default policies, and allows administrators to create specific rules to permit or deny connections based on applications, ports, or IP addresses. You can enable the firewall, view its status, and manage rules using simple command-line tools to secure your system.

**Warning:** Configuration of a live systems firewall directly over a remote connection will often result in being locked out. It is advised to have a known good firewall configuration set to run on boot and to configure an entire firewall structure in a script that is then run and tested before saving to boot.

<a id="rec-4-1-1"></a>

### 4.1.1 Ensure ufw is installed (Automated)

*PDF pages 546-547*

> **Derived for automation** (not CIS text): packages query: ufw; packages install: ufw; STIG UBTU-22-251010

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Uncomplicated Firewall (ufw) is a frontend for iptables and is particularly well-suited for host-based firewalls. ufw provides a framework for managing netfilter, as well as a command-line interface for manipulating the firewall

#### Rationale

UFW acts as a frontend for both iptables and nftables and can use either as its backend, though the specific backend depends on the Linux distribution and system configuration.

You can enable the firewall, view its status, and manage rules using simple command-line tools to secure your system.

#### Impact

Changing firewall settings while connected over the network can result in being locked out of the system.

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

1. GRID: NIX-00000182

2. CCI-002314

3. NIST SP 800-53 :: AC-17 (1)

4. STIG ID: UBTU-22-251010 | Rule ID: SV-260514r958672 | CAT II

5. STIG ID: UBTU-24-100300 | Rule ID: SV-270654r1067143 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-2"></a>

### 4.1.2 Ensure ufw service is configured (Automated)

*PDF pages 548-550*

> **Derived for automation** (not CIS text): systemctl is-enabled: ufw.service; systemctl is-active: ufw.service; systemctl unmask: ufw.service; systemctl enable --now: ufw.service; STIG UBTU-20-010434

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The service, `ufw.service`, manages UFW. This service is responsible for applying and maintaining firewall rules, controlling which network traffic is allowed in and out of the system.

**Note:**

- When running ufw enable or starting `ufw.service`, ufw will flush its chains. This is required so ufw can maintain a consistent state, but it may drop existing connections, eg ssh. ufw does support adding rules before enabling the firewall.

- Once ufw is 'enabled', ufw will not flush the chains when adding or removing rules (but will when modifying a rule or changing the default policy)

- By default ufw will prompt when enabling the firewall while running under ssh. This can be disabled by using `ufw --force enable`

**Warning:** If a rule for openSSH server does not exist, and openSSH is used to administer the host, the ability to administer and/or connect to the host may be lost.

Example command to create a rule to allow ssh:

```
# ufw allow proto tcp from any to any port 22
```

This rule will allow connection to the ssh server from any location. It is highly recommended that this rule be modified to restrict ssh access to only required hosts and to follow local site policy.

- The rules will still be flushed, but the ssh port will be open after enabling the firewall. Please note that once ufw is 'enabled', ufw will not flush the chains when adding or removing rules (but will when modifying a rule or changing the default policy)

- By default, ufw will prompt when enabling the firewall while running under ssh. This can be disabled by using `ufw --force enable`

#### Rationale

The ufw service must be enabled and running in order for ufw to protect the system

#### Impact

Changing firewall settings while connected over network can result in being locked out of the system.

#### Audit

Run the following command to verify `ufw.service` is enabled:

```
# systemctl is-enabled ufw.service

enabled
```

Run the following command to verify `ufw.service` is active:

```
# systemctl is-active ufw.service

active
```

Run the following command to verify ufw is active

```
# ufw status

Status: active
```

#### Remediation

Run the following command to unmask the `ufw.service`:

```
# systemctl unmask ufw.service
```

Run the following command to enable and start the `ufw.service`:

```
# systemctl --now enable ufw.service

active
```

Run the following command to enable `ufw`:

```
# ufw enable
```

#### Default Value

Inactive

#### References

1. GRID: NIX-00000183

2. CCI-002314

3. NIST SP 800-53 :: AC-17 (1)

4. http://manpages.ubuntu.com/manpages/precise/en/man8/ufw.8.html

5. STIG ID: UBTU-20-010434 | Rule ID: SV-238355r958672 | CAT II

6. STIG ID: UBTU-22-251015 | Rule ID: SV-260515r958672 | CAT II

7. STIG ID: UBTU-24-100310 | Rule ID: SV-270655r1067145 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-3"></a>

### 4.1.3 Ensure ufw incoming default is configured (Automated)

*PDF pages 551-552*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The default policy for incoming traffic determines if connections attempting to reach your server from external sources will be allowed without requiring specific `UFW` rules.

#### Rationale

With a default accept policy the firewall will accept any packet that is not configured to be denied. It is easier to allow list acceptable usage than to deny list unacceptable usage.

#### Impact

Any port or protocol without a explicit allow before the default deny will be blocked. A deny policy silently drops packs causing an eventual time out with no response while a 'reject' policy sends an immediate and explicit "connection refused" or "destination unreachable" message in response.

The following is and example of a command to create a rule to allow connection to the ssh server on the host. This rule should be considered before applying the default deny.

Example:

```
# ufw allow ssh
```

#### Audit

Run the following command to verify that the default policy for `incoming` is `deny` or `reject`:

```
# ufw status verbose | awk -F',' '$1~/Default/ {print $1}'
```

Example output:

```
Default: deny (incoming)
```

#### Remediation

Run the following command to set the default for `incoming` to `deny`:

```
# ufw default deny incoming
```

**Warning:** Any port or protocol without an explicit allow before the default deny will be blocked.

#### References

1. GRID: NIX-00000184

2. NIST SP 800-53 Rev. 5: SC-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-4"></a>

### 4.1.4 Ensure ufw outgoing default is configured (Automated)

*PDF pages 553-554*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The default policy for outgoing traffic determines if applications and services running on your server can initiate connections to external networks without requiring specific `UFW` rules.

#### Rationale

With a default deny outgoing policy the firewall will deny **ALL** outgoing traffic and is a highly restrictive policy that requires the addition of specific allow rules.

#### Impact

Any port and protocol not explicitly allowed will be blocked. The following rules are an example of some outgoing allow rules that should be considered before applying this default deny.

```
ufw allow out http
ufw allow out https
ufw allow out ntp # Network Time Protocol
ufw allow out to any port 53 # DNS
ufw allow out to any port 853 # DNS over TLS
ufw logging on
```

#### Audit

Run the following command and verify that the default policy for `outgoing` is `deny` or `reject`:

```
# ufw status verbose | awk -F',' '$1~/Default/ {print $2}'
```

Example output:

```
 deny (outgoing)
```

#### Remediation

Run the following command to set the default for `outgoing` to `deny`:

```
# ufw default deny outgoing
```

**Warning:** Any port or protocol without an explicit allow before the default deny will be blocked.

#### Default Value

allow (outgoing)

#### References

1. GRID: NIX-00000185

2. CCI-000382

3. NIST SP 800-53 :: CM-7

4. NIST SP 800-53A :: CM-7.1 (iii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |

<a id="rec-4-1-5"></a>

### 4.1.5 Ensure ufw routed default is configured (Automated)

*PDF pages 555-556*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The default policy for routed traffic determines if `UFW` forwards traffic between different network interfaces without requiring specific UFW rules.

#### Rationale

A default `disabled` or `deny` policy ensures that UFW does not forward traffic between different network interfaces by default. This reduces the risk from unwanted or malicious routed traffic.

#### Impact

Any port and protocol will be prevented for being routed.

#### Audit

Run the following command and verify that the default policy for `routed` is `deny`:

```
# ufw status verbose | awk '/^Default:/{print}' | grep -w routed
```

Example output:

```
 deny (routed)
```

**Note:** If `net.ipv4.ip_forward` is disabled at the kernel level, `ufw status verbose` may display `disabled (routed)` instead of `deny (routed)`. This reflects the kernel forwarding state, not the UFW routed policy setting. If forwarding is disabled, run `grep` `-i routed /etc/default/ufw` to verify the UFW policy directly.

**Important:** Any port and protocol will be prevented from being routed.

#### Remediation

Run the following command to set the default for `routed` to `deny`:

```
# ufw default deny routed
```

#### Default Value

disabled

#### References

1. GRID: NIX-00000186

2. CCI-000382

3. NIST SP 800-53 :: CM-7

4. NIST SP 800-53A :: CM-7.1 (iii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.4 Implement and Manage a Firewall on Servers<br>Implement and manage a firewall on servers, where supported. Example implementations include a virtual firewall, operating system firewall, or a third- party firewall agent. | ● | ● | ● |
| v8 | 4.5 Implement and Manage a Firewall on End-User Devices<br>Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
| v7 | 9.4 Apply Host-based Firewalls or Port Filtering<br>Apply host-based firewalls or port filtering tools on end systems, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed. | ● | ● | ● |
