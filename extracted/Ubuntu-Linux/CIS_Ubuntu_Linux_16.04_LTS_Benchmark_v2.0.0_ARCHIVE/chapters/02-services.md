# CIS Ubuntu Linux 16.04 LTS Benchmark v2.0.0

[Back to index](../README.md)

## 2 Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

Note: This should not be considered a comprehensive list of insecure services. You may wish to consider additions to those listed here for your environment.

## 2.1 Special Purpose Services

This section describes services that are installed on systems that specifically need to run these services. If any of these services are not required, it is recommended that they be deleted from the system to reduce the potential attack surface. If a package is required as a dependency, and the service is not required, the service should be stopped and masked.

The following command can be used to stop and mask the service:

```
# systemctl --now mask <service_name>
```

## 2.1.1 Time Synchronization

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured to synchronize their time using a service such as systemd-timesyncd, chrony, or ntp.

Notes:

- If access to a physical host's clock is available and configured according to site policy, this section can be skipped

- Only one time synchronization method should be in use on the system

- Only the section related to the time synchronization method in use on the system should be followed, all other time synchronization recommendations should be skipped

- If access to a physical host's clock is available and configured according to site policy, `systemd-timesyncd` should be stopped and masked

<a id="rec-2-1-1-1"></a>

### 2.1.1.1 Ensure time synchronization is in use (Automated)

*PDF pages 130-131*

> **Derived for automation** (not CIS text): packages query: chrony ntp; packages install: chrony ntp; systemctl is-enabled: systemd-timesyncd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

Notes:

- If access to a physical host's clock is available and configured according to site policy, this section can be skipped

- Only one time synchronization method should be in use on the system

- If access to a physical host's clock is available and configured according to site policy, systemd-timesyncd should be stopped and masked

#### Rationale

Time synchronization is important to support time sensitive security mechanisms like Kerberos and also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Audit

On physical systems or virtual systems where host based time synchronization is not available verify that timesyncd, chrony, or NTP is installed. Use one of the following commands to determine the needed information: If systemd-timesyncd is used:

```
# systemctl is-enabled systemd-timesyncd
```

If chrony is used:

```
# dpkg -s chrony
```

If ntp is used:

```
# dpkg -s ntp
```

On virtual systems where host based time synchronization is available consult your virtualization software documentation and verify that host based synchronization is in use

#### Remediation

On systems where host based time synchronization is not available, configure systemd-timesyncd. If "full featured" and/or encrypted time synchronization is required, install chrony or NTP. To install chrony:

```
# apt install chrony
```

To install ntp:

```
# apt install ntp
```

On virtual systems where host based time synchronization is available consult your virtualization software documentation and setup host based synchronization

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-1-1-2"></a>

### 2.1.1.2 Ensure systemd-timesyncd is configured (Manual)

*PDF pages 132-134*

> **Derived for automation** (not CIS text): packages remove: ntp chrony; systemctl is-enabled: systemd-timesyncd.service; systemctl enable: systemd-timesyncd.service; systemctl start: systemd-timesyncd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

systemd-timesyncd is a daemon that has been added for synchronizing the system clock across the network. It implements an SNTP client. In contrast to NTP implementations such as chrony or the NTP reference server this only implements a client side, and does not bother with the full NTP complexity, focusing only on querying time from one remote server and synchronizing the local clock to it. The daemon runs with minimal privileges, and has been hooked up with networkd to only operate when network connectivity is available. The daemon saves the current clock to disk every time a new NTP sync has been acquired, and uses this to possibly correct the system clock early at bootup, in order to accommodate for systems that lack an RTC such as the Raspberry Pi and embedded devices, and make sure that time monotonically progresses on these systems, even if it is not always correct. To make use of this daemon a new system user and group "systemd-timesync" needs to be created on installation of systemd.

Notes:

- If `chrony` or `ntp` are used, `systemd-timesyncd` should be stopped and masked, and this section skipped

- This recommendation only applies if `timesyncd` is in use on the system

- Only one time synchronization method should be in use on the system

#### Rationale

Proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

- Verify that only one time synchronization method is in use on the system:

Run the following command to verify that `ntp` is not installed:

```
dpkg -s ntp

dpkg-query: package 'ntp' is not installed and no information is available
```

Run the following command to verify that `chrony` is not installed:

```
dpkg -s chrony

dpkg-query: package 'chrony' is not installed and no information is available
```

- Ensure that timesyncd is enabled and started

Run the following commands:

```
# systemctl is-enabled systemd-timesyncd.service

enabled
```

- Verify that `systemd-timesyncd` is configured:

Review `/etc/systemd/timesyncd.conf` and ensure that the NTP servers, NTP FallbackNTP servers, and RootDistanceMaxSec listed are in accordance with local policy Run the following command

```
# timedatectl status
```

This should return something similar to:

```
      Local time: Tue 2019-06-04 15:40:45 EDT
  Universal time: Tue 2019-06-04 19:40:45 UTC
        RTC time: Tue 2019-06-04 19:40:45
       Time zone: America/New_York (EDT, -0400)
     NTP enabled: yes
NTP synchronized: yes
 RTC in local TZ: no
      DST active: yes
 Last DST change: DST began at
                  Sun 2019-03-10 01:59:59 EST
                  Sun 2019-03-10 03:00:00 EDT
 Next DST change: DST ends (the clock jumps one hour backwards) at
                  Sun 2019-11-03 01:59:59 EDT
                  Sun 2019-11-03 01:00:00 EST
```

#### Remediation

- Remove additional time synchronization methods:

Run the following commands to remove `ntp` and `chrony`:

```
# apt purge ntp
# apt purge chrony
```

- Configure `systemd-timesyncd`:

Run the following command to enable systemd-timesyncd

```
# systemctl enable systemd-timesyncd.service
```

Edit the file /etc/systemd/timesyncd.conf and add/modify the following lines:

```
NTP=0.debian.pool.ntp.org 1.debian.pool.ntp.org #Servers listed should be In Accordence With Local Policy

FallbackNTP=2.debian.pool.ntp.org 3.debian.pool.ntp.org #Servers listed should be In Accordence With Local Policy

RootDistanceMax=1 #should be In Accordence With Local Policy
```

Run the following commands to start systemd-timesyncd.service

```
# systemctl start systemd-timesyncd.service

# timedatectl set-ntp true
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

#### Additional Information

The systemd-timesyncd service specifically implements only SNTP. This minimalistic service will set the system clock for large offsets or slowly adjust it for smaller deltas. More complex use cases are not covered by systemd-timesyncd

<a id="rec-2-1-1-3"></a>

### 2.1.1.3 Ensure chrony is configured (Automated)

*PDF pages 135-136*

> **Derived for automation** (not CIS text): packages remove: ntp; systemctl is-enabled: systemd-timesyncd; systemctl mask --now: systemd-timesyncd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP) and is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on `chrony` can be found at: http://chrony.tuxfamily.org/. `chrony` can be configured to be a client and/or a server.

Notes:

- If `ntp` or `systemd-timesyncd` are used, `chrony` should be removed and this section skipped

- This recommendation only applies if chrony is in use on the system

- Only one time synchronization method should be in use on the system

#### Rationale

If chrony is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

Verify that only one time synchronization method is in use on the system: Run the following command to verify that `ntp` is not installed:

```
dpkg -s ntp | grep -E '(Status:|not installed)'

dpkg-query: package 'ntp' is not installed and no information is available
```

Run the following command to verify that systemd-timsyncd is masked:

```
# systemctl is-enabled systemd-timesyncd

masked
```

Verify that `chrony` is configured: Run the following command and verify remote server is configured properly:

```
# grep -E "^(server|pool)" /etc/chrony/chrony.conf

server <remote-server>
```

Multiple servers may be configured Run the following command and verify the first field for the `chronyd` process is `_chrony`:

```
# ps -ef | grep chronyd

_chrony     491     1  0 20:32 ?        00:00:00 /usr/sbin/chronyd
```

Note: The compiled-in default value is `_chrony`

#### Remediation

Remove and/or disable additional time synchronization methods: Run the following command to remove `ntp`:

```
# apt purge ntp
```

Run the following command to stop and mask systemd-timesyncd:

```
# systemctl --now mask systemd-timesyncd
```

Configure `chrony`: Add or edit server or pool lines to `/etc/chrony/chrony.conf` as appropriate:

```
server <remote-server>
```

Add or edit the `user` line to `/etc/chrony/chrony.conf`:

```
user _chrony
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-1-1-4"></a>

### 2.1.1.4 Ensure ntp is configured (Automated)

*PDF pages 137-139*

> **Derived for automation** (not CIS text): packages query: chrony; systemctl is-enabled: systemd-timesyncd; systemctl mask --now: systemd-timesyncd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`ntp` is a daemon which implements the Network Time Protocol (NTP). It is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on NTP can be found at http://www.ntp.org. `ntp` can be configured to be a client and/or a server.

Notes:

- If `chrony` or `systemd-timesyncd` are used, `ntp` should be removed and this section skipped

- This recommendation only applies if ntp is in use on the system

- Only one time synchronization method should be in use on the system

#### Rationale

If ntp is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

- Verify that only one time synchronization method is in use on the system:

Run the following command to verify `chrony` is not in use on the system:

```
# dpkg -s chrony | grep -E '(Status:|not installed)'

dpkg-query: package 'chrony' is not installed and no information is available
```

Run the following command to verify that systemd-timesyncd is not in use on the system:

```
# systemctl is-enabled systemd-timesyncd

masked
```

- Verify that `ntp` is configured:

Run the following command and verify output matches:

```
# grep "^restrict" /etc/ntp.conf

restrict -4 default kod nomodify notrap nopeer noquery
restrict -6 default kod nomodify notrap nopeer noquery
```

The `-4` in the first line is optional and options after `default` can appear in any order. Additional restriction lines may exist Run the following command and verify remote server is configured properly:

```
# grep -E "^(server|pool)" /etc/ntp.conf

server <remote-server>
```

Multiple servers may be configured. Verify that `ntp` is configured to run as the `ntp` user by running the following command and verifying output matches:

```
# grep "RUNASUSER=ntp" /etc/init.d/ntp

RUNASUSER=ntp
```

Additional options may be present

#### Remediation

- Remove and/or disable additional time synchronization methods:

Run the following command to remove `chrony`:

```
apt purge chrony
```

Run the following command to stop and mask `systemd-timesyncd`:

```
# systemctl --now mask systemd-timesyncd
```

- Configure `ntp`:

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

<a id="rec-2-1-2"></a>

### 2.1.2 Ensure X Window System is not installed (Automated)

*PDF pages 140-140*

#### Profile Applicability

- Level 1 - Server

#### Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Impact

Many Linux systems run applications which require a Java runtime. Some Linux Java packages have a dependency on specific X Windows xorg-x11-fonts. One workaround to avoid this dependency is to use the "headless" Java packages for your specific Java runtime, if provided by your distribution.

#### Audit

Verify X Windows System is not installed:

```
dpkg -l xserver-xorg*
```

#### Remediation

Remove the X Windows System packages:

```
apt purge xserver-xorg*
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-1-3"></a>

### 2.1.3 Ensure Avahi Server is not installed (Automated)

*PDF pages 141-141*

> **Derived for automation** (not CIS text): packages query: avahi-daemon; packages remove: avahi-daemon; systemctl stop: avahi-daaemon.service avahi-daemon.socket

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Automatic discovery of network services is not normally required for system functionality. It is recommended to remove this package to reduce the potential attack surface.

#### Audit

Run the following command to verify `avahi-daemon` is not installed:

```
# dpkg -s avahi-daemon | grep -E '(Status:|not installed)'

dpkg-query: package 'avahi-daemon' is not installed and no information is available
```

#### Remediation

Run the following commands to remove `avahi-daemon`:

```
# systemctl stop avahi-daaemon.service
# systemctl stop avahi-daemon.socket
# apt purge avahi-daemon
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-4"></a>

### 2.1.4 Ensure CUPS is not installed (Automated)

*PDF pages 142-143*

> **Derived for automation** (not CIS text): packages query: cups; packages remove: cups

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be removed to reduce the potential attack surface.

#### Impact

Removing CUPS will prevent printing from the system, a common task for workstation systems.

#### Audit

Run the following command to verify `cups` is not Installed:

```
# dpkg -s cups | grep -E '(Status:|not installed)'

dpkg-query: package 'cups' is not installed and no information is available
```

#### Remediation

Run one of the following commands to remove `cups` :

```
# apt purge cups
```

#### References

1. More detailed documentation on CUPS is available at the project homepage at http://www.cups.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-5"></a>

### 2.1.5 Ensure DHCP Server is not installed (Automated)

*PDF pages 144-144*

> **Derived for automation** (not CIS text): packages query: isc-dhcp-server; packages remove: isc-dhcp-server

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.

#### Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that this package be removed to reduce the potential attack surface.

#### Audit

Run the following commands to verify `isc-dhcp-server` is not installed:

```
# dpkg -s isc-dhcp-server | grep -E '(Status:|not installed)'

dpkg-query: package 'isc-dhcp-server' is not installed and no information is available
```

#### Remediation

Run the following command to remove `isc-dhcp-server`:

```
# apt purge isc-dhcp-server
```

#### References

1. More detailed documentation on DHCP is available at http://www.isc.org/software/dhcp.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-6"></a>

### 2.1.6 Ensure LDAP server is not installed (Automated)

*PDF pages 145-145*

> **Derived for automation** (not CIS text): packages query: slapd; packages remove: slapd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP server, it is recommended that the software be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `slapd` is not installed:

```
# dpkg -s slapd | grep -E '(Status:|not installed)'

dpkg-query: package 'slapd' is not installed and no information is available
```

#### Remediation

Run one of the following commands to remove `slapd`:

```
# apt purge slapd
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-7"></a>

### 2.1.7 Ensure NFS is not installed (Automated)

*PDF pages 146-146*

> **Derived for automation** (not CIS text): packages query: nfs-kernel-server; packages remove: nfs-kernel-server

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not export NFS shares or act as an NFS client, it is recommended that these services be removed to reduce the remote attack surface.

#### Audit

Run the following command to verify `nfs` is not installed:

```
# dpkg -s nfs-kernel-server | grep -E '(Status:|not installed)'

dpkg-query: package 'nfs-kernel-server' is not installed and no information is available
```

#### Remediation

Run the following command to remove `nfs`:

```
# apt purge nfs-kernel-server
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-8"></a>

### 2.1.8 Ensure DNS Server is not installed (Automated)

*PDF pages 147-147*

> **Derived for automation** (not CIS text): packages query: bind9; packages remove: bind9

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `DNS server` is not installed:

```
# dpkg -s bind9 | grep -E '(Status:|not installed)'

dpkg-query: package 'bind9' is not installed and no information is available
```

#### Remediation

Run the following commands to disable `DNS server`:

```
# apt purge bind9
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-9"></a>

### 2.1.9 Ensure FTP Server is not installed (Automated)

*PDF pages 148-148*

> **Derived for automation** (not CIS text): packages query: vsftpd; packages remove: vsftpd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The File Transfer Protocol (FTP) provides networked computers with the ability to transfer files.

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended SFTP be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `vsftpd` is not installed:

```
# dpkg -s vsftpd | grep -E '(Status:|not installed)'

dpkg-query: package 'vsftpd' is not installed and no information is available
```

#### Remediation

Run the following command to remove `vsftpd`:

```
# apt purge vsftpd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

#### Additional Information

Additional FTP servers also exist and should be audited.

<a id="rec-2-1-10"></a>

### 2.1.10 Ensure HTTP server is not installed (Automated)

*PDF pages 149-149*

> **Derived for automation** (not CIS text): packages query: apache2; packages remove: apache2

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

HTTP or web servers provide the ability to host web site content.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `apache` is not installed:

```
# dpkg -s apache2 | grep -E '(Status:|not installed)'

dpkg-query: package 'apache2' is not installed and no information is available
```

#### Remediation

Run the following command to remove `apache`:

```
# apt purge apache2
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

#### Additional Information

Several httpd servers exist and can use other service names. `apache2` and `nginx` are example services that provide an HTTP server. These and other services should also be audited

<a id="rec-2-1-11"></a>

### 2.1.11 Ensure IMAP and POP3 server are not installed (Automated)

*PDF pages 150-151*

> **Derived for automation** (not CIS text): packages query: dovecot-imapd dovecot-pop3d; packages remove: dovecot-imapd dovecot-pop3d

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`dovecot-imapd` and `dovecot-pop3d` are an open source IMAP and POP3 server for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `dovecot-imapd` and `dovecot-pop3d` are not installed:

```
# dpkg -s dovecot-imapd dovecot-pop3d  | grep -E '(Status:|not installed)'

dpkg-query: package 'dovecot-imapd' is not installed and no information is available
dpkg-query: package 'dovecot-pop3d' is not installed and no information is available
```

#### Remediation

Run one of the following commands to remove `dovecot-imapd` and `dovecot-pop3d`:

```
# apt purge dovecot-imapd dovecot-pop3d
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

#### Additional Information

Several IMAP/POP3 servers exist and can use other service names. `courier-imap` and `cyrus-imap` are example services that provide a mail server. These and other services should also be audited.

<a id="rec-2-1-12"></a>

### 2.1.12 Ensure Samba is not installed (Automated)

*PDF pages 152-152*

> **Derived for automation** (not CIS text): packages query: samba; packages remove: samba

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Server Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this service should be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `samba` is not installed:

```
# dpkg -s samba | grep -E '(Status:|not installed)'

dpkg-query: package 'samba' is not installed and no information is available
```

#### Remediation

Run the following command to remove `samba`:

```
# apt purge samba
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-13"></a>

### 2.1.13 Ensure HTTP Proxy Server is not installed (Automated)

*PDF pages 153-153*

> **Derived for automation** (not CIS text): packages query: squid; packages remove: squid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

If there is no need for a proxy server, it is recommended that the squid proxy be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `squid` is not installed:

```
# dpkg -s squid | grep -E '(Status:|not installed)'

dpkg-query: package 'squid' is not installed and no information is available
```

#### Remediation

Run the following command to remove `squid`:

```
# apt purge squid
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

#### Additional Information

Several HTTP proxy servers exist. These and other services should be checked

<a id="rec-2-1-14"></a>

### 2.1.14 Ensure SNMP Server is not installed (Automated)

*PDF pages 154-155*

> **Derived for automation** (not CIS text): packages query: snmpd; packages remove: snmpd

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

Note: If SNMP is required:

- The server should be configured for `SNMP v3` only. `User Authentication` and `Message` `Encryption` should be configured.

- If `SNMP v2` is **absolutely** necessary, modify the community strings' values.

#### Audit

Run the following command to verify `snmpd` is not installed:

```
# dpkg -s snmpd | grep -E '(Status:|not installed)'
```

```
dpkg-query: package 'snmpd' is not installed and no information is available
```

#### Remediation

Run the following command to remove `snmpd`:

```
# apt purge snmpd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-15"></a>

### 2.1.15 Ensure mail transfer agent is configured for local-only mode (Automated)

*PDF pages 156-157*

> **Derived for automation** (not CIS text): systemctl restart: exim4

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

Note: This recommendation is designed around the exim4 mail server, depending on your environment you may have an alternative MTA installed such as sendmail. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### Audit

Run the following command to verify that the MTA is not listening on any non-loopback address (`127.0.0.1` or`::1`). Nothing should be returned

```
#  ss -lntu | grep -E ':25\s' | grep -E -v '\s(127.0.0.1|::1):25\s'
```

#### Remediation

Edit `/etc/exim4/update-exim4.conf.conf` and and or modify following lines to look like the lines below:

```
dc_eximconfig_configtype='local'
dc_local_interfaces='127.0.0.1 ; ::1'
dc_readhost=''
dc_relay_domains=''
dc_minimaldns='false'
dc_relay_nets=''
dc_smarthost=''
dc_use_split_config='false'
dc_hide_mailname=''
dc_mailname_in_oh='true'
dc_localdelivery='mail_spool'
```

Restart exim4:

```
# systemctl restart exim4
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-16"></a>

### 2.1.16 Ensure rsync service is not installed (Automated)

*PDF pages 158-158*

> **Derived for automation** (not CIS text): packages query: rsync; packages remove: rsync

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsync` service can be used to synchronize files between systems over network links.

#### Rationale

The `rsync` service presents a security risk as it uses unencrypted protocols for communication. The rsync package should be removed to reduce the attack area of the system.

#### Audit

Run the following command to verify `rsync` is not installed:

```
# dpkg -s rsync | grep -E '(Status:|not installed)'

dpkg-query: package 'rsync' is not installed and no information is available
```

#### Remediation

Run the following command to remove `rsync`:

```
# apt purge rsync
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-17"></a>

### 2.1.17 Ensure NIS Server is not installed (Automated)

*PDF pages 159-159*

> **Derived for automation** (not CIS text): packages query: nis; packages remove: nis

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network Information Service (NIS) (formally known as Yellow Pages) is a client-server directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed and other, more secure services be used

#### Audit

Run the following command to verify `nis` is not installed:

```
# dpkg -s nis | grep -E '(Status:|not installed)'

dpkg-query: package 'nis' is not installed and no information is available
```

#### Remediation

Run the following command to remove `nis`:

```
# apt purge nis
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

## 2.2 Service Clients

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

Note: This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-2-1"></a>

### 2.2.1 Ensure NIS Client is not installed (Automated)

*PDF pages 161-162*

> **Derived for automation** (not CIS text): packages query: nis; packages remove: nis

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Verify `nis` is not installed. Use the following command to provide the needed information:

```
# dpkg -s nis  | grep -E '(Status:|not installed)'

dpkg-query: package 'nis' is not installed and no information is available
```

#### Remediation

Uninstall `nis`:

```
# apt purge nis
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure rsh client is not installed (Automated)

*PDF pages 163-164*

> **Derived for automation** (not CIS text): packages query: rsh-client; packages remove: rsh-client

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsh-client` package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh` package removes the clients for `rsh` , `rcp` and `rlogin` .

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Verify `rsh-client` is not installed. Use the following command to provide the needed information:

```
# dpkg -s rsh-client | grep -E '(Status:|not installed)'

dpkg-query: package 'rsh-client' is not installed and no information is available
```

#### Remediation

Uninstall `rsh`:

```
# apt purge rsh-client
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.5 Use Multifactor Authentication For All Administrative Access<br>Use multi-factor authentication and encrypted channels for all administrative account access. |  |  |  |

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure talk client is not installed (Automated)

*PDF pages 165-165*

> **Derived for automation** (not CIS text): packages query: talk; packages remove: talk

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

Verify `talk` is not installed. The following command may provide the needed information:

```
# dpkg -s talk | grep -E '(Status:|not installed)'

dpkg-query: package 'talk' is not installed and no information is available
```

#### Remediation

Uninstall `talk`:

```
# apt purge talk
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure telnet client is not installed (Automated)

*PDF pages 166-167*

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

Verify `telnet` is not installed. Use the following command to provide the needed information:

```
# dpkg -s telnet | grep -E '(Status:|not installed)'

dpkg-query: package 'telnet' is not installed and no information is available
```

#### Remediation

Uninstall `telnet`:

```
# apt purge telnet
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.5 Use Multifactor Authentication For All Administrative Access<br>Use multi-factor authentication and encrypted channels for all administrative account access. |  |  |  |

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure LDAP client is not installed (Automated)

*PDF pages 168-169*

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

Verify that `ldap-utils` is not installed. Use the following command to provide the needed information:

```
# dpkg -s ldap-utils | grep -E '(Status:|not installed)'

dpkg-query: package 'ldap-utils' is not installed and no information is available
```

#### Remediation

Uninstall `ldap-utils`:

```
# apt purge ldap-utils
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure RPC is not installed (Automated)

*PDF pages 170-170*

> **Derived for automation** (not CIS text): packages query: rpcbind; packages remove: rpcbind

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Remote Procedure Call (RPC) is a method for creating low level client server applications across different system architectures. It requires an RPC compliant client listening on a network port. The supporting package is rpcbind."

#### Rationale

If RPC is not required, it is recommended that this services be removed to reduce the remote attack surface.

#### Audit

Run the following command to verify `rpcbind` is not installed:

```
# dpkg -s rpcbind | grep -E '(Status:|not installed)'

dpkg-query: package 'rpcbind' is not installed and no information is available
```

#### Remediation

Run the following command to remove `rpcbind`:

```
# apt purge rpcbind
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-3"></a>

### 2.3 Ensure nonessential services are removed or masked (Manual)

*PDF pages 171-172*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A network port is identified by its number, the associated IP address, and the type of the communication protocol such as TCP or UDP.

A listening port is a network port on which an application or process listens on, acting as a communication endpoint.

Each listening port can be open or closed (filtered) using a firewall. In general terms, an open port is a network port that accepts incoming packets from remote locations.

#### Rationale

Services listening on the system pose a potential risk as an attack vector. These services should be reviewed, and if not required, the service should be stopped, and the package containing the service should be removed. If required packages have a dependency, the service should be stopped and masked to reduce the attack surface of the system.

#### Audit

Run the following command:

```
# lsof -i -P -n | grep -v "(ESTABLISHED)"
```

Review the output to ensure that all services listed are required on the system. If a listed service is not required, remove the package containing the service. If the package containing a non-essential service is required, stop and mask the non-essential service.

#### Remediation

Run the following command to remove the package containing the service:

```
# apt purge <package_name>
```

OR If required packages have a dependency: Run the following command to stop and mask the service:

```
# systemctl --now mask <service_name>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |
