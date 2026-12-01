# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 6 Special Purpose Services

This section describes services that are installed on servers that specifically need to run these services. If any of these services are not required, it is recommended that they be disabled or deleted from the system to reduce the potential attack surface.

<a id="rec-6-1"></a>

### 6.1 Ensure X Windows is not installed (Scored)

*PDF pages 49-49*

> **Derived for automation** (not CIS text): packages query: xorg-x11

#### Profile Applicability

  Level 1

#### Description

The X Windows system provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on desktops where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Audit

Ensure X Windows is not installed:

```
# rpm -q xorg-x11
package xorg-x11 is not installed
```

#### Remediation

Uninstall X Windows:

```
# zypper remove xorg-x11*
```

<a id="rec-6-2"></a>

### 6.2 Ensure Avahi Server is not enabled (Scored)

*PDF pages 49-50*

> **Derived for automation** (not CIS text): systemctl is-enabled: avahi-daemon; systemctl disable: avahi-daemon

#### Profile Applicability

  Level 1

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Since servers are not normally used for printing, this service is not needed unless dependencies require it. If this is the case, disable the service to reduce the potential attack surface. If for some reason the service is required on the server, follow the recommendations in sub-sections 3.2.1 - 3.2.5 to secure it.

#### Audit

Perform the following to determine if Avahi is disabled.

```
# systemctl is-enabled avahi-daemon
```

Ensure result is not enabled.

#### Remediation

Disable Avahi server:

```
# systemctl disable avahi-daemon
```

In addition, edit the `/etc/sysconfig/network/config` file and set `LINKLOCAL_INTERFACES` to `""`.

<a id="rec-6-3"></a>

### 6.3 Ensure print server is not enabled (Not Scored)

*PDF pages 50-51*

> **Derived for automation** (not CIS text): systemctl is-enabled: cups

#### Profile Applicability

  Level 1

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be disabled to reduce the potential attack surface.

#### Audit

Perform the following to determine if CUPS is disabled.

```
# systemctl is-enabled cups
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disabled cups
```

#### References

1. More detailed documentation on CUPS is available at the project homepage at http://www.cups.org.

<a id="rec-6-4"></a>

### 6.4 Ensure DHCP Server is not enabled (Scored)

*PDF pages 51-52*

> **Derived for automation** (not CIS text): systemctl is-enabled: dhcpd; systemctl disable: dhcpd

#### Profile Applicability

  Level 1

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.

#### Rationale

Unless a server is specifically set up to act as a DHCP server, it is recommended that this service be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if DHCP is disabled.

```
# systemctl is-enabled dhcpd
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable dhcpd
```

#### References

1. More detailed documentation on DHCP is available at http://www.isc.org/software/dhcp.

<a id="rec-6-5"></a>

### 6.5 Configure Network Time Protocol (NTP) (Scored)

*PDF pages 52-53*

#### Profile Applicability

  Level 1

#### Description

The Network Time Protocol (NTP) is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on NTP can be found at http://www.ntp.org. NTP can be configured to be a client and/or a server.

#### Rationale

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured as NTP clients to synchronize their clocks (especially to support time sensitive security mechanisms like Kerberos). This also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Audit

The following script checks for the correct parameters on restrict default and restrict -6 default:

```
# grep "restrict default" /etc/ntp.conf
restrict default kod nomodify notrap nopeer noquery
# grep "restrict -6 default" /etc/ntp.conf
restrict -6 default kod nomodify notrap nopeer noquery
```

Perform the following to determine if the system is configured to use an NTP Server and that the ntp daemon is running as an unprivileged user.

```
# grep "^server" /etc/ntp.conf
server
# grep "ntp:ntp" /etc/sysconfig/ntp
NTPD_OPTIONS="-g -u ntp:ntp"
```

#### Remediation

Ensure the following lines are in `/etc/ntp.conf`:

```
restrict default kod nomodify notrap nopeer noquery
restrict -6 default kod nomodify notrap nopeer noquery
```

Also, make sure `/etc/ntp.conf` has at least one NTP server specified:

```
server <ntp-server>
```

**Note:** <ntp-server> is the IP address or hostname of a trusted time server. Configuring an NTP server is outside the scope of this benchmark.

Modify `NTPD_OPTIONS` in `/etc/sysconfig/ntp` to include `'-u ntp:ntp'`:

```
NTPD_OPTIONS="-g -u ntp:ntp"
```

#### References

1. For more information on configuring NTP servers, go to the NTP homepage at http://www.ntp.org.

<a id="rec-6-6"></a>

### 6.6 Ensure LDAP is not enabled (Not Scored)

*PDF pages 53-54*

> **Derived for automation** (not CIS text): packages query: openldap2 openldap2-client; packages remove: openldap2 openldap2-client

#### Profile Applicability

  Level 1

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the server will not need to act as an LDAP client or server, it is recommended that the software be disabled to reduce the potential attack surface.

#### Audit

Ensure openldap is not installed:

```
# rpm -q openldap2
package openldap2 is not installed
# rpm -q openldap2-client
package openldap2-client is not installed
```

#### Remediation

Uninstall openldap:

```
# zypper remove openldap2 openldap2-client
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

<a id="rec-6-7"></a>

### 6.7 Ensure NFS and RPC are not enabled (Not Scored)

*PDF pages 54-54*

> **Derived for automation** (not CIS text): systemctl is-enabled: nfsserver rpcbind; systemctl disable: nfsserver rpcbind

#### Profile Applicability

  Level 1

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the server does not export NFS shares or act as an NFS client, it is recommended that these services be disabled to reduce remote attack surface.

#### Audit

Ensure NFS and RPC are not enabled:

```
# systemctl is-enabled nfsserver
# systemctl is-enabled rpcbind
```

Ensure result is not enabled.

#### Remediation

Disable NFS and RPC:

```
# systemctl disable nfsserver
# systemctl disable rpcbind
```

<a id="rec-6-8"></a>

### 6.8 Ensure DNS Server is not enabled (Not Scored)

*PDF pages 54-55*

#### Profile Applicability

  Level 1

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a server is specifically designated to act as a DNS server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Ensure DNS Server is not enabled:

```
# chkconfig --list named
named                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Disable DNS Server:

```
# chkconfig named off
```

<a id="rec-6-9"></a>

### 6.9 Ensure FTP Server is not enabled (Not Scored)

*PDF pages 55-56*

> **Derived for automation** (not CIS text): systemctl is-enabled: vsftpd; systemctl disable: vsftpd

#### Profile Applicability

  Level 1

#### Description

The File Transfer Protocol (FTP) provides networked computers with the ability to transfer files.

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended sftp be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if vsftpd is disabled.

```
# systemctl is-enabled vsftpd
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable vsftpd
```

<a id="rec-6-10"></a>

### 6.10 Ensure HTTP Server is not enabled (Not Scored)

*PDF pages 56-56*

> **Derived for automation** (not CIS text): systemctl is-enabled: apache2; systemctl disable: apache2

#### Profile Applicability

  Level 1

#### Description

HTTP or web servers provide the ability to host web site content.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if apache2 is disabled.

```
# systemctl is-enabled apache2
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable apache2
```

<a id="rec-6-11"></a>

### 6.11 Ensure IMAP and POP server is not enabled (Not Scored)

*PDF pages 56-57*

> **Derived for automation** (not CIS text): systemctl is-enabled: dovecot; systemctl disable: dovecot

#### Profile Applicability

  Level 1

#### Description

`Dovecot` is an open source IMAP and POP3 server for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided to this server, it is recommended that the service be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if dovecot is disabled.

```
# systemctl is-enabled dovecot
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable dovecot
```

<a id="rec-6-12"></a>

### 6.12 Ensure Samba is not enabled (Not Scored)

*PDF pages 57-57*

> **Derived for automation** (not CIS text): systemctl is-enabled: smb; systemctl disable: smb

#### Profile Applicability

  Level 1

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Small Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this service can be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if Samba is disabled.

```
# systemctl is-enabled smb
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable smb
```

<a id="rec-6-13"></a>

### 6.13 Ensure HTTP Proxy Server is not enabled (Not Scored)

*PDF pages 57-58*

> **Derived for automation** (not CIS text): systemctl is-enabled: squid; systemctl disable: squid

#### Profile Applicability

  Level 1

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

If there is no need for a proxy server, it is recommended that the squid proxy be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if Squid is disabled.

```
# systemctl is-enabled squid
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable squid
```

<a id="rec-6-14"></a>

### 6.14 Ensure SNMP Server is not enabled (Not Scored)

*PDF pages 58-59*

#### Profile Applicability

  Level 1

#### Description

The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server communicates using SNMP v1, which transmits data in the clear and does not require authentication to execute commands. Unless absolutely necessary, it is recommended that the SNMP service not be used.

#### Audit

Ensure SNMP Server is not enabled:

```
# chkconfig --list snmpd
snmpd                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Disable SNMP Server:

```
# chkconfig snmpd off
```

<a id="rec-6-15"></a>

### 6.15 Configure Mail Transfer Agent for Local-Only Mode (Scored)

*PDF pages 59-59*

#### Profile Applicability

  Level 1

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

**Note:** The remediation given here provides instructions for configuring the postfix mail server, depending on your environment you may have an alternative MTA installed such as sendmail.  If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### Audit

Perform the following command and make sure that the MTA is listening on the loopback address (127.0.0.1):

```
# netstat -an | grep LIST | grep ":25[[:space:]]"
tcp 0 0 127.0.0.1:25 0.0.0.0:* LISTEN
```

#### Remediation

Edit `/etc/postfix/main.cf` and add the following line to the RECEIVING MAIL section. If the line already exists, change it to look like the line below.

```
inet_interfaces = localhost
```

Restart postfix:

```
# service postfix restart
```

<a id="rec-6-16"></a>

### 6.16 Ensure rsync service is not enabled (Scored)

*PDF pages 59-60*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsyncd; systemctl disable: rsyncd

#### Profile Applicability

  Level 1

#### Description

The `rsyncd` service can be used to synchronize files between systems over network links.

#### Rationale

The `rsyncd` service presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Perform the following to determine if rsyncd is disabled.

```
# systemctl is-enabled rsyncd
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable rsyncd
```

<a id="rec-6-17"></a>

### 6.17 Ensure Biosdevname is not enabled (Scored)

*PDF pages 60-61*

> **Derived for automation** (not CIS text): packages query: biosdevname; packages remove: biosdevname

#### Profile Applicability

  Level 1

#### Description

`YaST2` automatically installs `biosdevname`, if `YaST2` auto-detects hardware compatible with `biosdevname`. `biosdevname` uses three methods to determine NIC names:

1. PCI firmware spec.3.1

2. smbios (matches # after "em" to OEM # printed on board or housing)

3. PCI IRQ Routing Table (uses # of NIC position in the device history).  If the BIOS does not support `biosdevname`, no NICs' are re-named.

#### Rationale

`biosdevname` is an external tool that works with the udev framework for naming devices. The feature can automatically be installed if YaST2 detects compatible hardware with `biosdevname`.  `biosdevname` can also be enabled or disabled by using the kernel command line.  `biosdevname` is an external tool that works with the `udev` framework for custom re-naming of system hardware connections made by the kernel and BIOS.  As allowing the re-naming of devices can severely disrupt network communications by creating resource conflicts and provide an attack vector for denial of service exploits, this capability should be disabled or restricted according to the needs of the organization.

#### Audit

Ensure `biosdevname` is not installed:

```
# rpm -q biosdevname
```

#### Remediation

Uninstall the `biosdevname` package:

```
# zypper remove biosdevname
```
