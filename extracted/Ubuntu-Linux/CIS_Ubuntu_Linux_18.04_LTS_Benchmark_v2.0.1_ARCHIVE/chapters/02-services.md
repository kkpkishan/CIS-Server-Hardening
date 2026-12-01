# CIS Ubuntu Linux 18.04 LTS Benchmark v2.0.1

[Back to index](../README.md)

## 2 Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

## 2.1 inetd Services

inetd is a super-server daemon that provides internet services and passes connections to configured services. While not commonly used inetd and any unneeded inetd based services should be disabled if possible.

<a id="rec-2-1-1"></a>

### 2.1.1 Ensure xinetd is not installed (Scored)

*PDF pages 133-134*

> **Derived for automation** (not CIS text): packages query: xinetd; packages remove: xinetd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# apt purge xinetd
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-1-2"></a>

### 2.1.2 Ensure openbsd-inetd is not installed (Scored)

*PDF pages 135-135*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured to synchronize their time using a service such as systemd-timesyncd, chrony, or ntp.

If access to a physical host's clock is available and configured according to site policy, this section can be skipped.

<a id="rec-2-2-1-1"></a>

### 2.2.1.1 Ensure time synchronization is in use (Scored)

*PDF pages 138-139*

> **Derived for automation** (not CIS text): packages query: chrony ntp; packages install: ntp; systemctl is-enabled: systemd-timesyncd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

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

On virtual systems where host based time synchronization is available consult your virtualization software documentation and verify that host based synchronization is in use.

#### Remediation

On systems where host based time synchronization is not available, configure systemd-timesyncd. If "full featured" and/or encrypted time synchronization is required, install chrony or NTP. To install chrony:

```
# atp install chrony
```

To install ntp:

```
# apt install ntp
```

On virtual systems where host based time synchronization is available consult your virtualization software documentation and setup host based synchronization.

**Notes:**

systemd-timesyncd is part of systemd. Some versions of systemd have been compiled without systemd-timesycnd. On these distributions, chrony or NTP should be used instead of systemd-timesycnd.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-1-2"></a>

### 2.2.1.2 Ensure systemd-timesyncd is configured (Not Scored)

*PDF pages 140-142*

> **Derived for automation** (not CIS text): systemctl is-enabled: systemd-timesyncd.service; systemctl enable: systemd-timesyncd.service; systemctl start: systemd-timesyncd.service

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

systemd-timesyncd is a daemon that has been added for synchronizing the system clock across the network. It implements an SNTP client. In contrast to NTP implementations such as chrony or the NTP reference server this only implements a client side, and does not bother with the full NTP complexity, focusing only on querying time from one remote server and synchronizing the local clock to it. The daemon runs with minimal privileges, and has been hooked up with networkd to only operate when network connectivity is available. The daemon saves the current clock to disk every time a new NTP sync has been acquired, and uses this to possibly correct the system clock early at bootup, in order to accommodate for systems that lack an RTC such as the Raspberry Pi and embedded devices, and make sure that time monotonically progresses on these systems, even if it is not always correct. To make use of this daemon a new system user and group "systemd-timesync" needs to be created on installation of systemd.

**Note:** The systemd-timesyncd service specifically implements only SNTP. This minimalistic service will set the system clock for large offsets or slowly adjust it for smaller deltas. More complex use cases are not covered by systemd-timesyncd.

This recommendation only applies if timesyncd is in use on the system.

#### Rationale

Proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

Ensure that timesyncd is enabled and started Run the following commands:

```
# systemctl is-enabled systemd-timesyncd.service
```

This should return:

```
enabled
```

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

Run the following command to enable systemd-timesyncd

```
# systemctl enable systemd-timesyncd.service
```

edit the file /etc/systemd/timesyncd.conf and add/modify the following lines in accordance with local site policy

```
NTP=0.ubuntu.pool.ntp.org 1.ubuntu.pool.ntp.org 2.ubuntu.pool.ntp.org

FallbackNTP=ntp.ubuntu.com 3.ubuntu.pool.ntp.org

RootDistanceMaxSec=1
```

Run the following commands to start systemd-timesyncd.service

```
# systemctl start systemd-timesyncd.service
```

```
# timedatectl set-ntp true
```

**Notes:**

some versions of systemd have been compiled without systemd-timesycnd. On these distributions, chrony or NTP should be used instead of systemd-timesycnd.

Not all options are avalible on all versions of systemd-timesyncd

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-1-3"></a>

### 2.2.1.3 Ensure chrony is configured (Scored)

*PDF pages 143-144*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP) is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on `chrony` can be found at http://chrony.tuxfamily.org/. `chrony` can be configured to be a client and/or a server.

#### Rationale

If chrony is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

This recommendation only applies if chrony is in use on the system.

#### Audit

Run the following command and verify remote server is configured properly:

```
# grep -E "^(server|pool)" /etc/chrony.conf
server <remote-server>
```

Multiple servers may be configured. Run the following command and verify the first field for the `chronyd` process is `chrony`:

```
# ps -ef | grep chronyd
chrony     491     1  0 20:32 ?        00:00:00 /usr/sbin/chronyd
```

#### Remediation

Add or edit server or pool lines to `/etc/chrony.conf` as appropriate:

```
server <remote-server>
```

Configure `chrony` to run as the `chrony` user by configuring the appropriate startup script for your distribution. Startup scripts are typically stored in `/etc/init.d` or `/etc/systemd`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-1-4"></a>

### 2.2.1.4 Ensure ntp is configured (Scored)

*PDF pages 145-147*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# grep -E "^(server|pool)" /etc/ntp.conf
server <remote-server>
```

Multiple servers may be configured. Verify that `ntp` is configured to run as the `ntp` user by running one of the following commands as appropriate for your distribution and verifying output matches:

```
# grep "^OPTIONS" /etc/sysconfig/ntpd
OPTIONS="-u ntp:ntp"
# grep "^NTPD_OPTIONS" /etc/sysconfig/ntp
OPTIONS="-u ntp:ntp"
```

Additional options may be present.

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

Configure `ntp` to run as the `ntp` user by adding or editing one of the following files as appropriate for your distribution: `/etc/sysconfig/ntpd` :

```
OPTIONS="-u ntp:ntp"
```

`/etc/sysconfig/ntp` :

```
NTPD_OPTIONS="-u ntp:ntp"
```

`/etc/init.d/ntp`:

```
RUNASUSER=ntp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  |  |  |

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure X Window System is not installed (Scored)

*PDF pages 148-148*

#### Profile Applicability

  Level 1 - Server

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

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure Avahi Server is not enabled (Scored)

*PDF pages 149-150*

> **Derived for automation** (not CIS text): systemctl is-enabled: avahi-daemon; systemctl disable --now: avahi-daemon

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Automatic discovery of network services is not normally required for system functionality. It is recommended to disable the service to reduce the potential attack surface.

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
# systemctl --now disable avahi-daemon
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure CUPS is not enabled (Scored)

*PDF pages 151-152*

> **Derived for automation** (not CIS text): systemctl is-enabled: cups; systemctl disable --now: cups

#### Profile Applicability

  Level 1 - Server

  Level 2 - Workstation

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

Run one of the following commands to disable `cups` :

```
# systemctl --now disable cups
```

#### References

1. More detailed documentation on CUPS is available at the project homepage at http://www.cups.org.

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure DHCP Server is not enabled (Scored)

*PDF pages 153-154*

> **Derived for automation** (not CIS text): systemctl is-enabled: isc-dhcp-server isc-dhcp-server6; systemctl disable --now: isc-dhcp-server isc-dhcp-server6

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.

#### Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that this service be deleted to reduce the potential attack surface.

#### Audit

Run the following commands to verify `dhcpd` is not enabled:

```
# systemctl is-enabled isc-dhcp-server

disabled
```

```
# systemctl is-enabled isc-dhcp-server6

disabled
```

Verify results are not `enabled`.

#### Remediation

Run one of the following commands to disable `dhcpd`:

```
# systemctl --now disable isc-dhcp-server
```

```
# systemctl --now disable isc-dhcp-server6
```

#### References

1. More detailed documentation on DHCP is available at http://www.isc.org/software/dhcp.

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure LDAP server is not enabled (Scored)

*PDF pages 155-156*

> **Derived for automation** (not CIS text): systemctl is-enabled: slapd; systemctl disable --now: slapd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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

Run one of the following commands to disable `slapd`:

```
# systemctl --now disable slapd
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-7"></a>

### 2.2.7 Ensure NFS and RPC are not enabled (Scored)

*PDF pages 157-158*

> **Derived for automation** (not CIS text): systemctl is-enabled: nfs-server; systemctl disable --now: nfs-server rpcbind

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not export NFS shares or act as an NFS client, it is recommended that these services be disabled to reduce the remote attack surface.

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
# systemctl --now disable nfs-server

# systemctl --now disable rpcbind
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-8"></a>

### 2.2.8 Ensure DNS Server is not enabled (Scored)

*PDF pages 159-159*

> **Derived for automation** (not CIS text): systemctl is-enabled: bind9; systemctl disable --now: bind9

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `DNS server` is not enabled:

```
# systemctl is-enabled bind9

disabled
```

Verify result is not "enabled".

#### Remediation

Run the following commands to disable `DNS server`:

```
# systemctl --now disable bind9
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-9"></a>

### 2.2.9 Ensure FTP Server is not enabled (Scored)

*PDF pages 160-161*

> **Derived for automation** (not CIS text): systemctl is-enabled: vsftpd; systemctl disable --now: vsftpd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The File Transfer Protocol (FTP) provides networked computers with the ability to transfer files.

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended SFTP be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be deleted to reduce the potential attack surface.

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
# systemctl --now disable vsftpd
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

Additional FTP servers also exist and should be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-10"></a>

### 2.2.10 Ensure HTTP server is not enabled (Scored)

*PDF pages 162-163*

> **Derived for automation** (not CIS text): systemctl is-enabled: apache2; systemctl disable --now: apache2

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

HTTP or web servers provide the ability to host web site content.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `apache` is not enabled:

```
# systemctl is-enabled apache2

disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `apache`:

```
# systemctl --now disable apache2
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

Several httpd servers exist and can use other service names. `apache`, `apache2`, `lighttpd`, and `nginx` are example services that provide an HTTP server. These and other services should also be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-11"></a>

### 2.2.11 Ensure email services are not enabled (Scored)

*PDF pages 164-165*

> **Derived for automation** (not CIS text): systemctl is-enabled: dovecot; systemctl disable --now: dovecot

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`dovecot` is an open source mail submission and transport server for Linux based systems.

#### Rationale

Unless mail transport services are to be provided by this system, it is recommended that the service be disabled or deleted to reduce the potential attack surface.

#### Audit

Run one of the following commands to verify `dovecot` is not enabled:

```
# systemctl is-enabled dovecot

disabled
```

Verify result is not "enabled".

#### Remediation

Run one of the following commands to disable `dovecot` :

```
# systemctl --now disable dovecot
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

Several IMAP/POP3 servers exist and can use other service names. `dovecot`, `courier-imap` and `cyrus-imap` are example services that provide a mail server. These and other services should also be audited.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-12"></a>

### 2.2.12 Ensure Samba is not enabled (Scored)

*PDF pages 166-167*

> **Derived for automation** (not CIS text): systemctl is-enabled: smbd; systemctl disable --now: smbd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Server Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this service can be deleted to reduce the potential attack surface.

#### Audit

Run the following command to verify `Samba` is not enabled:

```
# systemctl is-enabled smbd

disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `Samba`:

```
# systemctl --now disable smbd
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-13"></a>

### 2.2.13 Ensure HTTP Proxy Server is not enabled (Scored)

*PDF pages 168-169*

> **Derived for automation** (not CIS text): systemctl is-enabled: squid; systemctl disable --now: squid

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# systemctl --now disable squid
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

On some distributions the squid service is known as `squid3`, not `squid`. Several HTTP proxy servers exist. These and other services should be checked.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-14"></a>

### 2.2.14 Ensure SNMP Server is not enabled (Scored)

*PDF pages 170-171*

> **Derived for automation** (not CIS text): systemctl is-enabled: snmpd; systemctl disable --now: snmpd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# systemctl --now disable snmpd
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-15"></a>

### 2.2.15 Ensure mail transfer agent is configured for local-only mode (Scored)

*PDF pages 172-173*

> **Derived for automation** (not CIS text): systemctl restart: postfix

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

#### Audit

Run the following command to verify that the MTA is not listening on any non-loopback address ( `127.0.0.1` or `::1` ) Nothing should be returned

```
#  ss -lntu | grep -E ':25\s' | grep -E -v '\s(127.0.0.1|::1):25\s'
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

This recommendation is designed around the postfix mail server, depending on your environment you may have an alternative MTA installed such as exim4. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-16"></a>

### 2.2.16 Ensure rsync service is not enabled (Scored)

*PDF pages 174-175*

> **Derived for automation** (not CIS text): systemctl is-enabled: rsync; systemctl disable --now: rsync

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `rsyncd` service can be used to synchronize files between systems over network links.

#### Rationale

The `rsyncd` service presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Run the following command to verify `rsyncd` is not enabled:

```
# systemctl is-enabled rsync

disabled
```

Verify result is not "enabled".

#### Remediation

Run the following command to disable `rsyncd`:

```
# systemctl --now disable rsync
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

On some distributions the rsync service is known as `rsync`, not `rsyncd`.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

<a id="rec-2-2-17"></a>

### 2.2.17 Ensure NIS Server is not enabled (Scored)

*PDF pages 176-177*

> **Derived for automation** (not CIS text): systemctl is-enabled: nis; systemctl disable --now: nis

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Network Information Service (NIS) (formally known as Yellow Pages) is a client-server directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be disabled and other, more secure services be used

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
# systemctl --now disable nis
```

**Notes:**

Additional methods of disabling a service exist. Consult your distribution documentation for appropriate methods.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  |  |  |

## 2.3 Service Clients

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

**Note**: This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-3-1"></a>

### 2.3.1 Ensure NIS Client is not installed (Scored)

*PDF pages 179-180*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Verify `nis` is not installed. Use the following command to provide the needed information:

```
dpkg -s nis
```

#### Remediation

Uninstall `nis`:

```
apt purge nis
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-3-2"></a>

### 2.3.2 Ensure rsh client is not installed (Scored)

*PDF pages 181-182*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `rsh` package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh` package removes the clients for `rsh` , `rcp` and `rlogin` .

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Verify `rsh` is not installed. Use the following command to provide the needed information:

```
dpkg -s rsh-client
```

#### Remediation

Uninstall `rsh`:

```
apt remove rsh-client
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.5 Use Multifactor Authentication For All Administrative Access<br>Use multi-factor authentication and encrypted channels for all administrative account access. |  |  |  |

<a id="rec-2-3-3"></a>

### 2.3.3 Ensure talk client is not installed (Scored)

*PDF pages 183-183*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `talk` software makes it possible for users to send and receive messages across systems through a terminal session. The `talk` client, which allows initialization of talk sessions, is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Verify `talk` is not installed. The following command may provide the needed information:

```
dpkg -s talk
```

#### Remediation

Uninstall `talk`:

```
apt remove talk
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner |  |  |  |

<a id="rec-2-3-4"></a>

### 2.3.4 Ensure telnet client is not installed (Scored)

*PDF pages 184-185*

> **Derived for automation** (not CIS text): packages query: telnet; packages remove: telnet

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `telnet` package contains the `telnet` client, which allows users to start connections to other systems via the telnet protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow an unauthorized user to steal credentials. The `ssh` package provides an encrypted session and stronger security and is included in most Linux distributions.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Verify `telnet` is not installed. Use the following command to provide the needed information:

```
# dpkg -s telnet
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

<a id="rec-2-3-5"></a>

### 2.3.5 Ensure LDAP client is not installed (Scored)

*PDF pages 186-187*

> **Derived for automation** (not CIS text): packages query: ldap-utils; packages remove: ldap-utils

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP client, it is recommended that the software be removed to reduce the potential attack surface.

#### Impact

Removing the LDAP client will prevent or inhibit using LDAP for authentication in your environment.

**Notes:**

The `openldap-clients` package can go by other names on some distributions. `openldap2-``client`, and `ldap-utils` are known alternative package names.

#### Audit

Verify that `ldap-utils` is not installed. Use the following command to provide the needed information:

```
# dpkg -s ldap-utils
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
