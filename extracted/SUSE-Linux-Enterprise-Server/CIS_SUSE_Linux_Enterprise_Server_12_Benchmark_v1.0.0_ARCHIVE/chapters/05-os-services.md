# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 5 OS Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation.  This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited.  The actions in this section of the document provide guidance on what services can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system.

## 5.1 Ensure Legacy Services are Not Enabled

The items in this section are intended to ensure that legacy services are not active on the system.  This guidance recommends disabling the software however removal is also an acceptable remediation.

**Note:** The audit items in the section check to see if the packages are listed in the yast database and installed using rpm. It could be argued that someone may have installed them separately. However, this is also true for any other type of rogue software. It is beyond the scope of this benchmark to address software that is installed using non-standard methods and installation directories.

<a id="rec-5-1-1"></a>

### 5.1.1 Ensure NIS Server is not enabled (Scored)

*PDF pages 37-38*

> **Derived for automation** (not CIS text): systemctl is-enabled: ypserv; systemctl disable: ypserv

#### Profile Applicability

  Level 1

#### Description

The Network Information Service (NIS) (formally known as Yellow Pages) is a client-server directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be disabled and other, more secure services be used

#### Audit

Perform the following to determine if Avahi is disabled.

```
# systemctl is-enabled ypserv
```

Ensure result is not enabled.

#### Remediation

```
# systemctl disable ypserv
```

<a id="rec-5-1-2"></a>

### 5.1.2 Ensure NIS Client is not installed (Scored)

*PDF pages 38-38*

> **Derived for automation** (not CIS text): packages query: ypbind; packages remove: ypbind

#### Profile Applicability

  Level 1

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client (`ypbind`) was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Audit

Ensure the `ypbind` package is not installed:

```
# rpm -q ypbind
package ypbind is not installed
```

#### Remediation

Uninstall the `ypbind` package:

```
# zypper remove ypbind
```

<a id="rec-5-1-3"></a>

### 5.1.3 Ensure rsh server is not enabled (Scored)

*PDF pages 38-39*

#### Profile Applicability

  Level 1

#### Description

The Berkeley `rsh-server` (`rsh`, `rlogin`, `rcp`) package contains legacy services that exchange credentials in clear-text.

#### Rationale

These legacy service contain numerous security exposures and have been replaced with the more secure SSH package.

#### Audit

Ensure `rsh` server is not enabled:

```
# chkconfig --list rsh
rsh: off
```

#### Remediation

Disable the `rsh` server:

```
# chkconfig rsh off
```

<a id="rec-5-1-4"></a>

### 5.1.4 Ensure rsh client is not installed (Scored)

*PDF pages 39-40*

> **Derived for automation** (not CIS text): packages query: rsh; packages remove: rsh

#### Profile Applicability

  Level 1

#### Description

The `rsh` package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh` package removes the clients for `rsh`, `rcp` and `rlogin`.

#### Audit

Ensure `rsh` package in not installed:

```
# rpm -q rsh
package rsh is not installed
```

#### Remediation

Uninstalled the `rsh` package:

```
# zypper remove rsh
```

<a id="rec-5-1-5"></a>

### 5.1.5 Ensure talk server is not enabled (Scored)

*PDF pages 40-40*

#### Profile Applicability

  Level 1

#### Description

The talk software makes it possible for users to send and receive messages across systems through a terminal session. The talk client (allows initiate of talk sessions) is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Ensure talk server is not enabled:

```
# chkconfig --list talk
        talk:               off
```

#### Remediation

Disable talk server:

```
# chkconfig talk off
```

<a id="rec-5-1-6"></a>

### 5.1.6 Ensure talk client is not installed (Scored)

*PDF pages 40-41*

> **Derived for automation** (not CIS text): packages query: talk; packages remove: talk

#### Profile Applicability

  Level 1

#### Description

The `talk` software makes it possible for users to send and receive messages across systems through a terminal session. The `talk` client (allows initialization of talk sessions) is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Ensure talk client is not installed:

```
# rpm -q talk
package talk is not installed
```

#### Remediation

Uninstall talk client:

```
# zypper remove talk
```

<a id="rec-5-1-7"></a>

### 5.1.7 Ensure telnet server is not enabled (Scored)

*PDF pages 41-42*

#### Profile Applicability

  Level 1

#### Description

The `telnet-server` package contains the `telnet` daemon, which accepts connections from users from other systems via the `telnet` protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow a user with access to sniff network traffic the ability to steal credentials.  The `ssh` package provides an encrypted session and stronger security.

#### Audit

Ensure `telnet` server is not enabled:

```
# chkconfig --list telnet
telnet: off
```

#### Remediation

Disable `telnet` server if enabled:

```
# chkconfig telnet off
```

<a id="rec-5-1-8"></a>

### 5.1.8 Ensure tftp-server is not enabled (Scored)

*PDF pages 42-42*

#### Profile Applicability

  Level 1

#### Description

Trivial File Transfer Protocol (TFTP) is a simple file transfer protocol, typically used to automatically transfer configuration or boot machines from a boot server. The packages `tftp` and `atftp` are both used to define and support a TFTP server.

#### Rationale

TFTP does not support authentication nor does it ensure the confidentiality or integrity of data. It is recommended that TFTP be removed, unless there is a specific need for TFTP. In that case, extreme caution must be used when configuring the services.

#### Audit

Ensure TFPT servers are disabled:

```
# chkconfig --list tftp
        tftp:               off
# chkconfig --list atftpd
atftpd                    0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Disable TFPT servers:

```
# chkconfig tftp off
# chkconfig atftpd off
```

<a id="rec-5-1-9"></a>

### 5.1.9 Ensure xinetd is not enabled (Scored)

*PDF pages 42-43*

#### Profile Applicability

  Level 1

#### Description

The eXtended InterNET Daemon (`xinetd`) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `xinetd` services required, it is recommended that the daemon be disabled.

#### Audit

Ensure xinetd is not enabled:

```
# chkconfig --list xinetd
xinetd                    0:off  1:off  2:off  3:off  4:off  5:off  6:off
```

#### Remediation

Disable xinetd:

```
# chkconfig xinetd off
```

<a id="rec-5-2"></a>

### 5.2 Ensure chargen-udp is not enabled (Scored)

*PDF pages 43-43*

#### Profile Applicability

  Level 1

#### Description

`chargen-udp` is a network service that responds with 0 to 512 ASCII characters for each datagram it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list chargen-udp
chargen-udp: off
```

#### Remediation

```
# chkconfig chargen-udp off
```

<a id="rec-5-3"></a>

### 5.3 Ensure chargen is not enabled (Scored)

*PDF pages 43-44*

#### Profile Applicability

  Level 1

#### Description

`chargen` is a network service that responds with 0 to 512 ASCII characters for each connection it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list chargen
chargen: off
```

#### Remediation

```
# chkconfig chargen off
```

<a id="rec-5-4"></a>

### 5.4 Ensure daytime-udp is not enabled (Scored)

*PDF pages 44-44*

#### Profile Applicability

  Level 1

#### Description

`daytime-udp` is a network service that responds with the server's current date and time. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list daytime-udp
daytime-udp: off
```

#### Remediation

```
# chkconfig daytime-udp off
```

<a id="rec-5-5"></a>

### 5.5 Ensure daytime is not enabled (Scored)

*PDF pages 45-45*

#### Profile Applicability

  Level 1

#### Description

`daytime` is a network service that responds with the server's current date and time. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list daytime
daytime: off
```

#### Remediation

```
# chkconfig daytime off
```

<a id="rec-5-6"></a>

### 5.6 Ensure echo-udp is not enabled (Scored)

*PDF pages 45-46*

#### Profile Applicability

  Level 1

#### Description

`echo-udp` is a network service that responds to clients with the data sent to it by the client. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list echo-udp
echo-udp: off
```

#### Remediation

```
# chkconfig echo-udp off
```

<a id="rec-5-7"></a>

### 5.7 Ensure echo is not enabled (Scored)

*PDF pages 46-46*

#### Profile Applicability

  Level 1

#### Description

`echo` is a network service that responds to clients with the data sent to it by the client. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list echo
echo: off
```

#### Remediation

```
# chkconfig echo off
```

<a id="rec-5-8"></a>

### 5.8 Ensure discard-udp is not enabled (Scored)

*PDF pages 46-47*

#### Profile Applicability

  Level 1

#### Description

`discard-udp` is a network service that simply discards all data it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list discard-udp
discard-udp: off
```

#### Remediation

```
chkconfig discard-udp off
```

<a id="rec-5-9"></a>

### 5.9 Ensure discard is not enabled (Scored)

*PDF pages 47-47*

#### Profile Applicability

  Level 1

#### Description

`discard` is a network service that simply discards all data it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list discard
discard: off
```

#### Remediation

```
chkconfig discard off
```

<a id="rec-5-10"></a>

### 5.10 Ensure time-udp is not enabled (Scored)

*PDF pages 47-48*

#### Profile Applicability

  Level 1

#### Description

`time-udp` is a network service that responds with the server's current date and time as a 32 bit integer. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list time-udp
time-udp: off
```

#### Remediation

```
chkconfig time-udp off
```

<a id="rec-5-11"></a>

### 5.11 Ensure time is not enabled (Scored)

*PDF pages 48-48*

#### Profile Applicability

  Level 1

#### Description

`time` is a network service that responds with the server's current date and time as a 32 bit integer. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list time
time: off
```

#### Remediation

```
chkconfig time off
```
