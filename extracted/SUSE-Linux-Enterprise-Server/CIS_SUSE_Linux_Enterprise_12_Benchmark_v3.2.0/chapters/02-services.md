# CIS SUSE Linux Enterprise 12 Benchmark v3.2.0

[Back to index](../README.md)

## 2 Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

## 2.1 inetd Services

inetd is a super-server daemon that provides internet services and passes connections to configured services. While not commonly used inetd and any unneeded inetd based services should be disabled if possible.

<a id="rec-2-1-1"></a>

### 2.1.1 Ensure xinetd is not installed (Automated)

*PDF pages 127-127*

> **Derived for automation** (not CIS text): packages query: xinetd; packages remove: xinetd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The eXtended InterNET Daemon ( `xinetd` ) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `xinetd` services required, it is recommended that the package be removed to reduce the attack surface are of the system.

**Note:** If an `xinetd` service or services are required, ensure that any `xinetd` service not required is stopped and disabled

#### Audit

Run the following command to verify `xinetd` is not installed:

```
# rpm -q xinetd

package xinetd is not installed
```

#### Remediation

Run the following command to remove `xinetd`:

```
# zypper remove xinetd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 2.2 Special Purpose Services

This section describes services that are installed on systems that specifically need to run these services. If any of these services are not required, it is recommended that the package be removed, or the service be stopped and masked to reduce the potential attack surface.

## 2.2.1 Time Synchronization

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured to synchronize their time using a service such as `chrony` or `timesyncd`.

**Note:**

- 

**- IF -** `ntp` or `systemd-timesyncd` are used, `chrony` should be removed and this section skipped.

- This recommendation only applies if `chrony` is in use on the system.

- **Only one** time synchronization method should be in use on the system.

<a id="rec-2-2-1-1"></a>

### 2.2.1.1 Ensure time synchronization is in use (Automated)

*PDF pages 130-131*

> **Derived for automation** (not CIS text): packages query: chrony; packages install: chrony; systemctl is-enabled: systemd-timesyncd; systemctl enable: systemd-timesyncd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

**Note:**

- On systems where host-based time synchronization is not available, verify that chrony is installed or systemd-timesyncd is enabled.

- On systems where host-based time synchronization is available consult your documentation and verify that host-based synchronization is in use.

- 

**- IF -** another method for time synchronization is being used, this section may be skipped.

#### Rationale

Time synchronization is important to support time sensitive security mechanisms like Kerberos and also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Audit

On systems where host based time synchronization is not available, verify `chrony` is installed OR `systemd-timesyncd` is enabled: **Note:** Only one time synchronization package should be installed and/or enabled. Run the following command to verify that `chrony` is installed:

```
# rpm -q chrony

chrony-<version>
```

**- OR -**

Run the following command to verify that `systemd-timesyncd` is enabled:

```
# systemctl is-enabled systemd-timesyncd
```

#### Remediation

On systems where host based time synchronization is not available, install `chrony` **- OR**

**-** enable `systemd-timesyncd`:

Run the following command to install `chrony`:

```
# zypper install chrony
```

**- OR -**

Run the following command to enable `systemd-timesyncd`

```
# systemctl enable systemd-timesyncd
```

**Note:** On systems where host-based time synchronization is available consult your virtualization software documentation and setup host-based synchronization.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-2-1-2"></a>

### 2.2.1.2 Ensure systemd-timesyncd is configured (Manual)

*PDF pages 132-134*

> **Derived for automation** (not CIS text): systemctl is-enabled: systemd-timesyncd.service; systemctl enable --now: systemd-timesyncd.service

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

systemd-timesyncd is a daemon that has been added for synchronizing the system clock across the network.

The systemd-timesyncd daemon:

- Implements an SNTP client.

- Only implements a client side `o` Does not bother with the full NTP complexity `o` Only on querys time from one remote server, synchronizing the local clock to it

- runs with minimal privileges

- saves the current clock to disk every time a new NTP sync has been acquired `o` Uses this to correct the system clock early at bootup `o` to make sure that time monotonically progresses on these systems, even if it is not always correct

- Requires a new system user and group "systemd-timesync" to be created on installation of systemd

- Hooked up with networkd to only operate when network connectivity is available

**Notes:**

- The `systemd-timesyncd` service specifically implements only SNTP. This minimalistic service will set the system clock for large offsets or slowly adjust it for smaller deltas. More complex use cases are not covered by `systemd-``timesyncd`.

- 

**- IF -** `chrony` or `ntp` are used, `systemd-timesyncd` should be removed and this section skipped.

- This recommendation only applies if `timesyncd` is in use on the system.

- **Only one** time synchronization method should be in use on the system.

#### Rationale

Proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

Ensure that timesyncd is enabled and started Run the following command to verify that `systemd-timesyncd` is enabled:

```
# systemctl is-enabled systemd-timesyncd.service

enabled
```

Review `/etc/systemd/timesyncd.conf` and ensure that the NTP servers, NTP FallbackNTP servers, and RootDistanceMaxSec listed are in accordance with local policy Run the following command:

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

Edit the file `/etc/systemd/timesyncd.conf` and add/modify the following lines:

```
NTP=0.suse.pool.ntp.org 1.suse.pool.ntp.org #Servers listed should be In Accordance With Local Policy

FallbackNTP=2.suse.pool.ntp.org 3.suse.pool.ntp.org #Servers listed should be In Accordance With Local Policy

RootDistanceMax=1 #should be In Accordance With Local Policy
```

Run the following commands to enable and start `systemd-timesyncd`:

```
# systemctl --now enable systemd-timesyncd.service

# timedatectl set-ntp true
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-2-1-3"></a>

### 2.2.1.3 Ensure chrony is configured (Automated)

*PDF pages 135-136*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP) and is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on `chrony` can be found at: http://chrony.tuxfamily.org/. `chrony` can be configured to be a client and/or a server.

#### Rationale

If chrony is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

**Note:**

- 

**- IF -** `ntp` or `systemd-timesyncd` are used, `chrony` should be removed and this section skipped.

- This recommendation only applies if `chrony` is in use on the system.

- **Only one** time synchronization method should be in use on the system.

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-2-1-4"></a>

### 2.2.1.4 Ensure ntp is configured (Automated)

*PDF pages 137-138*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`ntp` is a daemon which implements the Network Time Protocol (NTP). It is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on NTP can be found at http://www.ntp.org. `ntp` can be configured to be a client and/or a server.

**Note:**

- 

**- IF -** `ntp` or `systemd-timesyncd` are used, `chrony` should be removed and this section skipped.

- This recommendation only applies if `chrony` is in use on the system.

- **Only one** time synchronization method should be in use on the system.

#### Rationale

If ntp is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

Run the following command and verify output matches:

```
# grep "^restrict" /etc/ntp.conf

restrict -4 default kod limited nomodify notrap nopeer noquery
restrict -6 default kod limited nomodify notrap nopeer noquery
```

The `-4` in the first line is optional and options after `default` can appear in any order. Additional restriction lines may exist Run the following command and verify remote server is configured properly:

```
# grep -E "^(server|pool)" /etc/ntp.conf

server <remote-server>
```

Multiple servers may be configured. Run the following command and verify that '-u ntp:ntp' is included in NTPD_OPTIONS :

```
# grep "^NTPD_OPTIONS" /etc/sysconfig/ntp

NTPD_OPTIONS="-u ntp:ntp"
```

Additional options may be present.

#### Remediation

Add or edit restrict lines in `/etc/ntp.conf` to match the following:

```
restrict -4 default kod limited nomodify notrap nopeer noquery
restrict -6 default kod limited nomodify notrap nopeer noquery
```

Add or edit server or pool lines to `/etc/ntp.conf` as appropriate:

```
server <remote-server>
```

Add or edit the NTPD_OPTIONS in /etc/sysconfig/ntp to include '-u ntp:ntp':

```
NTPD_OPTIONS="-u ntp:ntp"
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure X11 Server components are not installed (Automated)

*PDF pages 139-139*

#### Profile Applicability

- Level 1 - Server

#### Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.

#### Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.

#### Impact

Many Linux systems run applications which require a Java runtime. Some Linux Java packages have a dependency on specific X Windows xorg-x11-fonts. One workaround to avoid this dependency is to use the "headless" Java packages for your specific Java runtime.

#### Audit

Run the following command to Verify X Windows Server is not installed.

```
# rpm -qa xorg-x11-server*
```

#### Remediation

Run the following command to remove the X Windows Server packages:

```
# zypper remove xorg-x11-server*
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure Avahi Server is not installed (Automated)

*PDF pages 140-140*

> **Derived for automation** (not CIS text): packages query: avahi-autoipd avahi; packages remove: avahi-autoipd avahi; systemctl stop: avahi-daemon.socket avahi-daemon.service

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

Avahi is a free zeroconf implementation, including a system for multicast DNS/DNS-SD service discovery. Avahi allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example, a user can plug a computer into a network and Avahi automatically finds printers to print to, files to look at and people to talk to, as well as network services running on the machine.

#### Rationale

Automatic discovery of network services is not normally required for system functionality. It is recommended to remove this package to reduce the potential attack surface.

#### Audit

Run one of the following command to verify `avahi-autoipd` and `avahi` are not installed:

```
# rpm -q avahi-autoipd avahi

package avahi-autoipd is not installed
package avahi is not installed
```

#### Remediation

Run the following commands to stop, mask and remove `avahi-autoipd` and `avahi`:

```
# systemctl stop avahi-daemon.socket avahi-daemon.service

# zypper remove avahi-autoipd avahi
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure CUPS is not installed (Automated)

*PDF pages 141-142*

> **Derived for automation** (not CIS text): packages query: cups; packages remove: cups

#### Profile Applicability

- Level 1 - Server

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be removed to reduce the potential attack surface.

**Note:** Removing CUPS will prevent printing from the system

#### Impact

Disabling CUPS will prevent printing from the system, a common task for workstation systems.

#### Audit

Run the following command to verify `cups` is not installed:

```
# rpm -q cups

package cups is not installed
```

#### Remediation

Run the following command to remove `cups`:

```
# zypper remove cups
```

#### References

1. More detailed documentation on CUPS is available at the project homepage at http://www.cups.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-5"></a>

### 2.2.5 Ensure DHCP Server is not installed (Automated)

*PDF pages 143-143*

> **Derived for automation** (not CIS text): packages query: dhcp; packages remove: dhcp

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.

#### Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that the dhcp package be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `dhcp` is not installed:

```
# rpm -q dhcp

package dhcp is not installed
```

#### Remediation

Run the following command to remove `dhcp`:

```
# zypper remove dhcp
```

#### References

1. dhcpd(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-6"></a>

### 2.2.6 Ensure LDAP server is not installed (Automated)

*PDF pages 144-144*

> **Derived for automation** (not CIS text): packages query: openldap2; packages remove: openldap2

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP server, it is recommended that the software be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `openldap-servers` is not installed:

```
# rpm -q openldap2

package openldap2 is not installed
```

#### Remediation

Run the following command to remove `openldap-servers`:

```
# zypper remove openldap2
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-7"></a>

### 2.2.7 Ensure nfs-utils is not installed or the nfs-server service is masked (Automated)

*PDF pages 145-146*

> **Derived for automation** (not CIS text): packages query: nfs-utils nfs-kernel-server; packages remove: nfs-utils nfs-kernel-server; systemctl is-enabled: nfs-server; systemctl mask --now: nfs-server

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not require network shares, it is recommended that the `nfs-utils` and `nfs-kernel-server` packages be removed to reduce the attack surface of the system.

**Note:** many of the `libvirt` packages used by Enterprise Linux virtualization are dependent on the `nfs-utils` package. If the `nfs-utils` or `nfs-kernel-server` packages are required as a dependency, the nfs-server service should be disabled and masked to reduce the attack surface of the system

#### Audit

Run the following command to verify `nfs-utils` and `nfs-kernel-server` are not installed:

```
# rpm -q nfs-utils nfs-kernel-server

package nfs-utils is not installed
package nfs-kernel-server is not installed
```

**- OR/IF -** the `nfs-utils` or `nfs-kernel-server` packages are required as a dependency

Run the following command to verify that the `nfs-server` service is masked:

```
# systemctl is-enabled nfs-server

masked
```

#### Remediation

Run the following commands to remove `nfs-utils` and `nfs-kernel-server`:

```
# zypper remove nfs-utils

# zypper remove nfs-kernel-server
```

**- OR/IF -** the `nfs-utils` or `nfs-kernel-server` packages are required as a dependency Run the following command to stop and mask the `nfs-server` service:

```
# systemctl --now mask nfs-server
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-8"></a>

### 2.2.8 Ensure rpcbind is not installed or the rpcbind services are masked (Automated)

*PDF pages 147-148*

> **Derived for automation** (not CIS text): packages query: rpcbind; packages remove: rpcbind; systemctl is-enabled: rpcbind rpcbind.socket; systemctl mask --now: rpcbind rpcbind.socket

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The rpcbind utility maps RPC services to the ports on which they listen. RPC processes notify rpcbind when they start, registering the ports they are listening on and the RPC program numbers they expect to serve. The client system then contacts rpcbind on the server with a particular RPC program number. The rpcbind service redirects the client to the proper port number so it can communicate with the requested service

Portmapper is an RPC service, which always listens on tcp and udp 111, and is used to map other RPC services (such as nfs, nlockmgr, quotad, mountd, etc.) to their corresponding port number on the server. When a remote host makes an RPC call to that server, it first consults with portmap to determine where the RPC server is listening.

#### Rationale

A small request (~82 bytes via UDP) sent to the Portmapper generates a large response (7x to 28x amplification), which makes it a suitable tool for DDoS attacks. If rpcbind is not required, it is recommended that the rpcbind package be removed to reduce the attack surface of the system.

**Note:** many of the `libvirt` packages used by Enterprise Linux virtualization, and the `nfs-utils` package used for The Network File System (NFS) are dependent on the `rpcbind` package. If the `rpcbind` is required as a dependency, the services `rpcbind.service` and `rpcbind.socket` should be stopped and masked to reduce the attack surface of the system.

#### Audit

Run the following command to verify `rpcbind` is not installed:

```
# rpm -q rpcbind

package rpcbind is not installed
```

**- OR/IF -** the `rpcbind` package is required as a dependency

Run the following commands to verify that the `rpcbind` is masked:

```
# systemctl is-enabled rpcbind

masked
```

Run the following command to verify that the `rpcbind.socket` is masked:

```
# systemctl is-enabled rpcbind.socket

masked
```

#### Remediation

Run the following command to remove `nfs-utils`:

```
# zypper remove rpcbind
```

**- OR/IF -** the `rpcbind` package is required as a dependency Run the following commands to stop and mask the `rpcbind` and `rpcbind.socket` services:

```
# systemctl --now mask rpcbind

# systemctl --now mask rpcbind.socket
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-9"></a>

### 2.2.9 Ensure DNS Server is not installed (Automated)

*PDF pages 149-149*

> **Derived for automation** (not CIS text): packages query: bind; packages remove: bind

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.

#### Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the package be removed to reduce the potential attack surface.

#### Audit

Run one of the following commands to verify `bind` is not installed:

```
# rpm -q bind

package bind is not installed
```

#### Remediation

Run the following command to remove `bind`:

```
# zypper remove bind
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-10"></a>

### 2.2.10 Ensure FTP Server is not installed (Automated)

*PDF pages 150-150*

> **Derived for automation** (not CIS text): packages query: vsftpd; packages remove: vsftpd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

FTP (File Transfer Protocol) is a traditional and widely used standard tool for transferring files between a server and clients over a network, especially where no authentication is necessary (permits anonymous users to connect to a server).

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended SFTP be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be removed to reduce the potential attack surface.

**Note:** Additional FTP servers also exist and should be removed if not required.

#### Audit

Run the following command to verify `vsftpd` is not installed:

```
# rpm -q vsftpd

package vsftpd is not installed
```

#### Remediation

Run the following command to remove `vsftpd`:

```
# zypper remove vsftpd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-11"></a>

### 2.2.11 Ensure HTTP server is not installed (Automated)

*PDF pages 151-151*

> **Derived for automation** (not CIS text): packages query: apache2; packages remove: apache2

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

HTTP or web servers provide the ability to host web site content.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be removed to reduce the potential attack surface.

**Note:**

- Several http servers exist. `apache`, `apache2`, `lighttpd`, and `nginx` are example packages that provide an HTTP server

- These and other packages should also be audited, and removed if not required

#### Audit

Run the following command to verify `apache2` is not installed:

```
# rpm -q apache2

package httpd is not installed
```

#### Remediation

Run the following command to remove `apache2`:

```
# zypper remove apache2
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-12"></a>

### 2.2.12 Ensure IMAP and POP3 server is not installed (Automated)

*PDF pages 152-152*

> **Derived for automation** (not CIS text): packages query: dovecot; packages remove: dovecot

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`dovecot` is an open source IMAP and POP3 server for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface.

**Note:**

- Several IMAP/POP3 servers exist and can use other service names. `courier-``imap` and `cyrus-imap` are example services that provide a mail server.

- These and other services should also be audited and the packages removed if not required.

#### Audit

Run the following command to verify `dovecot` is not installed:

```
# rpm -q dovecot

package dovecot is not installed
```

#### Remediation

Run the following command to remove `dovecot`:

```
# zypper remove dovecot
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-13"></a>

### 2.2.13 Ensure Samba is not installed (Automated)

*PDF pages 153-153*

> **Derived for automation** (not CIS text): packages query: samba; packages remove: samba

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Server Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.

#### Rationale

If there is no need to mount directories and file systems to Windows systems, then this package can be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `samba` is not installed:

```
# rpm -q samba

package samba is not installed
```

#### Remediation

Run the following command to remove `samba`:

```
# zypper remove samba
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-14"></a>

### 2.2.14 Ensure HTTP Proxy Server is not installed (Automated)

*PDF pages 154-154*

> **Derived for automation** (not CIS text): packages query: squid; packages remove: squid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

Unless a system is specifically set up to act as a proxy server, it is recommended that the squid package be removed to reduce the potential attack surface.

**Note:** Several HTTP proxy servers exist. These should be checked and removed unless required.

#### Audit

Run the following command to verify `squid` is not installed:

```
# rpm -q squid

package squid is not installed
```

#### Remediation

Run the following command to remove the `squid` package:

```
# zypper remove squid
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-15"></a>

### 2.2.15 Ensure net-snmp is not installed (Automated)

*PDF pages 155-156*

> **Derived for automation** (not CIS text): packages query: net-snmp; packages remove: net-snmp

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Simple Network Management Protocol (SNMP) is a widely used protocol for monitoring the health and welfare of network equipment, computer equipment and devices like UPSs.

- Net-SNMP is a suite of applications used to implement SNMPv1 (RFC 1157), SNMPv2 (RFCs 1901-1908), and SNMPv3 (RFCs 3411-3418) using both IPv4 and IPv6.

- Support for SNMPv2 classic (a.k.a. "SNMPv2 historic" - RFCs 1441-1452) was dropped with the 4.0 release of the UCD-snmp package.

- The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server can communicate using `SNMPv1`, which transmits data in the clear and does not require authentication to execute commands. `SNMPv3` replaces the simple/clear text password sharing used in `SNMPv2` with more securely encoded parameters. If the the SNMP service is not required, the `net-snmp` package should be removed to reduce the attack surface of the system.

**Note: - IF -** SNMP is required:

- The server should be configured for `SNMP v3` only. `User Authentication` and `Message Encryption` should be configured.

- 

**- IF -** `SNMP v2` is **absolutely** necessary, modify the community strings' values.

#### Audit

Run the following command to verify `net-snmp` is not installed:

```
# rpm -q net-snmp

package net-snmp is not installed
```

#### Remediation

Run the following command to remove `net-snmpd`:

```
# zypper remove net-snmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-16"></a>

### 2.2.16 Ensure mail transfer agent is configured for local-only mode (Automated)

*PDF pages 157-158*

> **Derived for automation** (not CIS text): systemctl restart: postfix

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

**Note:**

- This recommendation is designed around the postfix mail server.

- Depending on your environment you may have an alternative MTA installed such as sendmail. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### Audit

Run the following command to verify that the MTA is not listening on any non-loopback address ( `127.0.0.1` or `::1` )

```
#  ss -lntu | grep -E ':25\s' | grep -E -v '\s(127.0.0.1|\[?::1\]?):25\s'
```

Nothing should be returned.

#### Remediation

Edit `/etc/postfix/main.cf` and add the following line to the RECEIVING MAIL section. If the line already exists, change it to look like the line below:

```
inet_interfaces = loopback-only
```

Run the following command to restart `postfix`:

```
# systemctl restart postfix
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-17"></a>

### 2.2.17 Ensure rsync is not installed or the rsyncd service is masked (Automated)

*PDF pages 159-160*

> **Derived for automation** (not CIS text): packages query: rsync; packages remove: rsync; systemctl is-enabled: rsyncd; systemctl mask --now: rsyncd

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsyncd` service can be used to synchronize files between systems over network links.

#### Rationale

Unless required, the `rsync` package should be removed to reduce the attack surface area of the system.

The `rsyncd` service presents a security risk as it uses unencrypted protocols for communication.

**Note:** If a required dependency exists for the `rsync` package, but the `rsyncd` service is not required, the service should be masked.

#### Impact

There are packages that are dependent on the rsync package. If the rsync package is removed, these packages will be removed as well.

Before removing the rsync package, review any dependent packages to determine if they are required on the system. If a dependent package is required, mask the rsyncd service and leave the rsync package installed.

#### Audit

Run the following command to verify that `rsync` is not installed:

```
# rpm -q rsync

package rsync is not installed
```

**- OR -**

Run the following command to verify the `rsyncd` service is masked:

```
# systemctl is-enabled rsyncd

masked
```

#### Remediation

Run the following command to remove the `rsync` package:

```
# zypper remove rsync
```

**- OR -**

Run the following command to mask the `rsyncd` service:

```
# systemctl --now mask rsyncd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-18"></a>

### 2.2.18 Ensure NIS server is not installed (Automated)

*PDF pages 161-161*

> **Derived for automation** (not CIS text): packages query: ypserv; packages remove: ypserv

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `ypserv` package provides the Network Information Service (NIS). This service, formally known as Yellow Pages, is a client-server directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the `ypserv` package be removed, and if required a more secure services be used.

#### Audit

Run the following command to verify `ypserv` is not installed:

```
# rpm -q ypserv

package ypserv is not installed
```

#### Remediation

Run the following command to remove `ypserv`:

```
# zypper remove ypserv
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-19"></a>

### 2.2.19 Ensure telnet-server is not installed (Automated)

*PDF pages 162-162*

> **Derived for automation** (not CIS text): packages remove: telnet-server

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `telnet-server` package contains the `telnet` daemon, which accepts connections from users from other systems via the `telnet` protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow a user with access to sniff network traffic the ability to steal credentials. The `ssh` package provides an encrypted session and stronger security.

#### Audit

Run the following command to verify the `telnet` package is not installed:

```
rpm -q telnet-server

package telnet-server is not installed
```

#### Remediation

Run the following command to remove the telnet-server package:

```
# zypper remove telnet-server
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 2.3 Service Clients

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

**Note:** This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-3-1"></a>

### 2.3.1 Ensure NIS Client is not installed (Automated)

*PDF pages 164-165*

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

Run the following command to remove the `ypbind` package:

```
# zypper remove ypbind
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-3-2"></a>

### 2.3.2 Ensure rsh client is not installed (Automated)

*PDF pages 166-166*

> **Derived for automation** (not CIS text): packages query: rsh; packages remove: rsh

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `rsh` package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh` package removes the clients for `rsh` , `rcp` and `rlogin`.

#### Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.

#### Audit

Run the following command to verify that the `rsh` package is not installed:

```
# rpm -q rsh

package rsh is not installed
```

#### Remediation

Run the following command to remove the `rsh` package:

```
# zypper remove rsh
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-3-3"></a>

### 2.3.3 Ensure talk client is not installed (Automated)

*PDF pages 167-167*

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

Run the following command to verify that the `talk` package is not installed:

```
# rpm -q talk

package talk is not installed
```

#### Remediation

Run the following command to remove the `talk` package:

```
# zypper remove talk
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-3-4"></a>

### 2.3.4 Ensure telnet client is not installed (Automated)

*PDF pages 168-168*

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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-3-5"></a>

### 2.3.5 Ensure LDAP client is not installed (Automated)

*PDF pages 169-169*

> **Derived for automation** (not CIS text): packages query: openldap2-clients; packages remove: openldap2-clients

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

Run the following command to verify that the `openldap-clients` package is not installed:

```
# rpm -q openldap2-clients

package openldap2-clients is not installed
```

#### Remediation

Run the following command to remove the `openldap-clients` package:

```
# zypper remove openldap2-clients
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-4"></a>

### 2.4 Ensure nonessential services are removed or masked (Manual)

*PDF pages 170-171*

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

Review the output to ensure that all services listed are required on the system. If a listed service is not required, remove the package containing the service. If the package containing the service is required, stop and mask the service

#### Remediation

Run the following command to remove the package containing the service:

```
# zypper remove <package_name>
```

**- OR/IF -** required packages have a dependency: Run the following command to stop and mask the service:

```
# systemctl --now mask <service_name>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |
