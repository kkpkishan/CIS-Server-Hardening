# CIS Amazon Linux Benchmark v2.1.0

[Back to index](../README.md)

## 2 Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

## 2.1 inetd Services

inetd is a super-server daemon that provides internet services and passes connections to configured services. While not commonly used inetd and any unneeded inetd based services should be disabled if possible.

<a id="rec-2-1-1"></a>

### 2.1.1 Ensure chargen services are not enabled (Scored)

*PDF pages 92-93*

#### Profile Applicability

- Level 1

#### Description

`chargen`is a network service that responds with 0 to 512 ASCII characters for each connection it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Run the following command and verify `chargen-dgram` and `chargen-stream` are off or missing:

```
# chkconfig --list
xinetd based services:
        chargen-dgram:  off
        chargen-stream: off
```

#### Remediation

Run the following commands to disable `chargen-dgram` and `chargen-stream` :

```
# chkconfig chargen-dgram off
# chkconfig chargen-stream off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-2"></a>

### 2.1.2 Ensure daytime services are not enabled (Scored)

*PDF pages 94-94*

#### Profile Applicability

- Level 1

#### Description

`daytime` is a network service that responds with the server's current date and time. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Run the following command and verify `daytime-dgram` and `daytime-stream` are off or missing:

```
# chkconfig --list
xinetd based services:
        daytime-dgram:  off
        daytime-stream: off
```

#### Remediation

Run the following commands to disable `daytime` -dgram and `daytime` -stream:

```
# chkconfig daytime-dgram off
# chkconfig daytime-stream off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-3"></a>

### 2.1.3 Ensure discard services are not enabled (Scored)

*PDF pages 95-95*

#### Profile Applicability

- Level 1

#### Description

`discard`is a network service that simply discards all data it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Run the following command and verify `discard-dgram` and `discard-stream` are off or missing:

```
# chkconfig --list
xinetd based services:
        discard-dgram:  off
        discard-stream: off
```

#### Remediation

Run the following commands to disable `discard` -dgram and `discard` -stream:

```
# chkconfig discard-dgram off
# chkconfig discard-stream off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-4"></a>

### 2.1.4 Ensure echo services are not enabled (Scored)

*PDF pages 96-96*

#### Profile Applicability

- Level 1

#### Description

`echo`is a network service that responds to clients with the data sent to it by the client. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Run the following command and verify `echo-dgram` and `echo-stream` are off or missing:

```
# chkconfig --list
xinetd based services:
        echo-dgram:     off
        echo-stream:    off
```

#### Remediation

Run the following commands to disable `echo` -dgram and `echo` -stream:

```
# chkconfig echo-dgram off
# chkconfig echo-stream off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-5"></a>

### 2.1.5 Ensure time services are not enabled (Scored)

*PDF pages 97-97*

#### Profile Applicability

- Level 1

#### Description

`time`is a network service that responds with the server's current date and time as a 32 bit integer. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Run the following command and verify `time-dgram` and `time-stream` are off or missing:

```
# chkconfig --list
xinetd based services:
        time-dgram:     off
        time-stream:    off
```

#### Remediation

Run the following commands to disable `time` -dgram and `time` -stream:

```
# chkconfig time-dgram off
# chkconfig time-stream off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-6"></a>

### 2.1.6 Ensure rsh server is not enabled (Scored)

*PDF pages 98-99*

#### Profile Applicability

- Level 1

#### Description

The Berkeley `rsh-server` ( `rsh` , `rlogin` , `rexec` ) package contains legacy services that exchange credentials in clear-text.

#### Rationale

These legacy services contain numerous security exposures and have been replaced with the more secure SSH package.

#### Audit

Run the following command and verify `rsh` , `rlogin` , and `rexec` are off or missing:

```
# chkconfig --list
xinetd based services:
        rexec:          off
        rlogin:         off
        rsh:            off
```

#### Remediation

Run the following commands to disable `rsh` , `rlogin` , and `rexec` :

```
# chkconfig rexec off
# chkconfig rlogin off
# chkconfig rsh off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 3.4 Use Only Secure Channels For Remote System Administration<br>Perform all remote administration of servers, workstation, network devices, and similar equipment over secure channels. Protocols such as telnet, VNC, RDP, or others that do not actively support strong encryption should only be used if they are performed over a secondary encryption channel, such as SSL, TLS or IPSEC. |  |  |  |
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-7"></a>

### 2.1.7 Ensure talk server is not enabled (Scored)

*PDF pages 100-100*

#### Profile Applicability

- Level 1

#### Description

The talk software makes it possible for users to send and receive messages across systems through a terminal session. The talk client (allows initiate of talk sessions) is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Run the following command and verify `talk` is off or missing:

```
# chkconfig --list
xinetd based services:
        talk:           off
```

#### Remediation

Run the following command to disable talk:

```
# chkconfig talk off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-8"></a>

### 2.1.8 Ensure telnet server is not enabled (Scored)

*PDF pages 101-101*

#### Profile Applicability

- Level 1

#### Description

The `telnet-server` package contains the `telnet` daemon, which accepts connections from users from other systems via the `telnet` protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow a user with access to sniff network traffic the ability to steal credentials. The `ssh` package provides an encrypted session and stronger security.

#### Audit

Run the following command and verify `telnet` is off or missing:

```
# chkconfig --list
xinetd based services:
        telnet:         off
```

#### Remediation

Run the following command to disable telnet:

```
# chkconfig telnet off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 3.4 Use Only Secure Channels For Remote System Administration<br>Perform all remote administration of servers, workstation, network devices, and similar equipment over secure channels. Protocols such as telnet, VNC, RDP, or others that do not actively support strong encryption should only be used if they are performed over a secondary encryption channel, such as SSL, TLS or IPSEC. |  |  |  |
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-9"></a>

### 2.1.9 Ensure tftp server is not enabled (Scored)

*PDF pages 102-102*

#### Profile Applicability

- Level 1

#### Description

Trivial File Transfer Protocol (TFTP) is a simple file transfer protocol, typically used to automatically transfer configuration or boot machines from a boot server. The package `tftp-server` is used to define and support a TFTP server.

#### Rationale

TFTP does not support authentication nor does it ensure the confidentiality or integrity of data. It is recommended that TFTP be removed, unless there is a specific need for TFTP. In that case, extreme caution must be used when configuring the services.

#### Audit

Run the following command and verify `tftp` is off or missing:

```
# chkconfig --list
xinetd based services:
        tftp:           off
```

#### Remediation

Run the following command to disable tftp:

```
# chkconfig tftp off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-10"></a>

### 2.1.10 Ensure rsync service is not enabled (Scored)

*PDF pages 103-103*

#### Profile Applicability

- Level 1

#### Description

The `rsyncd` service can be used to synchronize files between systems over network links.

#### Rationale

The `rsyncd` service presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Run the following command and verify `rsync` is of or missing:

```
# chkconfig --list
xinetd based services:
        rsync:          off
```

#### Remediation

Run the following command to disable `rsync` :

```
# chkconfig rsync off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-1-11"></a>

### 2.1.11 Ensure xinetd is not enabled (Scored)

*PDF pages 104-104*

#### Profile Applicability

- Level 1

#### Description

The eXtended InterNET Daemon ( `xinetd` ) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `xinetd` services required, it is recommended that the daemon be disabled.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `xinetd` is not available:

```
# chkconfig --list xinetd
xinetd                    0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run one of the following command to disable `xinetd` :

```
# chkconfig xinetd off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

## 2.2 Special Purpose Services

This section describes services that are installed on systems that specifically need to run these services. If any of these services are not required, it is recommended that they be disabled or deleted from the system to reduce the potential attack surface.

## 2.2.1 Time Synchronization

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured to synchronize their time using a service such as NTP or chrony.

<a id="rec-2-2-1-1"></a>

### 2.2.1.1 Ensure time synchronization is in use (Not Scored)

*PDF pages 105-106*

> **Derived for automation** (not CIS text): packages query: ntp chrony; packages install: ntp chrony

#### Profile Applicability

- Level 1

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

#### Rationale

Time synchronization is important to support time sensitive security mechanisms like Kerberos and also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Audit

On physical systems or virtual systems where host based time synchronization is not available run the following commands and verify either `ntp` or `chrony` is installed:

```
# rpm -q ntp
# rpm -q chrony
```

On virtual systems where host based time synchronization is available consult your virtualization software documentation and verify that host based synchronization is in use.

#### Remediation

On physical systems or virtual systems where host based time synchronization is not available run one of the following commands to install either `ntp` or `chrony` :

```
# yum install ntp
# yum install chrony
```

On virtual systems where host based time synchronization is available consult your virtualization software documentation and setup host based synchronization.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 6.1 Use At Least Two Synchronized Time Sources For All Servers And Network Equipment<br>Include at least two synchronized time sources from which all servers and network equipment retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-1-2"></a>

### 2.2.1.2 Ensure ntp is configured (Scored)

*PDF pages 107-108*

#### Profile Applicability

- Level 1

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
# grep "^(server|pool)" /etc/ntp.conf
server <remote-server>
```

Multiple servers may be configured. Run the following command and verify that '`-u ntp:ntp`' is included:

```
# grep "daemon" /etc/init.d/ntpd
daemon $prog -u ntp:ntp -p /var/run/ntpd.pid $OPTIONS
```

Additional options may be present.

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

Add or edit the `daemon` line in `/etc/init.d/ntpd` to include '`-u ntp:ntp`':

```
daemon $prog -u ntp:ntp -p /var/run/ntpd.pid $OPTIONS
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 6.1 Use At Least Two Synchronized Time Sources For All Servers And Network Equipment<br>Include at least two synchronized time sources from which all servers and network equipment retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-1-3"></a>

### 2.2.1.3 Ensure chrony is configured (Scored)

*PDF pages 109-110*

#### Profile Applicability

- Level 1

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP) is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on `chrony` can be found at http://chrony.tuxfamily.org/. `chrony` can be configured to be a client and/or a server.

#### Rationale

If chrony is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

This recommendation only applies if chrony is in use on the system.

#### Audit

Run the following command and verify remote server is configured properly:

```
# grep "^(server|pool)" /etc/chrony.conf
server <remote-server>
```

Multiple servers may be configured. Run the following command and verify `OPTIONS` includes '`-u chrony`':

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 6.1 Use At Least Two Synchronized Time Sources For All Servers And Network Equipment<br>Include at least two synchronized time sources from which all servers and network equipment retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure X Window System is not installed (Scored)

*PDF pages 111-111*

#### Profile Applicability

- Level 1

#### Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Audit

Run the following command and verify no output is returned:

```
# rpm -qa xorg-x11*
```

#### Remediation

Run the following command to remove the X Windows System packages:

```
# yum remove xorg-x11*
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 2 Inventory of Authorized and Unauthorized Software<br>Inventory of Authorized and Unauthorized Software |  |  |  |

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure Avahi Server is not enabled (Scored)

*PDF pages 112-112*

#### Profile Applicability

- Level 1

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Automatic discovery of network services is not normally required for system functionality. It is recommended to disable the service to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `avahi-daemon` is not available:

```
# chkconfig --list avahi-daemon
avahi-daemon              0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `avahi-daemon` :

```
# chkconfig avahi-daemon off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure CUPS is not enabled (Scored)

*PDF pages 113-114*

#### Profile Applicability

- Level 1

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be disabled to reduce the potential attack surface.

#### Impact

Disabling CUPS will prevent printing from the system, a common task for workstation systems.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `cups` is not available:

```
# chkconfig --list cups
cups                      0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `cups` :

```
# chkconfig cups off
```

#### References

1. More detailed documentation on CUPS is available at the project homepage at http://www.cups.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure DHCP Server is not enabled (Scored)

*PDF pages 115-115*

#### Profile Applicability

- Level 1

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.

#### Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that this service be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `dhcpd` is not available:

```
# chkconfig --list dhcpd
dhcpd                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `dhcpd` :

```
# chkconfig dhcpd off
```

#### References

1. More detailed documentation on DHCP is available at http://www.isc.org/software/dhcp.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure LDAP server is not enabled (Scored)

*PDF pages 116-116*

#### Profile Applicability

- Level 1

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP server, it is recommended that the software be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `slapd` is not available:

```
# chkconfig --list slapd
slapd                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `slapd` :

```
# chkconfig slapd off
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-7"></a>

### 2.2.7 Ensure NFS and RPC are not enabled (Scored)

*PDF pages 117-117*

#### Profile Applicability

- Level 1

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not export NFS shares or act as an NFS client, it is recommended that these services be disabled to reduce remote attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `nfs` is not available:

```
# chkconfig --list nfs
nfs                       0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

Run the following command and verify all runlevels are listed as "off" or `rpcbind` is not available:

```
# chkconfig --list rpcbind
rpcbind                   0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following commands to disable `nfs` and `rpcbind` :

```
# chkconfig nfs off
# chkconfig rpcbind off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-8"></a>

### 2.2.8 Ensure DNS Server is not enabled (Scored)

*PDF pages 118-118*

#### Profile Applicability

- Level 1

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the service be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `named` is not available:

```
# chkconfig --list named
named                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `named` :

```
# chkconfig named off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-9"></a>

### 2.2.9 Ensure FTP Server is not enabled (Scored)

*PDF pages 119-119*

#### Profile Applicability

- Level 1

#### Description

The File Transfer Protocol (FTP) provides networked computers with the ability to transfer files.

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended sftp be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the service be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `vsftpd` is not available:

```
# chkconfig --list vsftpd
vsftpd                    0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `vsftpd` :

```
# chkconfig vsftpd off
```

**Notes:**

Additional FTP servers also exist and should be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-10"></a>

### 2.2.10 Ensure HTTP server is not enabled (Scored)

*PDF pages 120-120*

#### Profile Applicability

- Level 1

#### Description

HTTP or web servers provide the ability to host web site content.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the service be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `httpd` is not available:

```
# chkconfig --list httpd
httpd                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `httpd` :

```
# chkconfig httpd off
```

**Notes:**

Several httpd servers exist and can use other service names. `apache`, `apache2`, `lighttpd`, and `nginx` are example services that provide an HTTP server. These and other services should also be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-11"></a>

### 2.2.11 Ensure IMAP and POP3 server is not enabled (Scored)

*PDF pages 121-121*

#### Profile Applicability

- Level 1

#### Description

`dovecot` is an open source IMAP and POP3 server for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the service be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `dovecot` is not available.:

```
# chkconfig --list dovecot
dovecot                   0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `dovecot` :

```
# chkconfig dovecot off
```

**Notes:**

Several IMAP/POP3 servers exist and can use other service names. `cyrus-imapd` is an example service that provides an IMAP/POP3 server. These and other services should also be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-12"></a>

### 2.2.12 Ensure Samba is not enabled (Scored)

*PDF pages 122-122*

#### Profile Applicability

- Level 1

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Small Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this service can be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `smb` is not available:

```
# chkconfig --list smb
smb                       0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `smb` :

```
# chkconfig smb off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-13"></a>

### 2.2.13 Ensure HTTP Proxy Server is not enabled (Scored)

*PDF pages 123-123*

#### Profile Applicability

- Level 1

#### Description

Squid is a standard proxy server used in many environments.

#### Rationale

If there is no need for a proxy server, it is recommended that the squid proxy be disabled to reduce the potential attack surface.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `squid` is not available:

```
# chkconfig --list squid
squid                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `squid` :

```
# chkconfig squid off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-14"></a>

### 2.2.14 Ensure SNMP Server is not enabled (Scored)

*PDF pages 124-124*

#### Profile Applicability

- Level 1

#### Description

The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server can communicate using SNMP v1, which transmits data in the clear and does not require authentication to execute commands. Unless absolutely necessary, it is recommended that the SNMP service not be used. If SNMP is required the server should be configured to disallow SNMP v1.

#### Audit

Run the following command and verify all runlevels are listed as "off" or `snmpd` is not available:

```
# chkconfig --list snmpd
snmpd                     0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `snmpd`:

```
# chkconfig snmpd off
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-15"></a>

### 2.2.15 Ensure mail transfer agent is configured for local-only mode (Scored)

*PDF pages 125-126*

#### Profile Applicability

- Level 1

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
# service postfix restart
```

**Notes:**

This recommendation is designed around the postfix mail server, depending on your environment you may have an alternative MTA installed such as sendmail. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

<a id="rec-2-2-16"></a>

### 2.2.16 Ensure NIS Server is not enabled (Scored)

*PDF pages 127-127*

#### Profile Applicability

- Level 1

#### Description

The Network Information Service (NIS) (formally known as Yellow Pages) is a client-server directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be disabled and other, more secure services be used

#### Audit

Run the following command and verify all runlevels are listed as "off" or `ypserv` is not available:

```
# chkconfig --list ypserv
ypserv                    0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Run the following command to disable `ypserv` :

```
# chkconfig ypserv off
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 9.1 Limit Open Ports, Protocols, and Services<br>Ensure that only ports, protocols, and services with validated business needs are running on each system. |  |  |  |

## 2.3 Service Clients

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

**Note**: This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-3-1"></a>

### 2.3.1 Ensure NIS Client is not installed (Scored)

*PDF pages 128-129*

> **Derived for automation** (not CIS text): packages query: ypbind; packages remove: ypbind

#### Profile Applicability

- Level 1

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client ( `ypbind` ) was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following command and verify `ypbind` is not installed:

```
# rpm -q ypbind
```

#### Remediation

Run the following command to uninstall `ypbind` :

```
# yum remove ypbind
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 2 Inventory of Authorized and Unauthorized Software<br>Inventory of Authorized and Unauthorized Software |  |  |  |

<a id="rec-2-3-2"></a>

### 2.3.2 Ensure rsh client is not installed (Scored)

*PDF pages 130-131*

> **Derived for automation** (not CIS text): packages query: rsh; packages remove: rsh

#### Profile Applicability

- Level 1

#### Description

The `rsh` package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh` package removes the clients for `rsh` , `rcp` and `rlogin` .

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following command and verify `rsh` is not installed:

```
# rpm -q rsh
```

#### Remediation

`Run the following command to uninstall`rsh:

```
# yum remove rsh
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 3.4 Use Only Secure Channels For Remote System Administration<br>Perform all remote administration of servers, workstation, network devices, and similar equipment over secure channels. Protocols such as telnet, VNC, RDP, or others that do not actively support strong encryption should only be used if they are performed over a secondary encryption channel, such as SSL, TLS or IPSEC. |  |  |  |

<a id="rec-2-3-3"></a>

### 2.3.3 Ensure talk client is not installed (Scored)

*PDF pages 132-132*

> **Derived for automation** (not CIS text): packages query: talk; packages remove: talk

#### Profile Applicability

- Level 1

#### Description

The `talk` software makes it possible for users to send and receive messages across systems through a terminal session. The `talk` client, which allows initialization of talk sessions, is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

`Run the following command and verify`talk is not installed:

```
# rpm -q talk
```

#### Remediation

`Run the following command to uninstall`talk:

```
# yum remove talk
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 2 Inventory of Authorized and Unauthorized Software<br>Inventory of Authorized and Unauthorized Software |  |  |  |

<a id="rec-2-3-4"></a>

### 2.3.4 Ensure telnet client is not installed (Scored)

*PDF pages 133-133*

> **Derived for automation** (not CIS text): packages query: telnet; packages remove: telnet

#### Profile Applicability

- Level 1

#### Description

The `telnet` package contains the `telnet` client, which allows users to start connections to other systems via the telnet protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow an unauthorized user to steal credentials. The `ssh` package provides an encrypted session and stronger security and is included in most Linux distributions.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

`Run the following command and verify`telnet is not installed:

```
# rpm -q telnet
```

#### Remediation

Run the following command to uninstall `telnet` :

```
# yum remove telnet
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 3.4 Use Only Secure Channels For Remote System Administration<br>Perform all remote administration of servers, workstation, network devices, and similar equipment over secure channels. Protocols such as telnet, VNC, RDP, or others that do not actively support strong encryption should only be used if they are performed over a secondary encryption channel, such as SSL, TLS or IPSEC. |  |  |  |

<a id="rec-2-3-5"></a>

### 2.3.5 Ensure LDAP client is not installed (Scored)

*PDF pages 134-134*

> **Derived for automation** (not CIS text): packages query: openldap-clients; packages remove: openldap-clients

#### Profile Applicability

- Level 1

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP client, it is recommended that the software be removed to reduce the potential attack surface.

#### Impact

Removing the LDAP client will prevent or inhibit using LDAP for authentication in your environment.

#### Audit

Run the following command and verify `openldap-clients` is not installed:

```
# rpm -q openldap-clients
```

#### Remediation

`Run the following command to uninstall`openldap-clients:

```
# yum remove openldap-clients
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
|  | 2 Inventory of Authorized and Unauthorized Software<br>Inventory of Authorized and Unauthorized Software |  |  |  |
