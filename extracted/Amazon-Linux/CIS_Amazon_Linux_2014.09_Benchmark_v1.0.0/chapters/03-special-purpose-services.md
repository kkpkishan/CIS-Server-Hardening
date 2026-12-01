# CIS Amazon Linux 2014.09 Benchmark v1.0.0

[Back to index](../README.md)

## 3 Special Purpose Services

This section describes services that are installed on servers that specifically need to run these services. If any of these services are not required, it is recommended that they be disabled or deleted from the system to reduce the potential attack surface.

<a id="rec-3-1"></a>

### 3.1 Set Daemon umask (Scored)

*PDF pages 52-53*

#### Profile Applicability

  Level 1

#### Description

Set the default `umask` for all processes started at boot time. The settings in `umask` selectively turn off default permission when a file is created by a daemon process.

#### Rationale

Setting the `umask` to 027 will make sure that files created by daemons will not be readable, writable or executable by any other than the group and owner of the daemon process and will not be writable by the group of the daemon process. The daemon process can manually override these settings if these files need additional permission.

#### Audit

Perform the following to determine if the daemon `umask` is set.

```
# grep umask /etc/sysconfig/init
umask 027
```

#### Remediation

Add the following line to the `/etc/sysconfig/init` file.

```
umask 027
```

<a id="rec-3-2"></a>

### 3.2 Remove the X Window System (Scored)

*PDF pages 53-54*

> **Derived for automation** (not CIS text): packages query: xorg-x11-server-common; packages remove: xorg-x11-server-common

#### Profile Applicability

  Level 1

#### Description

The X Window system provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Window system is typically used on desktops where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via the X Window System, remove the server to reduce the potential attack surface.

#### Audit

Perform the following to ensure the system is not booting into graphical mode:

```
# grep "^id:" /etc/inittab
id:3:initdefault
```

Perform the following to determine if the X Window server is installed on the system:

```
# rpm -q xorg-x11-server-common
package xorg-x11-server-common is not installed
```

#### Remediation

Edit the /etc/inittab file to set the default runlevel as follows:

```
id:3:initdefault
```

Uninstall the X Window Server:

```
# yum remove xorg-x11-server-common
```

<a id="rec-3-3"></a>

### 3.3 Disable Avahi Server (Scored)

*PDF pages 54-54*

#### Profile Applicability

  Level 1

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Since servers are not normally used for printing, this service is not needed unless dependencies require it. If this is the case, disable the service to reduce the potential attack surface. If for some reason the service is required on the server, follow the recommendations in sub-sections 3.2.1 - 3.2.5 to secure it.

#### Audit

Perform the following to determine if Avahi is disabled.

```
# chkconfig --list avahi-daemon
avahi-daemon: 0:off 1:off 2:off 3:off 4:off 5:off 6:off
```

#### Remediation

```
# chkconfig avahi-daemon off
```

In addition, edit the `/etc/sysconfig/network` file and remove zeroconf.

<a id="rec-3-4"></a>

### 3.4 Disable Print Server - CUPS (Not Scored)

*PDF pages 54-55*

#### Profile Applicability

  Level 1

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be disabled to reduce the potential attack surface.

#### Audit

Perform the following to determine if CUPS is disabled.

```
# chkconfig --list cups
chkconfig: 0:off 1:off 2:off 3:off 4:off 5:off 6:off
```

#### Remediation

```
# chkconfig cups off
```

#### References

1. More detailed documentation on CUPS is available at the project homepage at http://www.cups.org.

<a id="rec-3-5"></a>

### 3.5 Remove DHCP Server (Scored)

*PDF pages 55-56*

> **Derived for automation** (not CIS text): packages query: dhcp; packages remove: dhcp

#### Profile Applicability

  Level 1

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.

#### Rationale

Unless a server is specifically set up to act as a DHCP server, it is recommended that this service be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if DHCP is disabled.

```
# rpm -q dhcp
package dhcp is not installed
```

#### Remediation

```
# yum erase dhcp
```

#### References

1. More detailed documentation on DHCP is available at http://www.isc.org/software/dhcp.

<a id="rec-3-6"></a>

### 3.6 Configure Network Time Protocol (NTP) (Scored)

*PDF pages 56-57*

#### Profile Applicability

  Level 1

#### Description

The Network Time Protocol (NTP) is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. The version of NTP delivered with Amazon Linux can be found at http://www.ntp.org. NTP can be configured to be a client and/or a server.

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
# grep "ntp:ntp" /etc/sysconfig/ntpd
OPTIONS="-u ntp:ntp -p /var/run/ntpd.pid"
```

#### Remediation

Set the following restrict parameters in `/etc/ntp.conf`:

```
restrict default kod nomodify notrap nopeer noquery
restrict -6 default kod nomodify notrap nopeer noquery
```

Also, make sure `/etc/ntp.conf` has an NTP server specified:

```
server <ntp-server>
```

**Note:** <ntp-server> is the IP address or hostname of a trusted time server. Configuring an NTP server is outside the scope of this benchmark.

Ensure `-u ntp:ntp` in options in `/etc/sysconfig/ntpd`:

```
OPTIONS="-u ntp:ntp"
```

#### References

1. For more information on configuring NTP servers, go to the NTP homepage at http://www.ntp.org.

<a id="rec-3-7"></a>

### 3.7 Remove LDAP (Not Scored)

*PDF pages 57-58*

> **Derived for automation** (not CIS text): packages query: openldap-servers openldap-clients; packages remove: openldap-servers openldap-clients

#### Profile Applicability

  Level 1

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database. The default client/server LDAP application for Amazon Linux is OpenLDAP.

#### Rationale

If the server will not need to act as an LDAP client or server, it is recommended that the software be disabled to reduce the potential attack surface.

#### Audit

Perform the following to determine if LDAP is running.

```
# rpm -q openldap-servers
package openldap-servers is not installed
# rpm -q openldap-clients
package openldap-clients is not installed
```

#### Remediation

If LDAP is running on the system and is not needed, remove it as follows:

```
# yum erase openldap-servers
# yum erase openldap-clients
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

<a id="rec-3-8"></a>

### 3.8 Disable NFS and RPC (Not Scored)

*PDF pages 58-58*

#### Profile Applicability

  Level 1

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the server does not export NFS shares or act as an NFS client, it is recommended that these services be disabled to reduce remote attack surface.

#### Audit

Perform the following to determine if NFS is disabled.

```
# chkconfig --list nfslock
nfslock: 0:off 1:off 2:off 3:off 4:off 5:off 6:off
# chkconfig --list rpcgssd
rpcgssd: 0:off 1:off 2:off 3:off 4:off 5:off 6:off
# chkconfig --list rpcbind
rpcbind: 0:off 1:off 2:off 3:off 4:off 5:off 6:off
# chkconfig --list rpcidmapd
rpcidmapd: 0:off 1:off 2:off 3:off 4:off 5:off 6:off
# chkconfig --list rpcsvcgssd
rpcsvcgssd: 0:off 1:off 2:off 3:off 4:off 5:off 6:off
```

#### Remediation

```
# chkconfig nfslock off
# chkconfig rpcgssd off
# chkconfig rpcbind off
# chkconfig rpcidmapd off
# chkconfig rpcsvcgssd off
```

<a id="rec-3-9"></a>

### 3.9 Remove DNS Server (Not Scored)

*PDF pages 59-59*

> **Derived for automation** (not CIS text): packages query: bind; packages remove: bind

#### Profile Applicability

  Level 1

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a server is specifically designated to act as a DNS server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if DNS is disabled on the system.

```
# rpm -q bind
package bind is not installed
```

#### Remediation

```
# yum erase bind
```

<a id="rec-3-10"></a>

### 3.10 Remove FTP Server (Not Scored)

*PDF pages 59-60*

> **Derived for automation** (not CIS text): packages query: vsftpd; packages remove: vsftpd

#### Profile Applicability

  Level 1

#### Description

The File Transfer Protocol (FTP) provides networked computers with the ability to transfer files.

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended sftp be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if FTP is disabled.

```
# rpm -q vsftpd
package vsftpd is not installed
```

#### Remediation

```
# yum erase vsftpd
```

<a id="rec-3-11"></a>

### 3.11 Remove HTTP Server (Not Scored)

*PDF pages 60-60*

> **Derived for automation** (not CIS text): packages query: httpd; packages remove: httpd

#### Profile Applicability

  Level 1

#### Description

HTTP or web servers provide the ability to host web site content. The default HTTP server shipped with Amazon Linux is Apache.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if apache is disabled.

```
# rpm -q httpd
package httpd is not installed
```

#### Remediation

```
# yum erase httpd
```

<a id="rec-3-12"></a>

### 3.12 Remove Dovecot (IMAP and POP3 services) (Not Scored)

*PDF pages 60-61*

> **Derived for automation** (not CIS text): packages query: dovecot; packages remove: dovecot

#### Profile Applicability

  Level 1

#### Description

Dovecot is an open source IMAP and POP3 server for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided to this server, it is recommended that the service be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if dovecot is installed on the system.

```
# rpm -q dovecot
package dovecot is not installed
```

#### Remediation

```
# yum erase dovecot
```

#### References

1. http://www.dovecot.org

<a id="rec-3-13"></a>

### 3.13 Remove Samba (Not Scored)

*PDF pages 61-61*

> **Derived for automation** (not CIS text): packages query: samba; packages remove: samba

#### Profile Applicability

  Level 1

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Small Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this service can be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if samba is installed on the system.

```
# rpm -q samba
package samba is not installed
```

#### Remediation

```
# yum erase samba
```

<a id="rec-3-14"></a>

### 3.14 Remove HTTP Proxy Server (Not Scored)

*PDF pages 62-62*

> **Derived for automation** (not CIS text): packages query: squid; packages remove: squid

#### Profile Applicability

  Level 1

#### Description

The default HTTP proxy package shipped with Amazon Linux is squid.

#### Rationale

If there is no need for a proxy server, it is recommended that the squid proxy be deleted to reduce the potential attack surface.

#### Audit

Perform the following to determine if squid is installed on the system.

```
# rpm -q squid
package squid is not installed
```

#### Remediation

```
# yum erase squid
```

<a id="rec-3-15"></a>

### 3.15 Remove SNMP Server (Not Scored)

*PDF pages 62-63*

> **Derived for automation** (not CIS text): packages query: net-snmp; packages remove: net-snmp

#### Profile Applicability

  Level 1

#### Description

The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server communicates using SNMP v1, which transmits data in the clear and does not require authentication to execute commands. Unless absolutely necessary, it is recommended that the SNMP service not be used.

#### Audit

Perform the following to determine if net-snmp is installed on the system.

```
# rpm -q net-snmp
package net-snmp is not installed
```

#### Remediation

```
# yum erase net-snmp
```

<a id="rec-3-16"></a>

### 3.16 Configure Mail Transfer Agent for Local-Only Mode (Scored)

*PDF pages 63-63*

#### Profile Applicability

  Level 1

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail. By default, the MTA is set to loopback mode on Amazon Linux.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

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

# Execute the following command to restart postfix
# service postfix restart
```
