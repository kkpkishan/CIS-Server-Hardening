# CIS SUSE Linux Enterprise 16 Benchmark v1.0.0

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

*PDF pages 281-283*

> **Derived for automation** (not CIS text): packages query: autofs; packages remove: autofs; systemctl is-enabled: autofs.service; systemctl is-active: autofs.service; systemctl stop: autofs.service; systemctl mask: autofs.service

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

`autofs` allows automatic mounting of devices, typically including CD/DVDs and USB drives.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in system even if they lacked permissions to mount it themselves.

#### Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations is considered adequate there is little value add in turning off automounting. There may be packages that are dependent on the `autofs` package. If the `autofs` package is removed, these dependent packages will be removed as well. Before removing the `autofs` package, review any dependent packages to determine if they are required on the system.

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
```

Nothing should be returned. Run the following command to verify the `autofs.service` is not active:

```
# systemctl is-active autofs.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `autofs.service` and remove `autofs` package:

```
# systemctl stop autofs.service
# zypper remove autofs
```

**- OR -**

**- IF -** the `autofs` package is required as a dependency: Run the following commands to stop and mask `autofs.service`:

```
# systemctl stop autofs.service
# systemctl mask autofs.service
```

#### References

1. GRID: NIX-00000124

2. NIST SP 800-53 Rev. 5: SI-3, MP-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

#### Additional Information

This control should align with the tolerance of the use of portable drives and optical media in the organization. On a server requiring an admin to manually mount media can be part of defense-in-depth to reduce the risk of unapproved software or information being introduced or proprietary software or information being exfiltrated. If admins commonly use flash drives and Server access has sufficient physical controls, requiring manual mounting may not increase security.

<a id="rec-2-1-2"></a>

### 2.1.2 Ensure avahi daemon services are not in use (Automated)

*PDF pages 284-285*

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

package autofs is not installed
```

**- OR -**

**- IF -** the `avahi` package is required as a dependency: Run the following command to verify `avahi-daemon.socket` and `avahi-``daemon.service` are not enabled:

```
# systemctl is-enabled avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `avahi-daemon.socket` and `avahi-``daemon.service` are not active:

```
# systemctl is-active avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `avahi-daemon.socket` and `avahi-``daemon.service`, and remove the `avahi` package:

```
# systemctl stop avahi-daemon.socket avahi-daemon.service
# zypper remove avahi
```

**- OR -**

**- IF -** the `avahi` package is required as a dependency: Run the following commands to stop and mask the `avahi-daemon.socket` and `avahi-``daemon.service`:

```
# systemctl stop avahi-daemon.socket avahi-daemon.service
# systemctl mask avahi-daemon.socket avahi-daemon.service
```

#### References

1. GRID: NIX-00000125

2. NIST SP 800-53 Rev. 5: SI-4

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-3"></a>

### 2.1.3 Ensure dhcp server services are not in use (Automated)

*PDF pages 286-287*

> **Derived for automation** (not CIS text): packages query: kea; packages remove: kea; systemctl stop: kea-dhcp-ddns.service kea-dhcp4.service kea-dhcp6.service; systemctl mask: kea-dhcp-ddns.service kea-dhcp4.service kea-dhcp6.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses. There are two versions of the DHCP protocol `DHCPv4` and `DHCPv6`. At startup the server may be started for one or the other via the `-4` or `-6` arguments.

#### Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that the `kea` package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `kea` package. If the `kea` package is removed, these dependent packages will be removed as well. Before removing the `kea` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `kea` and `dhcpd6.service` leaving the `kea` package installed.

#### Audit

Run the following command to verify `kea` is not installed:

```
# rpm -q kea
```

Verify output includes:

```
package kea is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `kea-dhcp-ddns.service`, `kea-dhcp4.service`, and `kea-dhcp6.service` UnitFileState is not enabled and ActiveState is not active:

```
# systemctl show kea-dhcp-ddns.service kea-dhcp4.service kea-dhcp6.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'
```

Nothing should be returned.

**Note:**

- Other dhcp server packages may exist. They should also be audited, if not required and authorized by local site policy

- If the package is required for a dependency: `o` Ensure the dependent package is approved by local site policy `o` Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `kea-dhcp-ddns.service`, `kea-dhcp4.service`, and `kea-dhcp6.service` and remove the `kea` package:

```
# systemctl stop kea-dhcp-ddns.service kea-dhcp4.service kea-dhcp6.service
# zypper remove kea
```

**- OR -**

**- IF -** the `kea` package is required as a dependency: Run the following commands to stop and mask `kea-dhcp-ddns.service`, `kea-``dhcp4.service`, and `kea-dhcp6.service`:

```
# systemctl stop kea-dhcp-ddns.service kea-dhcp4.service kea-dhcp6.service
# systemctl mask kea-dhcp-ddns.service kea-dhcp4.service kea-dhcp6.service
```

#### References

1. GRID: NIX-00000127

2. dhcpd(8)

3. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-4"></a>

### 2.1.4 Ensure dns server services are not in use (Automated)

*PDF pages 288-289*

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
```

Nothing should be returned. Run the following command to verify the `named.service` is not active:

```
# systemctl is-active named.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `named.service` and remove `bind` package:

```
# systemctl stop named.service
# zypper remove bind
```

**- OR -**

**- IF -** the `bind` package is required as a dependency: Run the following commands to stop and mask `named.service`:

```
# systemctl stop named.service
# systemctl mask named.service
```

#### References

1. GRID: NIX-00000128

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-5"></a>

### 2.1.5 Ensure dnsmasq services are not in use (Automated)

*PDF pages 290-291*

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
```

Nothing should be returned. Run the following command to verify the `dnsmasq.service` is not active:

```
# systemctl is-active dnsmasq.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site pol

#### Remediation

Run the following commands to stop `dnsmasq.service` and remove `dnsmasq` package:

```
# systemctl stop dnsmasq.service
# zypper remove dnsmasq
```

**- OR -**

**- IF -** the `dnsmasq` package is required as a dependency: Run the following commands to stop and mask the `dnsmasq.service`:

```
# systemctl stop dnsmasq.service
# systemctl mask dnsmasq.service
```

#### References

1. GRID: NIX-00000129

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-6"></a>

### 2.1.6 Ensure samba file server services are not in use (Automated)

*PDF pages 292-294*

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
```

Nothing should be returned. Run the following command to verify the `smb.service` is not active:

```
# systemctl is-active smb.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following command to stop `smb.service` and remove `samba` package:

```
# systemctl stop smb.service
# zypper remove samba
```

**- OR -**

**- IF -** the `samba` package is required as a dependency: Run the following commands to stop and mask the `smb.service`:

```
# systemctl stop smb.service
# systemctl mask smb.service
```

#### References

1. GRID: NIX-00000141

2. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-7"></a>

### 2.1.7 Ensure ldap server services are not in use (Automated)

*PDF pages 295-296*

> **Derived for automation** (not CIS text): packages query: openldap2 openldap2_6; packages remove: openldap2_6; systemctl is-enabled: slapd.service; systemctl is-active: slapd.service; systemctl stop: slapd.service; systemctl mask: slapd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP server, it is recommended that the software be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `openldap2_6` package. If the `openldap2_6` package is removed, these dependent packages will be removed as well. Before removing the `openldap2_6` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `slapd.service` leaving the `openldap2_6` package installed.

#### Audit

Run the following command to verify `openldap2_6` are not installed:

```
# rpm -q openldap2 openldap2_6

package openldap2_6 is not installed
```

**- OR -**

**- IF -** the package is required for dependencies: Run the following command to verify `slapd.service` is not enabled:

```
# systemctl is-enabled slapd.service 2>/dev/null | grep 'enabled'

Nothing should be returned
```

Run the following command to verify `slapd.service` is not active:

```
# systemctl is-active slapd.service 2>/dev/null | grep '^active'

Nothing should be returned
```

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following command remove the `openldap2_6` packages:

```
# systemctl stop slapd.service
# zypper remove openldap2_6
```

**- OR -**

**- IF -** the `slapd` package is required as a dependency: Run the following commands to stop and mask `slapd.service`:

```
# systemctl stop slapd.service
# systemctl mask slapd.service
```

#### References

1. GRID: NIX-00000132

2. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

3. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-8"></a>

### 2.1.8 Ensure ftp server services are not in use (Automated)

*PDF pages 297-298*

> **Derived for automation** (not CIS text): packages query: vsftpd; packages remove: vsftpd; systemctl is-enabled: vsftpd.service; systemctl is-active: vsftpd.service; systemctl stop: vsftpd.service; systemctl mask: vsftpd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
```

Nothing should be returned. Run the following command to verify the `vsftpd` service is not active:

```
# systemctl is-active vsftpd.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:**

- Other ftp server packages may exist. They should also be audited, if not required and authorized by local site policy

- If the package is required for a dependency: `o` Ensure the dependent package is approved by local site policy `o` Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `vsftpd.service` and remove `vsftpd` package:

```
# systemctl stop vsftpd.service
# zypper remove vsftpd
```

**- OR -**

**- IF -** the `vsftpd` package is required as a dependency: Run the following commands to stop and mask the `vsftpd.service`:

```
# systemctl stop vsftpd.service
# systemctl mask vsftpd.service
```

**Note:** Other ftp server packages may exist. If not required and authorized by local site policy, they should also be removed. If the package is required for a dependency, the service should be stopped and masked.

#### References

1. GRID: NIX-00000130

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-9"></a>

### 2.1.9 Ensure message access server services are not in use (Automated)

*PDF pages 299-300*

> **Derived for automation** (not CIS text): packages query: dovecot cyrus-imapd; packages remove: dovecot cyrus-imapd; systemctl is-enabled: dovecot.socket dovecot.service cyrus-imapd.service; systemctl is-active: dovecot.socket dovecot.service cyrus-imapd.service; systemctl stop: dovecot.socket dovecot.service cyrus-imapd.service; systemctl mask: dovecot.socket dovecot.service cyrus-imapd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`dovecot` and `cyrus-imapd` are open source IMAP and POP3 server packages for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface. **Note:** Several IMAP/POP3 servers exist and can use other service names. These should also be audited and the packages removed if not required.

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
```

Nothing should be returned.

Run the following command to verify `dovecot.socket`, `dovecot.service`, and `cyrus-``imapd.service` are not active:

```
# systemctl is-active dovecot.socket dovecot.service cyrus-imapd.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `dovecot.socket`, `dovecot.service`, and `cyrus-``imapd.service`, and remove `dovecot` and `cyrus-imapd` packages:

```
# systemctl stop dovecot.socket dovecot.service cyrus-imapd.service
# zypper remove dovecot cyrus-imapd
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following commands to stop and mask `dovecot.socket`, `dovecot.service`, and `cyrus-imapd.service`:

```
# systemctl stop dovecot.socket dovecot.service cyrus-imapd.service
# systemctl mask dovecot.socket dovecot.service cyrus-imapd.service
```

#### References

1. GRID: NIX-00000134

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-10"></a>

### 2.1.10 Ensure network file system services are not in use (Automated)

*PDF pages 301-302*

> **Derived for automation** (not CIS text): packages query: nfs-kernel-server; packages remove: nfs-kernel-server; systemctl is-enabled: nfs-server.service; systemctl is-active: nfs-server.service; systemctl stop: nfs-server.service; systemctl mask: nfs-server.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not require access to network shares or the ability to provide network file system services for other host's network shares, it is recommended that the `nfs-``kernel-server` package be removed to reduce the attack surface of the system.

#### Impact

Many of the `libvirt` packages used by Enterprise Linux virtualization are dependent on the `nfs-kernel-server` package. If the `nfs-kernel-server` package is removed, these dependent packages will be removed as well. Before removing the `nfs-kernel-``server` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `nfs-server.service` leaving the `nfs-kernel-server` package installed.

#### Audit

Run the following command to verify `nfs-kernel-server` is not installed:

```
# rpm -q nfs-kernel-server

package nfs-kernel-server is not installed
```

**- OR -** If package is required for dependencies: Run the following command to verify that the `nfs-server.service` is not enabled:

```
# systemctl is-enabled nfs-server.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned. Run the following command to verify the `nfs-server.service` is not active:

```
# systemctl is-active nfs-server.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following command to stop `nfs-server.service` and remove `nfs-kernel-``server` package:

```
# systemctl stop nfs-server.service
# zypper remove nfs-kernel-server
```

**- OR -**

**- IF -** the `nfs-kernel-server` package is required as a dependency: Run the following commands to stop and mask the `nfs-server.service`:

```
# systemctl stop nfs-server.service
# systemctl mask nfs-server.service
```

#### References

1. GRID: NIX-00000135

2. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Many of the libvirt packages used by Enterprise Linux virtualization are dependent on the nfs-utils package. If the nfs-utils package is required as a dependency, the nfs-server service should be disabled and masked to reduce the attack surface of the system.

<a id="rec-2-1-11"></a>

### 2.1.11 Ensure print server services are not in use (Automated)

*PDF pages 303-305*

> **Derived for automation** (not CIS text): packages query: cups; packages remove: cups; systemctl is-enabled: cups.socket cups.service; systemctl is-active: cups.socket cups.service; systemctl stop: cups.socket cups.service; systemctl mask: cups.socket cups.service

#### Profile Applicability

- Level 1 - Server

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be removed to reduce the potential attack surface.

#### Impact

Removing the cups package, or disabling `cups.socket` and/or `cups.service` will prevent printing from the system, a common task for workstation systems. There may be packages that are dependent on the `cups` package. If the `cups` package is removed, these dependent packages will be removed as well. Before removing the `cups` package, review any dependent packages to determine if they are required on the system.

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
```

Nothing should be returned. Run the following command to verify the `cups.socket` and `cups.service` are not active:

```
# systemctl is-active cups.socket cups.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `cups.socket` and `cups.service`, and remove the `cups` package:

```
# systemctl stop cups.socket cups.service
# zypper remove cups
```

**- OR -**

**- IF -** the `cups` package is required as a dependency: Run the following commands to stop and mask the `cups.socket` and `cups.service`:

```
# systemctl stop cups.socket cups.service
# systemctl mask cups.socket cups.service
```

#### References

1. GRID: NIX-00000138

2. http://www.cups.org

3. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-12"></a>

### 2.1.12 Ensure rpcbind services are not in use (Automated)

*PDF pages 306-308*

> **Derived for automation** (not CIS text): packages query: rpcbind; packages remove: rpcbind; systemctl is-enabled: rpcbind.socket rpcbind.service; systemctl is-active: rpcbind.socket rpcbind.service; systemctl stop: rpcbind.socket rpcbind.service; systemctl mask: rpcbind.socket rpcbind.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rpcbind` utility maps RPC services to the ports on which they listen. RPC processes notify `rpcbind` when they start, registering the ports they are listening on and the RPC program numbers they expect to serve. The client system then contacts `rpcbind` on the server with a particular RPC program number. The `rpcbind.service` redirects the client to the proper port number so it can communicate with the requested service. Portmapper is an RPC service, which always listens on tcp and udp 111, and is used to map other RPC services (such as nfs, nlockmgr, quotad, mountd, etc.) to their corresponding port number on the server. When a remote host makes an RPC call to that server, it first consults with portmap to determine where the RPC server is listening.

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
```

Nothing should be returned. Run the following command to verify `rpcbind.socket` and `rpcbind.service` are not active:

```
# systemctl is-active rpcbind.socket rpcbind.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `rpcbind.socket` and `rpcbind.service`, and remove the `rpcbind` package:

```
# systemctl stop rpcbind.socket rpcbind.service
# zypper remove rpcbind
```

**- OR -**

**- IF -** the `rpcbind` package is required as a dependency: Run the following commands to stop and mask the `rpcbind.socket` and `rpcbind.service`:

```
# systemctl stop rpcbind.socket rpcbind.service
# systemctl mask rpcbind.socket rpcbind.service
```

#### References

1. GRID: NIX-00000139

2. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-13"></a>

### 2.1.13 Ensure rsync services are not in use (Automated)

*PDF pages 309-311*

> **Derived for automation** (not CIS text): packages query: rsync; packages remove: rsync; systemctl is-enabled: rsyncd.socket rsyncd.service; systemctl is-active: rsyncd.socket rsyncd.service; systemctl stop: rsyncd.socket rsyncd.service; systemctl mask: rsyncd.socket rsyncd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsyncd.service` can be used to synchronize files between systems over network links.

#### Rationale

Unless required, the `rsync` package should be removed to reduce the potential attack surface. The `rsyncd.service` presents a security risk as it uses unencrypted protocols for communication.

#### Impact

There may be packages that are dependent on the `rsync` package. If the `rsync` package is removed, these dependent packages will be removed as well. Before removing the `rsync` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `rsyncd.socket` and `rsyncd.service` leaving the `rsync-daemon` package installed.

#### Audit

Run the following command to verify the `rsync` package is not installed:

```
# rpm -q rsync

package rsync is not installed
```

**- OR -**

**- IF -** the `rsync` package is required as a dependency: Run the following command to verify `rsyncd.socket` and `rsyncd.service` are not enabled:

```
# systemctl is-enabled rsyncd.socket rsyncd.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned. Run the following command to verify `rsyncd.socket` and `rsyncd.service` are not active:

```
# systemctl is-active rsyncd.socket rsyncd.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `rsyncd.socket` and `rsyncd.service`, and remove the `rsync` package:

```
# systemctl stop rsyncd.socket rsyncd.service
# zypper remove rsync
```

**- OR -**

**- IF -** the `rsync` package is required as a dependency: Run the following commands to stop and mask the `rsyncd.socket` and `rsyncd.service`:

```
# systemctl stop rsyncd.socket rsyncd.service
# systemctl mask rsyncd.socket rsyncd.service
```

#### References

1. GRID: NIX-00000140

2. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-14"></a>

### 2.1.14 Ensure snmp services are not in use (Automated)

*PDF pages 312-314*

> **Derived for automation** (not CIS text): packages query: net-snmp; packages remove: net-snmp; systemctl is-enabled: snmpd.service; systemctl is-active: snmpd.service; systemctl stop: snmpd.service; systemctl mask: snmpd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Simple Network Management Protocol (SNMP) is a widely used protocol for monitoring the health and welfare of network equipment, computer equipment and devices like UPSs. Net-SNMP is a suite of applications used to implement SNMPv1 (RFC 1157), SNMPv2 (RFCs 1901-1908), and SNMPv3 (RFCs 3411-3418) using both IPv4 and IPv6. Support for SNMPv2 classic (a.k.a. "SNMPv2 historic" - RFCs 1441-1452) was dropped with the 4.0 release of the UCD-snmp package. The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server can communicate using `SNMPv1`, which transmits data in the clear and does not require authentication to execute commands. `SNMPv3` replaces the simple/clear text password sharing used in `SNMPv2` with more securely encoded parameters. If the the SNMP service is not required, the `net-snmp` package should be removed to reduce the attack surface of the system. **Note:** If SNMP is required:

- The server should be configured for `SNMP v3` only. `User Authentication` and `Message Encryption` should be configured.

- If `SNMP v2` is **absolutely** necessary, modify the community strings' values.

#### Impact

There may be packages that are dependent on the `net-snmp` package. If the `net-snmp` package is removed, these packages will be removed as well. Before removing the `net-snmp` package, review any dependent packages to determine if they are required on the system. If a dependent package is required, stop and mask the `snmpd.service` leaving the `net-snmp` package installed.

#### Audit

Run the following command to verify `net-snmp` package is not installed:

```
# rpm -q net-snmp

package net-snmp is not installed
```

**- OR -** If the package is required for dependencies: Run the following command to verify the `snmpd.service` is not enabled:

```
# systemctl is-enabled snmpd.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned. Run the following command to verify the `snmpd.service` is not active:

```
# systemctl is-active snmpd.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `snmpd.service` and remove `net-snmp` package:

```
# systemctl stop snmpd.service
# zypper remove net-snmp
```

**- OR -** If the package is required for dependencies: Run the following commands to stop and mask the `snmpd.service`:

```
# systemctl stop snmpd.service
# systemctl mask snmpd.service
```

#### References

1. GRID: NIX-00000142

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-15"></a>

### 2.1.15 Ensure telnet server services are not in use (Automated)

*PDF pages 315-316*

> **Derived for automation** (not CIS text): packages query: telnet-server; packages remove: telnet-server; systemctl is-enabled: telnet.socket; systemctl is-active: telnet.socket; systemctl stop: telnet.socket; systemctl mask: telnet.socket

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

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
# rpm -q telnet-server

package telnet-server is not installed
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following command to verify `telnet.socket` is not enabled:

```
# systemctl is-enabled telnet.socket 2>/dev/null | grep 'enabled'
```

Nothing should be returned. Run the following command to verify `telnet.socket` is not active:

```
# systemctl is-active telnet.socket 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `telnet.socket` and remove the `telnet-server` package:

```
# systemctl stop telnet.socket
# zypper remove telnet-server
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following commands to stop and mask `telnet.socket`:

```
# systemctl stop telnet.socket
# systemctl mask telnet.socket
```

#### References

1. GRID: NIX-00000143

2. NIST SP 800-53 Rev. 5: CM-7, CM-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-16"></a>

### 2.1.16 Ensure tftp server services are not in use (Automated)

*PDF pages 317-318*

> **Derived for automation** (not CIS text): packages query: tftp-server; packages remove: tftp-server; systemctl is-enabled: tftp.socket tftp.service; systemctl is-active: tftp.socket tftp.service; systemctl stop: tftp.socket tftp.service; systemctl mask: tftp.socket tftp.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Trivial File Transfer Protocol (TFTP) is a simple protocol for exchanging files between two TCP/IP machines. TFTP servers allow connections from a TFTP Client for sending and receiving files.

#### Rationale

Unless there is a need to run the system as a TFTP server, it is recommended that the package be removed to reduce the potential attack surface. TFTP does not have built-in encryption, access control or authentication. This makes it very easy for an attacker to exploit TFTP to gain access to files

#### Impact

TFTP is often used to provide files for network booting such as for PXE based installation of servers. There may be packages that are dependent on the `tftp-server` package. If the `tftp-``server` package is removed, these dependent packages will be removed as well. Before removing the `tftp-server` package, review any dependent packages to determine if they are required on the system.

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
```

Nothing should be returned. Run the following command to verify the `tftp.socket` and `tftp.service` are not active:

```
# systemctl is-active tftp.socket tftp.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `tftp.socket` and `tftp.service`, and remove the `tftp-server` package:

```
# systemctl stop tftp.socket tftp.service
# zypper remove tftp-server
```

**- OR -**

**- IF -** the `tftp-server` package is required as a dependency: Run the following commands to stop and mask `tftp.socket` and `tftp.service`:

```
# systemctl stop tftp.socket tftp.service
# systemctl mask tftp.socket tftp.service
```

#### References

1. GRID: NIX-00000144

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-17"></a>

### 2.1.17 Ensure web proxy server services are not in use (Automated)

*PDF pages 319-320*

> **Derived for automation** (not CIS text): packages query: squid; packages remove: squid; systemctl is-enabled: squid.service; systemctl is-active: squid.service; systemctl stop: squid.service; systemctl mask: squid.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

Unless a system is specifically set up to act as a proxy server, it is recommended that the squid package be removed to reduce the potential attack surface. **Note:** Several HTTP proxy servers exist. These should be checked and removed unless required.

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
```

Nothing should be returned. Run the following command to verify the `squid.service` is not active:

```
# systemctl is-active squid.service 2>/dev/null | grep '^active'
```

Nothing should be returned. **Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `squid.service` and remove the `squid` package:

```
# systemctl stop squid.service
# zypper remove squid
```

**- OR -** If the `squid` package is required as a dependency: Run the following commands to stop and mask the `squid.service`:

```
# systemctl stop squid.service
# systemctl mask squid.service
```

#### References

1. GRID: NIX-00000145

2. NIST SP 800-53 Rev. 5: CM-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Several HTTP proxy servers exist. These and other services should be checked.

<a id="rec-2-1-18"></a>

### 2.1.18 Ensure web server services are not in use (Automated)

*PDF pages 321-323*

> **Derived for automation** (not CIS text): packages query: apache2 nginx; packages remove: apache2 nginx; systemctl stop: apache2.service nginx.service; systemctl mask: apache2.service nginx.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Web servers provide the ability to host web site content.

#### Rationale

Unless there is a local site approved requirement to run a web server service on the system, web server packages should be removed to reduce the potential attack surface.

#### Impact

Removal of a web server's package, or changing the state of its service and/or socket, will prevent the server from hosting web services.

**- IF -** a web server package is required for a dependency, any related service or socket should be stopped and masked. **Note:** If the remediation steps to mask a service are followed and that package is not installed on the system, the service and/or socket will still be masked. If the package is installed due to an approved requirement to host a web server, the associated service and/or socket would need to be unmasked before it could be enabled and/or started.

#### Audit

Run the following command to verify `apache2` and `nginx` are not installed:

```
# rpm -q apache2 nginx

package apache2 is not installed
package nginx is not installed
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies:

**- IF -** the httpd package is required for dependencies: Run the following command to verify `httpd.socket` and `httpd.service` `UnitFileState` is not `enabled` and `ActiveState` is not `active`:

```
# systemctl show httpd.socket httpd.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'

Nothing should be returned
```

**- IF -** the nginx package is required for dependencies:

Run the following command to verify `nginx.service UnitFileState` is not `enabled` and `ActiveState` is not `active`:

```
# systemctl show nginx.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'

Nothing should be returned
```

**Note:**

- Other web server packages may exist. They should also be audited, if not required and authorized by local site policy

- If the package is required for a dependency: `o` Ensure the dependent package is approved by local site policy `o` Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `apache2.service` and remove the `apache2` package:

```
# systemctl stop apache2.service
# zypper remove apache2
```

Run the following commands to stop `nginx.service` and remove the `nginx` package:

```
# systemctl stop nginx.service
# zypper remove nginx
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies: Run the following commands to stop and mask `apache2.service`, and `nginx.service`:

```
# systemctl stop apache2.service nginx.service
# systemctl mask apache2.service nginx.service
```

**Note:** Other web server packages may exist. If not required and authorized by local site policy, they should also be removed. If the package is required for a dependency, the service and socket should be stopped and masked.

#### References

1. GRID: NIX-00000146

2. NIST SP 800-53 :: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-19"></a>

### 2.1.19 Ensure xinetd services are not in use (Automated)

*PDF pages 324-325*

> **Derived for automation** (not CIS text): packages query: xinetd; packages remove: xinetd; systemctl is-enabled: xinetd.service; systemctl is-active: xinetd.service; systemctl stop: xinetd.service; systemctl mask: xinetd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The eXtended InterNET Daemon (`xinetd`) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `xinetd` services required, it is recommended that the package be removed to reduce the attack surface are of the system. **Note:** If an `xinetd` service or services are required, ensure that any `xinetd` service not required is stopped and masked

#### Impact

There may be packages that are dependent on the `xinetd` package. If the `xinetd` package is removed, these dependent packages will be removed as well. Before removing the `xinetd` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `xinetd.service` leaving the `xinetd` package installed.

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
```

Nothing should be returned. Run the following command to verify `xinetd.service` is not active:

```
# systemctl is-active xinetd.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

#### Remediation

Run the following commands to stop `xinetd.service`, and remove the `xinetd` package:

```
# systemctl stop xinetd.service
# zypper remove xinetd
```

**- OR -**

**- IF -** the `xinetd` package is required as a dependency: Run the following commands to stop and mask the `xinetd.service`:

```
# systemctl stop xinetd.service
# systemctl mask xinetd.service
```

#### References

1. GRID: NIX-00000148

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-20"></a>

### 2.1.20 Ensure X window server services are not in use (Automated)

*PDF pages 326-327*

> **Derived for automation** (not CIS text): packages query: xwayland; packages remove: xwayland

#### Profile Applicability

- Level 2 - Server

#### Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Impact

If a Graphical Desktop Manager (GDM) is in use on the system, there may be a dependency on the `xwayland` package. If the GDM is required and approved by local site policy, the package should **not** be removed. Many Linux systems run applications which require a Java runtime. Some Linux Java packages have a dependency on specific X Windows xorg-x11-fonts. One workaround to avoid this dependency is to use the "headless" Java packages for your specific Java runtime.

#### Audit

**- IF -** a Graphical Desktop Manager or `xwayland` is not required and approved by local site policy:

```
# rpm -q xwayland
```

Verify output includes:

```
package xwayland  is not installed
```

#### Remediation

**- IF -** a Graphical Desktop Manager or `xwayland` is not required and approved by local site policy: Run the following command to remove the `xwayland` packages:

```
# zypper remove xwayland
```

#### References

1. GRID: NIX-00000147

2. NIST SP 800-53 Rev. 5: CM-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-21"></a>

### 2.1.21 Ensure mail transfer agents are configured for local-only mode (Automated)

*PDF pages 328-330*

> **Derived for automation** (not CIS text): systemctl restart: postfix

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Mail Transfer Agents (MTA), such as sendmail, Exim and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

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
      elif ! grep -Pqi '(inet_interfaces\h*=\h*)?(0\.0\.0\.0|::1|loopback-only|localhost)' <<< "$l_interfaces"; then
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

- This recommendation is designed around the postfix mail server.

- Depending on your environment you may have an alternative MTA installed such as exim4 or sendmail. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### References

1. GRID: NIX-00000133

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-22"></a>

### 2.1.22 Ensure only approved services are listening on a network interface (Manual)

*PDF pages 331-332*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A network port is identified by its number, the associated IP address, and the type of the communication protocol such as TCP or UDP. A listening port is a network port on which an application or process listens on, acting as a communication endpoint. Each listening port can be open or closed (filtered) using a firewall. In general terms, an open port is a network port that accepts incoming packets from remote locations.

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
# zypper remove <package_name>
```

**- OR -** If required packages have a dependency: Run the following commands to stop and mask the service and socket:

```
# systemctl stop <service_name>.socket <service_name>.service
# systemctl mask <service_name>.socket <service_name>.service
```

**Note:** replace `<service_name>` with the appropriate service name.

#### References

1. GRID: NIX-00000137

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 2.2 Configure Client Services

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required. **Note:** This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-2-1"></a>

### 2.2.1 Ensure ftp client is not installed (Automated)

*PDF pages 334-335*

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
# zypper remove ftp
```

#### References

1. GRID: NIX-00000149

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure ldap client is not installed (Automated)

*PDF pages 336-337*

> **Derived for automation** (not CIS text): packages query: openldap2_6-client; packages remove: openldap2_6-client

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

Run the following command to verify that the `openldap2_6-client` package are not installed:

```
# rpm -q openldap2_6-client

package openldap2_6-client is not installed
```

#### Remediation

Run the following command to remove the `openldap2_6-client` packages:

```
# zypper remove openldap2_6-client
```

#### References

1. GRID: NIX-00000150

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure nis client is not installed (Automated)

*PDF pages 338-339*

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
# zypper remove ypbind
```

#### References

1. GRID: NIX-00000151

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure telnet client is not installed (Automated)

*PDF pages 340-341*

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
# zypper remove telnet
```

#### References

1. GRID: NIX-00000152

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure tftp client is not installed (Automated)

*PDF pages 342-343*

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
# zypper remove tftp
```

#### References

1. GRID: NIX-00000153

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 2.3 Configure Time Synchronization

It is recommended that systems be configured to synchronize their time using a service such as `systemd-timesyncd`, or `chrony`. Virtual systems may be configured to receive their time synchronization from their host system. The host system must be configured to synchronize its time from an authoritative source to be considered compliant with this section. Any "physical" clock present on a system should be synchronized from an authoritative time source. **Only one time synchronization method should be in use on the system** **Notes:** Only the section related to the time synchronization method in use on the system should be followed, all other time synchronization recommendations should be skipped

## 2.3.1 Configure chrony

`chrony` is a daemon which implements the Network Time Protocol (NTP) and is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. `chrony` can be configured to be a client and/or a server. More information on `chrony` can be found at: http://chrony.tuxfamily.org/.

**Note:**

- If `systemd-timesyncd` is being used, `chrony` should be removed and this section skipped

- Only one time synchronization method should be in use on the system

<a id="rec-2-3-1-1"></a>

### 2.3.1.1 Ensure chrony is configured (Automated)

*PDF pages 346-347*

> **Derived for automation** (not CIS text): systemctl reload: chronyd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP) and is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on `chrony` can be found at: http://chrony.tuxfamily.org/. `chrony` can be configured to be a client and/or a server.

#### Rationale

If chrony is in use on the system proper configuration is vital to ensuring time synchronization is working properly. **Note:** This recommendation only applies if chrony is in use on the system. If another method of time synchronization is in use on the system, this recommendation can be skipped.

#### Audit

Run the following command and verify remote server is configured properly:

```
# grep -E "^(server|pool)" /etc/chrony.conf

server <remote-server>
```

Multiple servers may be configured Run the following command and verify `OPTIONS` includes '`-u chrony`':

```
# grep ^OPTIONS /etc/sysconfig/chronyd

OPTIONS="-u chrony"
```

Additional options may be present.

#### Remediation

Add or edit server or pool lines to `/etc/chrony.conf` as appropriate:

```
server <remote-server>
```

Add or edit the `OPTIONS` in `/etc/sysconfig/chronyd` to include '`-u chrony`':

```
OPTIONS="-u chrony"
```

Run the following command to reload the `chrony` config:

```
# systemctl reload-or-restart chronyd
```

#### References

1. GRID: NIX-00000155

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-3-1-2"></a>

### 2.3.1.2 Ensure chrony is enabled and running (Automated)

*PDF pages 348-349*

> **Derived for automation** (not CIS text): packages remove: chrony; systemctl is-enabled: chronyd.service; systemctl is-active: chronyd.service; systemctl unmask: chronyd.service; systemctl enable --now: chronyd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

chrony is a daemon for synchronizing the system clock across the network

#### Rationale

chrony needs to be enabled and running in order to synchronize the system to a timeserver. Time synchronization is important to support time sensitive security mechanisms and to ensure log files have consistent time records across the enterprise to aid in forensic investigations

**Note:**

- If `systemd-timesyncd` is being used, `chrony` should be removed and this section skipped

- **Only one** time synchronization method should be in use on the system

#### Audit

**- IF -** chrony is in use on the system, run the following commands: Run the following command to verify that the `chrony` service is enabled:

```
# systemctl is-enabled chronyd.service

enabled
```

Run the following command to verify that the `chrony` service is active:

```
# systemctl is-active chronyd.service

active
```

#### Remediation

**- IF -** `chrony` is in use on the system, run the following commands: Run the following command to unmask `chronyd.service`:

```
# systemctl unmask chronyd.service
```

Run the following command to enable and start `chronyd.service`:

```
# systemctl --now enable chronyd.service
```

**- OR -** If another time synchronization service is in use on the system, run the following command to remove `chrony`:

```
# zypper remove chrony
```

#### References

1. GRID: NIX-00000156

2. NIST SP 800-53 Rev. 5: AU-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

## 2.4 Job Schedulers

A job scheduler is used to execute jobs, commands, or shell scripts, at fixed times, dates, or intervals

## 2.4.1 Configure cron

`cron` is a time based job scheduler

**- IF -** `cron` is not installed on the system, this sub section can be skipped **Note:** Other methods such as `systemd timers` exist for scheduling jobs. If an alternate method is in use, it should be secured in accordance with local site policy

<a id="rec-2-4-1-1"></a>

### 2.4.1.1 Ensure cron daemon is enabled and active (Automated)

*PDF pages 352-353*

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

1. GRID: NIX-00000161

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-2-4-1-2"></a>

### 2.4.1.2 Ensure access to /etc/crontab is configured (Automated)

*PDF pages 354-355*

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

1. GRID: NIX-00000162

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-3"></a>

### 2.4.1.3 Ensure access to /etc/cron.hourly is configured (Automated)

*PDF pages 356-357*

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

1. GRID: NIX-00000163

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-4"></a>

### 2.4.1.4 Ensure access to /etc/cron.daily is configured (Automated)

*PDF pages 358-359*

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

1. GRID: NIX-00000164

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-5"></a>

### 2.4.1.5 Ensure access to /etc/cron.weekly is configured (Automated)

*PDF pages 360-361*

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

1. GRID: NIX-00000165

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-6"></a>

### 2.4.1.6 Ensure access to /etc/cron.monthly is configured (Automated)

*PDF pages 362-363*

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

1. GRID: NIX-00000166

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-7"></a>

### 2.4.1.7 Ensure access to /etc/cron.yearly is configured (Automated)

*PDF pages 364-365*

> **Derived for automation** (not CIS text): /etc/cron.yearly/ owner=root group=root; /etc/cron.yearly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.yearly` directory contains system cron jobs that need to run on an annual basis. The files in this directory cannot be manipulated by the crontab command but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

**- IF -** cron is installed on the system: Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.yearly/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system: Run the following commands to set ownership and permissions on the `/etc/cron.yearly` directory:

```
# chown root:root /etc/cron.yearly/
# chmod og-rwx /etc/cron.yearly/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

<a id="rec-2-4-1-8"></a>

### 2.4.1.8 Ensure access to /etc/cron.d is configured (Automated)

*PDF pages 366-367*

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

1. GRID: NIX-00000168

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-9"></a>

### 2.4.1.9 Ensure access to crontab is configured (Automated)

*PDF pages 368-371*

> **Derived for automation** (not CIS text): /etc/cron.allow mode=u-x,g-wx,o-rwx; /etc/cron.allow owner=root group=crontab; /etc/cron.allow owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`crontab` is the program used to install, deinstall, or list the tables used to drive the cron daemon. Each user can have their own crontab, and though files are created, they are not intended to be edited directly. If the `/etc/cron.allow` file exists, then you must be listed (one user per line) therein in order to be allowed to use this command. If the `/etc/cron.allow` file does not exist but the `/etc/cron.deny` file does exist, then you must not be listed in the `/etc/cron.deny` file in order to use this command. If neither of these files exists, then depending on site-dependent configuration parameters, only the super user will be allowed to use this command, or all users will be able to use this command. If both files exist then `/etc/cron.allow` takes precedence. Which means that `/etc/cron.deny` is not considered and your user must be listed in `/etc/cron.allow` in order to be able to use the crontab. Regardless of the existence of any of these files, the root administrative user is always allowed to setup a crontab. The files `/etc/cron.allow` and `/etc/cron.deny`, if they exist, must be either world-readable, or readable by group `crontab`. If they are not, then cron will deny access to all users until the permissions are fixed. There is one file for each user's crontab. Users are not allowed to edit the file directly to ensure that only users allowed by the system to run periodic tasks can add them, and only syntactically correct crontabs will be written. This is enforced by having the directory writable only by the `crontab` group and configuring crontab command with the setgid bid set for that specific group.

**Note:**

- The files `/etc/cron.allow` and `/etc/cron.deny`, if they exist, only controls administrative access to the crontab command for scheduling and modifying cron jobs

- If you are using SELinux or AppArmor, these security modules may prevent crontab access. Check the audit logs for any related `permission denied` entries and adjust your policies if necessary.

#### Rationale

On many systems, only the system administrator is authorized to schedule `cron` jobs. Using the `cron.allow` file to control who can run `cron` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Impact

When the `/etc/cron.allow` file exists, a user must be listed, one user per line, in the `/etc/cron.allow` file in order to be allowed to use the `crontab` command.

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
   [ ! -e "/etc/cron.allow" ] && touch /etc/cron.allow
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

**Note:**

- When the `/etc/cron.allow` file exists, **a user must be listed, one user per** **line, in the** `/etc/cron.allow` **file in order to be allowed to use the** `crontab` **command**.

- If both `/etc/cron.allow` and `/etc/cron.deny` exist, `/etc/cron.allow` takes precedence. Which means that `/etc/cron.deny` is not considered and users must be listed in `/etc/cron.allow` in order to use the crontab.

- If the `/etc/cron.allow` file does not exist but the `/etc/cron.deny` file does exist, then you must not be listed in the `/etc/cron.deny` file in order to use the `crontab` command.

- Regardless of the existence of any of these files, the root administrative user is always allowed to setup a crontab.

- On systems where cron is configured to use the group `crontab`, if the group `crontab` is not set as the owner of `/etc/cron.allow`, then cron will deny access to all users but `root`, and you will see an error similar to:

```
You (<USERNAME>) are not allowed to use this program (crontab)
See crontab(1) for more information
```

#### References

1. GRID: NIX-00000169

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 2.4.2 Configure at

`at` is a command-line utility used to schedule a job for later execution **Note:** if `at` is not installed on the system, this section can be skipped

<a id="rec-2-4-2-1"></a>

### 2.4.2.1 Ensure access to at is configured (Automated)

*PDF pages 373-376*

> **Derived for automation** (not CIS text): /etc/at.allow mode=u-x,g-wx,o-rwx; /etc/at.deny mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`at` allows fairly complex time specifications, extending the POSIX.2 standard. It accepts times of the form HH:MM to run a job at a specific time of day. (If that time is already past, the next day is assumed.) You may also specify midnight, noon, or teatime (4pm) and you can have a time-of-day suffixed with AM or PM for running in the morning or the evening. You can also say what day the job will be run, by giving a date in the form month-name day with an optional year, or giving a date of the form MMDD[CC]YY, MM/DD/[CC]YY, DD.MM.[CC]YY or [CC]YY-MM-DD. The specification of a date must follow the specification of the time of day. You can also give times like now + count time-units, where the time-units can be minutes, hours, days, or weeks and you can tell at to run the job today by suffixing the time with today and to run the job tomorrow by suffixing the time with tomorrow. The `/etc/at.allow` and `/etc/at.deny` files determine which user can submit commands for later execution via at or batch. The format of the files is a list of usernames, one on each line. Whitespace is not permitted. If the file `/etc/at.allow` exists, only usernames mentioned in it are allowed to use at. If `/etc/at.allow` does not exist, `/etc/at.deny` is checked, every username not mentioned in it is then allowed to use at. An empty `/etc/at.deny` means that every user may use at. If neither file exists, only the superuser is allowed to use at.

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

1. GRID: NIX-00000170

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 2.4.3 Configure systemd Timers

`systemd` timer units provide a mechanism for scheduling jobs on Linux. The execution time of these jobs can be based on the time and date or on events. `systemd` timer units are identified by the `.timer` file name extension. Each timer file requires a corresponding service file it controls. In other words, a timer file activates and manages the corresponding service file. `systemd` timers support the following features:

- Jobs scheduled using a timer unit can depend on other `systemd` services. Timer units are treated as regular `systemd` services, so can be managed with `systemctl`.

- Timers can be real-time (being triggered on calendar events) or monotonic (being triggered at a specified time elapsed from a certain starting point).

- Time units are logged to the system journal, which makes it easier to monitor and troubleshoot them.

- Timers use the centralized `systemd` management services.

- If the system is off during the expected execution time, the timer is executed once the system is running again.

<a id="rec-2-4-3-1"></a>

### 2.4.3.1 Ensure access to systemd timer unit files is configured (Automated)

*PDF pages 378-379*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

For each timer file, a matching unit file must exist, describing the unit to activate when the timer elapses. By default, a service by the same name as the timer (except for the suffix) is activated. Example: a timer file `foo.timer` activates a matching service `foo.service`.

#### Rationale

Timer units define scheduled execution and should be protected from unauthorized access to prevent persistence or malicious code execution.

#### Impact

Service execution failures due to restrictive permissions and reduced functionality from least-privilege enforcement.

#### Audit

Run the following script to verify `systemd` timer unit files are mode `0644` or more restrictive, owned by the `root` user, and owned by the `root` group:

```
#!/usr/bin/env bash

{
    dirs=()
    for d in /run/systemd/system /etc/systemd/system /usr/lib/systemd/system /lib/systemd/system; do
        [ -d "$d" ] && dirs+=("$d")
    done
    while IFS= read -r -d $'\0' file; do
        stat -Lc 'File: %n Mode: (%#a) User: (%U) Group: (%G)' "$file"
    done < <(find -L "${dirs[@]}" -mount -xdev -type f -name '*.timer' \( ! -user root -o ! -group root -o -perm /133 \) -print0)
}
```

Nothing should be returned.

#### Remediation

Run the following commands to set permissions to mode `0644`, owned by the `root` user, and owned by the `root` group:

```
# chmod u-x,go-wx
# chown root:root </path/to/systemd.timer>
```

#### References

1. GRID: NIX-00000382

2. NIST 800-53 Rev 5 CM-6, CM-5, AC-6

3. https://documentation.suse.com/sles/16.0/html/SLES-systemd-timers/index.html#systemd-timer-concept

4. https://www.man7.org/linux/man-pages/man5/systemd.timer.5.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-3-2"></a>

### 2.4.3.2 Ensure access to systemd service unit files is configured (Automated)

*PDF pages 380-381*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`systemd` service unit files contain information about the service and the process it supervises defines how and when the service is started, stopped, and managed by `systemd`, which is the `init` system and service manager.

#### Rationale

Improperly secured service unit files can allow authorized code execution or privilege execution.

#### Impact

Service execution failures due to restrictive permissions and reduced functionality from least-privilege enforcement

#### Audit

Run the following script to verify access is set to mode `0644`or more restrictive, owned by the `root` user, and owned by the `root` group:

```
#!/usr/bin/env bash

{
    dirs=()
    for d in /run/systemd/system /etc/systemd/system /usr/lib/systemd/system /lib/systemd/system; do
        [ -d "$d" ] && dirs+=("$d")
    done
    while IFS= read -r -d $'\0' file; do
        stat -Lc 'File: %n Mode: (%#a) User: (%U) Group: (%G)' "$file"
    done < <(find -L "${dirs[@]}" -mount -xdev -type f -name '*.service' \( ! -user root -o ! -group root -o -perm /133 \) -print0)
}
```

Nothing should be returned.

#### Remediation

Run the following commands to set access to mode `0644`or more restrictive, owned by the `root` user, and owned by the `root` group:

```
# chmod u-x,go-wx
# chown root:root </path/to/systemd/.service>
```

#### References

1. GRID: NIX-00000383

2. https://www.man7.org/linux/man-pages/man5/systemd.timer.5.html

3. NIST SP 800-53 Rev. 5: CM-6, AC-6

4. https://documentation.suse.com/sles/16.0/html/SLES-systemd-timers/index.html#systemd-timer-concept

5. https://www.man7.org/linux/man-pages/man5/systemd.service.5.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-3-3"></a>

### 2.4.3.3 Ensure access to systemd timer drop in directories is configured (Automated)

*PDF pages 382-383*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Drop-in directories are `systemd` override directories (e.g., `*.timer.d/`,`*.service.d/`) that allow administrators to add or modify unit configuration settings without editing the original unit file. Files placed in these directories are merged with the base unit at runtime and have the same security impact as the unit file itself.

#### Rationale

Systemd drop-in directories override unit behavior at runtime. Restricting access prevents unauthorized changes that could alter service execution or weaken security controls.

#### Audit

Run the following script and verify drop-in override directories for timers/services are `0750` or more restrictive:

```
#!/usr/bin/env bash

{
    dirs=()
    for d in /run/systemd/system /etc/systemd/system /usr/lib/systemd/system /lib/systemd/system; do
       [[ -d "$d" ]] && dirs+=("$d")
    done
    l_umask=0027
    l_allowed=$((0777 & ~l_umask))
    while IFS= read -r -d $'\0' dir; do
       stat -Lc 'File: %n Mode: (%#a) User: (%U) Group: (%G)' "$dir"
    done < <(find "${dirs[@]}" -xdev -type d \( ! -user root -o ! -group root -o -perm /022 -o -perm /7000 \) -print0)
}
```

**Note:** Default vendor drop-in directories permissions of `0755` is acceptable.

#### Remediation

Run the following commands and set ownership and permissions on drop-in override directories for timers/services to `0750`:

```
# chmod g-w,o-rwx </path/to/drop-in-directory>
```

#### References

1. GRID: NIX-00000384

2. https://documentation.suse.com/sles/16.0/html/SLES-systemd-timers/index.html#systemd-timer-concept

3. https://www.man7.org/linux/man-pages/man5/systemd.timer.5.html

4. NIST SP 800-53 Rev. 5: AC-6, CM-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-3-4"></a>

### 2.4.3.4 Ensure systemd user timers disable-linger is configured (Automated)

*PDF pages 384-385*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`systemd` timers can also be used by regular users. As with other `systemd` services started as a regular user, user timers only run when the user is logged in. If linger is enabled for a specific user, a user manager is spawned for the user at boot and kept around after logouts. This allows users who are not logged in to run long-running services.

#### Rationale

Disabling systemd user lingering prevents user-level services and timers from running with the user is not logged in. This reduces the risk of unauthorized persistence and ensures scheduled background tasks execute only during active user sessions unless explicitly approved.

#### Audit

Run the following script and verify `disable-linger` is configured for users:

```
#  while read -r user uid _; do
      [[ "$user" == "root" ]] && continue
      linger="$(loginctl show-user "$user" --property=Linger 2>/dev/null | cut -d= -f2)"
      [[ "$linger" != "no" ]] && echo "Linger enabled for $user (UID: $uid)"
   done < <(loginctl list-users --no-legend)
```

Nothing should be returned.

#### Remediation

Run the following command to set `disable-linger`:

```
# loginctl disable-linger <username>
```

#### References

1. GRID: NIX-00000385

2. https://documentation.suse.com/sles/16.0/html/SLES-systemd-timers/index.html#systemd-timer-concept

3. https://man7.org/linux/man-pages/man1/loginctl.1.html

4. https://www.man7.org/linux/man-pages/man5/systemd.timer.5.html

5. NIST SP 800-53 Rev. 5: AC-6, CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |
