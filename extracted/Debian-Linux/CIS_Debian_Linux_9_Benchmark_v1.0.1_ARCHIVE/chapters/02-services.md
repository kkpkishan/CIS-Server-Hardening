# CIS Debian Linux 9 Benchmark v1.0.1

[Back to index](../README.md)

## 2 Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

## 2.1 inetd Services

inetd is a super-server daemon that provides internet services and passes connections to configured services.

**Note:** Both inetd and xinetd are available to run these services.

To reduce the surface attack area of the system; initd and xinedt should not be installed, unless a subordinate service is specifically required.

<a id="rec-2-1-1"></a>

### 2.1.1 Ensure xinetd is not installed (Scored)

*PDF pages 117-118*

> **Derived for automation** (not CIS text): packages query: xinetd; packages remove: xinetd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The eXtended InterNET Daemon (`xinetd`) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `xinetd` services required, it is recommended that the package be removed.

#### Audit

Run the following command to verify `xinetd` is not installed:

```
# dpkg -s xinetd
```

Verify result is:

```
dpkg-query: package 'xinetd' is not installed and no information is available Use dpkg --info (= dpkg-deb --info) to examine archive files,
and dpkg --contents (= dpkg-deb --contents) to list their contents.
```

#### Remediation

Run the following commands to remove `xinetd`:

```
# apt-get remove xinetd

# apt-get purge xinetd
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-2"></a>

### 2.1.2 Ensure openbsd-inetd is not installed (Scored)

*PDF pages 119-119*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `inetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `inetd` services required, it is recommended that the daemon be removed.

#### Audit

Run the following command and verify `openbsd-inetd` is not installed:

```
dpkg -s openbsd-inetd
```

#### Remediation

Run the following command to uninstall `openbsd-inetd`:

```
apt-get remove openbsd-inetd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

## 2.2 Special Purpose Services

This section describes services that are installed on systems that specifically need to run these services. If any of these services are not required, it is recommended that they be disabled or deleted from the system to reduce the potential attack surface.

## 2.2.1 Time Synchronization

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured to synchronize their time using a service such as NTP or chrony.

<a id="rec-2-2-1-1"></a>

### 2.2.1.1 Ensure time synchronization is in use (Not Scored)

*PDF pages 122-123*

> **Derived for automation** (not CIS text): packages query: ntp chrony; packages install: ntp chrony

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

#### Rationale

Time synchronization is important to support time sensitive security mechanisms like Kerberos and also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Audit

On physical systems or virtual systems where host based time synchronization is not available run the following commands and verify either NTP or chrony is installed:

```
# dpkg -s ntp
# dpkg -s chrony
```

On virtual systems where host based time synchronization is available consult your virtualization software documentation and verify that host based synchronization is in use.

#### Remediation

On physical systems or virtual systems where host based time synchronization is not available install NTP or chrony using one of the following commands:

```
# apt-get install ntp
# apt-get install chrony
```

On virtual systems where host based time synchronization is available consult your virtualization software documentation and setup host based synchronization.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-1-2"></a>

### 2.2.1.2 Ensure ntp is configured (Scored)

*PDF pages 124-125*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`ntp` is a daemon which implements the Network Time Protocol (NTP). It is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on NTP can be found at http://www.ntp.org. `ntp` can be configured to be a client and/or a server.

This recommendation only applies if ntp is in use on the system.

#### Rationale

If ntp is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

Run the following command and verify output matches:

```
# grep "^restrict" /etc/ntp.conf
restrict -4 default kod nomodify notrap nopeer noquery
restrict -6 default kod nomodify notrap nopeer noquery
```

The `-4` in the first line is optional and options after `default` can appear in any order. Additional restriction lines may exist. Run the following command and verify remote server is configured properly:

```
# egrep "^(server|pool)" /etc/ntp.conf
server <remote-server>
```

Multiple servers may be configured. Verify that `ntp` is configured to run as the `ntp` user by running the following command:

```
# grep "RUNASUSER=ntp" /etc/init.d/ntp
RUNASUSER=ntp
```

#### Remediation

Add or edit restrict lines in `/etc/ntp.conf` to match the following:

```
restrict -4 default kod nomodify notrap nopeer noquery
restrict -6 default kod nomodify notrap nopeer noquery
```

Add or edit server or pool lines to `/etc/ntp.conf` as appropriate:

```
server <remote-server>
```

Configure `ntp` to run as the `ntp` user by adding or editing the `/etc/init.d/ntp` file:

```
RUNASUSER=ntp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-1-3"></a>

### 2.2.1.3 Ensure chrony is configured (Scored)

*PDF pages 126-126*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP) is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on `chrony` can be found at http://chrony.tuxfamily.org/. `chrony` can be configured to be a client and/or a server.

#### Rationale

If chrony is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

This recommendation only applies if chrony is in use on the system.

#### Audit

Run the following command and verify remote server is configured properly:

```
# egrep "^(server|pool)" /etc/chrony/chrony.conf
server <remote-server>
```

Multiple servers may be configured.

#### Remediation

Add or edit server or pool lines to `/etc/chrony/chrony.conf` as appropriate:

```
server <remote-server>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure X Window System is not installed (Scored)

*PDF pages 127-127*

#### Profile Applicability

- Level 1 - Server

#### Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Audit

Run the following command and verify X Windows System is not installed:

```
dpkg -l xserver-xorg*
```

#### Remediation

Run the following command to remove the X Windows System packages:

```
apt-get remove xserver-xorg*
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure Avahi Server is not enabled (Scored)

*PDF pages 128-128*

> **Derived for automation** (not CIS text): systemctl is-enabled: avahi-daemon; systemctl disable: avahi-daemon

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Automatic discovery of network services is not normally required for system functionality. It is recommended to disable the service to reduce the potential attach surface.

#### Audit

Run the following command to verify `avahi-daemon` is not enabled:

```
# systemctl is-enabled avahi-daemon
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `avahi-daemon`:

```
# systemctl disable avahi-daemon
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure CUPS is not enabled (Scored)

*PDF pages 129-130*

> **Derived for automation** (not CIS text): systemctl is-enabled: cups; systemctl disable: cups

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be disabled to reduce the potential attack surface.

#### Impact

Disabling CUPS will prevent printing from the system, a common task for workstation systems.

#### Audit

Run the following command to verify `cups` is not enabled:

```
# systemctl is-enabled cups
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `cups`:

```
# systemctl disable cups
```

#### References

1. More detailed documentation on CUPS is available at the project homepage at http://www.cups.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure DHCP Server is not enabled (Scored)

*PDF pages 131-132*

> **Derived for automation** (not CIS text): systemctl is-enabled: isc-dhcp-server isc-dhcp-server6; systemctl disable: isc-dhcp-server isc-dhcp-server6

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.

#### Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that this service be disabled to reduce the potential attack surface.

#### Audit

Run the following commands to verify dhcpd is not enabled:

```
# systemctl is-enabled isc-dhcp-server
disabled
# systemctl is-enabled isc-dhcp-server6
disabled
```

Verify both results are not "enabled".

#### Remediation

Run the following commands to disable dhcpd:

```
# systemctl disable isc-dhcp-server
# systemctl disable isc-dhcp-server6
```

#### References

1. More detailed documentation on DHCP is available at http://www.isc.org/software/dhcp.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure LDAP server is not enabled (Scored)

*PDF pages 133-133*

> **Derived for automation** (not CIS text): systemctl is-enabled: slapd; systemctl disable: slapd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP server, it is recommended that the software be disabled to reduce the potential attack surface.

#### Audit

Run the following command to verify `slapd` is not enabled:

```
# systemctl is-enabled slapd
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `slapd`:

```
# systemctl disable slapd
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-7"></a>

### 2.2.7 Ensure NFS and RPC are not enabled (Scored)

*PDF pages 134-135*

> **Derived for automation** (not CIS text): systemctl is-enabled: nfs-server; systemctl disable: nfs-server rpcbind

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not export NFS shares or act as an NFS client, it is recommended that these services be disabled to reduce remote attack surface.

#### Audit

Run the following command to verify `nfs` is not enabled:

```
# systemctl is-enabled nfs-server
disabled
```

Verify result is not "enabled". Run the following command to verify `rpcbind` is not enabled:

```
# systemctl is-enabled rpcbind
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following commands to disable `nfs` and `rpcbind`:

```
# systemctl disable nfs-server
# systemctl disable rpcbind
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-8"></a>

### 2.2.8 Ensure DNS Server is not enabled (Scored)

*PDF pages 136-136*

> **Derived for automation** (not CIS text): systemctl is-enabled: bind9; systemctl disable: bind9

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `named` is not enabled:

```
# systemctl is-enabled bind9
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `named`:

```
# systemctl disable bind9
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-9"></a>

### 2.2.9 Ensure FTP Server is not enabled (Scored)

*PDF pages 137-137*

> **Derived for automation** (not CIS text): systemctl is-enabled: vsftpd; systemctl disable: vsftpd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The File Transfer Protocol (FTP) provides networked computers with the ability to transfer files.

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended sftp be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `vsftpd` is not enabled:

```
# systemctl is-enabled vsftpd
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `vsftpd`:

```
# systemctl disable vsftpd
```

**Notes:**

Additional FTP servers also exist and should be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-10"></a>

### 2.2.10 Ensure HTTP server is not enabled (Scored)

*PDF pages 138-138*

> **Derived for automation** (not CIS text): systemctl is-enabled: apache2; systemctl disable: apache2

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

HTTP or web servers provide the ability to host web site content.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `apache2` is not enabled:

```
# systemctl is-enabled apache2
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `apache2`:

```
# systemctl disable apache2
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-11"></a>

### 2.2.11 Ensure IMAP and POP3 server is not enabled (Scored)

*PDF pages 139-140*

> **Derived for automation** (not CIS text): packages query: exim4; packages remove: exim4

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`exim` is an open source IMAP and POP3 server for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `exim` is not installed:

```
# dpkg -s exim4
```

Verify result is:

```
dpkg-query: package 'exim4' is not installed and no information is available Use dpkg --info (= dpkg-deb --info) to examine archive files,
and dpkg --contents (= dpkg-deb --contents) to list their contents.
```

#### Remediation

Run the following commands to remove `exim`:

```
# apt-get remove exim4

# apt-get purge exim4
```

**Notes:**

Several IMAP/POP3 servers exist and can use other service names. `dovecot` and `cyrus-``imap` are example services that provide a mail server. These and other services should also be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-12"></a>

### 2.2.12 Ensure Samba is not enabled (Scored)

*PDF pages 141-141*

> **Derived for automation** (not CIS text): systemctl is-enabled: smbd; systemctl disable: smbd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Small Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this service can be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `smbd` is not enabled:

```
# systemctl is-enabled smbd
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `smbd`:

```
# systemctl disable smbd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-13"></a>

### 2.2.13 Ensure HTTP Proxy Server is not enabled (Scored)

*PDF pages 142-142*

> **Derived for automation** (not CIS text): systemctl is-enabled: squid; systemctl disable: squid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

If there is no need for a proxy server, it is recommended that the squid proxy be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `squid` is not enabled:

```
# systemctl is-enabled squid
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `squid`:

```
# systemctl disable squid
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-14"></a>

### 2.2.14 Ensure SNMP Server is not enabled (Scored)

*PDF pages 143-144*

> **Derived for automation** (not CIS text): systemctl is-enabled: snmpd; systemctl disable: snmpd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server can communicate using SNMP v1, which transmits data in the clear and does not require authentication to execute commands. Unless absolutely necessary, it is recommended that the SNMP service not be used. If SNMP is required the server should be configured to disallow SNMP v1.

#### Audit

Run the following command to verify `snmpd` is not enabled:

```
# systemctl is-enabled snmpd
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `snmpd`:

```
# systemctl disable snmpd
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-15"></a>

### 2.2.15 Ensure mail transfer agent is configured for local-only mode (Scored)

*PDF pages 145-146*

> **Derived for automation** (not CIS text): systemctl restart: postfix

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

#### Audit

Run the following command and verify that the MTA is not listening on any non-loopback address ( `127.0.0.1` or `::1` ):

```
# netstat -an | grep LIST | grep ":25[[:space:]]"
tcp 0 0 127.0.0.1:25 0.0.0.0:* LISTEN
```

#### Remediation

Edit `/etc/postfix/main.cf` and add the following line to the RECEIVING MAIL section. If the line already exists, change it to look like the line below:

```
inet_interfaces = loopback-only
```

Restart postfix:

```
# systemctl restart postfix
```

**Notes:**

This recommendation is designed around the postfix mail server, depending on your environment you may have an alternative MTA installed such as sendmail. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-16"></a>

### 2.2.16 Ensure rsync service is not enabled (Scored)

*PDF pages 147-147*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsync; systemctl disable: rsync

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsyncd` service can be used to synchronize files between systems over network links.

#### Rationale

The `rsyncd` service presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Run the following command to verify `rsync` is not enabled:

```
# systemctl is-enabled rsync
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `rsync`:

```
# systemctl disable rsync
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-17"></a>

### 2.2.17 Ensure NIS Server is not enabled (Scored)

*PDF pages 148-148*

> **Derived for automation** (not CIS text): systemctl is-enabled: nis; systemctl disable: nis

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network Information Service (NIS) (formally known as Yellow Pages) is a client-server directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be disabled and other, more secure services be used

#### Audit

Run the following command to verify `nis` is not enabled:

```
# systemctl is-enabled nis
disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `nis`:

```
# systemctl disable nis
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

## 2.3 Service Clients

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

**Note**: This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-3-1"></a>

### 2.3.1 Ensure NIS Client is not installed (Scored)

*PDF pages 150-151*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client (`ypbind`) was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following command and verify `nis` is not installed:

```
dpkg -s nis
```

#### Remediation

Run the following command to uninstall nis:

```
apt-get remove nis
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-3-2"></a>

### 2.3.2 Ensure rsh client is not installed (Scored)

*PDF pages 152-153*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsh`package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh`package removes the clients for `rsh`, `rcp`and `rlogin`.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following commands and verify `rsh` is not installed:

```
dpkg -s rsh-client
dpkg -s rsh-redone-client
```

#### Remediation

Run the following command to uninstall `rsh`:

```
apt-get remove rsh-client rsh-redone-client
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |
| v7 | 4.5 Use Multifactor Authentication For All Administrative Access<br>Use multi-factor authentication and encrypted channels for all administrative account access. |  |  |  |

<a id="rec-2-3-3"></a>

### 2.3.3 Ensure talk client is not installed (Scored)

*PDF pages 154-154*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `talk` software makes it possible for users to send and receive messages across systems through a terminal session. The `talk` client, which allows initialization of talk sessions, is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following command and verify `talk` is not installed:

```
dpkg -s talk
```

#### Remediation

Run the following command to uninstall `talk`:

```
apt-get remove talk
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-3-4"></a>

### 2.3.4 Ensure telnet client is not installed (Scored)

*PDF pages 155-156*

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

Run the following command and verify `telnet` is not installed:

```
# dpkg -s telnet
```

#### Remediation

Run the following command to uninstall `telnet`:

```
# apt-get remove telnet
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |
| v7 | 4.5 Use Multifactor Authentication For All Administrative Access<br>Use multi-factor authentication and encrypted channels for all administrative account access. |  |  |  |

<a id="rec-2-3-5"></a>

### 2.3.5 Ensure LDAP client is not installed (Scored)

*PDF pages 157-157*

> **Derived for automation** (not CIS text): packages query: ldap-utils; packages remove: ldap-utils

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP client, it is recommended that the software be removed to reduce the potential attack surface.

#### Impact

Removing the LDAP client will prevent or inhibit using LDAP for authentication in your environment.

#### Audit

Run the following command and verify `ldap-utils` is not installed:

```
# dpkg -s ldap-utils
```

#### Remediation

Uninstall `ldap-utils` using the appropriate package manager or manual installation:

```
# apt-get remove ldap-utils
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |
