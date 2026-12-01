# CIS Amazon Linux 2 STIG Benchmark v2.0.0

[Back to index](../README.md)

## 2 Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation. This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited. The actions in this section of the document provide guidance on some services which can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system. Additionally some services which should remain enabled but with secure configuration are covered as well as insecure service clients.

## 2.1 inetd Services

inetd is a super-server daemon that provides internet services and passes connections to configured services. While not commonly used inetd and any unneeded inetd based services should be disabled if possible.

<a id="rec-2-1-1"></a>

### 2.1.1 Ensure xinetd is not installed (Automated)

*PDF pages 255-256*

> **Derived for automation** (not CIS text): packages query: xinetd; packages remove: xinetd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The eXtended InterNET Daemon ( `xinetd` ) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no xinetd services required, it is recommended that the package be removed to reduce the attack surface are of the system.

Note: If an xinetd service or services are required, ensure that any xinetd service not required is stopped and disabled

#### Audit

Run the following command to verify `xinetd` is not installed:

```
# rpm -q xinetd

package xinetd is not installed
```

#### Remediation

Run the following command to remove `xinetd`:

```
# yum remove xinetd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 2.2 Special Purpose Services

This section describes services that are installed on systems that specifically need to run these services. If any of these services are not required, it is recommended that the package be removed, or the service be masked to reduce the potential attack surface.

## 2.2.1 Time Synchronization

It is recommended that physical systems and virtual guests lacking direct access to the physical host's clock be configured to synchronize their time using a service such as NTP or chrony.

<a id="rec-2-2-1-1"></a>

### 2.2.1.1 Ensure time synchronization is in use (Manual)

*PDF pages 259-260*

> **Derived for automation** (not CIS text): packages query: chrony ntp; packages install: chrony ntp

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

System time should be synchronized between all systems in an environment. This is typically done by establishing an authoritative time server or set of servers and having all systems synchronize their clocks to them.

**Note:**

 If another method for time synchronization is being used, this section may be skipped.  Only **one** time synchronization package should be installed

#### Rationale

Time synchronization is important to support time sensitive security mechanisms like Kerberos and also ensures log files have consistent time records across the enterprise, which aids in forensic investigations.

#### Audit

Run the following commands to verify that a time synchronization packages is installed:

```
# rpm -q chrony ntp

chrony-<version>

# rpm -q ntp

ntp-<version>
```

#### Remediation

Run **One** of the following commands to install chrony **or** NTP: To install chrony, run the following command:

```
# yum install chrony
```

**OR** To install ntp, run the following command:

```
# yum install ntp
```

Note: On systems where host based time synchronization is available consult your virtualization software documentation and setup host based synchronization.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

 On systems where host based time synchronization is not available, verify that chrony or NTP is installed.  On systems where host based time synchronization is available consult your documentation and verify that host based synchronization is in use.

<a id="rec-2-2-1-2"></a>

### 2.2.1.2 Ensure chrony is configured (Automated)

*PDF pages 261-262*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`chrony` is a daemon which implements the Network Time Protocol (NTP) and is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on `chrony` can be found at http://chrony.tuxfamily.org/. `chrony` can be configured to be a client and/or a server.

#### Rationale

If chrony is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

Note: This recommendation only applies if chrony is in use on the system.

#### Audit

IF chrony is installed on the system: Run the following command and verify remote server is configured properly:

```
# grep -E "^(server|pool)" /etc/chrony.conf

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
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-2-1-3"></a>

### 2.2.1.3 Ensure ntp is configured (Automated)

*PDF pages 263-265*

> **Derived for automation** (not CIS text): systemctl is-enabled: ntpd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`ntp` is a daemon which implements the Network Time Protocol (NTP). It is designed to synchronize system clocks across a variety of systems and use a source that is highly accurate. More information on NTP can be found at http://www.ntp.org. `ntp` can be configured to be a client and/or a server.

Note: This recommendation only applies if ntp is in use on the system.

#### Rationale

If ntp is in use on the system proper configuration is vital to ensuring time synchronization is working properly.

#### Audit

IF NTP is installed on the system: Run the following command and verify ntpd is enabled:

```
# systemctl is-enabled ntpd

enabled
```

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

Multiple servers may be configured Run the following commands and verify that ' `-u ntp:ntp` ' is included in `OPTIONS` OR `ExecStart` as listed:

```
# grep "^OPTIONS" /etc/sysconfig/ntpd

OPTIONS="-u ntp:ntp"
```

OR

```
# grep "^ExecStart" /usr/lib/systemd/system/ntpd.service

ExecStart=/usr/sbin/ntpd -u ntp:ntp $OPTIONS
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

Add or edit the `OPTIONS` in `/etc/sysconfig/ntpd` to include '`-u ntp:ntp`':

```
OPTIONS="-u ntp:ntp"
```

Reload the systemd daemon:

```
systemctl daemon-reload
```

Enable and start the ntp service:

```
systemctl --now enable ntpd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

<a id="rec-2-2-1-4"></a>

### 2.2.1.4 Ensure internal information system clocks are synchronizing (Automated)

*PDF pages 266-269*

> **Derived for automation** (not CIS text): systemctl restart: ntpd chronyd.service; systemctl start: ntpd chronyd.service; STIG RHEL-07-040500

#### Profile Applicability

  STIG

#### Description

The Linux operating system must, for networked systems, synchronize clocks with a server that is synchronized to one of the redundant United States Naval Observatory (USNO) time servers, a time server designated for the appropriate DoD network (NIPRNet/SIPRNet), and/or the Global Positioning System (GPS)

#### Rationale

Inaccurate time stamps make it more difficult to correlate events and can lead to an inaccurate analysis. Determining the correct time a particular event occurred on a system is critical when conducting forensic analysis and investigating system events. Sources outside the configured acceptable allowance (drift) may be inaccurate.

Synchronizing internal information system clocks provides uniformity of time stamps for information systems with multiple system clocks and systems connected over a network.

Organizations should consider endpoints that may not have regular access to the authoritative time server (e.g., mobile, teleworking, and tactical endpoints).

Satisfies: SRG-OS-000355-GPOS-00143, SRG-OS-000356-GPOS-00144

#### Audit

Check to see if NTP is running in continuous mode:

```
# ps -ef | grep ntp
```

If NTP is not running, check to see if "chronyd" is running in continuous mode:

```
# ps -ef | grep chronyd
```

If NTP or "chronyd" is not running, this is a finding. If the NTP process is found, then check the "ntp.conf" file for the "maxpoll" option setting:

```
# grep maxpoll /etc/ntp.conf

server 0.rhel.pool.ntp.org iburst maxpoll 10
```

If the option is set to "17" or is not set, this is a finding. If the file does not exist, check the "/etc/cron.daily" subdirectory for a crontab file controlling the execution of the "ntpd -q" command.

```
# grep -i "ntpd -q" /etc/cron.daily/*
# ls -al /etc/cron.* | grep ntp

ntp
```

If a crontab file does not exist in the "/etc/cron.daily" that executes the "ntpd -q" command, this is a finding. If the "chronyd" process is found, then check the "chrony.conf" file for the "maxpoll" option setting:

```
# grep maxpoll /etc/chrony.conf

server 0.rhel.pool.ntp.org iburst maxpoll 10
```

If the option is not set or the line is commented out, this is a finding

#### Remediation

Edit the "/etc/ntp.conf" or "/etc/chrony.conf" file and add or update an entry to define "maxpoll" to "10" as follows:

```
server 0.rhel.pool.ntp.org iburst maxpoll 10
```

If NTP was running and "maxpoll" was updated, the NTP service must be restarted:

```
# systemctl restart ntpd
```

If NTP was not running, it must be started:

```
# systemctl start ntpd
```

If "chronyd" was running and "maxpoll" was updated, the service must be restarted:

```
# systemctl restart chronyd.service
```

If "chronyd" was not running, it must be started:

```
# systemctl start chronyd.service
```

#### References

1. CCI-001891: The information system compares internal information system clocks on an organization-defined frequency with an organization-defined authoritative time source

2. NIST SP 800-53 Revision 4 :: AU-8 (1) (a)

3. CCI-002046: The information system synchronizes the internal system clocks to the authoritative time source when the time difference is greater than the organization-defined time period

4. NIST SP 800-53 Revision 4 :: AU-8 (1) (b)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.4 Standardize Time Synchronization<br>Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported. |  | ● | ● |
| v7 | 6.1 Utilize Three Synchronized Time Sources<br>Use at least three synchronized time sources from which all servers and network devices retrieve time information on a regular basis so that timestamps in logs are consistent. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204603
Rule ID: SV-204603r603261_rule
STIG ID: RHEL-07-040500
Severity: CAT II
```

<a id="rec-2-2-2"></a>

### 2.2.2 Ensure X11 Server components are not installed (Automated)

*PDF pages 270-271*

> **Derived for automation** (not CIS text): STIG RHEL-07-040730

#### Profile Applicability

  Level 1 - Server

  STIG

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
# yum remove xorg-x11-server*
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204624
Rule ID: SV-204624r646847_rule
STIG ID: RHEL-07-040730
Severity: CAT II
```

<a id="rec-2-2-3"></a>

### 2.2.3 Ensure Avahi Server is not installed (Automated)

*PDF pages 272-273*

> **Derived for automation** (not CIS text): packages query: avahi-autoipd avahi; packages remove: avahi-autoipd avahi; systemctl stop: avahi-daemon.socket avahi-daemon.service

#### Profile Applicability

  Level 1 - Server

  Level 2 - Workstation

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
# yum remove avahi-autoipd avahi
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-4"></a>

### 2.2.4 Ensure CUPS is not installed (Automated)

*PDF pages 274-275*

> **Derived for automation** (not CIS text): packages query: cups; packages remove: cups

#### Profile Applicability

  Level 1 - Server

#### Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.

#### Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be removed to reduce the potential attack surface.

Note: Removing CUPS will prevent printing from the system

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
# yum remove cups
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

*PDF pages 276-277*

> **Derived for automation** (not CIS text): packages query: dhcp; packages remove: dhcp

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# yum remove dhcp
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

*PDF pages 278-279*

> **Derived for automation** (not CIS text): packages query: openldap-servers; packages remove: openldap-servers

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.

#### Rationale

If the system will not need to act as an LDAP server, it is recommended that the software be removed to reduce the potential attack surface.

#### Audit

Run the following command to verify `openldap-servers` is not installed:

```
# rpm -q openldap-servers

package openldap-servers is not installed
```

#### Remediation

Run the following command to remove `openldap-servers`:

```
# yum remove openldap-servers
```

#### References

1. For more detailed documentation on OpenLDAP, go to the project homepage at http://www.openldap.org.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-7"></a>

### 2.2.7 Ensure DNS Server is not installed (Automated)

*PDF pages 280-281*

> **Derived for automation** (not CIS text): packages query: bind; packages remove: bind

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# yum remove bind
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-8"></a>

### 2.2.8 Ensure FTP Server is not installed (Automated)

*PDF pages 282-283*

> **Derived for automation** (not CIS text): packages query: vsftpd; packages remove: vsftpd; STIG RHEL-07-040690

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

#### Description

FTP (File Transfer Protocol) is a traditional and widely used standard tool for transferring files between a server and clients over a network, especially where no authentication is necessary (permits anonymous users to connect to a server).

#### Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended SFTP be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be removed to reduce the potential attack surface.

Note: Additional FTP servers also exist and should be removed if not required.

#### Audit

Run the following command to verify `vsftpd` is not installed:

```
# rpm -q vsftpd

package vsftpd is not installed
```

#### Remediation

Run the following command to remove `vsftpd`:

```
# yum remove vsftpd
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204620
Rule ID: SV-204620r603261_rule
STIG ID: RHEL-07-040690
Severity: CAT I
```

<a id="rec-2-2-9"></a>

### 2.2.9 Ensure HTTP server is not installed (Automated)

*PDF pages 284-285*

> **Derived for automation** (not CIS text): packages query: httpd; packages remove: httpd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

HTTP or web servers provide the ability to host web site content.

#### Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be removed to reduce the potential attack surface.

Notes:

 Several http servers exist. `apache`, `apache2`, `lighttpd`, and `nginx` are example packages that provide an HTTP server.  These and other packages should also be audited, and removed if not required.

#### Audit

Run the following command to verify `httpd` is not installed:

```
# rpm -q httpd

package httpd is not installed
```

#### Remediation

Run the following command to remove `httpd`:

```
# yum remove httpd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-10"></a>

### 2.2.10 Ensure IMAP and POP3 server is not installed (Automated)

*PDF pages 286-287*

> **Derived for automation** (not CIS text): packages query: dovecot; packages remove: dovecot

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

`dovecot` is an open source IMAP and POP3 server for Linux based systems.

#### Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface.

Notes:

 Several IMAP/POP3 servers exist and can use other service names. `courier-imap` and `cyrus-imap` are example services that provide a mail server.  These and other services should also be audited and the packages removed if not required.

#### Audit

Run the following command to verify `dovecot` is not installed:

```
# rpm -q dovecot

package dovecot is not installed
```

#### Remediation

Run the following command to remove `dovecot`:

```
# yum remove dovecot
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-11"></a>

### 2.2.11 Ensure Samba is not installed (Automated)

*PDF pages 288-289*

> **Derived for automation** (not CIS text): packages query: samba; packages remove: samba

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# yum remove samba
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-12"></a>

### 2.2.12 Ensure HTTP Proxy Server is not installed (Automated)

*PDF pages 290-291*

> **Derived for automation** (not CIS text): packages query: squid; packages remove: squid

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Squid is a standard proxy server used in many distributions and environments.

#### Rationale

Unless a system is specifically set up to act as a proxy server, it is recommended that the squid package be removed to reduce the potential attack surface.

Note: Several HTTP proxy servers exist. These should be checked and removed unless required.

#### Audit

Run the following command to verify `squid` is not installed:

```
# rpm -q squid

package squid is not installed
```

#### Remediation

Run the following command to remove the `squid` package:

```
# yum remove squid
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-13"></a>

### 2.2.13 Ensure net-snmp is not installed (Automated)

*PDF pages 292-293*

> **Derived for automation** (not CIS text): packages query: net-snmp; packages remove: net-snmp

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Simple Network Management Protocol (SNMP) is a widely used protocol for monitoring the health and welfare of network equipment, computer equipment and devices like UPSs.

Net-SNMP is a suite of applications used to implement SNMPv1 (RFC 1157), SNMPv2 (RFCs 1901-1908), and SNMPv3 (RFCs 3411-3418) using both IPv4 and IPv6.

Support for SNMPv2 classic (a.k.a. "SNMPv2 historic" - RFCs 1441-1452) was dropped with the 4.0 release of the UCD-snmp package.

The Simple Network Management Protocol (SNMP) server is used to listen for SNMP commands from an SNMP management system, execute the commands or collect the information and then send results back to the requesting system.

#### Rationale

The SNMP server can communicate using `SNMPv1`, which transmits data in the clear and does not require authentication to execute commands. `SNMPv3` replaces the simple/clear text password sharing used in `SNMPv2` with more securely encoded parameters. If the the SNMP service is not required, the `net-snmp` package should be removed to reduce the attack surface of the system.

Note: If SNMP is required:

 The server should be configured for `SNMP v3` only. `User Authentication` and `Message` `Encryption` should be configured.  If `SNMP v2` is **absolutely** necessary, modify the community strings' values.

#### Audit

Run the following command to verify `net-snmp` is not installed:

```
# rpm -q net-snmp
```

```
package net-snmp is not installed
```

#### Remediation

Run the following command to remove `net-snmpd`:

```
# yum remove net-snmp
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-14"></a>

### 2.2.14 Ensure NIS server is not installed (Automated)

*PDF pages 294-295*

> **Derived for automation** (not CIS text): packages query: ypserv; packages remove: ypserv; STIG RHEL-07-020010

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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
# yum remove ypserv
```

#### References

1. CCI: CCI-000381: The organization configures the information system to provide only essential capabilities.

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

4. NIST SP 800-53 Revision 4 :: CM-7 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204443
Rule ID: SV-204443r603261_rule
STIG ID: RHEL-07-020010
Severity: CAT I
```

<a id="rec-2-2-15"></a>

### 2.2.15 Ensure telnet-server is not installed (Automated)

*PDF pages 296-297*

> **Derived for automation** (not CIS text): packages remove: telnet-server

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `telnet-server` package contains the `telnet` daemon, which accepts connections from users from other systems via the `telnet` protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow a user with access to sniff network traffic the ability to steal credentials. The `ssh` package provides an encrypted session and stronger security.

#### Audit

Run the following command to verify the `telnet-server` package is not installed:

```
rpm -q telnet-server

package telnet-server is not installed
```

#### Remediation

Run the following command to remove the telnet-server package:

```
# yum remove telnet-server
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-16"></a>

### 2.2.16 Ensure mail transfer agent is configured for local-only mode (Automated)

*PDF pages 298-299*

> **Derived for automation** (not CIS text): systemctl restart: postfix

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

Mail Transfer Agents (MTA), such as sendmail and Postfix, are used to listen for incoming mail and transfer the messages to the appropriate user or mail server. If the system is not intended to be a mail server, it is recommended that the MTA be configured to only process local mail.

#### Rationale

The software for all Mail Transfer Agents is complex and most have a long history of security issues. While it is important to ensure that the system can process local mail messages, it is not necessary to have the MTA's daemon listening on a port unless the server is intended to be a mail server that receives and processes mail from other systems.

Notes:

 This recommendation is designed around the postfix mail server.  Depending on your environment you may have an alternative MTA installed such as sendmail. If this is the case consult the documentation for your installed MTA to configure the recommended state.

#### Audit

Run the following command to verify that the MTA is not listening on any non-loopback address ( `127.0.0.1` or `::1` ) Nothing should be returned

```
#  ss -lntu | grep -E ':25\s' | grep -E -v '\s(127.0.0.1|\[?::1\]?):25\s'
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

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-17"></a>

### 2.2.17 Ensure nfs-utils is not installed or the nfs-server service is masked (Automated)

*PDF pages 300-301*

> **Derived for automation** (not CIS text): packages query: nfs-utils; packages remove: nfs-utils; systemctl is-enabled: nfs-server; systemctl mask --now: nfs-server

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.

#### Rationale

If the system does not require network shares, it is recommended that the nfs-utils package be removed to reduce the attack surface of the system.

#### Audit

Run the following command to verify `nfs-utils` is not installed:

```
# rpm -q nfs-utils

package nfs-utils is not installed
```

OR If the nfs-package is required as a dependency, run the following command to verify that the `nfs-server` service is masked:

```
# systemctl is-enabled nfs-server

masked
```

#### Remediation

Run the following command to remove `nfs-utils`:

```
# yum remove nfs-utils
```

OR If the nfs-package is required as a dependency, run the following command to stop and mask the `nfs-server` service:

```
# systemctl --now mask nfs-server
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

many of the libvirt packages used by Enterprise Linux virtualization are dependent on the nfs-utils package. If the nfs-package is required as a dependency, the nfs-server should be disabled and masked to reduce the attack surface of the system.

<a id="rec-2-2-18"></a>

### 2.2.18 Ensure rpcbind is not installed or the rpcbind services are masked (Automated)

*PDF pages 302-304*

> **Derived for automation** (not CIS text): packages query: rpcbind; packages remove: rpcbind; systemctl is-enabled: rpcbind rpcbind.socket; systemctl mask --now: rpcbind rpcbind.socket

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The rpcbind utility maps RPC services to the ports on which they listen. RPC processes notify rpcbind when they start, registering the ports they are listening on and the RPC program numbers they expect to serve. The client system then contacts rpcbind on the server with a particular RPC program number. The rpcbind service redirects the client to the proper port number so it can communicate with the requested service

Portmapper is an RPC service, which always listens on tcp and udp 111, and is used to map other RPC services (such as nfs, nlockmgr, quotad, mountd, etc.) to their corresponding port number on the server. When a remote host makes an RPC call to that server, it first consults with portmap to determine where the RPC server is listening.

#### Rationale

A small request (~82 bytes via UDP) sent to the Portmapper generates a large response (7x to 28x amplification), which makes it a suitable tool for DDoS attacks. If rpcbind is not required, it is recommended that the rpcbind package be removed to reduce the attack surface of the system.

#### Audit

Run the following command to verify `rpcbind` is not installed:

```
# rpm -q rpcbind

package rpcbind is not installed
```

OR If the `rpcbind` package is required as a dependency, run the following commands to verify that the `rpcbind` and `rpcbind.socket` services are masked:

```
# systemctl is-enabled rpcbind

masked
# systemctl is-enabled rpcbind.socket

masked
```

#### Remediation

Run the following command to remove `nfs-utils`:

```
# yum remove rpcbind
```

OR If the `rpcbind` package is required as a dependency, run the following commands to stop and mask the `rpcbind` and `rpcbind.socket` services:

```
# systemctl --now mask rpcbind
# systemctl --now mask rpcbind.socket
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Many of the libvirt packages used by Enterprise Linux virtualization, and the nfs-utils package used for The Network File System (NFS), are dependent on the rpcbind package. If the rpcbind is required as a dependency, the services rpcbind.service and rpcbind.socket should be stopped and masked to reduce the attack surface of the system.

<a id="rec-2-2-19"></a>

### 2.2.19 Ensure rsync is not installed or the rsyncd service is masked (Automated)

*PDF pages 305-306*

> **Derived for automation** (not CIS text): packages query: rsync; packages remove: rsync; systemctl is-enabled: rsyncd; systemctl mask --now: rsyncd

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

#### Description

The `rsyncd` service can be used to synchronize files between systems over network links.

#### Rationale

Unless required, the `rsync` package should be removed to reduce the attack surface area of the system.

The `rsyncd` service presents a security risk as it uses unencrypted protocols for communication.

Note: If a required dependency exists for the `rsync` package, but the `rsyncd` service is not required, the service should be masked.

#### Impact

There are packages that are dependent on the rsync package. If the rsync package is removed, these packages will be removed as well.

Before removing the rsync package, review any dependent packages to determine if they are required on the system. If a dependent package is required, mask the rsyncd service and leave the rsync package installed.

#### Audit

Run the following command to verify that `rsync` is not installed:

```
# rpm -q rsync

package rsync is not installed
```

OR Run the following command to verify the `rsyncd` service is masked:

```
# systemctl is-enabled rsyncd

masked
```

#### Remediation

Run the following command to remove the `rsync` package:

```
# yum remove rsync
```

OR Run the following command to mask the `rsyncd` service:

```
# systemctl --now mask rsyncd
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-2-2-20"></a>

### 2.2.20 Ensure the rsh package has been removed (Automated)

*PDF pages 307-308*

> **Derived for automation** (not CIS text): packages remove: rsh-server; STIG RHEL-07-020000

#### Profile Applicability

  STIG

#### Description

The operating system must not have the rsh-server package installed.

#### Rationale

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Operating systems are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

The rsh-server service provides an unencrypted remote access service that does not provide for the confidentiality and integrity of user passwords or the remote session and has very weak authentication.

If a privileged user were to log on using this service, the privileged user password could be compromised.

#### Audit

Check to see if the `rsh-server` package is installed with the following command:

```
# yum list installed rsh-server
```

If the `rsh-server` package is installed, refer to the remediation procedure below.

#### Remediation

Configure the operating system to disable non-essential capabilities by removing the `rsh-``server` package from the system with the following command:

```
# yum remove rsh-server
```

#### References

1. CCI: CCI-000381: The organization configures the information system to provide only essential capabilities.

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

4. NIST SP 800-53 Revision 4 :: CM-7 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204442
Rule ID: SV-204442r603261_rule
STIG ID: RHEL-07-020000
Severity: CAT I
```

<a id="rec-2-2-21"></a>

### 2.2.21 Ensure the TFTP server has not been installed (Automated)

*PDF pages 309-310*

> **Derived for automation** (not CIS text): packages remove: tftp-server; STIG RHEL-07-040700

#### Profile Applicability

  STIG

#### Description

The operating system must not have the Trivial File Transfer Protocol (TFTP) server package installed if not required for operational support.

#### Rationale

If TFTP is required for operational support (such as the transmission of router configurations) its use must be documented with the Information System Security Officer (ISSO), restricted to only authorized personnel, and have access control rules established.

#### Audit

Verify a TFTP server has not been installed on the system. Check to see if a TFTP server has been installed with the following command:

```
# yum list installed tftp-server
tftp-server-0.49-9.el7.x86_64.rpm
```

If TFTP is installed and the requirement for TFTP is not documented with the Authorizing Official, refer to the remediation procedure below.

#### Remediation

Remove the TFTP package from the system with the following command:

```
# yum remove tftp-server
```

#### References

1. CCI-000318: The organization audits and reviews activities associated with configuration controlled changes to the system

2. NIST SP 800-53 :: CM-3 e

3. NIST SP 800-53A :: CM-3.1 (v)

4. NIST SP 800-53 Revision 4 :: CM-3 f

5. CCI-000368: The organization documents any deviations from the established configuration settings for organization-defined information system components based on organization-defined operational requirements

6. NIST SP 800-53 :: CM-6 c

7. NIST SP 800-53A :: CM-6.1 (v)

8. NIST SP 800-53 Revision 4 :: CM-6 c

9. CCI-001812: The information system prohibits user installation of software without explicit privileged status

10. NIST SP 800-53 Revision 4 :: CM-11 (2)

11. CCI-001813: The information system enforces access restrictions.

12. NIST SP 800-53 Revision 4 :: CM-5 (1)

13. CCI-001814: The Information system supports auditing of the enforcement actions.

14. NIST SP 800-53 Revision 4 :: CM-5 (1)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204621
Rule ID: SV-204621r603261_rule
STIG ID: RHEL-07-040700
Severity: CAT I
```

<a id="rec-2-2-22"></a>

### 2.2.22 Ensure TFTP daemon is configured to operate in secure mode (Automated)

*PDF pages 311-312*

> **Derived for automation** (not CIS text): STIG RHEL-07-040720

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that if the Trivial File Transfer Protocol (TFTP) server is required, the TFTP daemon is configured to operate in secure mode.

#### Rationale

Restricting TFTP to a specific directory prevents remote users from copying, transferring, or overwriting system files.

#### Audit

Verify the TFTP daemon is configured to operate in secure mode. Check to see if a TFTP server has been installed with the following commands:

```
# yum list installed tftp-server

tftp-server.x86_64 x.x-x.el7 rhel-7-server-rpms
```

If a TFTP server is not installed, this is Not Applicable. If a TFTP server is installed, check for the server arguments with the following command:

```
# grep server_args /etc/xinetd.d/tftp

server_args = -s /var/lib/tftpboot
```

If the `server_args` line does not have a `-s` option and a subdirectory is not assigned, refer to the remediation procedure below.

#### Remediation

Configure the TFTP daemon to operate in secure mode by adding the following line to `/etc/xinetd.d/tftp` (or modify the line to have the required value): Example: vim /etc/xinetd.d/tftp Add this line.

```
server_args = -s /var/lib/tftpboot
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204623
Rule ID: SV-204623r603261_rule
STIG ID: RHEL-07-040720
Severity: CAT II
```

<a id="rec-2-2-23"></a>

### 2.2.23 Ensure default SNMP community strings don't exist (Automated)

*PDF pages 313-314*

> **Derived for automation** (not CIS text): STIG RHEL-07-040800

#### Profile Applicability

  STIG

#### Description

SNMP community strings must be changed from the default values.

#### Rationale

Whether active or not, default Simple Network Management Protocol (SNMP) community strings must be changed to maintain security. If the service is running with the default authenticators, anyone can gather data about the system and the network and use the information to potentially compromise the integrity of the system or network(s). It is highly recommended that SNMP version 3 user authentication and message encryption be used in place of the version 2 community strings.

#### Audit

Verify that a system using SNMP is not using default community strings. Check to see if the `/etc/snmp/snmpd.conf` file exists with the following command:

```
# ls -al /etc/snmp/snmpd.conf
-rw------- 1 root root 52640 Mar 12 11:08 snmpd.conf
```

If the file does not exist, this is Not Applicable. If the file does exist, check for the default community strings with the following commands:

```
# grep public /etc/snmp/snmpd.conf
# grep private /etc/snmp/snmpd.conf
```

If either of these commands returns any output, refer to the remediation procedure below.

#### Remediation

If the `/etc/snmp/snmpd.conf` file exists, modify any lines that contain a community string value of `public` or `private` to another string value.

```
Example: vim /etc/snmp/snmpd.conf
```

Example of changing the `public` and `private` string value:

```
snmp-server community nEV8rM1ndthi$ RO
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204627
Rule ID: SV-204627r603261_rule
STIG ID: RHEL-07-040800
Severity: CAT I
```

<a id="rec-2-2-24"></a>

### 2.2.24 Ensure NFS is configured to use RPCSEC_GSS (Automated)

*PDF pages 315-316*

> **Derived for automation** (not CIS text): STIG RHEL-07-040750

#### Profile Applicability

  STIG

#### Description

The operating system must be configured so that the Network File System (NFS) is configured to use RPCSEC_GSS.

#### Rationale

When an NFS server is configured to use RPCSEC_SYS, a selected userid and groupid are used to handle requests from the remote user. The userid and groupid could mistakenly or maliciously be set incorrectly. The RPCSEC_GSS method of authentication uses certificates on the server and client systems to more securely authenticate the remote mount request.

#### Audit

Verify `AUTH_GSS` is being used to authenticate NFS mounts. To check if the system is importing an NFS file system, look for any entries in the `/etc/fstab` file that have a file system type of `nfs` with the following command:

```
# cat /etc/fstab | grep nfs

192.168.21.5:/mnt/export /data1 nfs4 rw,sync ,soft,sec=krb5:krb5i:krb5p
```

If the system is mounting file systems via NFS and has the sec option without the `krb5:krb5i:krb5p` settings, the `sec` option has the `sys` setting, or the `sec` option is missing, refer to the remediation procedure below.

#### Remediation

Update the `/etc/fstab` file so the option `sec` is defined for each NFS mounted file system and the `sec` option does not have the `sys` setting. Example: `vim /etc/fstab` Ensure the `sec` option is defined as `krb5:krb5i:krb5p`.

```
192.168.21.5:/mnt/export /data1 nfs4 rw,sync ,soft,sec=krb5:krb5i:krb5p
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204626
Rule ID: SV-204626r603261_rule
STIG ID: RHEL-07-040750
Severity: CAT II
```

<a id="rec-2-2-25"></a>

### 2.2.25 Ensure unrestricted mail relaying is prevented (Automated)

*PDF pages 317-318*

> **Derived for automation** (not CIS text): STIG RHEL-07-040680

#### Profile Applicability

  STIG

#### Description

The operating system must be configured to prevent unrestricted mail relaying.

#### Rationale

If unrestricted mail relaying is permitted, unauthorized senders could use this host as a mail relay for the purpose of sending spam or other unauthorized activity.

#### Audit

Verify the system is configured to prevent unrestricted mail relaying. Determine if `postfix` is installed with the following commands:

```
# yum list installed postfix
postfix-2.6.6-6.el7.x86_64.rpm
```

If `postfix` is not installed, this is Not Applicable. If `postfix` is installed, determine if it is configured to reject connections from unknown or untrusted networks with the following command:

```
# postconf -n smtpd_client_restrictions
smtpd_client_restrictions = permit_mynetworks, reject
```

If the `smtpd_client_restrictions` parameter contains any entries other than `permit_mynetworks` and `reject`, refer to the remediation procedure below.

#### Remediation

If `postfix` is installed, modify the `/etc/postfix/main.cf` file to restrict client connections to the local network with the following command:

```
Example: vim /etc/postfix/main.cf
```

Add this line:

```
# postconf -e 'smtpd_client_restrictions = permit_mynetworks,reject'
```

#### References

1. CCI-000366: The organization implements the security configuration settings

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. NIST SP 800-53 Revision 4 :: CM-6 b

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204619
Rule ID: SV-204619r603261_rule
STIG ID: RHEL-07-040680
Severity: CAT II
```

<a id="rec-2-2-26"></a>

### 2.2.26 Ensure ldap_tls_cacert is set for LDAP. (Automated)

*PDF pages 319-320*

> **Derived for automation** (not CIS text): systemctl status: sssd.service; STIG RHEL-07-040200

#### Profile Applicability

  STIG

#### Description

The operating system must implement cryptography to protect the integrity of Lightweight Directory Access Protocol (LDAP) communications is set for ldap_tls_cacert.

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the key used to generate the hash.

#### Audit

If LDAP is not being utilized, this requirement is Not Applicable. Verify the operating system implements cryptography to protect the integrity of remote LDAP access sessions. To determine if LDAP is being used for authentication, use the following command:

```
# systemctl status sssd.service
sssd.service - System Security Services Daemon
Loaded: loaded (/usr/lib/systemd/system/sssd.service; enabled; vendor preset: disabled)
Active: active (running) since Wed 2018-06-27 10:58:11 EST; 1h 50min ago
```

If the `sssd.service` is `active`, then LDAP is being used. Check that the path to the X.509 certificate for peer authentication with the following command:

```
# grep -i tls_cacert /etc/sssd/sssd.conf

ldap_tls_cacert = /etc/pki/tls/certs/ca-bundle.crt
```

Verify the `ldap_tls_cacert` option points to a file that contains the trusted CA certificate. If this file does not exist, or the option is commented out or missing, refer to the remediation procedure.

#### Remediation

Configure the operating system to implement cryptography to protect the integrity of LDAP remote access sessions. Add or modify the following line in `/etc/sssd/sssd.conf`: Example: `vim /etc/sssd/sssd.conf` Add, uncomment or update the following line:

```
ldap_tls_cacert = /etc/pki/tls/certs/ca-bundle.crt
```

#### References

1. CCI-001453: The information system implements cryptographic mechanisms to protect the integrity of remote access sessions

2. NIST SP 800-53 :: AC-17 (2)

3. NIST SP 800-53A :: AC-17 (2).1

4. NIST SP 800-53 Revision 4 :: AC-17 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204583
Rule ID: SV-204583r603261_rule
STIG ID: RHEL-07-040200
Severity: CAT II
```

<a id="rec-2-2-27"></a>

### 2.2.27 Ensure ldap_id_use_start_tls is set for LDAP. (Automated)

*PDF pages 321-322*

> **Derived for automation** (not CIS text): systemctl status: sssd.service; STIG RHEL-07-040180

#### Profile Applicability

  STIG

#### Description

The operating system must implement cryptography to protect the integrity of Lightweight Directory Access Protocol (LDAP) authentication communications setting ldap_id_use_start_tls.

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the key used to generate the hash.

#### Audit

NOTE *** If LDAP is not being utilized, this requirement is Not Applicable. Verify the operating system implements cryptography to protect the integrity of remote LDAP authentication sessions. To determine if LDAP is being used for authentication, use the following command:

```
# systemctl status sssd.service
sssd.service - System Security Services Daemon
Loaded: loaded (/usr/lib/systemd/system/sssd.service; enabled; vendor preset: disabled)
Active: active (running) since Wed 2018-06-27 10:58:11 EST; 1h 50min ago
```

If the `sssd.service` is `active`, then LDAP is being used. To see if LDAP is configured to use TLS, use the following command:

```
# grep -i "start_tls" /etc/sssd/sssd.conf

ldap_id_use_start_tls = true
```

If the `ldap_id_use_start_tls` option is not `true`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to implement cryptography to protect the integrity of LDAP authentication sessions. Add or modify the following line in `/etc/sssd/sssd.conf`: Example: `vim /etc/sssd/sssd.conf` Add, uncomment or update the following line:

```
ldap_id_use_start_tls = true
```

#### References

1. CCI-001453: The information system implements cryptographic mechanisms to protect the integrity of remote access sessions

2. NIST SP 800-53 :: AC-17 (2)

3. NIST SP 800-53A :: AC-17 (2).1

4. NIST SP 800-53 Revision 4 :: AC-17 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204581
Rule ID: SV-204581r603261_rule
STIG ID: RHEL-07-040180
Severity: CAT II
```

<a id="rec-2-2-28"></a>

### 2.2.28 Ensure ldap_tls_reqcert is set for LDAP (Automated)

*PDF pages 323-324*

> **Derived for automation** (not CIS text): systemctl status: sssd.service; STIG RHEL-07-040190

#### Profile Applicability

  STIG

#### Description

The operating system must implement cryptography to protect the integrity of Lightweight Directory Access Protocol (LDAP) communications by setting ldap_tls_reqcert.

#### Rationale

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

Cryptographic mechanisms used for protecting the integrity of information include, for example, signed hash functions using asymmetric cryptography enabling distribution of the public key to verify the hash information while maintaining the confidentiality of the key used to generate the hash.

#### Audit

NOTE*** If LDAP is not being utilized, this requirement is Not Applicable. Verify the operating system implements cryptography to protect the integrity of remote LDAP access sessions. To determine if LDAP is being used for authentication, use the following command:

```
# systemctl status sssd.service
sssd.service - System Security Services Daemon
Loaded: loaded (/usr/lib/systemd/system/sssd.service; enabled; vendor preset: disabled)
Active: active (running) since Wed 2018-06-27 10:58:11 EST; 1h 50min ago
```

If the `sssd.service` is `active`, then LDAP is being used. Verify that the sssd service is configured to require the use of certificates:

```
# grep -i tls_reqcert /etc/sssd/sssd.conf

ldap_tls_reqcert = demand
```

If the `ldap_tls_reqcert` setting is missing, commented out, or does not exist, refer to the remediation procedure below. If the `ldap_tls_reqcert` setting is not set to `demand` or `hard`, refer to the remediation procedure below.

#### Remediation

Configure the operating system to implement cryptography to protect the integrity of LDAP remote access sessions. Add or modify the following line in `/etc/sssd/sssd.conf`: Example: `vim /etc/sssd/sssd.conf` Add, uncomment or update the following line:

```
ldap_tls_reqcert = demand
```

#### References

1. CCI-001453: The information system implements cryptographic mechanisms to protect the integrity of remote access sessions

2. NIST SP 800-53 :: AC-17 (2)

3. NIST SP 800-53A :: AC-17 (2).1

4. NIST SP 800-53 Revision 4 :: AC-17 (2)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204582
Rule ID: SV-204582r603261_rule
STIG ID: RHEL-07-040190
Severity: CAT II
```

## 2.3 Service Clients

A number of insecure services exist. While disabling the servers prevents a local attack against these services, it is advised to remove their clients unless they are required.

Note: This should not be considered a comprehensive list of insecure service clients. You may wish to consider additions to those listed here for your environment.

<a id="rec-2-3-1"></a>

### 2.3.1 Ensure NIS Client is not installed (Automated)

*PDF pages 326-327*

> **Derived for automation** (not CIS text): packages query: ypbind; packages remove: ypbind

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# yum remove ypbind
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-3-2"></a>

### 2.3.2 Ensure rsh client is not installed (Automated)

*PDF pages 328-329*

> **Derived for automation** (not CIS text): packages query: rsh; packages remove: rsh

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

Run the following command to verify that the `rsh` package is not installed:

```
# rpm -q rsh

package rsh is not installed
```

#### Remediation

Run the following command to remove the `rsh` package:

```
# yum remove rsh
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-3-3"></a>

### 2.3.3 Ensure talk client is not installed (Automated)

*PDF pages 330-331*

> **Derived for automation** (not CIS text): packages query: talk; packages remove: talk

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

Run the following command to verify that the `talk` package is not installed:

```
# rpm -q talk

package talk is not installed
```

#### Remediation

Run the following command to remove the `talk` package:

```
# yum remove talk
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-3-4"></a>

### 2.3.4 Ensure telnet client is not installed (Automated)

*PDF pages 332-333*

> **Derived for automation** (not CIS text): packages query: telnet; packages remove: telnet; STIG RHEL-07-021710

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

  STIG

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
# yum remove telnet
```

#### References

1. CCI: CCI-000381: The organization configures the information system to provide only essential capabilities.

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

4. NIST SP 800-53 Revision 4 :: CM-7 a

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

#### Additional Information

```
Red Hat Enterprise Linux 7 Security Technical Implementation Guide
Version 3, Release: 4 Benchmark Date: 23 Jul 2021

Vul ID: V-204502
Rule ID: SV-204502r603261_rule
STIG ID: RHEL-07-021710
Severity: CAT I
```

<a id="rec-2-3-5"></a>

### 2.3.5 Ensure LDAP client is not installed (Automated)

*PDF pages 334-335*

> **Derived for automation** (not CIS text): packages query: openldap-clients; packages remove: openldap-clients

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# yum remove openldap-clients
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 2.6 Address unapproved software<br>Ensure that unauthorized software is either removed or the inventory is updated in a timely manner | ● | ● | ● |

<a id="rec-2-4"></a>

### 2.4 Ensure nonessential services are removed or masked (Manual)

*PDF pages 336-337*

#### Profile Applicability

  Level 1 - Server

  Level 1 - Workstation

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
# yum remove <package_name>
```

OR If required packages have a dependency: Run the following command to stop and mask the service:

```
# systemctl --now mask <service_name>
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |
