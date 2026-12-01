# CIS Amazon Linux 2023 Benchmark v2.0.0

[Back to index](../README.md)

## 2 Services

The Recommendations in this section cover the services on the system: server services, client services, time synchronization, and job schedulers.

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally, some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

## 2.1 Configure Server Services

The Recommendations in this subsection cover server services that may be installed on the system. Many are installed by default or pulled in to satisfy a dependency, and every running service expands the system's attack surface. Any service that is not required for the system's intended role should not be in use.

A service is **not in use** when its package is removed, or, where the package must remain, when its service and socket are both stopped and masked. Removing the package is preferred, as it also removes the associated binaries and configuration.

**- IF -** the package is required for a dependency:

- Ensure the dependent package is approved by local site policy

- Ensure stopping and masking the service and/or socket meets local site policy

- Stop and mask the service and/or socket to reduce the potential attack surface

The following commands can be used to stop and mask the service and socket:

```
# systemctl stop <service_name>.socket <service_name>.service
# systemctl mask <service_name>.socket <service_name>.service
```

Masking takes effect even when the corresponding package is not installed, and the service and socket will remain masked; if the package is later installed to meet an approved requirement, its service and/or socket must be unmasked before it can be enabled or started.

On Amazon Linux 2023, `nfs-utils` and `rpcbind` (a dependency of `nfs-utils`) are the only packages covered in this section that are installed by default, and their server units are disabled. `cockpit-ws`, `dhcp-server`, and `cyrus-imapd` are not available in the Amazon Linux 2023 repositories, and no mail transfer agent is installed by default.

**Note:** This should not be considered a comprehensive list of services not required for normal system operation. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-1-1"></a>

### 2.1.1 Ensure autofs services are not in use (Automated)

*PDF pages 278-280*

> **Derived for automation** (not CIS text): packages query: autofs; packages remove: autofs; systemctl is-enabled: autofs.service; systemctl is-active: autofs.service; systemctl stop: autofs.service; systemctl mask: autofs.service

#### Profile Applicability

- Level 1 - Server

#### Description

`autofs` allows automatic mounting of devices, typically including CD/DVDs and USB drives.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in the system even if they lacked permissions to mount it themselves. Requiring an administrator to manually mount media can be part of a defense-in-depth strategy that reduces the risk of unapproved software or information being introduced, or proprietary software or information being exfiltrated.

#### Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations are considered adequate, there is little value in turning off automounting.

There may be packages that are dependent on the `autofs` package. If the `autofs` package is removed, these dependent packages will be removed as well. Before removing the `autofs` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `autofs.service` leaving the `autofs` package installed.

#### Audit

As a preference `autofs` should not be installed unless other packages depend on it.

Run the following command to verify `autofs` is not installed:

```
# rpm -q autofs
```

Example output:

```
package autofs is not installed
```

**- OR -**

**- IF -** the package is required for dependencies:

Run the following command to verify `autofs.service` is not enabled:

```
# systemctl is-enabled autofs.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `autofs.service` is not active:

```
# systemctl is-active autofs.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `autofs.service` and remove `autofs` package:

```
# systemctl stop autofs.service
# dnf remove autofs
```

**- OR -**

**- IF -** the `autofs` package is required as a dependency:

Run the following commands to stop and mask `autofs.service`:

```
# systemctl stop autofs.service
# systemctl mask autofs.service
```

#### Default Value

`autofs` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-2-1-2"></a>

### 2.1.2 Ensure avahi daemon services are not in use (Automated)

*PDF pages 281-283*

> **Derived for automation** (not CIS text): packages query: avahi; packages remove: avahi; systemctl is-enabled: avahi-daemon.socket avahi-daemon.service; systemctl is-active: avahi-daemon.socket avahi-daemon.service; systemctl stop: avahi-daemon.socket avahi-daemon.service; systemctl mask: avahi-daemon.socket avahi-daemon.service

#### Profile Applicability

- Level 1 - Server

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
```

Example output:

```
package avahi is not installed
```

**- OR -**

**- IF -** the `avahi` package is required as a dependency:

Run the following command to verify `avahi-daemon.socket` and `avahi-``daemon.service` are not enabled:

```
# systemctl is-enabled avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `avahi-daemon.socket` and `avahi-``daemon.service` are not active:

```
# systemctl is-active avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `avahi-daemon.socket` and `avahi-``daemon.service`, and remove the `avahi` package:

```
# systemctl stop avahi-daemon.socket avahi-daemon.service
# dnf remove avahi
```

**- OR -**

**- IF -** the `avahi` package is required as a dependency:

Run the following commands to stop and mask the `avahi-daemon.socket` and `avahi-daemon.service`:

```
# systemctl stop avahi-daemon.socket avahi-daemon.service
# systemctl mask avahi-daemon.socket avahi-daemon.service
```

#### Default Value

`avahi` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-3"></a>

### 2.1.3 Ensure dns server services are not in use (Automated)

*PDF pages 284-286*

> **Derived for automation** (not CIS text): packages query: bind; packages remove: bind; systemctl is-enabled: named.service; systemctl is-active: named.service; systemctl stop: named.service; systemctl mask: named.service

#### Profile Applicability

- Level 1 - Server

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `bind` package. If the `bind` package is removed, these dependent packages will be removed as well. Before removing the `bind` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `named.service` leaving the `bind` package installed.

#### Audit

Run the following command to verify `bind` is not installed:

```
# rpm -q bind
```

Example output:

```
package bind is not installed
```

**- OR -**

**- IF -** the package is required for dependencies:

Run the following command to verify `named.service` is not enabled:

```
# systemctl is-enabled named.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `named.service` is not active:

```
# systemctl is-active named.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `named.service` and remove `bind` package:

```
# systemctl stop named.service
# dnf remove bind
```

**- OR -**

**- IF -** the `bind` package is required as a dependency:

Run the following commands to stop and mask `named.service`:

```
# systemctl stop named.service
# systemctl mask named.service
```

#### Default Value

`bind` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-4"></a>

### 2.1.4 Ensure dnsmasq services are not in use (Automated)

*PDF pages 287-289*

> **Derived for automation** (not CIS text): packages query: dnsmasq; packages remove: dnsmasq; systemctl is-enabled: dnsmasq.service; systemctl is-active: dnsmasq.service; systemctl stop: dnsmasq.service; systemctl mask: dnsmasq.service

#### Profile Applicability

- Level 1 - Server

#### Description

`dnsmasq` is a lightweight tool that provides DNS caching, DNS forwarding and DHCP (Dynamic Host Configuration Protocol) services.

#### Rationale

Unless a system is specifically designated to act as a DNS caching, DNS forwarding and/or DHCP server, it is recommended that the package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `dnsmasq` package. If the `dnsmasq` package is removed, these dependent packages will be removed as well. Before removing the `dnsmasq` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `dnsmasq.service` leaving the `dnsmasq` package installed.

#### Audit

Run the following command to verify `dnsmasq` is not installed:

```
# rpm -q dnsmasq
```

Example output:

```
package dnsmasq is not installed
```

**- OR -**

**- IF -** the package is required for dependencies:

Run the following command to verify `dnsmasq.service` is not enabled:

```
# systemctl is-enabled dnsmasq.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `dnsmasq.service` is not active:

```
# systemctl is-active dnsmasq.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `dnsmasq.service` and remove `dnsmasq` package:

```
# systemctl stop dnsmasq.service
# dnf remove dnsmasq
```

**- OR -**

**- IF -** the `dnsmasq` package is required as a dependency:

Run the following commands to stop and mask the `dnsmasq.service`:

```
# systemctl stop dnsmasq.service
# systemctl mask dnsmasq.service
```

#### Default Value

`dnsmasq` is not installed. It is the DHCP server package available in the Amazon Linux 2023 repositories; `dhcp-server` (ISC DHCP) and `kea` are not available.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-5"></a>

### 2.1.5 Ensure samba file server services are not in use (Automated)

*PDF pages 290-292*

> **Derived for automation** (not CIS text): packages query: samba; packages remove: samba; systemctl is-enabled: smb.service; systemctl is-active: smb.service; systemctl stop: smb.service; systemctl mask: smb.service

#### Profile Applicability

- Level 1 - Server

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
```

Example output:

```
package samba is not installed
```

**- OR -**

**- IF -** the package is required for dependencies:

Run the following command to verify `smb.service` is not enabled:

```
# systemctl is-enabled smb.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `smb.service` is not active:

```
# systemctl is-active smb.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following command to stop `smb.service` and remove `samba` package:

```
# systemctl stop smb.service
# dnf remove samba
```

**- OR -**

**- IF -** the `samba` package is required as a dependency:

Run the following commands to stop and mask the `smb.service`:

```
# systemctl stop smb.service
# systemctl mask smb.service
```

#### Default Value

`samba` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-6"></a>

### 2.1.6 Ensure ftp server services are not in use (Automated)

*PDF pages 293-295*

> **Derived for automation** (not CIS text): packages query: vsftpd; packages remove: vsftpd; systemctl is-enabled: vsftpd.service; systemctl is-active: vsftpd.service; systemctl stop: vsftpd.service; systemctl mask: vsftpd.service

#### Profile Applicability

- Level 1 - Server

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
```

Example output:

```
package vsftpd is not installed
```

**- OR -**

**- IF -** the package is required for dependencies:

Run the following command to verify `vsftpd` service is not enabled:

```
# systemctl is-enabled vsftpd.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `vsftpd` service is not active:

```
# systemctl is-active vsftpd.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:**

- Other ftp server packages may exist. If they are not required and authorized by local site policy, they should also be audited.

- If the package is required for a dependency, ensure the dependent package is approved by local site policy and that stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `vsftpd.service` and remove `vsftpd` package:

```
# systemctl stop vsftpd.service
# dnf remove vsftpd
```

**- OR -**

**- IF -** the `vsftpd` package is required as a dependency:

Run the following commands to stop and mask the `vsftpd.service`:

```
# systemctl stop vsftpd.service
# systemctl mask vsftpd.service
```

**Note:** Other ftp server packages may exist. If not required and authorized by local site policy, they should also be removed. If the package is required for a dependency, the service should be stopped and masked.

#### Default Value

`vsftpd` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-7"></a>

### 2.1.7 Ensure message access server services are not in use (Automated)

*PDF pages 296-298*

> **Derived for automation** (not CIS text): packages query: dovecot; packages remove: dovecot; systemctl is-enabled: dovecot.socket dovecot.service; systemctl is-active: dovecot.socket dovecot.service; systemctl stop: dovecot.socket dovecot.service; systemctl mask: dovecot.socket dovecot.service

#### Profile Applicability

- Level 1 - Server

#### Description

`dovecot` is an open source IMAP and POP3 server package for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `dovecot` package. If the `dovecot` package is removed, these dependent packages will be removed as well. Before removing the `dovecot` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask `dovecot.socket` and `dovecot.service` leaving the `dovecot` package installed.

#### Audit

Run the following command to verify `dovecot` is not installed:

```
# rpm -q dovecot
```

Example output:

```
package dovecot is not installed
```

**- OR -**

**- IF -** the package is installed **and** is required for dependencies:

Run the following command to verify `dovecot.socket` and `dovecot.service` are not enabled:

```
# systemctl is-enabled dovecot.socket dovecot.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `dovecot.socket` and `dovecot.service` are not active:

```
# systemctl is-active dovecot.socket dovecot.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `dovecot.socket` and `dovecot.service`, and remove the `dovecot` package:

```
# systemctl stop dovecot.socket dovecot.service
# dnf remove dovecot
```

**- OR -**

**- IF -** the package is installed **and** is required for dependencies:

Run the following commands to stop and mask `dovecot.socket` and `dovecot.service`:

```
# systemctl stop dovecot.socket dovecot.service
# systemctl mask dovecot.socket dovecot.service
```

#### Default Value

`dovecot` is not installed. `cyrus-imapd` is not available in the Amazon Linux 2023 repositories.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-8"></a>

### 2.1.8 Ensure network file system services are not in use (Automated)

*PDF pages 299-301*

> **Derived for automation** (not CIS text): packages query: nfs-utils; packages remove: nfs-utils; systemctl is-enabled: nfs-server.service; systemctl is-active: nfs-server.service; systemctl stop: nfs-server.service; systemctl mask: nfs-server.service

#### Profile Applicability

- Level 1 - Server

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not require access to network shares or the ability to provide network file system services for other host's network shares, it is recommended that the `nfs-``utils` package be removed to reduce the attack surface of the system.

#### Impact

On Amazon Linux 2023, `nfs-utils` is installed by default and provides the client used to mount NFS and Amazon EFS file systems (the `amazon-efs-utils` package requires it). If the `nfs-utils` package is removed, packages that depend on it are removed as well. Before removing the `nfs-utils` package, review any dependent packages and NFS client mounts to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `nfs-server.service` leaving the `nfs-utils` package installed.

#### Audit

Run the following command to verify `nfs-utils` is not installed:

```
# rpm -q nfs-utils
```

Example output:

```
package nfs-utils is not installed
```

**- OR -** If package is required for dependencies:

Run the following command to verify that the `nfs-server.service` is not enabled:

```
# systemctl is-enabled nfs-server.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `nfs-server.service` is not active:

```
# systemctl is-active nfs-server.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following command to stop `nfs-server.service` and remove `nfs-utils` package:

```
# systemctl stop nfs-server.service
# dnf remove nfs-utils
```

**- OR -**

**- IF -** the `nfs-utils` package is required as a dependency:

Run the following commands to stop and mask the `nfs-server.service`:

```
# systemctl stop nfs-server.service
# systemctl mask nfs-server.service
```

#### Default Value

`nfs-utils` is installed; `nfs-server.service` is disabled and inactive.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-9"></a>

### 2.1.9 Ensure print server services are not in use (Automated)

*PDF pages 302-304*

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
```

Example output:

```
package cups is not installed
```

**- OR -**

**- IF -** the `cups` package is required as a dependency:

Run the following command to verify the `cups.socket` and `cups.service` are not enabled:

```
# systemctl is-enabled cups.socket cups.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `cups.socket` and `cups.service` are not active:

```
# systemctl is-active cups.socket cups.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `cups.socket` and `cups.service`, and remove the `cups` package:

```
# systemctl stop cups.socket cups.service
# dnf remove cups
```

**- OR -**

**- IF -** the `cups` package is required as a dependency:

Run the following commands to stop and mask the `cups.socket` and `cups.service`:

```
# systemctl stop cups.socket cups.service
# systemctl mask cups.socket cups.service
```

#### Default Value

`cups` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

3. http://www.cups.org

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-10"></a>

### 2.1.10 Ensure rpcbind services are not in use (Automated)

*PDF pages 305-307*

> **Derived for automation** (not CIS text): packages query: rpcbind; packages remove: rpcbind; systemctl is-enabled: rpcbind.socket rpcbind.service; systemctl is-active: rpcbind.socket rpcbind.service; systemctl stop: rpcbind.socket rpcbind.service; systemctl mask: rpcbind.socket rpcbind.service

#### Profile Applicability

- Level 1 - Server

#### Description

The `rpcbind` utility maps RPC services to the ports on which they listen. RPC processes notify `rpcbind` when they start, registering the ports they are listening on and the RPC program numbers they expect to serve. The client system then contacts `rpcbind` on the server with a particular RPC program number. The `rpcbind.service` redirects the client to the proper port number so it can communicate with the requested service.

Portmapper is an RPC service, which always listens on tcp and udp 111, and is used to map other RPC services (such as nfs, nlockmgr, quotad, mountd, etc.) to their corresponding port number on the server. When a remote host makes an RPC call to that server, it first consults with portmap to determine where the RPC server is listening.

#### Rationale

A small request (~82 bytes via UDP) sent to the Portmapper generates a large response (7x to 28x amplification), which makes it a suitable tool for DDoS attacks. If `rpcbind` is not required, it is recommended to remove `rpcbind` package to reduce the potential attack surface.

#### Impact

On Amazon Linux 2023, `rpcbind` is installed by default as a dependency of `nfs-``utils`, which provides the client used to mount NFS and Amazon EFS file systems. If the `rpcbind` package is removed, `nfs-utils` and any other dependent packages are removed as well. Before removing the `rpcbind` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `rpcbind.socket` and `rpcbind.service` leaving the `rpcbind` package installed.

#### Audit

Run the following command to verify `rpcbind` package is not installed:

```
# rpm -q rpcbind
```

Example output:

```
package rpcbind is not installed
```

**- OR -**

**- IF -** the `rpcbind` package is required as a dependency:

Run the following command to verify `rpcbind.socket` and `rpcbind.service` are not enabled:

```
# systemctl is-enabled rpcbind.socket rpcbind.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `rpcbind.socket` and `rpcbind.service` are not active:

```
# systemctl is-active rpcbind.socket rpcbind.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `rpcbind.socket` and `rpcbind.service`, and remove the `rpcbind` package:

```
# systemctl stop rpcbind.socket rpcbind.service
# dnf remove rpcbind
```

**- OR -**

**- IF -** the `rpcbind` package is required as a dependency:

Run the following commands to stop and mask the `rpcbind.socket` and `rpcbind.service`:

```
# systemctl stop rpcbind.socket rpcbind.service
# systemctl mask rpcbind.socket rpcbind.service
```

#### Default Value

`rpcbind` is installed as a dependency of `nfs-utils`; `rpcbind.socket` and `rpcbind.service` are disabled and inactive.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-11"></a>

### 2.1.11 Ensure rsync services are not in use (Automated)

*PDF pages 308-310*

> **Derived for automation** (not CIS text): packages query: rsync-daemon; packages remove: rsync-daemon; systemctl is-enabled: rsyncd.socket rsyncd.service; systemctl is-active: rsyncd.socket rsyncd.service; systemctl stop: rsyncd.socket rsyncd.service; systemctl mask: rsyncd.socket rsyncd.service

#### Profile Applicability

- Level 1 - Server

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
```

Example output:

```
package rsync-daemon is not installed
```

**- OR -**

**- IF -** the `rsync-daemon` package is required as a dependency:

Run the following command to verify `rsyncd.socket` and `rsyncd.service` are not enabled:

```
# systemctl is-enabled rsyncd.socket rsyncd.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `rsyncd.socket` and `rsyncd.service` are not active:

```
# systemctl is-active rsyncd.socket rsyncd.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `rsyncd.socket` and `rsyncd.service`, and remove the `rsync-daemon` package:

```
# systemctl stop rsyncd.socket rsyncd.service
# dnf remove rsync-daemon
```

**- OR -**

**- IF -** the `rsync-daemon` package is required as a dependency:

Run the following commands to stop and mask the `rsyncd.socket` and `rsyncd.service`:

```
# systemctl stop rsyncd.socket rsyncd.service
# systemctl mask rsyncd.socket rsyncd.service
```

#### Default Value

`rsync-daemon` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-12"></a>

### 2.1.12 Ensure snmp services are not in use (Automated)

*PDF pages 311-313*

> **Derived for automation** (not CIS text): packages query: net-snmp; packages remove: net-snmp; systemctl is-enabled: snmpd.service; systemctl is-active: snmpd.service; systemctl stop: snmpd.service; systemctl mask: snmpd.service

#### Profile Applicability

- Level 1 - Server

#### Description

Simple Network Management Protocol (SNMP) is a widely used protocol for monitoring the health and welfare of network equipment, computer equipment and devices like UPSs.

Net-SNMP is a suite of applications used to implement SNMPv1 (RFC 1157), SNMPv2 (RFCs 1901-1908), and SNMPv3 (RFCs 3411-3418) using both IPv4 and IPv6.

Support for SNMPv2 classic (also known as "SNMPv2 historic", RFCs 1441-1452) was dropped with the 4.0 release of the UCD-snmp package.

The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server can communicate using `SNMPv1`, which transmits data in the clear and does not require authentication to execute commands. `SNMPv3` replaces the simple/clear text password sharing used in `SNMPv2` with more securely encoded parameters. If the SNMP service is not required, the `net-snmp` package should be removed to reduce the attack surface of the system.

**Note:** If SNMP is required:

- The server should be configured for `SNMP v3` only. `User` `Authentication` and `Message Encryption` should be configured.

- If `SNMP v2` is **absolutely** necessary, modify the community strings' values.

#### Impact

There may be packages that are dependent on the `net-snmp` package. If the `net-``snmp` package is removed, these packages will be removed as well.

Before removing the `net-snmp` package, review any dependent packages to determine if they are required on the system. If a dependent package is required, stop and mask the `snmpd.service` leaving the `net-snmp` package installed.

#### Audit

Run the following command to verify `net-snmp` package is not installed:

```
# rpm -q net-snmp
```

Example output:

```
package net-snmp is not installed
```

**- OR -** If the package is required for dependencies:

Run the following command to verify the `snmpd.service` is not enabled:

```
# systemctl is-enabled snmpd.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `snmpd.service` is not active:

```
# systemctl is-active snmpd.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `snmpd.service` and remove `net-snmp` package:

```
# systemctl stop snmpd.service
# dnf remove net-snmp
```

**- OR -** If the package is required for dependencies:

Run the following commands to stop and mask the `snmpd.service`:

```
# systemctl stop snmpd.service
# systemctl mask snmpd.service
```

#### Default Value

`net-snmp` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-13"></a>

### 2.1.13 Ensure telnet server services are not in use (Automated)

*PDF pages 314-316*

> **Derived for automation** (not CIS text): packages query: telnet-server; packages remove: telnet-server; systemctl is-enabled: telnet.socket; systemctl is-active: telnet.socket; systemctl stop: telnet.socket; systemctl mask: telnet.socket

#### Profile Applicability

- Level 1 - Server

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
```

Example output:

```
package telnet-server is not installed
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies:

Run the following command to verify `telnet.socket` is not enabled:

```
# systemctl is-enabled telnet.socket 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `telnet.socket` is not active:

```
# systemctl is-active telnet.socket 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `telnet.socket` and remove the `telnet-``server` package:

```
# systemctl stop telnet.socket
# dnf remove telnet-server
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies:

Run the following commands to stop and mask `telnet.socket`:

```
# systemctl stop telnet.socket
# systemctl mask telnet.socket
```

#### Default Value

`telnet-server` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-14"></a>

### 2.1.14 Ensure tftp server services are not in use (Automated)

*PDF pages 317-319*

> **Derived for automation** (not CIS text): packages query: tftp-server; packages remove: tftp-server; systemctl is-enabled: tftp.socket tftp.service; systemctl is-active: tftp.socket tftp.service; systemctl stop: tftp.socket tftp.service; systemctl mask: tftp.socket tftp.service

#### Profile Applicability

- Level 1 - Server

#### Description

Trivial File Transfer Protocol (TFTP) is a simple protocol for exchanging files between two TCP/IP machines. TFTP servers allow connections from a TFTP Client for sending and receiving files.

#### Rationale

Unless there is a need to run the system as a TFTP server, it is recommended that the package be removed to reduce the potential attack surface.

TFTP does not have built-in encryption, access control or authentication. This makes it very easy for an attacker to exploit TFTP to gain access to files

#### Impact

TFTP is often used to provide files for network booting such as for PXE based installation of servers.

There may be packages that are dependent on the `tftp-server` package. If the `tftp-server` package is removed, these dependent packages will be removed as well. Before removing the `tftp-server` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `tftp.socket` and `tftp.service` leaving the `tftp-server` package installed.

#### Audit

Run the following command to verify `tftp-server` is not installed:

```
# rpm -q tftp-server
```

Example output:

```
package tftp-server is not installed
```

**- OR -**

**- IF -** the package is required for dependencies:

Run the following command to verify `tftp.socket` and `tftp.service` are not enabled:

```
# systemctl is-enabled tftp.socket tftp.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `tftp.socket` and `tftp.service` are not active:

```
# systemctl is-active tftp.socket tftp.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `tftp.socket` and `tftp.service`, and remove the `tftp-server` package:

```
# systemctl stop tftp.socket tftp.service
# dnf remove tftp-server
```

**- OR -**

**- IF -** the `tftp-server` package is required as a dependency:

Run the following commands to stop and mask `tftp.socket` and `tftp.service`:

```
# systemctl stop tftp.socket tftp.service
# systemctl mask tftp.socket tftp.service
```

#### Default Value

`tftp-server` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-15"></a>

### 2.1.15 Ensure web proxy server services are not in use (Automated)

*PDF pages 320-322*

> **Derived for automation** (not CIS text): packages query: squid; packages remove: squid; systemctl is-enabled: squid.service; systemctl is-active: squid.service; systemctl stop: squid.service; systemctl mask: squid.service

#### Profile Applicability

- Level 1 - Server

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

Unless a system is specifically set up to act as a proxy server, it is recommended that the squid package be removed to reduce the potential attack surface.

#### Impact

There may be packages that are dependent on the `squid` package. If the `squid` package is removed, these dependent packages will be removed as well. Before removing the `squid` package, review any dependent packages to determine if they are required on the system.

**- IF -** a dependent package is required: stop and mask the `squid.service` leaving the `squid` package installed.

#### Audit

Run the following command to verify `squid` package is not installed:

```
# rpm -q squid
```

Example output:

```
package squid is not installed
```

**- OR -**

**- IF -** the package is required for dependencies:

Run the following command to verify `squid.service` is not enabled:

```
# systemctl is-enabled squid.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify the `squid.service` is not active:

```
# systemctl is-active squid.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:** If the package is required for a dependency:

- Ensure the dependent package is approved by local site policy.

- Ensure stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `squid.service` and remove the `squid` package:

```
# systemctl stop squid.service
# dnf remove squid
```

**- OR -** If the `squid` package is required as a dependency:

Run the following commands to stop and mask the `squid.service`:

```
# systemctl stop squid.service
# systemctl mask squid.service
```

#### Default Value

`squid` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-16"></a>

### 2.1.16 Ensure web server services are not in use (Automated)

*PDF pages 323-326*

> **Derived for automation** (not CIS text): packages query: httpd nginx; packages remove: httpd nginx; systemctl is-enabled: httpd.socket httpd.service nginx.service; systemctl is-active: httpd.socket httpd.service nginx.service; systemctl stop: httpd.socket httpd.service nginx.service; systemctl mask: httpd.socket httpd.service nginx.service

#### Profile Applicability

- Level 1 - Server

#### Description

Web servers provide the ability to host web site content.

#### Rationale

Unless there is a local site approved requirement to run a web server service on the system, web server packages should be removed to reduce the potential attack surface.

#### Impact

Removal of a web server's package, or changing the state of its service and/or socket, will prevent the server from hosting web services.

**- IF -** a web server package is required for a dependency, any related service or socket should be stopped and masked.

#### Audit

Run the following command to verify `httpd` and `nginx` are not installed:

```
# rpm -q httpd nginx
```

Example output:

```
package httpd is not installed
package nginx is not installed
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies:

**- IF -** the `httpd` package is required for dependencies:

Run the following command to verify `httpd.socket` and `httpd.service` are not enabled:

```
# systemctl is-enabled httpd.socket httpd.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `httpd.socket` and `httpd.service` are not active:

```
# systemctl is-active httpd.socket httpd.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**- IF -** the `nginx` package is required for dependencies:

Run the following command to verify `nginx.service` is not enabled:

```
# systemctl is-enabled nginx.service 2>/dev/null | grep 'enabled'
```

Nothing should be returned.

Run the following command to verify `nginx.service` is not active:

```
# systemctl is-active nginx.service 2>/dev/null | grep '^active'
```

Nothing should be returned.

**Note:**

- Other web server packages may exist. If they are not required and authorized by local site policy, they should also be audited.

- If the package is required for a dependency, ensure the dependent package is approved by local site policy and that stopping and masking the service and/or socket meets local site policy.

#### Remediation

Run the following commands to stop `httpd.socket` and `httpd.service` and remove the `httpd` package:

```
# systemctl stop httpd.socket httpd.service
# dnf remove httpd
```

Run the following commands to stop `nginx.service` and remove the `nginx` package:

```
# systemctl stop nginx.service
# dnf remove nginx
```

**- OR -**

**- IF -** a package is installed **and** is required for dependencies:

**- IF -** the httpd package is required for dependencies:

Run the following commands to stop and mask `httpd.socket` and `httpd.service`:

```
# systemctl stop httpd.socket httpd.service
# systemctl mask httpd.socket httpd.service
```

**- IF -** the nginx package is required for dependencies:

Run the following commands to stop and mask `nginx.service`:

```
# systemctl stop nginx.service
# systemctl mask nginx.service
```

**Note:** Other web server packages may exist. If not required and authorized by local site policy, they should also be removed. If the package is required for a dependency, the service and socket should be stopped and masked.

#### Default Value

`httpd` and `nginx` are not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-17"></a>

### 2.1.17 Ensure mail transfer agents are configured for local-only mode (Automated)

*PDF pages 327-329*

> **Derived for automation** (not CIS text): systemctl restart: postfix

#### Profile Applicability

- Level 1 - Server

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

#### Impact

Configuring the MTA for local-only mode does not affect local mail delivery, but the host will no longer accept mail from other systems. The `postfix` service must be restarted for the change to take effect.

#### Audit

This recommendation is designed around postfix. Amazon Linux 2023 does not install a Mail Transfer Agent (MTA) by default; `postfix`, `sendmail`, and `opensmtpd` are available in its repositories. If an alternative MTA such as sendmail or OpenSMTPD is installed, consult its documentation for the equivalent settings.

If no MTA is installed, the system is compliant with this recommendation.

**Verify the MTA is not listening on a non-loopback address:**

Run the following command:

```
# ss -plntu
```

Review the output for the standard mail ports 25, 465, and 587. Any of these ports that are in use should be bound only to a loopback address (`127.0.0.1` or `::1`); none should be listening on a non-loopback network interface.

**Verify the MTA is bound to the loopback interface only:**

Run the following command:

```
# postconf inet_interfaces
```

The returned value should be `loopback-only` (or `localhost`).

For an alternative MTA, use the equivalent command and confirm the MTA is bound only to a loopback address:

- sendmail: `# grep -i "O DaemonPortOptions="` `/etc/mail/sendmail.cf`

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

- Depending on your environment, you may have an alternative MTA installed, such as sendmail or OpenSMTPD. If this is the case, consult the documentation for your installed MTA to configure the recommended state.

#### Default Value

No mail transfer agent is installed by default. If the `postfix` package is installed, its default `/etc/postfix/main.cf` sets `inet_interfaces = localhost`, so it listens for mail only on the loopback interface.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-01

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-18"></a>

### 2.1.18 Ensure a graphical user interface is not in use (Automated)

*PDF pages 330-333*

> **Derived for automation** (not CIS text): packages query: gdm gnome-shell tigervnc-server; packages remove: gdm gnome-shell tigervnc-server

#### Profile Applicability

- Level 2 - Server

#### Description

A graphical user interface (GUI) is the desktop environment through which users interact with the system using graphical windows and a graphical login. On Amazon Linux 2023 it is provided by the `Desktop` package group, which installs the GNOME desktop (`gnome-shell`), the GNOME Display Manager (`gdm`), and the TigerVNC server (`tigervnc-server`). A system is using a graphical user interface when these packages are installed and the system boots into the graphical target.

#### Rationale

If a Graphical User Interface (GUI) is not required, it should be removed to reduce the attack surface of the system.

#### Impact

Removing the graphical user interface removes the ability to interact with the system through a local desktop and graphical login. A reboot is required for the change to take effect. Where a graphical interface is a documented operational requirement, this recommendation may not be applicable; before removing it, review any packages that depend on the graphical environment to determine whether they are required on the system.

#### Audit

Run the following command to verify the graphical user interface packages are not installed:

```
# rpm -q gdm gnome-shell tigervnc-server
```

Example output:

```
package gdm is not installed
package gnome-shell is not installed
package tigervnc-server is not installed
```

**- OR -**

**- IF -** a graphical package is required as a dependency, verify the system does not boot into the graphical target:

```
# systemctl get-default
```

Example output:

```
multi-user.target
```

**Note:** Amazon Linux 2023 does not define the "Server with GUI" environment group, so the graphical user interface cannot be identified from `dnf grouplist`.

#### Remediation

Run the following to remove the graphical user interface.

1. Run the following commands to review the packages that will be removed, and then remove the graphical user interface packages:

```
# dnf remove --assumeno gdm gnome-shell tigervnc-server
# dnf remove gdm gnome-shell tigervnc-server
```

Packages that depend on these packages are removed as well. Libraries and applications installed with the graphical environment, such as fonts and `firefox`, remain installed; review and remove them in accordance with local site policy.

2. Set the default target to multi-user and reboot:

```
# systemctl set-default multi-user.target
# reboot
```

**- OR -**

**- IF -** a graphical package is required as a dependency but a graphical session is not needed, set the default target so the system does not boot into the graphical interface, then reboot:

```
# systemctl set-default multi-user.target
# reboot
```

#### Default Value

No graphical user interface packages are installed. The default target is `graphical.target`, although no graphical user interface is installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

3. systemctl(1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-2-1-19"></a>

### 2.1.19 Ensure X window server services are not in use (Automated)

*PDF pages 334-335*

> **Derived for automation** (not CIS text): packages query: xorg-x11-server-common tigervnc-server-minimal; packages remove: xorg-x11-server-common tigervnc-server-minimal

#### Profile Applicability

- Level 2 - Server

#### Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add-ons. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.

On Amazon Linux 2023, the `tigervnc-server-minimal` package provides the `Xvnc` X server, which does not depend on `xorg-x11-server-common`.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Impact

Removing the X Window server removes the ability to run any local graphical interface; do not apply this on systems where a GUI is required.

If a Graphical Desktop Manager (such as GDM) is in use on the system, there may be a dependency on the `xorg-x11-server-common` package. If the display manager is required and approved by local site policy, the package should **not** be removed.

Many Linux systems run applications which require a Java runtime. Some Linux Java packages have a dependency on specific X Window `xorg-x11-fonts`. One workaround to avoid this dependency is to use the "headless" Java packages for your specific Java runtime.

#### Audit

**Note:** If a graphical user interface is required on this system (a display manager such as GDM is in use), this recommendation is **Not Applicable**.

**- IF -** a Graphical Desktop Manager or X Window server is not required and approved by local site policy:

Run the following command to verify the X Window servers are not installed:

```
# rpm -q xorg-x11-server-common tigervnc-server-minimal
```

Example output:

```
package xorg-x11-server-common is not installed
package tigervnc-server-minimal is not installed
```

#### Remediation

**- IF -** a Graphical Desktop Manager or X-Windows server is not required and approved by local site policy:

Run the following command to remove the X Windows Server packages:

```
# dnf remove xorg-x11-server-common tigervnc-server-minimal
```

#### Default Value

`xorg-x11-server-common` and `tigervnc-server-minimal` are not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-20"></a>

### 2.1.20 Ensure Xwayland is not in use (Automated)

*PDF pages 336-337*

> **Derived for automation** (not CIS text): packages query: xorg-x11-server-Xwayland; packages remove: xorg-x11-server-Xwayland

#### Profile Applicability

- Level 2 - Server

#### Description

Xwayland is a compatibility X server that allows legacy X11 (Xorg) applications to run within a Wayland session by enabling the X11 protocol for the applications that use it. It is provided by the `xorg-x11-server-Xwayland` package and is started on demand by the Wayland compositor when an X11 client requests a display.

#### Rationale

Xwayland reintroduces the X11 protocol. The X11 protocol provides no isolation between clients: any application connected to the X server can read another client's keystrokes, capture the contents of other windows, and inject synthetic input events. Removing Xwayland reduces the X11 attack surface and ensures all graphical applications run under the isolated Wayland protocol.

#### Impact

Legacy applications that rely on the X11 protocol will not run once Xwayland is removed. Where `xorg-x11-server-Xwayland` is a required dependency of the graphical environment, `dnf remove` does not remove it in isolation: it cascades to the display manager and the rest of the desktop stack (dozens of packages on a GNOME install), disabling the graphical user interface.

#### Audit

1. Run the following command to determine whether the Xwayland package is a required dependency of an installed package:

```
# dnf repoquery --installed --whatrequires xorg-x11-server-Xwayland
```

If any package is returned, `xorg-x11-server-Xwayland` is a required dependency. If a required dependency is listed, and approved by local site policy, it should be noted in the system security plan and this recommendation is not applicable. If nothing is returned, run the following to verify the package is not installed.

2. Run the following command to verify the `xorg-x11-server-Xwayland` package is not installed:

```
# rpm -q xorg-x11-server-Xwayland
```

Example output:

```
package xorg-x11-server-Xwayland is not installed
```

#### Remediation

1. Run the following command to confirm removal is limited to the `xorg-x11-``server-Xwayland` package:

```
# dnf remove --assumeno xorg-x11-server-Xwayland
```

Only `xorg-x11-server-Xwayland` should be listed. To intentionally remove a graphical environment, remove the environment group (see the graphical user interface recommendation).

2. Run the following command to remove the `xorg-x11-server-Xwayland` package:

```
# dnf remove xorg-x11-server-Xwayland
```

#### Default Value

`xorg-x11-server-Xwayland` is not installed, and the `Desktop` package group does not install it.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

3. Xwayland(1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-1-21"></a>

### 2.1.21 Ensure only approved services are listening on a network interface (Manual)

*PDF pages 338-340*

#### Profile Applicability

- Level 1 - Server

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

- If a listed service is not required:

- Remove the package containing the service

- **- IF -** the service's package is required for a dependency, stop and mask the service and/or socket

#### Remediation

Run the following commands to stop the service and remove the package containing the service:

```
# systemctl stop <service_name>.socket <service_name>.service
# dnf remove <package_name>
```

**- OR -** If required packages have a dependency:

Run the following commands to stop and mask the service and socket:

```
# systemctl stop <service_name>.socket <service_name>.service
# systemctl mask <service_name>.socket <service_name>.service
```

**Note:** Replace `<service_name>` with the appropriate service name.

#### Default Value

The services listening on a network interface by default are `sshd` (TCP port 22) and the `systemd-networkd` DHCP client (UDP port 68); `chronyd` listens on the loopback interface only (UDP port 323).

#### References

1. NIST SP 800-53:rev5:CM-7 (1)

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 2.2 Configure Client Services

The Recommendations in this subsection ensure insecure network service client packages are not installed unless they are required for an authorized purpose.

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

Insecure service clients are often used as troubleshooting or testing tools. Removing them can inhibit that capability; where a client is required for a specific task, it is advisable to remove it again after use to prevent accidental or intentional misuse.

**Note:** This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-2-1"></a>

### 2.2.1 Ensure ftp client is not installed (Automated)

*PDF pages 342-343*

> **Derived for automation** (not CIS text): packages query: ftp lftp; packages remove: ftp lftp

#### Profile Applicability

- Level 1 - Server

#### Description

FTP (File Transfer Protocol) is a traditional and widely used standard tool for transferring files between a server and clients over a network, especially where no authentication is necessary (permits anonymous users to connect to a server).

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended SFTP be used if file transfer is required. Unless there is a need to connect to FTP servers from this system, it is recommended that FTP client packages be removed to reduce the potential attack surface.

#### Impact

Removing the `ftp` client prevents connecting to FTP servers from this host. Where interactive file transfer is required, use `sftp` or `scp` instead.

#### Audit

Run the following command to verify `ftp` and `lftp` are not installed:

```
# rpm -q ftp lftp
```

Example output:

```
package ftp is not installed
package lftp is not installed
```

**Note:** On Amazon Linux 2023, the `ftp` package is not available in the repositories, and `lftp` provides an FTP client. `curl-minimal`, which is installed by default, also supports the FTP and FTPS protocols.

#### Remediation

Run the following command to remove `ftp` and `lftp`:

```
# dnf remove ftp lftp
```

#### Default Value

`ftp` is not available in the Amazon Linux 2023 repositories, and `lftp` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.3 Address Unauthorized Software<br>Ensure that unauthorized software is either removed from use on enterprise assets or receives a documented exception. Review monthly, or more frequently. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure ldap client is not installed (Automated)

*PDF pages 344-345*

> **Derived for automation** (not CIS text): packages query: openldap-clients; packages remove: openldap-clients

#### Profile Applicability

- Level 2 - Server

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP client, it is recommended that the software be removed to reduce the potential attack surface.

#### Impact

Removing the LDAP client will prevent or inhibit using LDAP for authentication in your environment. On Amazon Linux 2023, the `credentials-fetcher` package requires `openldap-clients`; removing `openldap-clients` also removes it.

#### Audit

Run the following command to verify that the `openldap-clients` package is not installed:

```
# rpm -q openldap-clients
```

Example output:

```
package openldap-clients is not installed
```

#### Remediation

Run the following command to remove the `openldap-clients` package:

```
# dnf remove openldap-clients
```

#### Default Value

`openldap-clients` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure telnet client is not installed (Automated)

*PDF pages 346-347*

> **Derived for automation** (not CIS text): packages query: telnet; packages remove: telnet

#### Profile Applicability

- Level 1 - Server

#### Description

The `telnet` package contains the `telnet` client, which allows users to start connections to other systems via the telnet protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow an unauthorized user to steal credentials. The `ssh` package provides an encrypted session and stronger security and is included in most Linux distributions.

#### Impact

Removing the `telnet` client prevents establishing outbound telnet connections from this host. Use `ssh` for remote command-line access instead.

#### Audit

Run the following command to verify that the `telnet` package is not installed:

```
# rpm -q telnet
```

Example output:

```
package telnet is not installed
```

#### Remediation

Run the following command to remove the `telnet` package:

```
# dnf remove telnet
```

#### Default Value

`telnet` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.6 Securely Manage Enterprise Assets and Software<br>Securely manage enterprise assets and software. Example implementations include managing configuration through version- controlled-infrastructure-as-code and accessing administrative interfaces over secure network protocols, such as Secure Shell (SSH) and Hypertext Transfer Protocol Secure (HTTPS). Do not use insecure management protocols, such as Telnet (Teletype Network) and HTTP, unless operationally essential. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure tftp client is not installed (Automated)

*PDF pages 348-349*

> **Derived for automation** (not CIS text): packages query: tftp; packages remove: tftp

#### Profile Applicability

- Level 1 - Server

#### Description

Trivial File Transfer Protocol (TFTP) is a simple protocol for exchanging files between two TCP/IP machines. TFTP servers allow connections from a TFTP Client for sending and receiving files.

#### Rationale

TFTP does not have built-in encryption, access control or authentication. This makes it very easy for an attacker to exploit TFTP to gain access to files.

#### Impact

Removing the `tftp` client prevents TFTP file transfers from this host (for example, fetching network device configuration or firmware images).

#### Audit

Run the following command to verify `tftp` is not installed:

```
# rpm -q tftp
```

Example output:

```
package tftp is not installed
```

#### Remediation

Run the following command to remove `tftp`:

```
# dnf remove tftp
```

#### Default Value

`tftp` is not installed.

#### References

1. NIST SP 800-53:rev5:CM-7 b

2. NIST CSF 2.0: PR.PS-02

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 2.3 Address Unauthorized Software<br>Ensure that unauthorized software is either removed from use on enterprise assets or receives a documented exception. Review monthly, or more frequently. | ● | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

## 2.3 Configure Time Synchronization

The Recommendations in this subsection cover ensuring a time synchronization service is in use, configuring it to synchronize from authorized upstream time sources, and running the service securely, for example not as the `root` user.

It is recommended that systems be configured to synchronize their time using a service such as `chrony`.

Virtual systems may be configured to receive their time synchronization from their host system. The host system must be configured to synchronize its time from an authoritative source to be considered compliant with this section. Any "physical" clock present on a system should be synchronized from an authoritative time source.

Where host-based time synchronization is in use, consult your virtualization platform's documentation to confirm it is active; otherwise, verify that `chrony` is installed and configured to use an authoritative time source.

On Amazon Linux 2023, `chrony` is installed and `chronyd` is enabled by default. Its time sources are defined in files with the `.sources` extension in `/run/chrony.d` and `/etc/chrony.d` rather than in `/etc/chrony.conf`; when the `amazon-chrony-``config` package is installed, it configures the Amazon Time Sync Service as the time source.

**Only one time synchronization method should be in use on the system.** Only the recommendations related to the method in use should be followed; the others should be skipped.

<a id="rec-2-3-1"></a>

### 2.3.1 Ensure time synchronization is in use (Automated)

*PDF pages 351-352*

> **Derived for automation** (not CIS text): packages query: chrony; packages install: chrony

#### Profile Applicability

- Level 1 - Server

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

**Note:** If another method for time synchronization is being used, this section may be skipped.

#### Rationale

Time synchronization is important to support time sensitive security mechanisms like Kerberos and also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Impact

Installing `chrony` has negligible operational impact. Accurate, synchronized time is required for reliable log correlation across systems and for time-sensitive security mechanisms such as Kerberos and certificate validation.

#### Audit

Run the following command to verify that `chrony` is installed:

```
# rpm -q chrony
```

Example output:

```
chrony-<version>
```

#### Remediation

Run the following command to install `chrony`:

```
# dnf install chrony
```

#### Default Value

`chrony` is installed, and `chronyd.service` is enabled and active.

#### References

1. NIST SP 800-53:rev5:SC-45

2. NIST CSF 2.0: 0.0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-3-2"></a>

### 2.3.2 Ensure chrony is configured (Automated)

*PDF pages 353-356*

> **Derived for automation** (not CIS text): systemctl reload: chronyd

#### Profile Applicability

- Level 1 - Server

#### Description

`chrony` is an implementation of the Network Time Protocol (NTP). Its time sources are configured with the following directives:

- server

- The server directive specifies an NTP server which can be used as a time source. The client-server relationship is strictly hierarchical: a client might synchronize its system time to that of the server, but the server's system time will never be influenced by that of a client.

- This directive can be used multiple times to specify multiple servers.

- The directive is immediately followed by either the name of the server, or its IP address.

- pool

- The syntax of this directive is similar to that for the server directive, except that it is used to specify a pool of NTP servers rather than a single NTP server. The pool name is expected to resolve to multiple addresses which might change over time.

- This directive can be used multiple times to specify multiple pools.

- All options valid in the server directive can be used in this directive too.

- refclock

- The refclock directive specifies a hardware reference clock to be used as a time source, for example the precision time protocol (PTP) hardware clock that Amazon EC2 provides on supported instances.

- This directive can be used multiple times to specify multiple reference clocks.

#### Rationale

Time synchronization is important to support time sensitive security mechanisms and to ensure log files have consistent time records across the enterprise to aid in forensic investigations.

#### Impact

Configuring `chrony` with authorized time sources has negligible operational impact and is required for accurate, synchronized time across the enterprise.

#### Audit

Verify that `chrony` is configured with at least one authorized time source (a `server`, `pool`, or `refclock` source).

Run the following command to list the time sources `chronyd` is currently using. This reflects the sources in effect, regardless of where they are defined:

```
# chronyc sources
```

At least one authorized time source should be listed.

If `chronyd` is not running, verify the persistent configuration instead:

1. Run the following command to check `/etc/chrony.conf` for `server`, `pool`, or `refclock` directives, and to list the included source directories:

```
# grep -PH -- '^\h*(server|pool|refclock|confdir|sourcedir)\h+\H+' /etc/chrony.conf
```

2. For each directory returned by a `sourcedir` or `confdir` directive, run the following command to check the files it contains:

```
# grep -PHRs -- '^\h*(server|pool|refclock)\h+\H+' <directory>
```

A `server`, `pool`, or `refclock` line referencing an authorized time source should be returned.

**Note:** On Amazon Linux 2023, `/etc/chrony.conf` contains no `server` or `pool` directives. The time sources are defined in files with the `.sources` extension in `/run/chrony.d` and `/etc/chrony.d`, which are read through the `sourcedir /run/chrony.d` and `sourcedir /etc/chrony.d` directives. Files in `/run/chrony.d` may be symbolic links, so the `-R` option is used to follow them.

#### Remediation

Add or edit `server` and/or `pool` directives that reference authorized time sources according to local site policy, either in a file with the `.sources` extension in `/etc/chrony.d/` (for example, `/etc/chrony.d/site.sources`) or in `/etc/chrony.conf`. The directive format is:

```
server <remote-server> iburst
pool <remote-pool> iburst
```

For example:

```
server time-a-g.nist.gov iburst
pool 2.pool.ntp.org iburst
```

Remove or update any `server`, `pool`, or `refclock` directives that do not reference authorized time sources, including those in the `sourcedir` and `confdir` directories.

On Amazon EC2 instances that support the precision time protocol (PTP) hardware clock, the hardware clock can be added as a `refclock` source, either in `/etc/chrony.conf` or in a file with the `.conf` extension in `/etc/chrony.d/`. Files with the `.sources` extension cannot contain `refclock` directives. For example:

```
refclock PHC /dev/ptp_ena poll 0 delay 0.000010 prefer
```

Run the following command to reload the `chronyd` configuration:

```
# systemctl reload-or-restart chronyd
```

**Note:**

- On Amazon Linux 2023, `/etc/chrony.conf` reads time sources from `sourcedir /run/chrony.d` and `sourcedir /etc/chrony.d`, and includes `.conf` files from `confdir /etc/chrony.d`. Before `chronyd` starts, `amazon-chrony-config`, if installed, writes Amazon Time Sync Service sources to `/run/chrony.d`; otherwise `chronyd.service` links `/usr/share/chrony/ntp-``pool.sources` into it. Files with the `.sources` extension may contain only `server`, `pool`, and `peer` directives.

- On Amazon Linux 2023, unless `/run/chrony.d/.configured` exists, restarting `chronyd` fails once it has run since boot: `chronyd.service` tries to link `/usr/share/chrony/ntp-pool.sources` into `/run/chrony.d` again, and `journalctl -u chronyd` shows `ln: failed to create symbolic link` `'/run/chrony.d/ntp-pool.sources': File` `exists`. Remove that link (`rm /run/chrony.d/ntp-``pool.sources`) and run `systemctl start chronyd`; the service recreates it.

#### Default Value

`/etc/chrony.conf` contains no `server` or `pool` directives. The time sources are read from `.sources` files in `/run/chrony.d` and `/etc/chrony.d`: the `*.amazon.pool.ntp.org` pools in `ntp-pool.sources`, or the Amazon Time Sync Service sources when `amazon-chrony-config` is installed.

#### References

1. NIST SP 800-53:rev5:SC-45 (1)

2. NIST CSF 2.0: 0.0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-3-3"></a>

### 2.3.3 Ensure chrony is not run as the root user (Automated)

*PDF pages 357-358*

> **Derived for automation** (not CIS text): systemctl reload: chronyd.service

#### Profile Applicability

- Level 1 - Server

#### Description

The file `/etc/sysconfig/chronyd` sets the command-line options for `chronyd`, including the `-u` option, which sets the user `chronyd` runs as. The `user` directive in the `chrony` configuration also sets this user. By default, neither is set, and `chronyd` runs as the `chrony` user.

#### Rationale

Services should not be set to run as the root user.

#### Impact

Running `chronyd` as the dedicated `chrony` user rather than `root` applies the principle of least privilege, limiting the potential impact if the service is compromised.

#### Audit

Run the following command to verify that `chronyd` is not configured to run as the `root` user:

```
# grep -Psi -- '^\h*OPTIONS=\"?\h*([^#\n\r]+\h+)?-u\h+root\b' /etc/sysconfig/chronyd
```

Nothing should be returned.

Run the following command to verify that no `user root` directive is set in the `chrony` configuration:

```
# grep -PHsi -- '^\h*user\h+root\b' /etc/chrony.conf /etc/chrony.d/*.conf
```

Nothing should be returned.

Run the following command to verify that `chronyd` is running as the `chrony` user:

```
# ps -C chronyd -o user=
```

Example output:

```
chrony
```

#### Remediation

Edit the file `/etc/sysconfig/chronyd` and add or modify the following line to remove `-u root` from any `OPTIONS=` argument:

Example:

```
OPTIONS="-F 2"
```

Remove any `user root` directive from `/etc/chrony.conf` and from the `.conf` files in `/etc/chrony.d/`.

Run the following command to reload the `chronyd.service` configuration:

```
# systemctl reload-or-restart chronyd.service
```

**Note:** On Amazon Linux 2023, unless `/run/chrony.d/.configured` exists, restarting `chronyd` fails once it has run since boot: `chronyd.service` tries to link `/usr/share/chrony/ntp-``pool.sources` into `/run/chrony.d` again, and `journalctl -u` `chronyd` shows `ln: failed to create symbolic link` `'/run/chrony.d/ntp-pool.sources': File exists`. Remove that link (`rm /run/chrony.d/ntp-pool.sources`) and run `systemctl` `start chronyd`; the service recreates it.

#### Default Value

`/etc/sysconfig/chronyd` sets `OPTIONS="-F 2"`, and `chronyd` runs as the `chrony` user.

#### References

1. NIST SP 800-53:rev5:AC-6

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 2.4 Job Schedulers

The Recommendations in this subsection cover the `cron` and `at` job schedulers.

A job scheduler is used to execute jobs, commands, or shell scripts, at fixed times, dates, or intervals.

On Amazon Linux 2023, `cronie` is not installed by default, and scheduled system maintenance runs from systemd timers. The `at` package is installed by default.

## 2.4.1 Configure cron

The Recommendations in this subsection ensure the cron daemon is active and that access to the cron configuration files and directories is restricted.

`cron` is a time-based job scheduler.

**- IF -** `cron` is not installed on the system, this subsection can be skipped.

On Amazon Linux 2023, `cronie` is not installed by default, and scheduled system maintenance runs from systemd timers. The `crontabs` package, which is installed by default, provides `/etc/crontab` and the `/etc/cron.hourly`, `/etc/cron.daily`, `/etc/cron.weekly`, and `/etc/cron.monthly` directories; no package creates `/etc/cron.yearly`.

**Note:** Other methods such as `systemd timers` exist for scheduling jobs. If an alternate method is in use, it should be secured in accordance with local site policy.

<a id="rec-2-4-1-1"></a>

### 2.4.1.1 Ensure cron daemon is enabled and active (Automated)

*PDF pages 360-361*

#### Profile Applicability

- Level 1 - Server

#### Description

The `cron` daemon is used to execute batch jobs on the system.

#### Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run, and `cron` is used to execute them.

#### Impact

The `cron` daemon must be enabled and active for scheduled jobs to run; ensuring this has no significant operational impact.

#### Audit

**- IF -** cron is installed on the system:

Run the following command to verify `cron` is enabled:

```
# systemctl list-unit-files | awk '$1~/^crond?\.service/{print $2}'
```

Example output:

```
enabled
```

Run the following command to verify that `cron` is active:

```
# systemctl list-units | awk '$1~/^crond?\.service/{print $3}'
```

Example output:

```
active
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to unmask, enable, and start `cron`:

```
# systemctl unmask "$(systemctl list-unit-files | awk '$1~/^crond?\.service/{print $1}')"
# systemctl --now enable "$(systemctl list-unit-files | awk '$1~/^crond?\.service/{print $1}')"
```

#### Default Value

`cronie` is not installed. When it is installed, the vendor preset (`/usr/lib/systemd/system-preset/90-default.preset`) enables `crond.service`.

#### References

1. NIST SP 800-53:rev5:CM-6

2. NIST CSF 2.0: PR

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-2-4-1-2"></a>

### 2.4.1.2 Ensure access to /etc/crontab is configured (Automated)

*PDF pages 362-363*

> **Derived for automation** (not CIS text): /etc/crontab owner=root group=root; /etc/crontab mode=og-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/crontab` file is used by `cron` to control its own jobs. The commands in this item make sure that root is the user and group owner of the file and that only the owner can access the file.

#### Rationale

This file contains information on what system jobs are run by cron. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.

#### Impact

No operational impact. Restricting access to `/etc/crontab` does not affect cron job execution; `crond` runs as root and retains access.

#### Audit

**- IF -** cron is installed on the system:

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/crontab
```

Example output:

```
Access: (600/-rw-------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to set ownership and permissions on `/etc/crontab`:

```
# chown root:root /etc/crontab
# chmod og-rwx /etc/crontab
```

#### Default Value

`/etc/crontab` is provided by the `crontabs` package, which is installed by default although `cronie` is not. It is mode `644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-3"></a>

### 2.4.1.3 Ensure access to /etc/cron.hourly is configured (Automated)

*PDF pages 364-365*

> **Derived for automation** (not CIS text): /etc/cron.hourly/ owner=root group=root; /etc/cron.hourly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

This directory contains system `cron` jobs that need to run on an hourly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Impact

No operational impact. Restricting access to `/etc/cron.hourly` does not affect cron job execution; `crond` runs as root and retains access.

#### Audit

**- IF -** cron is installed on the system:

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.hourly/
```

Example output:

```
Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to set ownership and permissions on the `/etc/cron.hourly` directory:

```
# chown root:root /etc/cron.hourly/
# chmod og-rwx /etc/cron.hourly/
```

#### Default Value

`/etc/cron.hourly` is provided by the `crontabs` package, which is installed by default although `cronie` is not. It is mode `755`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-4"></a>

### 2.4.1.4 Ensure access to /etc/cron.daily is configured (Automated)

*PDF pages 366-367*

> **Derived for automation** (not CIS text): /etc/cron.daily/ owner=root group=root; /etc/cron.daily/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/cron.daily` directory contains system cron jobs that need to run on a daily basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Impact

No operational impact. Restricting access to `/etc/cron.daily` does not affect cron job execution; `crond` runs as root and retains access.

#### Audit

**- IF -** cron is installed on the system:

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.daily/
```

Example output:

```
Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to set ownership and permissions on the `/etc/cron.daily` directory:

```
# chown root:root /etc/cron.daily/
# chmod og-rwx /etc/cron.daily/
```

#### Default Value

`/etc/cron.daily` is provided by the `crontabs` package, which is installed by default although `cronie` is not. It is mode `755`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-5"></a>

### 2.4.1.5 Ensure access to /etc/cron.weekly is configured (Automated)

*PDF pages 368-369*

> **Derived for automation** (not CIS text): /etc/cron.weekly/ owner=root group=root; /etc/cron.weekly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/cron.weekly` directory contains system cron jobs that need to run on a weekly basis. The files in this directory cannot be manipulated by the `crontab` command but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Impact

No operational impact. Restricting access to `/etc/cron.weekly` does not affect cron job execution; `crond` runs as root and retains access.

#### Audit

**- IF -** cron is installed on the system:

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.weekly/
```

Example output:

```
Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to set ownership and permissions on the `/etc/cron.weekly` directory:

```
# chown root:root /etc/cron.weekly/
# chmod og-rwx /etc/cron.weekly/
```

#### Default Value

`/etc/cron.weekly` is provided by the `crontabs` package, which is installed by default although `cronie` is not. It is mode `755`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-6"></a>

### 2.4.1.6 Ensure access to /etc/cron.monthly is configured (Automated)

*PDF pages 370-371*

> **Derived for automation** (not CIS text): /etc/cron.monthly/ owner=root group=root; /etc/cron.monthly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/cron.monthly` directory contains system cron jobs that need to run on a monthly basis. The files in this directory cannot be manipulated by the `crontab` command but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Impact

No operational impact. Restricting access to `/etc/cron.monthly` does not affect cron job execution; `crond` runs as root and retains access.

#### Audit

**- IF -** cron is installed on the system:

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.monthly/
```

Example output:

```
Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to set ownership and permissions on the `/etc/cron.monthly` directory:

```
# chown root:root /etc/cron.monthly/
# chmod og-rwx /etc/cron.monthly/
```

#### Default Value

`/etc/cron.monthly` is provided by the `crontabs` package, which is installed by default although `cronie` is not. It is mode `755`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-7"></a>

### 2.4.1.7 Ensure access to /etc/cron.yearly is configured (Automated)

*PDF pages 372-373*

> **Derived for automation** (not CIS text): /etc/cron.yearly/ owner=root group=root; /etc/cron.yearly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/cron.yearly` directory contains system cron jobs that run on an annual basis. Files in this directory are edited directly by system administrators rather than through the `crontab` command. The commands below restrict read, write, and search access to `root` only, preventing regular users from accessing this directory.

#### Rationale

Granting write access to `/etc/cron.yearly` for non-privileged users would allow them to introduce arbitrary commands that run annually as root, providing a path to unauthorized privilege escalation. Granting read access would expose the contents of scheduled jobs, potentially revealing sensitive system information or attack opportunities.

#### Impact

No operational impact. Restricting `/etc/cron.yearly` to `root:root 700` does not affect cron job execution; `crond` runs as root and retains access.

#### Audit

**- IF -** cron is installed on the system:

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.yearly/
```

Example output:

```
Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

**Note:** If the directory does not exist, this is considered a passing state. On Amazon Linux 2023, no package creates `/etc/cron.yearly`.

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to set ownership and permissions on the `/etc/cron.yearly` directory:

```
# chown root:root /etc/cron.yearly/
# chmod og-rwx /etc/cron.yearly/
```

#### Default Value

`/etc/cron.yearly` does not exist; no Amazon Linux 2023 package creates it.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-8"></a>

### 2.4.1.8 Ensure access to /etc/cron.d is configured (Automated)

*PDF pages 374-375*

> **Derived for automation** (not CIS text): /etc/cron.d/ owner=root group=root; /etc/cron.d/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

The `/etc/cron.d` directory contains system `cron` jobs that need to run in a similar manner to the hourly, daily weekly and monthly jobs from `/etc/crontab`, but require more granular control as to when they run. The files in this directory cannot be manipulated by the `crontab` command but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Impact

No operational impact. Restricting access to `/etc/cron.d` does not affect cron job execution; `crond` runs as root and retains access.

#### Audit

**- IF -** cron is installed on the system:

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.d/
```

Example output:

```
Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following commands to set ownership and permissions on the `/etc/cron.d` directory:

```
# chown root:root /etc/cron.d/
# chmod og-rwx /etc/cron.d/
```

#### Default Value

`/etc/cron.d` is created by the `cronie` package with mode `755`, owned by `root:root`; it does not exist unless `cronie` is installed.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-2-4-1-9"></a>

### 2.4.1.9 Ensure access to crontab is configured (Automated)

*PDF pages 376-380*

> **Derived for automation** (not CIS text): /etc/cron.allow mode=u-x,g-wx,o-rwx; /etc/cron.allow owner=root group=crontab; /etc/cron.allow owner=root group=root

#### Profile Applicability

- Level 1 - Server

#### Description

`crontab` is the program used to install, deinstall, or list the tables used to drive the cron daemon. Each user can have their own crontab, and though files are created, they are not intended to be edited directly.

If the `/etc/cron.allow` file exists, then you must be listed (one user per line) therein in order to be allowed to use this command. If the `/etc/cron.allow` file does not exist but the `/etc/cron.deny` file does exist, then you must not be listed in the `/etc/cron.deny` file in order to use this command.

If neither of these files exists, then depending on site-dependent configuration parameters, only the super user will be allowed to use this command, or all users will be able to use this command.

If both files exist then `/etc/cron.allow` takes precedence. Which means that `/etc/cron.deny` is not considered and your user must be listed in `/etc/cron.allow` in order to be able to use the crontab.

Regardless of the existence of any of these files, the root administrative user is always allowed to setup a crontab.

The files `/etc/cron.allow` and `/etc/cron.deny`, if they exist, must be either world-readable, or readable by group `crontab`. If they are not, then cron will deny access to all users until the permissions are fixed.

There is one file for each user's crontab. Users are not allowed to edit the file directly to ensure that only users allowed by the system to run periodic tasks can add them, and only syntactically correct crontabs will be written. On systems that use a `crontab` group, this is enforced by having the directory writable only by the `crontab` group and installing the `crontab` command with the setgid bit set for that group. On Amazon Linux 2023, there is no `crontab` group, and the `crontab` command provided by `cronie` is setuid `root`.

**Note:**

- The files `/etc/cron.allow` and `/etc/cron.deny`, if they exist, only control administrative access to the `crontab` command for scheduling and modifying cron jobs.

- If you are using SELinux, it may prevent crontab access. Check the audit logs for any related `permission denied` entries and adjust your policies if necessary.

#### Rationale

On many systems, only the system administrator is authorized to schedule `cron` jobs. Using the `cron.allow` file to control who can run `cron` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Impact

When the `/etc/cron.allow` file exists, a user must be listed, one user per line, in the `/etc/cron.allow` file in order to be allowed to use the `crontab` command.

#### Audit

**- IF -** cron is installed on the system:

Run the following command to verify `/etc/cron.allow`:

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

Run the following command to verify either `cron.deny` does not exist or is:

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

**Note:** On systems where `cron` is configured to use the group `crontab`, if the group `crontab` is not set as the owner of `cron.allow`, `cron` denies access to all users, with an error similar to the following:

```
You (<USERNAME>) are not allowed to use this program (crontab)
See crontab(1) for more information
```

#### Remediation

**- IF -** cron is installed on the system:

Run the following script to:

- Create `/etc/cron.allow` if it does not exist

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

- When the `/etc/cron.allow` file exists, **a user must be** **listed, one user per line, in the** `/etc/cron.allow` **file in** **order to be allowed to use the** `crontab` **command**.

- If both `/etc/cron.allow` and `/etc/cron.deny` exist, `/etc/cron.allow` takes precedence. Which means that `/etc/cron.deny` is not considered and users must be listed in `/etc/cron.allow` in order to use the crontab.

- If the `/etc/cron.allow` file does not exist but the `/etc/cron.deny` file does exist, then you must not be listed in the `/etc/cron.deny` file in order to use the `crontab` command.

- Regardless of the existence of any of these files, the root administrative user is always allowed to setup a crontab.

- On systems where cron is configured to use the group `crontab`, if the group `crontab` is not set as the owner of `/etc/cron.allow`, then cron will deny access to all users but `root`, with an error similar to the following:

```
You (<USERNAME>) are not allowed to use this program (crontab)
See crontab(1) for more information
```

#### Default Value

`/etc/cron.allow` does not exist. When the `cronie` package is installed, it creates an empty `/etc/cron.deny` with mode `644`, owned by `root:root`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 2.4.2 Configure at

The Recommendations in this subsection restrict which users may schedule jobs with the `at` command.

`at` is a command-line utility used to schedule a job for later execution.

On Amazon Linux 2023, `at` is installed and `atd` is enabled by default; `/etc/at.allow` does not exist and `/etc/at.deny` is empty, so every user can schedule jobs with `at`.

**Note:** If `at` is not installed on the system, this section can be skipped.

<a id="rec-2-4-2-1"></a>

### 2.4.2.1 Ensure access to at is configured (Automated)

*PDF pages 382-385*

> **Derived for automation** (not CIS text): /etc/at.allow mode=u-x,g-wx,o-rwx; /etc/at.deny mode=u-x,g-wx,o-rwx

#### Profile Applicability

- Level 1 - Server

#### Description

`at` allows fairly complex time specifications, extending the POSIX.2 standard. It accepts times of the form HH:MM to run a job at a specific time of day. (If that time is already past, the next day is assumed.) You may also specify midnight, noon, or teatime (4pm) and you can have a time-of-day suffixed with AM or PM for running in the morning or the evening. You can also say what day the job will be run, by giving a date in the form month-name day with an optional year, or giving a date of the form MMDD[CC]YY, MM/DD/[CC]YY, DD.MM.[CC]YY or [CC]YY-MM-DD. The specification of a date must follow the specification of the time of day. You can also give times like now + count time-units, where the time-units can be minutes, hours, days, or weeks and you can tell at to run the job today by suffixing the time with today and to run the job tomorrow by suffixing the time with tomorrow.

The `/etc/at.allow` and `/etc/at.deny` files determine which user can submit commands for later execution via at or batch. The format of the files is a list of usernames, one on each line. Whitespace is not permitted. If the file `/etc/at.allow` exists, only usernames mentioned in it are allowed to use at. If `/etc/at.allow` does not exist, `/etc/at.deny` is checked, every username not mentioned in it is then allowed to use at. An empty `/etc/at.deny` means that every user may use at. If neither file exists, only the superuser is allowed to use at.

#### Rationale

On many systems, only the system administrator is authorized to schedule `at` jobs. Using the `at.allow` file to control who can run `at` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Impact

Once `/etc/at.allow` exists, only the users listed in it can use the `at` and `batch` commands. On Amazon Linux 2023, the default empty `/etc/at.deny` allows every user to use `at`, so users who need `at` must be added to `/etc/at.allow` when the remediation is applied.

#### Audit

**- IF -** at is installed on the system:

Run the following command to verify `/etc/at.allow`:

- Exists

- Is mode `0640` or more restrictive

- Is owned by the user `root`

- Is group owned by the group `daemon` or group `root`

```
# stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.allow
```

Example output:

```
Access: (640/-rw-r-----) Owner: (root) Group: (daemon)
```

Verify the mode is `640` or more restrictive, the owner is `root`, and the group is `daemon` or `root`.

Run the following command to verify `/etc/at.deny` does not exist **- OR -** is:

- Mode `0640` or more restrictive

- Owned by the user `root`

- Group owned by the group `daemon` or group `root`

```
# [ -e "/etc/at.deny" ] && stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.deny
```

Example output:

```
Access: (640/-rw-r-----) Owner: (root) Group: (daemon)
```

Verify nothing is returned **- OR -** the mode is `640` or more restrictive, the owner is `root`, and the group is `daemon` or `root`.

#### Remediation

**- IF -** at is installed on the system:

Run the following script to:

- `/etc/at.allow`:

- Create the file if it does not exist

- Change the owner to user `root`

- If group `daemon` exists, change to group `daemon`, else change group to `root`

- Change mode to `640` or more restrictive

- **- IF -** `/etc/at.deny` exists:

- Change the owner to user `root`

- If group `daemon` exists, change to group `daemon`, else change group to `root`

- Change mode to `640` or more restrictive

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

#### Default Value

`at` is installed, and `atd.service` is enabled and active. `/etc/at.allow` does not exist. The `at` package installs an empty `/etc/at.deny` with mode `644`, owned by `root:root`, so every user can use `at`.

#### References

1. NIST SP 800-53:rev5:AC-3

2. NIST CSF 2.0: PR.AA-05

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |
