# CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 2 Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally, some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

## 2.1 Configure Server Services

This section describes services that are installed on systems that specifically need to run these services. If any of these services are not required, it is recommended that the package be removed.

**- IF -** the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

- Stop and mask the service and/or socket to reduce the potential attack surface

The following commands can be used to stop and mask the service and socket:

```
# systemctl stop <service_name>.socket <service_name>.service
# systemctl mask <service_name>.socket <service_name>.service
```

**Note:** This should not be considered a comprehensive list of services not required for normal system operation. You may wish to consider additions to those listed here for your environment

<a id="rec-2-1-1"></a>

### 2.1.1 Ensure autofs services are not in use (Automated)

*PDF pages 487-489*

> **Derived for automation** (not CIS text): packages query: autofs; packages remove: autofs; systemctl is-enabled: autofs.service; systemctl is-active: autofs.service; systemctl stop: autofs.service; systemctl mask: autofs.service; STIG RHEL-08-040070

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

- STIG

#### Description

`autofs` allows automatic mounting of devices, typically including CD/DVDs and USB drives.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in system even if they lacked permissions to mount it themselves.

#### Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations is considered adequate there is little value add in turning off automounting.

There may be packages that are dependent on the `autofs` package. If the `autofs` package is removed, these dependent packages will be removed as well. Before removing the `autofs` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `autofs.service` leaving the `autofs` package installed.

#### Audit

As a preference `autofs` should not be installed unless other packages depend on it. Run the following command to verify `autofs` is not installed:

```
# rpm -q autofs

package autofs is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `autofs.service` is not enabled:

```
# systemctl is-enabled autofs.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `autofs.service` is not active:

```
# systemctl is-active autofs.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `autofs.service` and remove `autofs` package:

```
# systemctl stop autofs.service
# dnf remove autofs
```

**- OR -**

**- IF -** the `autofs` package is required as a dependency: Run the following commands to stop and mask `autofs.service`:

```
# systemctl stop autofs.service
# systemctl mask autofs.service
```

#### References

1. NIST SP 800-53 Rev. 5: SI-3, MP-7

2. NIST SP 800-53 Revision 5 :: IA-3

3. NIST SP 800-53A :: IA-3.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

#### Additional Information

This control should align with the tolerance of the use of portable drives and optical media in the organization. On a server requiring an admin to manually mount media can be part of defense-in-depth to reduce the risk of unapproved software or information being introduced or proprietary software or information being exfiltrated. If admins commonly use flash drives and Server access has sufficient physical controls, requiring manual mounting may not increase security.

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230502
Rule ID: SV-230502r627750
STIG ID: RHEL-08-040070
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1068, T1068.000, T1203, T1203.000, T1211, T1211.000, T1212, T1212.000

<a id="rec-2-1-2"></a>

### 2.1.2 Ensure avahi daemon services are not in use (Automated)

*PDF pages 490-492*

> **Derived for automation** (not CIS text): packages query: avahi; packages remove: avahi; systemctl is-enabled: avahi-daemon.socket avahi-daemon.service; systemctl is-active: avahi-daemon.socket avahi-daemon.service; systemctl stop: avahi-daemon.socket avahi-daemon.service; systemctl mask: avahi-daemon.socket avahi-daemon.service

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Automatic discovery of network services is not normally required for system functionality. It is recommended to remove this package to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `avahi` package. If the `avahi` package is removed, these dependent packages will be removed as well. Before removing the `avahi` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `avahi-daemon.socket` and `avahi-daemon.service` leaving the `avahi` package installed.

#### Audit

Run the following command to verify the `avahi` package is not installed:

```
# rpm -q avahi

package avahi is not installed
```

**- OR -**

**- IF -** the `avahi` package is required as a dependency: Run the following command to verify `avahi-daemon.socket` and `avahi-``daemon.service` are not enabled:

```
# systemctl is-enabled avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `avahi-daemon.socket` and `avahi-``daemon.service` are not active:

```
# systemctl is-active avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `avahi-daemon.socket` and `avahi-``daemon.service`, and remove the `avahi` package:

```
# systemctl stop avahi-daemon.socket avahi-daemon.service
# dnf remove avahi
```

**- OR -**

**- IF -** the `avahi` package is required as a dependency: Run the following commands to stop and mask the `avahi-daemon.socket` and `avahi-``daemon.service`:

```
# systemctl stop avahi-daemon.socket avahi-daemon.service
# systemctl mask avahi-daemon.socket avahi-daemon.service
```

#### References

1. NIST SP 800-53 Rev. 5: SI-4

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-3"></a>

### 2.1.3 Ensure dhcp server services are not in use (Automated)

*PDF pages 493-495*

> **Derived for automation** (not CIS text): packages query: dhcp-server; packages remove: dhcp-server; systemctl is-enabled: dhcpd.service dhcpd6.service; systemctl is-active: dhcpd.service dhcpd6.service; systemctl stop: dhcpd.service dhcpd6.service; systemctl mask: dhcpd.service dhcpd6.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses. There are two versions of the DHCP protocol `DHCPv4` and `DHCPv6`. At startup the server may be started for one or the other via the `-4` or `-6` arguments.

#### Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that the `dhcp-server` package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `dhcp-server` package. If the `dhcp-``server` package is removed, these dependent packages will be removed as well. Before removing the `dhcp-server` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `dhcpd.service` and `dhcpd6.service` leaving the `dhcp-server` package installed.

#### Audit

Run the following command to verify `dhcp-server` is not installed:

```
# rpm -q dhcp-server

package dhcp-server is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `dhcpd.service` and `dhcpd6.service` are not enabled:

```
# systemctl is-enabled dhcpd.service dhcpd6.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `dhcpd.service` and `dhcpd6.service` are not active:

```
# systemctl is-active dhcpd.service dhcpd6.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `dhcpd.service` and `dhcpd6.service` and remove `dhcp-server` package:

```
# systemctl stop dhcpd.service dhcpd6.service
# dnf remove dhcp-server
```

**- OR -**

**- IF -** the `dhcp-server` package is required as a dependency: Run the following commands to stop and mask `dhcpd.service` and `dhcpd6.service`:

```
# systemctl stop dhcpd.service dhcpd6.service
# systemctl mask dhcpd.service dhcpd6.service
```

#### References

1. dhcpd(8)

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-4"></a>

### 2.1.4 Ensure dns server services are not in use (Automated)

*PDF pages 496-498*

> **Derived for automation** (not CIS text): packages query: bind; packages remove: bind; systemctl is-enabled: named.service; systemctl is-active: named.service; systemctl stop: named.service; systemctl mask: named.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `bind` package. If the `bind` package is removed, these dependent packages will be removed as well. Before removing the `bind` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `named.service` leaving the `bind` package installed.

#### Audit

Run one of the following commands to verify `bind` is not installed:

```
# rpm -q bind

package bind is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `named.service` is not enabled:

```
# systemctl is-enabled named.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `named.service` is not active:

```
# systemctl is-active named.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `named.service` and remove `bind` package:

```
# systemctl stop named.service
# dnf remove bind
```

**- OR -**

**- IF -** the `bind` package is required as a dependency: Run the following commands to stop and mask `named.service`:

```
# systemctl stop named.service
# systemctl mask named.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-5"></a>

### 2.1.5 Ensure dnsmasq services are not in use (Automated)

*PDF pages 499-501*

> **Derived for automation** (not CIS text): packages query: dnsmasq; packages remove: dnsmasq; systemctl is-enabled: dnsmasq.service; systemctl is-active: dnsmasq.service; systemctl stop: dnsmasq.service; systemctl mask: dnsmasq.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`dnsmasq` is a lightweight tool that provides DNS caching, DNS forwarding and DHCP (Dynamic Host Configuration Protocol) services.

#### Rationale

Unless a system is specifically designated to act as a DNS caching, DNS forwarding and/or DHCP server, it is recommended that the package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `dnsmasq` package. If the `dnsmasq` package is removed, these dependent packages will be removed as well. Before removing the `dnsmasq` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `dnsmasq.service` leaving the `dnsmasq` package installed.

#### Audit

Run one of the following commands to verify `dnsmasq` is not installed:

```
# rpm -q dnsmasq

package dnsmasq is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `dnsmasq.service` is not enabled:

```
# systemctl is-enabled dnsmasq.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `dnsmasq.service` is not active:

```
# systemctl is-active dnsmasq.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `dnsmasq.service` and remove `dnsmasq` package:

```
# systemctl stop dnsmasq.service
# dnf remove dnsmasq
```

**- OR -**

**- IF -** the `dnsmasq` package is required as a dependency: Run the following commands to stop and mask the `dnsmasq.service`:

```
# systemctl stop dnsmasq.service
# systemctl mask dnsmasq.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-6"></a>

### 2.1.6 Ensure ftp server services are not in use (Automated)

*PDF pages 502-504*

> **Derived for automation** (not CIS text): packages query: vsftpd; packages remove: vsftpd; systemctl is-enabled: vsftpd.service; systemctl is-active: vsftpd.service; systemctl stop: vsftpd.service; systemctl mask: vsftpd.service; STIG RHEL-08-040360

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

FTP (File Transfer Protocol) is a traditional and widely used standard tool for transferring files between a server and clients over a network, especially where no authentication is necessary (permits anonymous users to connect to a server).

#### Rationale

Unless there is a need to run the system as a FTP server, it is recommended that the package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `vsftpd` package. If the `vsftpd` package is removed, these dependent packages will be removed as well. Before removing the `vsftpd` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `vsftpd.service` leaving the `vsftpd` package installed.

#### Audit

Run the following command to verify `vsftpd` is not installed:

```
# rpm -q vsftpd

package vsftpd is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `vsftpd` service is not enabled:

```
# systemctl is-enabled vsftpd.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `vsftpd` service is not active:

```
# systemctl is-active vsftpd.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:**

- Other ftp server packages may exist. They should also be audited, if not required and authorized by local site policy

- If the package is required for a dependency: `o` Ensure the dependent package is approved by local site policy `o` Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `vsftpd.service` and remove `vsftpd` package:

```
# systemctl stop vsftpd.service
# dnf remove vsftpd
```

**- OR -**

**- IF -** the `vsftpd` package is required as a dependency: Run the following commands to stop and mask the `vsftpd.service`:

```
# systemctl stop vsftpd.service
# systemctl mask vsftpd.service
```

**Note:** Other ftp server packages may exist. If not required and authorized by local site policy, they should also be removed. If the package is required for a dependency, the service should be stopped and masked.

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230558
Rule ID: SV-230558r627750
STIG ID: RHEL-08-040360
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-7"></a>

### 2.1.7 Ensure message access server services are not in use (Automated)

*PDF pages 505-507*

> **Derived for automation** (not CIS text): packages query: dovecot cyrus-imapd; packages remove: dovecot cyrus-imapd; systemctl is-enabled: dovecot.socket dovecot.service cyrus-imapd.service; systemctl is-active: dovecot.socket dovecot.service cyrus-imapd.service; systemctl stop: dovecot.socket dovecot.service cyrus-imapd.service; systemctl mask: dovecot.socket dovecot.service cyrus-imapd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`dovecot` and `cyrus-imapd` are open source IMAP and POP3 server packages for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface.

**Note:** Several IMAP/POP3 servers exist and can use other service names. These should also be audited and the packages removed if not required.

#### Impact

There may be packages that are dependent on `dovecot` and `cyrus-imapd` packages. If `dovecot` and `cyrus-imapd` packages are removed, these dependent packages will be removed as well. Before removing `dovecot` and `cyrus-imapd` packages, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask `dovecot.socket`, `dovecot.service` and `cyrus-imapd.service` leaving `dovecot` and `cyrus-imapd` packages installed.

#### Audit

Run the following command to verify `dovecot` and `cyrus-imapd` are not installed:

```
# rpm -q dovecot cyrus-imapd

package dovecot is not installed
package cyrus-imapd is not installed
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following commands to verify `dovecot.socket`, `dovecot.service`, and `cyrus-imapd.service` are not enabled:

```
# systemctl is-enabled dovecot.socket dovecot.service cyrus-imapd.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `dovecot.socket`, `dovecot.service`, and `cyrus-``imapd.service` are not active:

```
# systemctl is-active dovecot.socket dovecot.service cyrus-imapd.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `dovecot.socket`, `dovecot.service`, and `cyrus-``imapd.service`, and remove `dovecot` and `cyrus-imapd` packages:

```
# systemctl stop dovecot.socket dovecot.service cyrus-imapd.service
# dnf remove dovecot cyrus-imapd
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following commands to stop and mask `dovecot.socket`, `dovecot.service`, and `cyrus-imapd.service`:

```
# systemctl stop dovecot.socket dovecot.service cyrus-imapd.service
# systemctl mask dovecot.socket dovecot.service cyrus-imapd.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-8"></a>

### 2.1.8 Ensure network file system services are not in use (Automated)

*PDF pages 508-510*

> **Derived for automation** (not CIS text): packages query: nfs-utils; packages remove: nfs-utils; systemctl is-enabled: nfs-server.service; systemctl is-active: nfs-server.service; systemctl stop: nfs-server.service; systemctl mask: nfs-server.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not require access to network shares or the ability to provide network file system services for other host's network shares, it is recommended that the `nfs-``utils` package be removed to reduce the attack surface of the system.

#### Impact

Many of the `libvirt` packages used by Enterprise Linux virtualization are dependent on the `nfs-utils` package. If the `nfs-utils` package is removed, these dependent packages will be removed as well. Before removing the `nfs-utils` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `nfs-server.service` leaving the `nfs-utils` package installed.

#### Audit

Run the following command to verify `nfs-utils` is not installed:

```
# rpm -q nfs-utils

package nfs-utils is not installed
```

**- OR -** If package is required for dependencies: Run the following command to verify that the `nfs-server.service` is not enabled:

```
# systemctl is-enabled nfs-server.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `nfs-server.service` is not active:

```
# systemctl is-active nfs-server.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following command to stop `nfs-server.service` and remove `nfs-utils` package:

```
# systemctl stop nfs-server.service
# dnf remove nfs-utils
```

**- OR -**

**- IF -** the `nfs-utils` package is required as a dependency: Run the following commands to stop and mask the `nfs-server.service`:

```
# systemctl stop nfs-server.service
# systemctl mask nfs-server.service
```

#### References

1. NIST SP 800-53 :: CM-7

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Many of the libvirt packages used by Enterprise Linux virtualization are dependent on the nfs-utils package. If the nfs-utils package is required as a dependency, the nfs-server service should be disabled and masked to reduce the attack surface of the system.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1005, T1005.000, T1039, T1039.000, T1083, T1083.000, T1135, T1135.000, T1210, T1210.000 TA0008 M1042

<a id="rec-2-1-9"></a>

### 2.1.9 Ensure nis server services are not in use (Automated)

*PDF pages 511-513*

> **Derived for automation** (not CIS text): packages query: ypserv; packages remove: ypserv; systemctl is-enabled: ypserv.service; systemctl is-active: ypserv.service; systemctl stop: ypserv.service; systemctl mask: ypserv.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client ( `ypbind` ) was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Impact

There may be packages that are dependent on the `ypserv` package. If the `ypserv` package is removed, these dependent packages will be removed as well. Before removing the `ypserv` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `ypserv.service` leaving the `ypserv` package installed.

#### Audit

Run the following command to verify `ypserv` is not installed:

```
# rpm -q ypserv

package ypserv is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `ypserv.service` is not enabled:

```
# systemctl is-enabled ypserv.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `ypserv.service` is not active:

```
# systemctl is-active ypserv.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `ypserv.service` and remove `ypserv` package:

```
# systemctl stop ypserv.service
# dnf remove ypserv
```

**- OR -**

**- IF -** the `ypserv` package is required as a dependency: Run the following commands to stop and mask `ypserv.service`:

```
# systemctl stop ypserv.service
# systemctl mask ypserv.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-10"></a>

### 2.1.10 Ensure print server services are not in use (Automated)

*PDF pages 514-516*

> **Derived for automation** (not CIS text): packages query: cups; packages remove: cups; systemctl is-enabled: cups.socket cups.service; systemctl is-active: cups.socket cups.service; systemctl stop: cups.socket cups.service; systemctl mask: cups.socket cups.service

#### Profile Applicability

- Level 1 - Server

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be removed to reduce the potential attack surface.

#### Impact

Removing the cups package, or disabling `cups.socket` and/or `cups.service` will prevent printing from the system, a common task for workstation systems.

There may be packages that are dependent on the `cups` package. If the `cups` package is removed, these dependent packages will be removed as well. Before removing the `cups` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask `cups.socket` and `cups.service` leaving the `cups` package installed.

#### Audit

Run the following command to verify `cups` is not installed:

```
# rpm -q cups

package cups is not installed
```

**- OR -**

**- IF -** the `cups` package is required as a dependency: Run the following command to verify the `cups.socket` and `cups.service` are not enabled:

```
# systemctl is-enabled cups.socket cups.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `cups.socket` and `cups.service` are not active:

```
# systemctl is-active cups.socket cups.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `cups.socket` and `cups.service`, and remove the `cups` package:

```
# systemctl stop cups.socket cups.service
# dnf remove cups
```

**- OR -**

**- IF -** the `cups` package is required as a dependency: Run the following commands to stop and mask the `cups.socket` and `cups.service`:

```
# systemctl stop cups.socket cups.service
# systemctl mask cups.socket cups.service
```

#### References

1. http://www.cups.org

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-11"></a>

### 2.1.11 Ensure rpcbind services are not in use (Automated)

*PDF pages 517-519*

> **Derived for automation** (not CIS text): packages query: rpcbind; packages remove: rpcbind; systemctl is-enabled: rpcbind.socket rpcbind.service; systemctl is-active: rpcbind.socket rpcbind.service; systemctl stop: rpcbind.socket rpcbind.service; systemctl mask: rpcbind.socket rpcbind.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rpcbind` utility maps RPC services to the ports on which they listen. RPC processes notify `rpcbind` when they start, registering the ports they are listening on and the RPC program numbers they expect to serve. The client system then contacts `rpcbind` on the server with a particular RPC program number. The `rpcbind.service` redirects the client to the proper port number so it can communicate with the requested service.

Portmapper is an RPC service, which always listens on tcp and udp 111, and is used to map other RPC services (such as nfs, nlockmgr, quotad, mountd, etc.) to their corresponding port number on the server. When a remote host makes an RPC call to that server, it first consults with portmap to determine where the RPC server is listening.

#### Rationale

A small request (~82 bytes via UDP) sent to the Portmapper generates a large response (7x to 28x amplification), which makes it a suitable tool for DDoS attacks. If `rpcbind` is not required, it is recommended to remove `rpcbind` package to reduce the potential attack surface.

#### Impact

Many of the libvirt packages used by Enterprise Linux virtualization, and the `nfs-utils` package used for The Network File System (NFS), are dependent on the `rpcbind` package. If the `rpcbind` package is removed, these dependent packages will be removed as well. Before removing the `rpcbind` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `rpcbind.socket` and `rpcbind.service` leaving the `rpcbind` package installed.

#### Audit

Run the following command to verify `rpcbind` package is not installed:

```
# rpm -q rpcbind

package rpcbind is not installed
```

**- OR -**

**- IF -** the `rpcbind` package is required as a dependency: Run the following command to verify `rpcbind.socket` and `rpcbind.service` are not enabled:

```
# systemctl is-enabled rpcbind.socket rpcbind.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `rpcbind.socket` and `rpcbind.service` are not active:

```
# systemctl is-active rpcbind.socket rpcbind.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `rpcbind.socket` and `rpcbind.service`, and remove the `rpcbind` package:

```
# systemctl stop rpcbind.socket rpcbind.service
# dnf remove rpcbind
```

**- OR -**

**- IF -** the `rpcbind` package is required as a dependency: Run the following commands to stop and mask the `rpcbind.socket` and `rpcbind.service`:

```
# systemctl stop rpcbind.socket rpcbind.service
# systemctl mask rpcbind.socket rpcbind.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1498, T1498.002, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-12"></a>

### 2.1.12 Ensure rsync services are not in use (Automated)

*PDF pages 520-522*

> **Derived for automation** (not CIS text): packages query: rsync-daemon; packages remove: rsync-daemon; systemctl is-enabled: rsyncd.socket rsyncd.service; systemctl is-active: rsyncd.socket rsyncd.service; systemctl stop: rsyncd.socket rsyncd.service; systemctl mask: rsyncd.socket rsyncd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsyncd.service` can be used to synchronize files between systems over network links.

#### Rationale

Unless required, the `rsync-daemon` package should be removed to reduce the potential attack surface.

The `rsyncd.service` presents a security risk as it uses unencrypted protocols for communication.

#### Impact

There may be packages that are dependent on the `rsync-daemon` package. If the `rsync-daemon` package is removed, these dependent packages will be removed as well. Before removing the `rsync-daemon` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `rsyncd.socket` and `rsyncd.service` leaving the `rsync-daemon` package installed.

#### Audit

Run the following command to verify the `rsync-daemon` package is not installed:

```
# rpm -q rsync-daemon

package rsync-daemon is not installed
```

**- OR -**

**- IF -** the `rsync-daemon` package is required as a dependency: Run the following command to verify `rsyncd.socket` and `rsyncd.service` are not enabled:

```
# systemctl is-enabled rsyncd.socket rsyncd.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `rsyncd.socket` and `rsyncd.service` are not active:

```
# systemctl is-active rsyncd.socket rsyncd.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `rsyncd.socket` and `rsyncd.service`, and remove the `rsync-daemon` package:

```
# systemctl stop rsyncd.socket rsyncd.service
# dnf remove rsync-daemon
```

**- OR -**

**- IF -** the `rsync-daemon` package is required as a dependency: Run the following commands to stop and mask the `rsyncd.socket` and `rsyncd.service`:

```
# systemctl stop rsyncd.socket rsyncd.service
# systemctl mask rsyncd.socket rsyncd.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1105, T1105.000, T1203, T1203.000, T1210, T1210.000, T1543, T1543.002, T1570, T1570.000 TA0008 M1042

<a id="rec-2-1-13"></a>

### 2.1.13 Ensure samba file server services are not in use (Automated)

*PDF pages 523-525*

> **Derived for automation** (not CIS text): packages query: samba; packages remove: samba; systemctl is-enabled: smb.service; systemctl is-active: smb.service; systemctl stop: smb.service; systemctl mask: smb.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Server Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this package can be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `samba` package. If the `samba` package is removed, these dependent packages will be removed as well. Before removing the `samba` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `smb.service` leaving the `samba` package installed.

#### Audit

Run the following command to verify `samba` package is not installed:

```
# rpm -q samba

package samba is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `smb.service` is not enabled:

```
# systemctl is-enabled smb.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `smb.service` is not active:

```
# systemctl is-active smb.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following command to stop `smb.service` and remove `samba` package:

```
# systemctl stop smb.service
# dnf remove samba
```

**- OR -**

**- IF -** the `samba` package is required as a dependency: Run the following commands to stop and mask the `smb.service`:

```
# systemctl stop smb.service
# systemctl mask smb.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1005, T1005.000, T1039, T1039.000, T1083, T1083.000, T1135, T1135.000, T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-14"></a>

### 2.1.14 Ensure snmp services are not in use (Automated)

*PDF pages 526-528*

> **Derived for automation** (not CIS text): packages query: net-snmp; packages remove: net-snmp; systemctl is-enabled: snmpd.service; systemctl is-active: snmpd.service; systemctl stop: snmpd.service; systemctl mask: snmpd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Simple Network Management Protocol (SNMP) is a widely used protocol for monitoring the health and welfare of network equipment, computer equipment and devices like UPSs.

Net-SNMP is a suite of applications used to implement SNMPv1 (RFC 1157), SNMPv2 (RFCs 1901-1908), and SNMPv3 (RFCs 3411-3418) using both IPv4 and IPv6.

Support for SNMPv2 classic (a.k.a. "SNMPv2 historic" - RFCs 1441-1452) was dropped with the 4.0 release of the UCD-snmp package.

The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server can communicate using `SNMPv1`, which transmits data in the clear and does not require authentication to execute commands. `SNMPv3` replaces the simple/clear text password sharing used in `SNMPv2` with more securely encoded parameters. If the the SNMP service is not required, the `net-snmp` package should be removed to reduce the attack surface of the system.

**Note:** If SNMP is required:

- The server should be configured for `SNMP v3` only. `User Authentication` and `Message Encryption` should be configured.

- If `SNMP v2` is **absolutely** necessary, modify the community strings' values.

#### Impact

There may be packages that are dependent on the `net-snmp` package. If the `net-snmp` package is removed, these packages will be removed as well.

Before removing the `net-snmp` package, review any dependent packages to determine if they are required on the system. If a dependent package is required, stop and mask the `snmpd.service` leaving the `net-snmp` package installed.

#### Audit

Run the following command to verify `net-snmp` package is not installed:

```
# rpm -q net-snmp

package net-snmp is not installed
```

**- OR -** If the package is required for dependencies: Run the following command to verify the `snmpd.service` is not enabled:

```
# systemctl is-enabled snmpd.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `snmpd.service` is not active:

```
# systemctl is-active snmpd.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `snmpd.service` and remove `net-snmp` package:

```
# systemctl stop snmpd.service
# dnf remove net-snmp
```

**- OR -** If the package is required for dependencies: Run the following commands to stop and mask the `snmpd.service`:

```
# systemctl stop snmpd.service
# systemctl mask snmpd.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-15"></a>

### 2.1.15 Ensure telnet server services are not in use (Automated)

*PDF pages 529-531*

> **Derived for automation** (not CIS text): packages remove: telnet-server; systemctl is-enabled: telnet.socket; systemctl is-active: telnet.socket; systemctl stop: telnet.socket; systemctl mask: telnet.socket; STIG RHEL-08-040000

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

- STIG

#### Description

The `telnet-server` package contains the `telnet` daemon, which accepts connections from users from other systems via the `telnet` protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow a user with access to sniff network traffic the ability to steal credentials. The `ssh` package provides an encrypted session and stronger security.

#### Impact

There may be packages that are dependent on the `telnet-server` package. If the `telnet-server` package is removed, these dependent packages will be removed as well. Before removing the `telnet-server` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `telnet.socket` leaving the `telnet-server` package installed.

#### Audit

Run the following command to verify the `telnet-server` package is not installed:

```
rpm -q telnet-server

package telnet-server is not installed
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following command to verify `telnet.socket` is not enabled:

```
# systemctl is-enabled telnet.socket 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `telnet.socket` is not active:

```
# systemctl is-active telnet.socket 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `telnet.socket` and remove the `telnet-server` package:

```
# systemctl stop telnet.socket
# dnf remove telnet-server
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following commands to stop and mask `telnet.socket`:

```
# systemctl stop telnet.socket
# systemctl mask telnet.socket
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7, CM-11

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230487
Rule ID: SV-230487r627750
STIG ID: RHEL-08-040000
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-16"></a>

### 2.1.16 Ensure tftp server services are not in use (Automated)

*PDF pages 532-534*

> **Derived for automation** (not CIS text): packages query: tftp-server; packages remove: tftp-server; systemctl is-enabled: tftp.socket tftp.service; systemctl is-active: tftp.socket tftp.service; systemctl stop: tftp.socket tftp.service; systemctl mask: tftp.socket tftp.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Trivial File Transfer Protocol (TFTP) is a simple protocol for exchanging files between two TCP/IP machines. TFTP servers allow connections from a TFTP Client for sending and receiving files.

#### Rationale

Unless there is a need to run the system as a TFTP server, it is recommended that the package be removed to reduce the potential attack surface.

TFTP does not have built-in encryption, access control or authentication. This makes it very easy for an attacker to exploit TFTP to gain access to files

#### Impact

TFTP is often used to provide files for network booting such as for PXE based installation of servers.

There may be packages that are dependent on the `tftp-server` package. If the `tftp-``server` package is removed, these dependent packages will be removed as well. Before removing the `tftp-server` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `tftp.socket` and `tftp.service` leaving the `tftp-server` package installed.

#### Audit

Run the following command to verify `tftp-server` is not installed:

```
# rpm -q tftp-server

package tftp-server is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `tftp.socket` and `tftp.service` are not enabled:

```
# systemctl is-enabled tftp.socket tftp.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `tftp.socket` and `tftp.service` are not active:

```
# systemctl is-active tftp.socket tftp.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `tftp.socket` and `tftp.service`, and remove the `tftp-server` package:

```
# systemctl stop tftp.socket tftp.service
# dnf remove tftp-server
```

**- OR -**

**- IF -** the `tftp-server` package is required as a dependency: Run the following commands to stop and mask `tftp.socket` and `tftp.service`:

```
# systemctl stop tftp.socket tftp.service
# systemctl mask tftp.socket tftp.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-17"></a>

### 2.1.17 Ensure web proxy server services are not in use (Automated)

*PDF pages 535-537*

> **Derived for automation** (not CIS text): packages query: squid; packages remove: squid; systemctl is-enabled: squid.service; systemctl is-active: squid.service; systemctl stop: squid.service; systemctl mask: squid.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

Unless a system is specifically set up to act as a proxy server, it is recommended that the squid package be removed to reduce the potential attack surface.

**Note:** Several HTTP proxy servers exist. These should be checked and removed unless required.

#### Impact

There may be packages that are dependent on the `squid` package. If the `squid` package is removed, these dependent packages will be removed as well. Before removing the `squid` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `squid.service` leaving the `squid` package installed.

#### Audit

Run the following command to verify `squid` package is not installed:

```
# rpm -q squid

package squid is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `squid.service` is not enabled:

```
# systemctl is-enabled squid.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify the `squid.service` is not active:

```
# systemctl is-active squid.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `squid.service` and remove the `squid` package:

```
# systemctl stop squid.service
# dnf remove squid
```

**- OR -** If the `squid` package is required as a dependency: Run the following commands to stop and mask the `squid.service`:

```
# systemctl stop squid.service
# systemctl mask squid.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Several HTTP proxy servers exist. These and other services should be checked.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-18"></a>

### 2.1.18 Ensure web server services are not in use (Automated)

*PDF pages 538-540*

> **Derived for automation** (not CIS text): packages query: httpd nginx; packages remove: httpd nginx; systemctl is-enabled: httpd.socket httpd.service nginx.service; systemctl is-active: httpd.socket httpd.service nginx.service; systemctl stop: httpd.socket httpd.service nginx.service; systemctl mask: httpd.socket httpd.service nginx.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Web servers provide the ability to host web site content.

#### Rationale

Unless there is a local site approved requirement to run a web server service on the system, web server packages should be removed to reduce the potential attack surface.

#### Impact

Removal of web server packages will remove that ability for the server to host web services.

**- IF -** the web server package is required for a dependency, any related service or socket should be stopped and masked.

**Note:** If the remediation steps to mask a service are followed and that package is not installed on the system, the service and/or socket will still be masked. If the package is installed due to an approved requirement to host a web server, the associated service and/or socket would need to be unmasked before it could be enabled and/or started.

#### Audit

Run the following command to verify `httpd` and `nginx` are not installed:

```
# rpm -q httpd nginx

package httpd is not installed
package nginx is not installed
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following command to verify `httpd.socket`, `httpd.service`, and `nginx.service` are not enabled:

```
# systemctl is-enabled httpd.socket httpd.service nginx.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `httpd.socket`, `httpd.service`, and `nginx.service` are not active:

```
# systemctl is-active httpd.socket httpd.service nginx.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:**

- Other web server packages may exist. They should also be audited, if not required and authorized by local site policy

- If the package is required for a dependency: `o` Ensure the dependent package is approved by local site policy `o` Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `httpd.socket`, `httpd.service`, and `nginx.service`, and remove `httpd` and `nginx` packages:

```
# systemctl stop httpd.socket httpd.service nginx.service
# dnf remove httpd nginx
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following commands to stop and mask `httpd.socket`, `httpd.service`, and `nginx.service`:

```
# systemctl stop httpd.socket httpd.service nginx.service
# systemctl mask httpd.socket httpd.service nginx.service
```

**Note:** Other web server packages may exist. If not required and authorized by local site policy, they should also be removed. If the package is required for a dependency, the service and socket should be stopped and masked.

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-19"></a>

### 2.1.19 Ensure xinetd services are not in use (Automated)

*PDF pages 541-543*

> **Derived for automation** (not CIS text): packages query: xinetd; packages remove: xinetd; systemctl is-enabled: xinetd.service; systemctl is-active: xinetd.service; systemctl stop: xinetd.service; systemctl mask: xinetd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The eXtended InterNET Daemon (`xinetd`) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `xinetd` services required, it is recommended that the package be removed to reduce the attack surface are of the system.

**Note:** If an `xinetd` service or services are required, ensure that any `xinetd` service not required is stopped and masked

#### Impact

There may be packages that are dependent on the `xinetd` package. If the `xinetd` package is removed, these dependent packages will be removed as well. Before removing the `xinetd` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the avahi-daemon.socket and avahi-daemon.service leaving the avahi package installed.

#### Audit

Run the following command to verify the `xinetd` package is not installed:

```
# rpm -q xinetd

package xinetd is not installed
```

**- OR -**

**- IF -** the `xinetd` package is required as a dependency: Run the following command to verify `xinetd.service` is not enabled:

```
# systemctl is-enabled xinetd.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `xinetd.service` is not active:

```
# systemctl is-active xinetd.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `xinetd.service`, and remove the `xinetd` package:

```
# systemctl stop xinetd.service
# dnf remove xinetd
```

**- OR -**

**- IF -** the `xinetd` package is required as a dependency: Run the following commands to stop and mask the `xinetd.service`:

```
# systemctl stop xinetd.service
# systemctl mask xinetd.service
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-20"></a>

### 2.1.20 Ensure X window server services are not in use (Automated)

*PDF pages 544-545*

> **Derived for automation** (not CIS text): packages query: xorg-x11-server-common; packages remove: xorg-x11-server-common; STIG RHEL-08-040320

#### Profile Applicability

- Level 2 - Server

- STIG

#### Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Impact

If a Graphical Desktop Manager (GDM) is in use on the system, there may be a dependency on the `xorg-x11-server-common` package. If the GDM is required and approved by local site policy, the package should **not** be removed.

Many Linux systems run applications which require a Java runtime. Some Linux Java packages have a dependency on specific X Windows xorg-x11-fonts. One workaround to avoid this dependency is to use the "headless" Java packages for your specific Java runtime.

#### Audit

**- IF -** a Graphical Desktop Manager or X-Windows server is not required and approved by local site policy: Run the following command to Verify X Windows Server is not installed.

```
# rpm -q xorg-x11-server-common

package xorg-x11-server-common is not installed
```

#### Remediation

**- IF -** a Graphical Desktop Manager or X-Windows server is not required and approved by local site policy: Run the following command to remove the X Windows Server packages:

```
# dnf remove xorg-x11-server-common
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230553
Rule ID: SV-230553r809324
STIG ID: RHEL-08-040320
Severity: CAT II
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-21"></a>

### 2.1.21 Ensure only approved services are listening on a network interface (Manual)

*PDF pages 546-548*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A network port is identified by its number, the associated IP address, and the type of the communication protocol such as TCP or UDP.

A listening port is a network port on which an application or process listens on, acting as a communication endpoint.

Each listening port can be open or closed (filtered) using a firewall. In general terms, an open port is a network port that accepts incoming packets from remote locations.

#### Rationale

Services listening on the system pose a potential risk as an attack vector. These services should be reviewed, and if not required, the service should be stopped, and the package containing the service should be removed. If required packages have a dependency, the service should be stopped and masked to reduce the attack surface of the system.

#### Impact

There may be packages that are dependent on the service's package. If the service's package is removed, these dependent packages will be removed as well. Before removing the service's package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `<service_name>.socket` and `<service_name>.service` leaving the service's package installed.

#### Audit

Run the following command:

```
# ss -plntu
```

Review the output to ensure:

- All services listed are required on the system and approved by local site policy.

- Both the port and interface the service is listening on are approved by local site policy.

- If a listed service is not required: `o` Remove the package containing the service `o` **- IF -** the service's package is required for a dependency, stop and mask the service and/or socket

#### Remediation

Run the following commands to stop the service and remove the package containing the service:

```
# systemctl stop <service_name>.socket <service_name>.service
# dnf remove <package_name>
```

**- OR -** If required packages have a dependency: Run the following commands to stop and mask the service and socket:

```
# systemctl stop <service_name>.socket <service_name>.service
# systemctl mask <service_name>.socket <service_name>.service
```

**Note:** replace `<service_name>` with the appropriate service name.

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1210, T1210.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-1-22"></a>

### 2.1.22 Ensure automated bug reporting tools are not installed (Automated)

*PDF pages 549-550*

> **Derived for automation** (not CIS text): STIG RHEL-08-040001

#### Profile Applicability

- STIG

#### Description

The operating system must not have any automated bug reporting tools installed.

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

Examples of non-essential capabilities include, but are not limited to, games, software packages, tools, and demonstration software not related to requirements or providing a wide array of functionality not required for every mission, but which cannot be disabled.

Verify the operating system is configured to disable non-essential capabilities. The most secure way of ensuring a non-essential capability is disabled is to not have the capability installed.

#### Audit

Check to see if any automated bug reporting packages are installed with the following command:

```
# dnf list installed abrt*
```

If any automated bug reporting package is installed, this is a finding.

#### Remediation

Configure the operating system to disable non-essential capabilities by removing automated bug reporting packages from the system with the following command:

```
# dnf remove abrt*
```

#### References

1. NIST SP 800-53 Revision 4 :: CM-7 a NIST SP 800-53 Revision 5 :: CM-7 a

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230488
Rule ID: SV-230488r627750
STIG ID: RHEL-08-040001
Severity: CAT II
```

<a id="rec-2-1-23"></a>

### 2.1.23 Ensure mail transfer agents are configured for local-only mode (Automated)

*PDF pages 551-553*

> **Derived for automation** (not CIS text): systemctl restart: postfix

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

#### Audit

Run the following script to verify that the MTA is not listening on any non-loopback address `( 127.0.0.1 or ::1)`:

```
#!/usr/bin/env bash

{
   a_output=(); a_output2=(); a_port_list=("25" "465" "587")
   for l_port_number in "${a_port_list[@]}"; do
      if ss -plntu | grep -P -- ':'"$l_port_number"'\b' | grep -Pvq -- '\h+(127\.0\.0\.1|\[?::1\]?):'"$l_port_number"'\b'; then
         a_output2+=(" - Port \"$l_port_number\" is listening on a non-loopback network interface")
      else
         a_output+=(" - Port \"$l_port_number\" is not listening on a non-loopback network interface")
      fi
   done
   if command -v postconf &> /dev/null; then
      l_interfaces="$(postconf -n inet_interfaces)"
   elif command -v exim &> /dev/null; then
      l_interfaces="$(exim -bP local_interfaces)"
   elif command -v sendmail &> /dev/null; then
      l_interfaces="$(grep -i "0 DaemonPortOptions=" /etc/mail/sendmail.cr | grep -oP '?<=Addr=)[^,+]+')"
   fi
   if [ -n "$l_interfaces" ]; then
      if grep -Pqi '\ball\b' <<< "$l_interfaces"; then
         a_output2+=(" - MTA is bound to all network interfaces")
      elif ! grep -Pqi '(inet_interfaces\h*=\h*)?(0\.0\.0\.0|::1|loopback-only)' <<< "$l_interfaces"; then
         a_output2+=(" - MTA is bound to a network interface" " \"$l_interfaces\"")
      else
         a_output+=(" - MTA is not bound to a non loopback network interface" "   \"$l_interfaces\"")
      fi
   else
      a_output+=(" - MTA not detected or in use")
   fi
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}"
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" "  * Reasons for audit failure *" "${a_output2[@]}" ""
      [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "- Correctly set:" "${a_output[@]}"
   fi
}
```

#### Remediation

Edit `/etc/postfix/main.cf` and add the following line to the RECEIVING MAIL section. If the line already exists, change it to look like the line below:

```
inet_interfaces = loopback-only
```

Run the following command to restart `postfix`:

```
# systemctl restart postfix
```

**Note:**

- This remediation is designed around the postfix mail server.

- Depending on your environment you may have an alternative MTA installed such as sendmail. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1018, T1018.000, T1210, T1210.000 TA0008 M1042

<a id="rec-2-1-24"></a>

### 2.1.24 Ensure the sendmail package is not installed (Automated)

*PDF pages 554-555*

> **Derived for automation** (not CIS text): packages remove: sendmail; STIG RHEL-08-040002

#### Profile Applicability

- STIG

#### Description

The operating system must not have the sendmail package installed.

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

Examples of non-essential capabilities include, but are not limited to, games, software packages, tools, and demonstration software not related to requirements or providing a wide array of functionality not required for every mission, but which cannot be disabled.

Verify the operating system is configured to disable non-essential capabilities. The most secure way of ensuring a non-essential capability is disabled is to not have the capability installed.

#### Audit

Check to see if the sendmail package is installed with the following command:

```
# dnf list installed sendmail
```

If the sendmail package is installed, this is a finding.

#### Remediation

Configure the operating system to disable non-essential capabilities by removing the sendmail package from the system with the following command:

```
# dnf remove sendmail
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-7 a

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version 1, Release: 14 Benchmark Date: 24 APR 2024

Vul ID: V-230489
Rule ID: SV-230489r627750
STIG ID: RHEL-08-040002
Severity: CAT II
```

<a id="rec-2-1-25"></a>

### 2.1.25 Ensure the rsh-server package is not installed (Automated)

*PDF pages 556-557*

> **Derived for automation** (not CIS text): packages remove: rsh-server; STIG RHEL-08-040010

#### Profile Applicability

- STIG

#### Description

The operating system must not have the rsh-server package installed.

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

The rsh-server service provides an unencrypted remote access service that does not provide for the confidentiality and integrity of user passwords or the remote session and has very weak authentication.

If a privileged user were to log on using this service, the privileged user password could be compromised.

Satisfies: SRG-OS-000095-GPOS-00049, SRG-OS-000074-GPOS-00042

#### Audit

Check to see if the rsh-server package is installed with the following command:

```
# dnf list installed rsh-server
```

If the rsh-server package is installed, this is a finding.

#### Remediation

Configure the operating system to disable non-essential capabilities by removing the rsh-server package from the system with the following command:

```
# dnf remove rsh-server
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-7 a

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230492
Rule ID: SV-230492r627750
STIG ID: RHEL-08-040010
Severity: CAT I
```

<a id="rec-2-1-26"></a>

### 2.1.26 Ensure system daemons are prevented from using Kerberos for authentication (Automated)

*PDF pages 558-559*

> **Derived for automation** (not CIS text): STIG RHEL-08-010161

#### Profile Applicability

- STIG

#### Description

Kerberos is a passwordless computer network security authentication protocol that was created by MIT to help solve network security problems

#### Rationale

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity, and DoD data may be compromised.

Operating systems utilizing encryption are required to use FIPS-compliant mechanisms for authenticating to cryptographic modules.

The key derivation function (KDF) in Kerberos is not FIPS compatible. Ensuring the system does not have any keytab files present prevents system daemons from using Kerberos for authentication. A keytab is a file containing pairs of Kerberos principals and encrypted keys.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements. This allows for Security Levels 1, 2, 3, or 4 for use on a general-purpose computing system.

#### Audit

**- IF -** the system is a server utilizing krb5-server-1.17-18.el8.x86_64 **- OR -** the system is a workstation utilizing krb5-workstation-1.17-18.el8.x86_64 or newer, this requirement is not applicable. Run the following command to verify there are no available keytab files:

```
# find /etc -mount -maxdepth 1 -type f -name '*.keytab'
```

Nothing should be returned

#### Remediation

Configure the operating system to prevent system daemons from using Kerberos for authentication. Run the following command to remove any files with the .keytab extension from the operating system:

```
# find /etc -mount -maxdepth 1 -type f -name '*.keytab' -exec rm -f {} +
```

#### References

1. NIST SP 800-53 :: IA-7

2. NIST SP 800-53A :: IA-7.1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Red Hat Enterprise Linux 8

```
Red Hat Enterprise Linux 8 STIG
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230238
RULE ID: SV-230238r646862
STIG ID: RHEL-08-010161
SEVERITY: CAT II
```

<a id="rec-2-1-27"></a>

### 2.1.27 Ensure the operating system is configured to mask the debug-shell systemd service (Automated)

*PDF pages 560-561*

> **Derived for automation** (not CIS text): systemctl status: debug-shell.service; systemctl mask: debug-shell.service; STIG RHEL-08-040180

#### Profile Applicability

- STIG

#### Description

The debug-shell systemd service must be disabled.

#### Rationale

The debug-shell requires no authentication and provides root privileges to anyone who has physical access to the machine. While this feature is disabled by default, masking it adds an additional layer of assurance that it will not be enabled via a dependency in systemd. This also prevents attackers with physical access from trivially bypassing security on the machine through valid troubleshooting configurations and gaining root access when the system is rebooted.

#### Audit

Verify the operating system is configured to mask the debug-shell systemd service with the following command:

```
# systemctl status debug-shell.service

debug-shell.service
Loaded: masked (Reason: Unit debug-shell.service is masked.)
Active: inactive (dead)
```

If the "debug-shell.service" is loaded and not masked, this is a finding.

#### Remediation

Configure the system to mask the debug-shell systemd service with the following command:

```
# systemctl mask debug-shell.service

Created symlink /etc/systemd/system/debug-shell.service -> /dev/null
```

Reload the daemon to take effect.

```
# systemctl daemon-reload
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230532
Rule ID: SV-230532r627750
STIG ID: RHEL-08-040180
Severity: CAT II
```

<a id="rec-2-1-28"></a>

### 2.1.28 Ensure the gssproxy package has not been installed on the system (Automated)

*PDF pages 562-563*

> **Derived for automation** (not CIS text): packages remove: gssproxy; STIG RHEL-08-040370

#### Profile Applicability

- STIG

#### Description

The gssproxy package must not be installed unless it is mission essential.

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

The gssproxy package is a proxy for GSS API credential handling and could expose secrets on some networks. It is not needed for normal function of the OS.

#### Audit

Verify the gssproxy package has not been installed on the system with the following commands:

```
# dnf list installed gssproxy

gssproxy.x86_64 0.8.0-14.el8 @anaconda
```

If the gssproxy package is installed and is not documented with the Information System Security Officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Document the gssproxy package with the ISSO as an operational requirement or remove it from the system with the following command:

```
# dnf remove gssproxy
```

#### References

1. NIST SP 800-53 :: CM-7

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230559
Rule ID: SV-230559r646887
STIG ID: RHEL-08-040370
Severity: CAT II
```

<a id="rec-2-1-29"></a>

### 2.1.29 Ensure the iprutils package has not been installed on the system (Automated)

*PDF pages 564-565*

> **Derived for automation** (not CIS text): packages remove: iprutils; STIG RHEL-08-040380

#### Profile Applicability

- STIG

#### Description

The iprutils package must not be installed unless it is mission essential.

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

The iprutils package provides a suite of utilities to manage and configure SCSI devices supported by the ipr SCSI storage device driver.

#### Audit

Verify the iprutils package has not been installed on the system with the following commands:

```
# dnf list installed iprutils

iprutils.x86_64 2.4.18.1-1.el8 @anaconda
```

If the iprutils package is installed and is not documented with the Information System Security Officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Document the iprutils package with the ISSO as an operational requirement or remove it from the system with the following command:

```
# dnf remove iprutils
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230560
Rule ID: SV-230560r627750
STIG ID: RHEL-08-040380
Severity: CAT II
```

<a id="rec-2-1-30"></a>

### 2.1.30 Ensure the krb5-server package has not been installed on the system (Automated)

*PDF pages 566-567*

> **Derived for automation** (not CIS text): packages remove: krb5-server; STIG RHEL-08-010163

#### Profile Applicability

- STIG

#### Description

The krb5-server package must not be installed.

#### Rationale

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity, and DoD data may be compromised.

RHEL 8 operating systems utilizing encryption are required to use FIPS-compliant mechanisms for authenticating to cryptographic modules.

Currently, Kerberos does not utilize FIPS 140-2 cryptography.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements. This allows for Security Levels 1, 2, 3, or 4 for use on a general-purpose computing system.

#### Audit

Verify the krb5-server package has not been installed on the system with the following commands: If the system is a workstation or is utilizing krb5-server-1.17-18.el8.x86_64 or newer, this is Not Applicable

```
# dnf list installed krb5-server

krb5-server.x86_64 1.17-9.el8 repository
```

If the krb5-server package is installed and is not documented with the Information System Security Officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Document the krb5-server package with the ISSO as an operational requirement or remove it from the system with the following command:

```
# dnf remove krb5-server
```

#### References

1. NIST SP 800-53 :: IA-7

2. NIST SP 800-53A :: IA-7.1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-237640
Rule ID: SV-237640r646890
STIG ID: RHEL-08-010163
Severity: CAT II
```

<a id="rec-2-1-31"></a>

### 2.1.31 Ensure a TFTP server has not been installed on the system (Automated)

*PDF pages 568-569*

> **Derived for automation** (not CIS text): packages remove: tftp-server; STIG RHEL-08-040190

#### Profile Applicability

- STIG

#### Description

The Trivial File Transfer Protocol (TFTP) server package must not be installed if not required for operational support.

#### Rationale

If TFTP is required for operational support (such as the transmission of router configurations) its use must be documented with the Information System Security Officer (ISSO), restricted to only authorized personnel, and have access control rules established.

#### Audit

Verify a TFTP server has not been installed on the system with the following command:

```
# dnf list installed tftp-server

tftp-server.x86_64 5.2-24.el8
```

If TFTP is installed and the requirement for TFTP is not documented with the ISSO, this is a finding.

#### Remediation

Remove the TFTP package from the system with the following command:

```
# dnf remove tftp-server
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230533
Rule ID: SV-230533r627750
STIG ID: RHEL-08-040190
Severity: CAT I
```

<a id="rec-2-1-32"></a>

### 2.1.32 Ensure the tuned package has not been installed on the system (Automated)

*PDF pages 570-571*

> **Derived for automation** (not CIS text): packages remove: tuned; STIG RHEL-08-040390

#### Profile Applicability

- STIG

#### Description

The tuned package must not be installed unless it is mission essential.

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

The tuned package contains a daemon that tunes the system settings dynamically. It does so by monitoring the usage of several system components periodically. Based on that information, components will then be put into lower or higher power savings modes to adapt to the current usage. The tuned package is not needed for normal OS operations.

#### Audit

Verify the tuned package has not been installed on the system with the following commands:

```
# dnf list installed tuned
tuned.noarch 2.12.0-3.el8 @anaconda
```

If the tuned package is installed and is not documented with the Information System Security Officer (ISSO) as an operational requirement, this is a finding.

#### Remediation

Document the tuned package with the ISSO as an operational requirement or remove it from the system with the following command:

```
# dnf remove tuned
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230561
Rule ID: SV-230561r627750
STIG ID: RHEL-08-040390
Severity: CAT II
```

<a id="rec-2-1-33"></a>

### 2.1.33 Ensure the operating system has enabled the hardware random number generator entropy gatherer service (Automated)

*PDF pages 572-573*

> **Derived for automation** (not CIS text): systemctl is-enabled: rngd; systemctl is-active: rngd; systemctl start: rngd.service; systemctl enable: rngd.service; STIG RHEL-08-010471

#### Profile Applicability

- STIG

#### Description

The operating system must enable the hardware random number generator entropy gatherer service.

#### Rationale

The most important characteristic of a random number generator is its randomness, namely its ability to deliver random numbers that are impossible to predict. Entropy in computer security is associated with the unpredictability of a source of randomness. The random source with high entropy tends to achieve a uniform distribution of random values. Random number generators are one of the most important building blocks of cryptosystems.

The rngd service feeds random data from hardware device to kernel random device. Quality (non-predictable) random number generation is important for several security functions (i.e., ciphers).

#### Audit

Check that the operating system has enabled the hardware random number generator entropy gatherer service. Verify the rngd service is enabled and active with the following commands:

```
# systemctl is-enabled rngd

enabled

# systemctl is-active rngd

active
```

If the service is not "enable and "active", this is a finding.

#### Remediation

Start the rngd service, and enable the rngd service with the following commands:

```
# systemctl start rngd.service

# systemctl enable rngd.service
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230285
Rule ID: SV-230285r928587
STIG ID: RHEL-08-010471
Severity: CAT III
```

<a id="rec-2-1-34"></a>

### 2.1.34 Ensure the operating system is configured to prevent unrestricted mail relaying (Automated)

*PDF pages 574-575*

> **Derived for automation** (not CIS text): STIG RHEL-08-040290

#### Profile Applicability

- STIG

#### Description

The operating system must be configured to prevent unrestricted mail relaying.

#### Rationale

If unrestricted mail relaying is permitted, unauthorized senders could use this host as a mail relay for the purpose of sending spam or other unauthorized activity.

#### Audit

Verify the system is configured to prevent unrestricted mail relaying. Determine if "postfix" is installed with the following commands:

```
# dnf list installed postfix

postfix.x86_64 2:3.3.1-9.el8
```

If postfix is not installed, this is Not Applicable. If postfix is installed, determine if it is configured to reject connections from unknown or untrusted networks with the following command:

```
# postconf -n smtpd_client_restrictions

smtpd_client_restrictions = permit_mynetworks, reject
```

If the "smtpd_client_restrictions" parameter contains any entries other than "permit_mynetworks" and "reject", this is a finding.

#### Remediation

If "postfix" is installed, modify the "/etc/postfix/main.cf" file to restrict client connections to the local network with the following command:

```
# postconf -e 'smtpd_client_restrictions = permit_mynetworks,reject'
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230550
Rule ID: SV-230550r627750
STIG ID: RHEL-08-040290
Severity: CAT II
```

<a id="rec-2-1-35"></a>

### 2.1.35 Ensure the TFTP daemon is configured to operate in secure mode (Automated)

*PDF pages 576-577*

> **Derived for automation** (not CIS text): STIG RHEL-08-040350

#### Profile Applicability

- STIG

#### Description

If the Trivial File Transfer Protocol (TFTP) server is required, the TFTP daemon must be configured to operate in secure mode.

#### Rationale

Restricting TFTP to a specific directory prevents remote users from copying, transferring, or overwriting system files.

#### Audit

Verify the TFTP daemon is configured to operate in secure mode with the following commands:

```
# dnf list installed tftp-server

tftp-server.x86_64 x.x-x.el8
```

If a TFTP server is not installed, this is Not Applicable. If a TFTP server is installed, check for the server arguments with the following command:

```
# grep server_args /etc/xinetd.d/tftp

server_args = -s /var/lib/tftpboot
```

If the "server_args" line does not have a "-s" option, and a subdirectory is not assigned, this is a finding.

#### Remediation

Configure the TFTP daemon to operate in secure mode by adding the following line to "/etc/xinetd.d/tftp" (or modify the line to have the required value):

```
server_args = -s /var/lib/tftpboot
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230557
Rule ID: SV-230557r627750
STIG ID: RHEL-08-040350
Severity: CAT II
```

## 2.2 Configure Client Services

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

**Note:** This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-2-1"></a>

### 2.2.1 Ensure ftp client is not installed (Automated)

*PDF pages 579-580*

> **Derived for automation** (not CIS text): packages query: ftp; packages remove: ftp

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

FTP (File Transfer Protocol) is a traditional and widely used standard tool for transferring files between a server and clients over a network, especially where no authentication is necessary (permits anonymous users to connect to a server).

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended SFTP be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `ftp` is not installed:

```
# rpm -q ftp

package ftp is not installed
```

#### Remediation

Run the following command to remove `ftp`:

```
# dnf remove ftp
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure ldap client is not installed (Automated)

*PDF pages 581-582*

> **Derived for automation** (not CIS text): packages query: openldap-clients; packages remove: openldap-clients

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP client, it is recommended that the software be removed to reduce the potential attack surface.

#### Impact

Removing the LDAP client will prevent or inhibit using LDAP for authentication in your environment.

#### Audit

Run the following command to verify that the `openldap-clients` package is not installed:

```
# rpm -q openldap-clients

package openldap-clients is not installed
```

#### Remediation

Run the following command to remove the `openldap-clients` package:

```
# dnf remove openldap-clients
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure nis client is not installed (Automated)

*PDF pages 583-584*

> **Derived for automation** (not CIS text): packages query: ypbind; packages remove: ypbind

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client ( `ypbind` ) was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following command to verify that the `ypbind` package is not installed:

```
# rpm -q ypbind

package ypbind is not installed
```

#### Remediation

Run the following command to remove the ypbind package:

```
# dnf remove ypbind
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure telnet client is not installed (Automated)

*PDF pages 585-586*

> **Derived for automation** (not CIS text): packages query: telnet; packages remove: telnet

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `telnet` package contains the `telnet` client, which allows users to start connections to other systems via the telnet protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow an unauthorized user to steal credentials. The `ssh` package provides an encrypted session and stronger security and is included in most Linux distributions.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following command to verify that the `telnet` package is not installed:

```
# rpm -q telnet

package telnet is not installed
```

#### Remediation

Run the following command to remove the `telnet` package:

```
# dnf remove telnet
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1040, T1040.000, T1203, T1203.000, T1543, T1543.002 TA0006, TA0008 M1041, M1042

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure tftp client is not installed (Automated)

*PDF pages 587-588*

> **Derived for automation** (not CIS text): packages query: tftp; packages remove: tftp

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Trivial File Transfer Protocol (TFTP) is a simple protocol for exchanging files between two TCP/IP machines. TFTP servers allow connections from a TFTP Client for sending and receiving files.

#### Rationale

TFTP does not have built-in encryption, access control or authentication. This makes it very easy for an attacker to exploit TFTP to gain access to files

#### Audit

Run the following command to verify `tftp` is not installed:

```
# rpm -q tftp

package tftp is not installed
```

#### Remediation

Run the following command to remove `tftp`:

```
# dnf remove tftp
```

#### References

1. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1203, T1203.000, T1543, T1543.002 TA0008 M1042

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure krb5-workstation is not installed (Automated)

*PDF pages 589-590*

> **Derived for automation** (not CIS text): packages query: krb5-workstation; packages remove: krb5-workstation; packages update: dnf; STIG RHEL-08-010162

#### Profile Applicability

- STIG

#### Description

Kerberos is a network authentication system. The krb5-workstation package contains the basic Kerberos programs `kinit`, `klist`, `kdestroy`, `kpasswd`.

#### Rationale

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity

Operating systems utilizing encryption are required to use FIPS-compliant mechanisms for authenticating to cryptographic modules.

Currently, Kerberos does not utilize FIPS 140-2 cryptography.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements. This allows for Security Levels 1, 2, 3, or 4 for use on a general-purpose computing system.

#### Impact

This package may be required for Kerberos authentication

#### Audit

Verify the krb5-workstation package has not been installed on the system with the following commands: If the system is a server or is utilizing krb5-workstation-1.17-18.el8.x86_64 or newer, this is Not Applicable. Run the following command to verify the `krb5-workstation` package is not installed **-** **OR -** version 1.17-18 or later

```
# rpm -q krb5-workstation
```

Example output:

```
package krb5-workstation is not installed
   - OR -
krb5-workstation-1.17-18.el8.x86_64
```

**Note:** If the krb5-workstation package is installed verify that it is documented and approved by local site policy

#### Remediation

Document the krb5-workstation package with the ISSO as an operational requirement or remove it from the system with the following command: Run the following command to remove the `krb5-workstation` package:

```
# dnf remove krb5-workstation
```

**- OR -** Run the following command to update the `krb5-workstation` package if it is required and approved by local site policy:

```
# dnf update krb5-workstation
```

#### References

1. NIST SP 800-53 :: IA-7

2. NIST SP 800-53A :: IA-7.1

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Red Hat Enterprise Linux 8

```
Red Hat Enterprise Linux 8 STIG
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

GROUP ID: V-230239
RULE ID: SV-230239r646864
STIG ID: RHEL-08-010162
SEVERITY: CAT II
```

## 2.3 Configure Time Synchronization

It is recommended that systems be configured to synchronize their time using a service such as `chrony`.

Virtual systems may be configured to receive their time synchronization from their host system.

The host system must be configured to synchronize its time from an authoritative source to be considered compliant with this section.

Any "physical" clock present on a system should be synchronized from an authoritative time source.

**Only one time synchronization method should be in use on the system**

**Notes:** Only the section related to the time synchronization method in use on the system should be followed, all other time synchronization recommendations should be skipped

<a id="rec-2-3-1"></a>

### 2.3.1 Ensure time synchronization is in use (Automated)

*PDF pages 592-593*

> **Derived for automation** (not CIS text): packages query: chrony; packages install: chrony

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

**Note:** If another method for time synchronization is being used, this section may be skipped.

#### Rationale

Time synchronization is important to support time sensitive security mechanisms like Kerberos and also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Audit

Run the following commands to verify that `chrony` is installed:

```
# rpm -q chrony

chrony-<version>
```

#### Remediation

Run the following command to install `chrony`:

```
# dnf install chrony
```

#### References

1. NIST SP 800-53 Rev. 5: AU-3, AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

On systems where host based time synchronization is not available, verify that `chrony` is installed.

On systems where host based time synchronization is available consult your documentation and verify that host based synchronization is in use.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1070, T1070.002, T1562, T1562.001 TA0005

<a id="rec-2-3-2"></a>

### 2.3.2 Ensure chrony is configured (Automated)

*PDF pages 594-597*

> **Derived for automation** (not CIS text): systemctl reload: chronyd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

- server `o` The server directive specifies an NTP server which can be used as a time source. The client-server relationship is strictly hierarchical: a client might synchronize its system time to that of the server, but the server’s system time will never be influenced by that of a client. `o` This directive can be used multiple times to specify multiple servers. `o` The directive is immediately followed by either the name of the server, or its IP address.

- pool `o` The syntax of this directive is similar to that for the server directive, except that it is used to specify a pool of NTP servers rather than a single NTP server. The pool name is expected to resolve to multiple addresses which might change over time. `o` This directive can be used multiple times to specify multiple pools. `o` All options valid in the server directive can be used in this directive too.

#### Rationale

Time synchronization is important to support time sensitive security mechanisms and to ensure log files have consistent time records across the enterprise to aid in forensic investigations

#### Audit

Run the following script to ensure `chrony` is configured with an authorized timeserver:

```
#!/usr/bin/env bash

{
   a_output=() a_output2=() a_config_files=("/etc/chrony.conf")
   l_include='(confdir|sourcedir)' l_parameter_name='(server|pool)' l_parameter_value='.+'
   while IFS= read -r l_conf_loc; do
      l_dir="" l_ext=""
      if [ -d "$l_conf_loc" ]; then
         l_dir="$l_conf_loc" l_ext="*"
      elif  grep -Psq '\/\*\.([^#/\n\r]+)?\h*$' <<< "$l_conf_loc" || [ -f "$(readlink -f "$l_conf_loc")" ]; then
         l_dir="$(dirname "$l_conf_loc")" l_ext="$(basename "$l_conf_loc")"
      fi
      if [[ -n "$l_dir" && -n "$l_ext" ]]; then
         while IFS= read -r -d $'\0' l_file_name; do
            [ -f "$(readlink -f "$l_file_name")" ] && a_config_files+=("$(readlink -f "$l_file_name")")
         done < <(find -L "$l_dir" -type f -name "$l_ext" -print0 2>/dev/null)
      fi
   done < <(awk '$1~/^\s*'"$l_include"'$/{print $2}' "${a_config_files[*]}" 2>/dev/null)
   for l_file in "${a_config_files[@]}"; do
      l_parameter_line="$(grep -Psi '^\h*'"$l_parameter_name"'(\h+|\h*:\h*)'"$l_parameter_value"'\b' "$l_file")"
      [ -n "$l_parameter_line" ] && a_output+=("  - Parameter: \"$(tr -d '()' <<< ${l_parameter_name//|/ or })\"" \
      "    Exists in the file: \"$l_file\" as:" "$l_parameter_line")
   done
   [ "${#a_output[@]}" -le "0" ] && a_output2+=("  - Parameter: \"$(tr -d '()' <<< ${l_parameter_name//|/ or })\"" \
   "    Does not exist in the chrony configuration")
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}" ""
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}"
   fi
}
```

#### Remediation

Edit `/etc/chrony.conf` or a file ending in `.sources` in `/etc/sources.d/` and add or edit server or pool lines as appropriate according to local site policy: Edit the `Chrony` configuration and add or edit the server and/or pool lines returned by the Audit Procedure as appropriate according to local site policy

```
<[server|pool]> <[remote-server|remote-pool]>
```

Example script to add a drop-in configuration for the `pool` directive:

```
#!/usr/bin/env bash

{
   [ ! -d "/etc/sources.d/" ] && mkdir /etc/sources.d/
   printf '%s\n' "" "#The maxsources option is unique to the pool directive" \
   "pool time.nist.gov iburst maxsources 4" >> /etc/sources.d/60-sources.sources
   chronyc reload sources &>/dev/null
}
```

Example script to add a drop-in configuration for the `server` directive:

```
#!/usr/bin/env bash

{
   [ ! -d "/etc/sources.d/" ] && mkdir /etc/sources.d/
   printf '%s\n' "" "server time-a-g.nist.gov iburst" "server 132.163.97.3 iburst" \
   "server time-d-b.nist.gov iburst" >> /etc/sources.d/60-sources.sources
   chronyc reload sources &>/dev/null
}
```

Run the following command to reload the `chronyd` config:

```
# systemctl reload-or-restart chronyd
```

#### References

1. NIST SP 800-53 Rev. 5: AU-3, AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

On systems where host based time synchronization is not available, verify that `chrony` is installed.

On systems where host based time synchronization is available consult your documentation and verify that host based synchronization is in use.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1070, T1070.002 TA0002 M1022

<a id="rec-2-3-3"></a>

### 2.3.3 Ensure chrony is not run as the root user (Automated)

*PDF pages 598-598*

> **Derived for automation** (not CIS text): systemctl reload: chronyd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The file `/etc/sysconfig/chronyd` allows configuration of options for `chrony` to include the user `chrony` is run as. By default, this is set to the user `chrony`

#### Rationale

Services should not be set to run as the root user

#### Audit

Run the following command to verify that `chrony` isn't configured to run as the `root` user:

```
# grep -Psi -- '^\h*OPTIONS=\"?\h*([^#\n\r]+\h+)?-u\h+root\b' /etc/sysconfig/chronyd

Nothing should be returned
```

#### Remediation

Edit the file `/etc/sysconfig/chronyd` and add or modify the following line to remove "`-u root`" from any `OPTIONS=` argument: Example:

```
OPTIONS="-F 2"
```

Run the following command to reload the `chronyd.service` configuration:

```
# systemctl reload-or-restart chronyd.service
```

#### Default Value

OPTIONS="-F 2"

<a id="rec-2-3-4"></a>

### 2.3.4 Ensure the operating system is securely comparing internal information system clocks at least every 24 hours with an NTP server (Automated)

*PDF pages 599-601*

> **Derived for automation** (not CIS text): STIG RHEL-08-030740

#### Profile Applicability

- STIG

#### Description

must securely compare internal information system clocks at least every 24 hours with a server synchronized to an authoritative time source, such as the United States Naval Observatory (USNO) time servers, or a time server designated for the appropriate DoD network (NIPRNet/SIPRNet), and/or the Global Positioning System (GPS).

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Synchronizing internal information system clocks provides uniformity of time stamps for information systems with multiple system clocks and systems connected over a network.

Organizations should consider endpoints that may not have regular access to the authoritative time server (e.g., mobile, teleworking, and tactical endpoints).

If time stamps are not consistently applied and there is no common time reference, it is difficult to perform forensic analysis.

Time stamps generated by the operating system include date and time. Time is commonly expressed in Coordinated Universal Time (UTC), a modern continuation of Greenwich Mean Time (GMT), or local time with an offset from UTC.

RHEL 8 operating systems utilize the "timedatectl" command to view the status of the "systemd-timesyncd.service". The "timedatectl" status will display the local time, UTC, and the offset from UTC.

Note that USNO offers authenticated NTP service to DoD and U.S. Government agencies operating on the NIPR and SIPR networks. Visit https://www.usno.navy.mil/USNO/time/ntp/dod-customers for more information.

Satisfies: SRG-OS-000355-GPOS-00143, SRG-OS-000356-GPOS-00144, SRG-OS-000359-GPOS-00146

#### Audit

Verify the operating system is securely comparing internal information system clocks at least every 24 hours with an NTP server with the following commands:

```
# grep maxpoll /etc/chrony.conf

server 0.us.pool.ntp.mil iburst maxpoll 16
```

If the "maxpoll" option is set to a number greater than 16 or the line is commented out, this is a finding. Verify the "chrony.conf" file is configured to an authoritative DoD time source by running the following command:

```
# grep -i server /etc/chrony.conf
server 0.us.pool.ntp.mil
```

If the parameter "server" is not set or is not set to an authoritative DoD time source, this is a finding.

#### Remediation

Configure the operating system to securely compare internal information system clocks at least every 24 hours with an NTP server by adding/modifying the following line in the /etc/chrony.conf file.

```
server [ntp.server.name] iburst maxpoll 16
```

#### References

1. NIST SP 800-53 Revision 4 :: AU-8 (1) (a)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230484
Rule ID: SV-230484r877038
STIG ID: RHEL-08-030740
Severity: CAT II
```

<a id="rec-2-3-5"></a>

### 2.3.5 Ensure the operating system disables network management of the chrony daemon (Automated)

*PDF pages 602-603*

> **Derived for automation** (not CIS text): STIG RHEL-08-030742

#### Profile Applicability

- STIG

#### Description

The operating system must disable network management of the chrony daemon.

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Not exposing the management interface of the chrony daemon on the network diminishes the attack space.

RHEL 8 operating systems utilize the "timedatectl" command to view the status of the "systemd-timesyncd.service". The "timedatectl" status will display the local time, UTC, and the offset from UTC.

Note that USNO offers authenticated NTP service to DoD and U.S. Government agencies operating on the NIPR and SIPR networks. Visit https://www.usno.navy.mil/USNO/time/ntp/dod-customers for more information.

#### Audit

Verify the operating system disables network management of the chrony daemon with the following command:

```
# grep -w 'cmdport' /etc/chrony.conf

cmdport 0
```

If the "cmdport" option is not set to "0", is commented out or missing, this is a finding.

#### Remediation

Configure the operating system disable network management of the chrony daemon by adding/modifying the following line in the /etc/chrony.conf file.

```
cmdport 0
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-7 a

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230486
Rule ID: SV-230486r928593
STIG ID: RHEL-08-030742
Severity: CAT III
```

<a id="rec-2-3-6"></a>

### 2.3.6 Ensure the operating system disables the chrony daemon from acting as a server (Automated)

*PDF pages 604-605*

> **Derived for automation** (not CIS text): STIG RHEL-08-030741

#### Profile Applicability

- STIG

#### Description

The operating system must disable the chrony daemon from acting as a server.

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Minimizing the exposure of the server functionality of the chrony daemon diminishes the attack surface.

RHEL 8 operating systems utilize the "timedatectl" command to view the status of the "systemd-timesyncd.service". The "timedatectl" status will display the local time, UTC, and the offset from UTC.

Note that USNO offers authenticated NTP service to DoD and U.S. Government agencies operating on the NIPR and SIPR networks. Visit https://www.usno.navy.mil/USNO/time/ntp/dod-customers for more information.

#### Audit

Verify the operating system disables the chrony daemon from acting as a server with the following command:

```
# grep -w 'port' /etc/chrony.conf

port 0
```

If the "port" option is not set to "0", is commented out or missing, this is a finding.

#### Remediation

Configure the operating system to disable the chrony daemon from acting as a server by adding/modifying the following line in the "/etc/chrony.conf" file.

```
port 0
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-7 a

2. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230485
Rule ID: SV-230485r928590
STIG ID: RHEL-08-030741
Severity: CAT III
```

## 2.4 Job Schedulers

A job scheduler is used to execute jobs, commands, or shell scripts, at fixed times, dates, or intervals

## 2.4.1 Configure cron

`cron` is a time based job scheduler

**- IF -** `cron` is not installed on the system, this sub section can be skipped

**Note:** Other methods such as `systemd timers` exist for scheduling jobs. If another method is used `cron` should may be removed. The alternate method should be secured in accordance with local site policy

<a id="rec-2-4-1-1"></a>

### 2.4.1.1 Ensure cron daemon is enabled and active (Automated)

*PDF pages 608-609*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `cron` daemon is used to execute batch jobs on the system.

#### Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run, and `cron` is used to execute them.

#### Audit

**- IF -** cron is installed on the system: Run the following command to verify `cron` is enabled:

```
# systemctl list-unit-files | awk '$1~/^crond?\.service/{print $2}'

enabled
```

Run the following command to verify that `cron` is active:

```
# systemctl list-units | awk '$1~/^crond?\.service/{print $3}'

active
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to unmask, enable, and start `cron`:

```
# systemctl unmask "$(systemctl list-unit-files | awk '$1~/^crond?\.service/{print $1}')"
# systemctl --now enable "$(systemctl list-unit-files | awk '$1~/^crond?\.service/{print $1}')"
```

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.001 TA0005 M1018

<a id="rec-2-4-1-2"></a>

### 2.4.1.2 Ensure permissions on /etc/crontab are configured (Automated)

*PDF pages 610-611*

> **Derived for automation** (not CIS text): /etc/crontab owner=root group=root; /etc/crontab mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/crontab` file is used by `cron` to control its own jobs. The commands in this item make sure that root is the user and group owner of the file and that only the owner can access the file.

#### Rationale

This file contains information on what system jobs are run by cron. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.

#### Audit

**- IF -** cron is installed on the system: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/crontab

Access: (600/-rw-------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to set ownership and permissions on `/etc/crontab`:

```
# chown root:root /etc/crontab
# chmod og-rwx /etc/crontab
```

#### Default Value

Access: (644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-2-4-1-3"></a>

### 2.4.1.3 Ensure permissions on /etc/cron.hourly are configured (Automated)

*PDF pages 612-613*

> **Derived for automation** (not CIS text): /etc/cron.hourly/ owner=root group=root; /etc/cron.hourly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This directory contains system `cron` jobs that need to run on an hourly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

**- IF -** cron is installed on the system: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.hourly/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to set ownership and permissions on the `/etc/cron.hourly` directory:

```
# chown root:root /etc/cron.hourly/
# chmod og-rwx /etc/cron.hourly/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-2-4-1-4"></a>

### 2.4.1.4 Ensure permissions on /etc/cron.daily are configured (Automated)

*PDF pages 614-615*

> **Derived for automation** (not CIS text): /etc/cron.daily/ owner=root group=root; /etc/cron.daily/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.daily` directory contains system cron jobs that need to run on a daily basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

**- IF -** cron is installed on the system: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.daily/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to set ownership and permissions on the `/etc/cron.daily` directory:

```
# chown root:root /etc/cron.daily/
# chmod og-rwx /etc/cron.daily/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-2-4-1-5"></a>

### 2.4.1.5 Ensure permissions on /etc/cron.weekly are configured (Automated)

*PDF pages 616-617*

> **Derived for automation** (not CIS text): /etc/cron.weekly/ owner=root group=root; /etc/cron.weekly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.weekly` directory contains system cron jobs that need to run on a weekly basis. The files in this directory cannot be manipulated by the `crontab` command but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

**- IF -** cron is installed on the system: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.weekly/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to set ownership and permissions on the `/etc/cron.weekly` directory:

```
# chown root:root /etc/cron.weekly/
# chmod og-rwx /etc/cron.weekly/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-2-4-1-6"></a>

### 2.4.1.6 Ensure permissions on /etc/cron.monthly are configured (Automated)

*PDF pages 618-619*

> **Derived for automation** (not CIS text): /etc/cron.monthly/ owner=root group=root; /etc/cron.monthly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.monthly` directory contains system cron jobs that need to run on a monthly basis. The files in this directory cannot be manipulated by the `crontab` command but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

**- IF -** cron is installed on the system: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.monthly/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to set ownership and permissions on the `/etc/cron.monthly` directory:

```
# chown root:root /etc/cron.monthly/
# chmod og-rwx /etc/cron.monthly/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-2-4-1-7"></a>

### 2.4.1.7 Ensure permissions on /etc/cron.d are configured (Automated)

*PDF pages 620-621*

> **Derived for automation** (not CIS text): /etc/cron.d/ owner=root group=root; /etc/cron.d/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.d` directory contains system `cron` jobs that need to run in a similar manner to the hourly, daily weekly and monthly jobs from `/etc/crontab`, but require more granular control as to when they run. The files in this directory cannot be manipulated by the `crontab` command but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

**- IF -** cron is installed on the system: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.d/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to set ownership and permissions on the `/etc/cron.d` directory:

```
# chown root:root /etc/cron.d/
# chmod og-rwx /etc/cron.d/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-2-4-1-8"></a>

### 2.4.1.8 Ensure crontab is restricted to authorized users (Automated)

*PDF pages 622-625*

> **Derived for automation** (not CIS text): /etc/cron.allow mode=u-x,g-wx,o-rwx; /etc/cron.allow owner=root group=crontab; /etc/cron.allow owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`crontab` is the program used to install, deinstall, or list the tables used to drive the cron daemon. Each user can have their own crontab, and though these are files in `/var/spool/cron/crontabs`, they are not intended to be edited directly.

If the `/etc/cron.allow` file exists, then you must be listed (one user per line) therein in order to be allowed to use this command. If the `/etc/cron.allow` file does not exist but the `/etc/cron.deny` file does exist, then you must not be listed in the `/etc/cron.deny` file in order to use this command.

If neither of these files exists, then depending on site-dependent configuration parameters, only the super user will be allowed to use this command, or all users will be able to use this command.

If both files exist then `/etc/cron.allow` takes precedence. Which means that `/etc/cron.deny` is not considered and your user must be listed in `/etc/cron.allow` in order to be able to use the crontab.

Regardless of the existence of any of these files, the root administrative user is always allowed to setup a crontab.

The files `/etc/cron.allow` and `/etc/cron.deny`, if they exist, must be either world-readable, or readable by group `crontab`. If they are not, then cron will deny access to all users until the permissions are fixed.

There is one file for each user's crontab under the `/var/spool/cron/crontabs` directory. Users are not allowed to edit the files under that directory directly to ensure that only users allowed by the system to run periodic tasks can add them, and only syntactically correct crontabs will be written there. This is enforced by having the directory writable only by the `crontab` group and configuring crontab command with the setgid bid set for that specific group.

**Note:**

- Even though a given user is not listed in `cron.allow`, cron jobs can still be run as that user

- The files `/etc/cron.allow` and `/etc/cron.deny`, if they exist, only controls administrative access to the crontab command for scheduling and modifying cron jobs

#### Rationale

On many systems, only the system administrator is authorized to schedule `cron` jobs. Using the `cron.allow` file to control who can run `cron` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

**- IF -** cron is installed on the system: Run the following command to verify `/etc/cron.allow`:

- Exists

- Is mode `0640` or more restrictive

- Is owned by the user `root`

- Is group owned by the group `root` **- OR -** the group `crontab`

```
# stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/cron.allow
```

Verify the returned value is:

```
Access: (640/-rw-r-----) Owner: (root) Group: (root)
- OR -
Access: (640/-rw-r-----) Owner: (root) Group: (crontab)
```

Run the following command to verify either `cron.deny` doesn't exist or is:

- Mode `0640` or more restrictive

- Owned by the user `root`

- Is group owned by the group `root` **- OR -** the group `crontab`

```
# [ -e "/etc/cron.deny" ] && stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/cron.deny
```

Verify either nothing is returned **- OR -** returned value is one of the following:

```
Access: (640/-rw-r-----) Owner: (root) Group: (root)
- OR -
Access: (640/-rw-r-----) Owner: (root) Group: (crontab)
```

**Note:** On systems where cron is configured to use the group `crontab`, if the group `crontab` is not set as the owner of `cron.allow`, then cron will deny access to all users and you will see an error similar to:

```
You (<USERNAME>) are not allowed to use this program (crontab)
See crontab(1) for more information
```

#### Remediation

**- IF -** cron is installed on the system: Run the following script to:

- Create `/etc/cron.allow` if it doesn't exist

- Change owner to user `root`

- Change group owner to group `root` **- OR -** group `crontab` if it exists

- Change mode to `640` or more restrictive

```
#!/usr/bin/env bash

{
   [ ! -e "/etc/cron.deny" ] && touch /etc/cron.allow
   chmod u-x,g-wx,o-rwx /etc/cron.allow
   if grep -Pq -- '^\h*crontab\:' /etc/group; then
      chown root:crontab /etc/cron.allow
   else
      chown root:root /etc/cron.allow
   fi
}
```

**- IF -** `/etc/cron.deny` exists, run the following script to:

- Change owner to user `root`

- Change group owner to group `root` **- OR -** group `crontab` if it exists

- Change mode to `640` or more restrictive

```
#!/usr/bin/env bash

{
   if [ -e "/etc/cron.deny" ]; then
      chmod u-x,g-wx,o-rwx /etc/cron.deny
      if grep -Pq -- '^\h*crontab\:' /etc/group; then
         chown root:crontab /etc/cron.deny
      else
         chown root:root /etc/cron.deny
      fi
   fi
}
```

**Note:** On systems where cron is configured to use the group `crontab`, if the group `crontab` is not set as the owner of `cron.allow`, then cron will deny access to all users and you will see an error similar to:

```
You (<USERNAME>) are not allowed to use this program (crontab)
See crontab(1) for more information
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002 M1018

## 2.4.2 Configure at

`at` is a command-line utility used to schedule a job for later execution

**Note:** if `at` is not installed on the system, this section can be skipped

<a id="rec-2-4-2-1"></a>

### 2.4.2.1 Ensure at is restricted to authorized users (Automated)

*PDF pages 627-630*

> **Derived for automation** (not CIS text): /etc/at.allow mode=u-x,g-wx,o-rwx; /etc/at.deny mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`at` allows fairly complex time specifications, extending the POSIX.2 standard. It accepts times of the form HH:MM to run a job at a specific time of day. (If that time is already past, the next day is assumed.) You may also specify midnight, noon, or teatime (4pm) and you can have a time-of-day suffixed with AM or PM for running in the morning or the evening. You can also say what day the job will be run, by giving a date in the form month-name day with an optional year, or giving a date of the form MMDD[CC]YY, MM/DD/[CC]YY, DD.MM.[CC]YY or [CC]YY-MM-DD. The specification of a date must follow the specification of the time of day. You can also give times like now + count time-units, where the time-units can be minutes, hours, days, or weeks and you can tell at to run the job today by suffixing the time with today and to run the job tomorrow by suffixing the time with tomorrow.

The `/etc/at.allow` and `/etc/at.deny` files determine which user can submit commands for later execution via at or batch. The format of the files is a list of usernames, one on each line. Whitespace is not permitted. If the file `/etc/at.allow` exists, only usernames mentioned in it are allowed to use at. If `/etc/at.allow` does not exist, `/etc/at.deny` is checked, every username not mentioned in it is then allowed to use at. An empty `/etc/at.deny` means that every user may use at. If neither file exists, only the superuser is allowed to use at.

#### Rationale

On many systems, only the system administrator is authorized to schedule `at` jobs. Using the `at.allow` file to control who can run `at` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

**- IF -** at is installed on the system: Run the following command to verify `/etc/at.allow`:

- Exists

- Is mode `0640` or more restrictive

- Is owned by the user `root`

- Is group owned by the group `daemon` or group `root`

```
# stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.allow

Access: (640/-rw-r-----) Owner: (root) Group: (daemon)
-OR-
Access: (640/-rw-r-----) Owner: (root) Group: (root)
```

Verify mode is `640` or more restrictive, owner is `root`, and group is `daemon` or `root` Run the following command to verify `at.deny` doesn't exist, **-OR-** is:

- Mode `0640` or more restrictive

- Owned by the user `root`

- Group owned by the group `daemon` or group `root`

```
# [ -e "/etc/at.deny" ] && stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.deny

Access: (640/-rw-r-----) Owner: (root) Group: (daemon)
-OR-
Access: (640/-rw-r-----) Owner: (root) Group: (root)
-OR-
Nothing is returned
```

If a value is returned, verify mode is 640 or more restrictive, owner is `root`, and group is `daemon` or `root`

#### Remediation

**- IF -** at is installed on the system: Run the following script to:

- `/etc/at.allow`: `o` Create the file if it doesn't exist `o` Change owner or user `root` `o` If group `daemon` exists, change to group `daemon`, else change group to `root` `o` Change mode to `640` or more restrictive

- 

**- IF -** `/etc/at.deny` exists: `o` Change owner or user `root` `o` If group `daemon` exists, change to group `daemon`, else change group to `root` `o` Change mode to `640` or more restrictive

```
#!/usr/bin/env bash

{
   grep -Pq -- '^daemon\b' /etc/group && l_group="daemon" || l_group="root"
   [ ! -e "/etc/at.allow" ] && touch /etc/at.allow
   chown root:"$l_group" /etc/at.allow
   chmod u-x,g-wx,o-rwx /etc/at.allow
   [ -e "/etc/at.deny" ] && chown root:"$l_group" /etc/at.deny
   [ -e "/etc/at.deny" ] && chmod u-x,g-wx,o-rwx /etc/at.deny
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002 M1018

## 2.5 Configure USBGuard

The USBGuard-daemon is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices

<a id="rec-2-5-1"></a>

### 2.5.1 Ensure USBGuard is installed on the operating system (Automated)

*PDF pages 632-633*

> **Derived for automation** (not CIS text): packages install: usbguard.x86_64; STIG RHEL-08-040139

#### Profile Applicability

- STIG

#### Description

The operating system must have USBGuard installed.

#### Rationale

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

Peripherals include, but are not limited to, such devices as flash drives, external storage, and printers.

A new feature that RHEL 8 operating systems provide is the USBGuard software framework. The USBguard-daemon is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices. The policy is defined by a set of rules using a rule language described in the "usbguard-rules.conf" file. The policy and the authorization state of USB devices can be modified during runtime using the USBGuard tool.

The System Administrator (SA) must work with the site Information System Security Officer (ISSO) to determine a list of authorized peripherals and establish rules within the USBGuard software framework to allow only authorized devices.

#### Audit

Verify USBGuard is installed on the operating system with the following command:

```
# dnf list installed usbguard

Installed Packages
usbguard.x86_64 0.7.8-7.el8 @ol8_appstream
```

If the USBGuard package is not installed, ask the SA to indicate how unauthorized peripherals are being blocked. If there is no evidence that unauthorized peripherals are being blocked before establishing a connection, this is a finding.

#### Remediation

Install the USBGuard package with the following command:

```
# dnf install usbguard.x86_64
```

#### References

1. NIST SP 800-53 Revision 5 :: IA-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 13.7 Manage USB Devices<br>If USB storage devices are required, enterprise software should be used that can configure systems to allow the use of specific devices. An inventory of such devices should be maintained. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244547
Rule ID: SV-244547r854076
STIG ID: RHEL-08-040139
Severity: CAT II
```

<a id="rec-2-5-2"></a>

### 2.5.2 Ensure USBGuard has a policy configured (Manual)

*PDF pages 634-635*

> **Derived for automation** (not CIS text): STIG RHEL-08-040140

#### Profile Applicability

- STIG

#### Description

The operating system must block unauthorized peripherals before establishing a connection.

#### Rationale

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

Peripherals include, but are not limited to, such devices as flash drives, external storage, and printers.

A new feature that RHEL 8 operating system's provide is the USBGuard software framework. The USBGuard-daemon is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices. The policy is defined by a set of rules using a rule language described in the usbguard-rules.conf file. The policy and the authorization state of USB devices can be modified during runtime using the USBGuard tool.

The System Administrator (SA) must work with the site Information System Security Officer (ISSO) to determine a list of authorized peripherals and establish rules within the USBGuard software framework to allow only authorized devices.

#### Audit

Verify the USBGuard has a policy configured with the following command:

```
# usbguard list-rules
```

If the command does not return results or an error is returned, ask the SA to indicate how unauthorized peripherals are being blocked. If there is no evidence that unauthorized peripherals are being blocked before establishing a connection, this is a finding.

#### Remediation

Configure the operating system to enable the blocking of unauthorized peripherals with the following command: This command must be run from a root shell and will create an allow list for any USB devices currently connect to the system.

```
# usbguard generate-policy > /etc/usbguard/rules.conf
```

Note: Enabling and starting USBguard without properly configuring it for an individual system will immediately prevent any access over a USB device such as a keyboard or mouse

#### References

1. NIST SP 800-53 Revision 5 :: IA-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 13.7 Manage USB Devices<br>If USB storage devices are required, enterprise software should be used that can configure systems to allow the use of specific devices. An inventory of such devices should be maintained. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230524
Rule ID: SV-230524r854065
STIG ID: RHEL-08-040140
Severity: CAT II
```

<a id="rec-2-5-3"></a>

### 2.5.3 Ensure the operating system enables Linux audit logging of the USBGuard daemon (Automated)

*PDF pages 636-637*

> **Derived for automation** (not CIS text): STIG RHEL-08-030603

#### Profile Applicability

- STIG

#### Description

The operating system must enable Linux audit logging for the USBGuard daemon.

#### Rationale

Without the capability to generate audit records, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

If auditing is enabled late in the startup process, the actions of some startup processes may not be audited. Some audit systems also maintain state information only available if auditing is enabled before a given process is created.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

The list of audited events is the set of events for which audits are to be generated. This set of events is typically a subset of the list of all events for which the system is capable of generating audit records.

DoD has defined the list of events for which the operating system will provide an audit record generation capability as the following:

1. Successful and unsuccessful attempts to access, modify, or delete privileges, security objects, security levels, or categories of information (e.g., classification levels);

2. Access actions, such as successful and unsuccessful logon attempts, privileged activities or other system-level access, starting and ending time for user access to the system, concurrent logons from different workstations, successful and unsuccessful accesses to objects, all program initiations, and all direct access to the information system;

3. All account creations, modifications, disabling, and terminations; and

4. All kernel module load, unload, and restart actions.

Satisfies: SRG-OS-000062-GPOS-00031, SRG-OS-000471-GPOS-00215

#### Audit

Verify the operating system enables Linux audit logging of the USBGuard daemon with the following commands: Note: If the USBGuard daemon is not installed and enabled, this requirement is not applicable.

```
# grep -i auditbackend /etc/usbguard/usbguard-daemon.conf

AuditBackend=LinuxAudit
```

If the "AuditBackend" entry does not equal "LinuxAudit", is missing, or the line is commented out, this is a finding.

#### Remediation

Configure the operating system to enable Linux audit logging of the USBGuard daemon by adding or modifying the following line in "/etc/usbguard/usbguard-daemon.conf":

```
AuditBackend=LinuxAudit
```

#### References

1. NIST SP 800-53 :: AU-12 a

2. NIST SP 800-53A :: AU-12.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230470
Rule ID: SV-230470r744006
STIG ID: RHEL-08-030603
Severity: CAT III
```

<a id="rec-2-5-4"></a>

### 2.5.4 Ensure the usbguard service is enabled and active (Automated)

*PDF pages 638-639*

> **Derived for automation** (not CIS text): systemctl status: usbguard.service; systemctl enable: usbguard.service; systemctl start: usbguard.service; STIG RHEL-08-040141

#### Profile Applicability

- STIG

#### Description

The operating system must enable USBGuard.

#### Rationale

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

Peripherals include, but are not limited to, such devices as flash drives, external storage, and printers.

A new feature that RHEL 8 operating systems provide is the USBGuard software framework. The USBGuard-daemon is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices. The policy is defined by a set of rules using a rule language described in the "usbguard-rules.conf" file. The policy and the authorization state of USB devices can be modified during runtime using the USBGuard tool.

The System Administrator (SA) must work with the site Information System Security Officer (ISSO) to determine a list of authorized peripherals and establish rules within the USBGuard software framework to allow only authorized devices.

#### Audit

Verify the operating system has enabled the use of the USBGuard with the following command:

```
# systemctl status usbguard.service

usbguard.service - USBGuard daemon
Loaded: loaded (/usr/lib/systemd/system/usbguard.service; enabled; vendor preset: disabled)
Active: active (running)
```

If the usbguard.service is not enabled and active, ask the SA to indicate how unauthorized peripherals are being blocked. If there is no evidence that unauthorized peripherals are being blocked before establishing a connection, this is a finding.

#### Remediation

Configure the operating system to enable the blocking of unauthorized peripherals with the following commands:

```
# systemctl enable usbguard.service

# systemctl start usbguard.service
```

Note: Enabling and starting USBGuard without properly configuring it for an individual system will immediately prevent any access over a USB device such as a keyboard or mouse.

#### References

1. NIST SP 800-53 Revision 5 :: IA-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 13.7 Manage USB Devices<br>If USB storage devices are required, enterprise software should be used that can configure systems to allow the use of specific devices. An inventory of such devices should be maintained. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244548
Rule ID: SV-244548r854077
STIG ID: RHEL-08-040141
Severity: CAT II
```

## 2.6 Configure fapolicyd

The `fapolicyd` software framework controls the execution of applications based on a user-defined policy. This is one of the most efficient ways to prevent running untrusted and possibly malicious applications on the system

<a id="rec-2-6-1"></a>

### 2.6.1 Ensure fapolicyd is installed (Automated)

*PDF pages 641-642*

> **Derived for automation** (not CIS text): packages install: fapolicyd.x86_64; STIG RHEL-08-040135

#### Profile Applicability

- STIG

#### Description

The "fapolicy" module must be installed.

#### Rationale

The organization must identify authorized software programs and permit execution of authorized software. The process used to identify software programs that are authorized to execute on organizational information systems is commonly referred to as whitelisting.

Utilizing a whitelist provides a configuration management method for allowing the execution of only authorized software. Using only authorized software decreases risk by limiting the number of potential vulnerabilities. Verification of whitelisted software occurs prior to execution or at system startup.

User home directories/folders may contain information of a sensitive nature. Non-privileged users should coordinate any sharing of information with an SA through shared resources.

RHEL 8 operating system's ship with many optional packages. One such package is a file access policy daemon called "fapolicyd". "fapolicyd" is a userspace daemon that determines access rights to files based on attributes of the process and file. It can be used to either blacklist or whitelist processes or file access.

Proceed with caution with enforcing the use of this daemon. Improper configuration may render the system non-functional. The "fapolicyd" API is not namespace aware and can cause issues when launching or running containers.

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000370-GPOS-00155, SRG-OS-000480-GPOS-00232

#### Audit

Verify that "fapolicyd" is installed. Check that "fapolicyd" is installed with the following command:

```
# dnf list installed fapolicyd

Installed Packages
fapolicyd.x86_64
```

If fapolicyd is not installed, this is a finding.

#### Remediation

Install "fapolicyd" with the following command:

```
# dnf install fapolicyd.x86_64
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-7 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-230523
Rule ID: SV-230523r854064
STIG ID: RHEL-08-040135
Severity: CAT II
```

<a id="rec-2-6-2"></a>

### 2.6.2 Ensure fapolicyd employs a deny-all, permit-by-exception policy (Automated)

*PDF pages 643-645*

> **Derived for automation** (not CIS text): STIG RHEL-08-040137

#### Profile Applicability

- STIG

#### Description

The "fapolicy" module must be configured to employ a deny-all, permit-by-exception policy to allow the execution of authorized software programs.

#### Rationale

The organization must identify authorized software programs and permit execution of authorized software. The process used to identify software programs that are authorized to execute on organizational information systems is commonly referred to as whitelisting.

Utilizing a whitelist provides a configuration management method for allowing the execution of only authorized software. Using only authorized software decreases risk by limiting the number of potential vulnerabilities. Verification of whitelisted software occurs prior to execution or at system startup.

User home directories/folders may contain information of a sensitive nature. Non-privileged users should coordinate any sharing of information with an SA through shared resources.

RHEL 8 operating systems ship with many optional packages. One such package is a file access policy daemon called "fapolicyd". "fapolicyd" is a userspace daemon that determines access rights to files based on attributes of the process and file. It can be used to either blacklist or whitelist processes or file access.

Proceed with caution with enforcing the use of this daemon. Improper configuration may render the system non-functional. The "fapolicyd" API is not namespace aware and can cause issues when launching or running containers.

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000370-GPOS-00155, SRG-OS-000480-GPOS-00232

#### Audit

Verify the operating system's "fapolicyd" employs a deny-all, permit-by-exception policy. Check that "fapolicyd" is in enforcement mode with the following command:

```
# grep permissive /etc/fapolicyd/fapolicyd.conf

permissive = 0
```

Check that "fapolicyd" employs a deny-all policy on system mounts with the following commands:

```
# tail /etc/fapolicyd/fapolicyd.rules

allow exe=/usr/bin/python3.7 : ftype=text/x-python
deny_audit perm=any pattern=ld_so : all
deny perm=any all : all

# cat /etc/fapolicyd/fapolicyd.mounts

/dev/shm
/run
/sys/fs/cgroup
/
/home
/boot
/run/user/42
/run/user/1000
```

If "fapolicyd" is not running in enforcement mode on all system mounts with a deny-all, permit-by-exception policy, this is a finding.

#### Remediation

Configure the operating system to employ a deny-all, permit-by-exception application whitelisting policy with "fapolicyd" using the following command: Note: Running this command requires a root shell

```
# mount | egrep '^tmpfs| ext4| ext3| xfs' | awk '{ printf "%s\n", $3 }' >> /etc/fapolicyd/fapolicyd.mounts
```

With the "fapolicyd" installed and enabled, configure the daemon to function in permissive mode until the whitelist is built correctly to avoid system lockout. Do this by editing the "/etc/fapolicyd/fapolicyd.conf" file with the following line:

```
permissive = 1
```

Build the whitelist in the "/etc/fapolicyd/fapolicyd.rules" file ensuring the last rule is "deny perm=any all : all". Once it is determined the whitelist is built correctly, set fapolicyd to enforcing mode by editing the "permissive" line in the "/etc/fapolicyd/fapolicyd.conf" file.

```
permissive = 0
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-7 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.5 Allowlist Authorized Software<br>Use technical controls, such as application allowlisting, to ensure that only authorized software can execute or be accessed. Reassess bi-annually, or more frequently. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244546
Rule ID: SV-244546r858730
STIG ID: RHEL-08-040137
Severity: CAT II
```

<a id="rec-2-6-3"></a>

### 2.6.3 Ensure fapolicyd is enabled and running (Automated)

*PDF pages 646-647*

> **Derived for automation** (not CIS text): systemctl status: fapolicyd.service; systemctl enable --now: fapolicyd; STIG RHEL-08-040136

#### Profile Applicability

- STIG

#### Description

The "fapolic4y" module must be enabled.

#### Rationale

The organization must identify authorized software programs and permit execution of authorized software. The process used to identify software programs that are authorized to execute on organizational information systems is commonly referred to as whitelisting or more correctly allow listing.

Utilizing a whitelist provides a configuration management method for allowing the execution of only authorized software. Using only authorized software decreases risk by limiting the number of potential vulnerabilities. Verification of whitelisted software occurs prior to execution or at system startup.

User home directories/folders may contain information of a sensitive nature. Non-privileged users should coordinate any sharing of information with an SA through shared resources.

RHEL 8 operating systems ship with many optional packages. One such package is a file access policy daemon called "fapolicyd". "fapolicyd" is a userspace daemon that determines access rights to files based on attributes of the process and file. It can be used to either blacklist or whitelist processes or file access.

Proceed with caution with enforcing the use of this daemon. Improper configuration may render the system non-functional. The "fapolicyd" API is not namespace aware and can cause issues when launching or running containers.

Satisfies: SRG-OS-000368-GPOS-00154, SRG-OS-000370-GPOS-00155, SRG-OS-000480-GPOS-00232

#### Audit

Verify "fapolicyd" is enabled and running with the following command:

```
# systemctl status fapolicyd.service

fapolicyd.service - File Access Policy Daemon
Loaded: loaded (/usr/lib/systemd/system/fapolicyd.service; enabled; vendor preset: disabled)
Active: active (running)
```

If fapolicyd is not enabled and running, this is a finding.

#### Remediation

Enable "fapolicyd" using the following command:

```
# systemctl enable --now fapolicyd
```

#### References

1. NIST SP 800-53 Revision 5 :: CM-7 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.5 Allowlist Authorized Software<br>Use technical controls, such as application allowlisting, to ensure that only authorized software can execute or be accessed. Reassess bi-annually, or more frequently. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 8 Security Technical Implementation Guide
Version: 1 Release: 14 Benchmark Date: 24 Apr 2024

Vul ID: V-244545
Rule ID: SV-244545r854074
STIG ID: RHEL-08-040136
Severity: CAT II
```
