# CIS Amazon Linux 2014.09 Benchmark v1.0.0

[Back to index](../README.md)

## 2 OS Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation.  This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited.  The actions in this section of the document provide guidance on what services can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system.

## 2.1 Remove Legacy Services

The items in this section are intended to ensure that legacy services are not installed on the system. Some guidance includes directives to both disable and remove the service. There is no good reason to have these services on the system, even in a disabled state.

**Note:** The audit items in the section check to see if the packages are listed in the yum database and installed using rpm. It could be argued that someone may have installed them separately. However, this is also true for any other type of rogue software. It is beyond the scope of this benchmark to address software that is installed using non-standard methods and installation directories.

<a id="rec-2-1-1"></a>

### 2.1.1 Remove telnet-server (Scored)

*PDF pages 41-42*

> **Derived for automation** (not CIS text): packages query: telnet-server; packages remove: telnet-server

#### Profile Applicability

  Level 1

#### Description

The telnet-server package contains the `telnetd` daemon, which accepts connections from users from other systems via the `telnet` protocol.

#### Rationale

The telnet protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow a user with access to sniff network traffic the ability to steal credentials. The `ssh` package provides an encrypted session and stronger security and is included in most Linux distributions.

#### Audit

Perform the following to determine if the `telnet-server` package is on the system.

```
# rpm -q telnet-server
package telnet-server is not installed
```

#### Remediation

```
# yum erase telnet-server
```

<a id="rec-2-1-2"></a>

### 2.1.2 Remove telnet Clients (Scored)

*PDF pages 42-43*

> **Derived for automation** (not CIS text): packages query: telnet; packages remove: telnet

#### Profile Applicability

  Level 1

#### Description

The `telnet` package contains the `telnet` client, which allows users to start connections to other systems via the telnet protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow an authorized user to steal credentials. The `ssh` package provides an encrypted session and stronger security and is included in most Linux distributions.

#### Audit

Perform the following to determine if the `telnet` package is on the system.

```
# rpm -q telnet
package telnet is not installed
```

#### Remediation

```
# yum erase telnet
```

<a id="rec-2-1-3"></a>

### 2.1.3 Remove rsh-server (Scored)

*PDF pages 43-43*

> **Derived for automation** (not CIS text): packages query: rsh-server; packages remove: rsh-server

#### Profile Applicability

  Level 1

#### Description

The Berkeley rsh-server (`rsh`, `rlogin`, `rcp`) package contains legacy services that exchange credentials in clear-text.

#### Rationale

These legacy service contain numerous security exposures and have been replaced with the more secure SSH package.

#### Audit

Perform the following to determine if rsh-server is installed on the system.

```
# rpm -q rsh-server
package rsh-server is not installed
```

#### Remediation

```
# yum erase rsh-server
```

<a id="rec-2-1-4"></a>

### 2.1.4 Remove rsh (Scored)

*PDF pages 43-44*

> **Derived for automation** (not CIS text): packages query: rsh; packages remove: rsh

#### Profile Applicability

  Level 1

#### Description

The `rsh` package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh` package removes the clients for `rsh`, `rcp` and `rlogin`.

#### Audit

Perform the following to determine if `rsh` is installed on the system.

```
# rpm -q rsh
package rsh is not installed
```

#### Remediation

```
# yum erase rsh
```

<a id="rec-2-1-5"></a>

### 2.1.5 Remove NIS Client (Scored)

*PDF pages 44-44*

> **Derived for automation** (not CIS text): packages query: ypbind; packages remove: ypbind

#### Profile Applicability

  Level 1

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files. The NIS client (`ypbind`) was used to bind a machine to an NIS server and receive the distributed configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Audit

Perform the following to determine if ypbind is installed on the system.

```
# rpm -q ypbind
package ypbind is not installed
```

#### Remediation

```
# yum erase ypbind
```

<a id="rec-2-1-6"></a>

### 2.1.6 Remove NIS Server (Scored)

*PDF pages 44-45*

> **Derived for automation** (not CIS text): packages query: ypserv; packages remove: ypserv

#### Profile Applicability

  Level 1

#### Description

The Network Information Service (NIS) (formally known as Yellow Pages) is a client-server directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be disabled and other, more secure services be used

#### Audit

Perform the following to determine if ypserv is installed on the system.

```
# rpm -q ypserv
package ypserv is not installed
```

#### Remediation

```
# yum erase ypserv
```

<a id="rec-2-1-7"></a>

### 2.1.7 Remove tftp (Scored)

*PDF pages 45-46*

> **Derived for automation** (not CIS text): packages query: tftp; packages remove: tftp

#### Profile Applicability

  Level 1

#### Description

Trivial File Transfer Protocol (TFTP) is a simple file transfer protocol, typically used to automatically transfer configuration or boot files between machines. TFTP does not support authentication and can be easily hacked. The package `tftp` is a client program that allows for connections to a `tftp` server.

#### Rationale

It is recommended that TFTP be removed, unless there is a specific need for TFTP (such as a boot server). In that case, use extreme caution when configuring the services.

#### Audit

Perform the following to determine if tftp is installed on the system.

```
# rpm -q tftp
package tftp is not installed
```

#### Remediation

```
# yum erase tftp
```

<a id="rec-2-1-8"></a>

### 2.1.8 Remove tftp-server (Scored)

*PDF pages 46-46*

> **Derived for automation** (not CIS text): packages query: tftp-server; packages remove: tftp-server

#### Profile Applicability

  Level 1

#### Description

Trivial File Transfer Protocol (TFTP) is a simple file transfer protocol, typically used to automatically transfer configuration or boot machines from a boot server. The package `tftp-server` is the server package used to define and support a TFTP server.

#### Rationale

TFTP does not support authentication nor does it ensure the confidentiality of integrity of data. It is recommended that TFTP be removed, unless there is a specific need for TFTP. In that case, extreme caution must be used when configuring the services.

#### Audit

Perform the following to determine if tftp-server is installed on the system.

```
# rpm -q tftp-server
package tftp-server is not installed
```

#### Remediation

```
# yum erase tftp-server
```

<a id="rec-2-1-9"></a>

### 2.1.9 Remove talk (Scored)

*PDF pages 46-47*

> **Derived for automation** (not CIS text): packages query: talk; packages remove: talk

#### Profile Applicability

  Level 1

#### Description

The `talk` software makes it possible for users to send and receive messages across systems through a terminal session. The `talk` client (allows initialization of talk sessions) is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Perform the following to determine if talk is installed on the system.

```
# rpm -q talk
package talk is not installed
```

#### Remediation

```
# yum erase talk
```

<a id="rec-2-1-10"></a>

### 2.1.10 Remove talk-server (Scored)

*PDF pages 47-47*

> **Derived for automation** (not CIS text): packages query: talk-server; packages remove: talk-server

#### Profile Applicability

  Level 1

#### Description

The talk software makes it possible for users to send and receive messages across systems through a terminal session. The talk client (allows initiate of talk sessions) is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Perform the following to determine if `talk-server` is installed on the system:

```
# rpm -q talk-server
package talk-server is not installed
```

#### Remediation

```
# yum erase talk-server
```

<a id="rec-2-1-11"></a>

### 2.1.11 Remove xinetd (Scored)

*PDF pages 47-48*

> **Derived for automation** (not CIS text): packages query: xinetd; packages remove: xinetd

#### Profile Applicability

  Level 2

#### Description

The eXtended InterNET Daemon (`xinetd`) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

#### Rationale

If there are no `xinetd` services required, it is recommended that the daemon be deleted from the system.

#### Audit

Perform the following to determine if `xinetd` is installed on the system.

```
# rpm -q xinetd
package xinetd is not installed
```

#### Remediation

```
# yum erase xinetd
```

<a id="rec-2-1-12"></a>

### 2.1.12 Disable chargen-dgram (Scored)

*PDF pages 48-49*

#### Profile Applicability

  Level 1

#### Description

`chargen-dram` is a network service that responds with 0 to 512 ASCII characters for each datagram it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list chargen-dgram
chargen-dgram: off
```

#### Remediation

Disable the `chargen-dgram` service by running the following command:

```
# chkconfig chargen-dgram off
```

<a id="rec-2-1-13"></a>

### 2.1.13 Disable chargen-stream (Scored)

*PDF pages 49-49*

#### Profile Applicability

  Level 1

#### Description

`chargen-stream` is a network service that responds with 0 to 512 ASCII characters for each connection it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list chargen-stream
chargen-stream: off
```

#### Remediation

Disable the `chargen-stream` service by running the following command:

```
# chkconfig chargen-stream off
```

<a id="rec-2-1-14"></a>

### 2.1.14 Disable daytime-dgram (Scored)

*PDF pages 49-50*

#### Profile Applicability

  Level 1

#### Description

`daytime-dgram` is a network service that responds with the server's current date and time. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list daytime-dgram
daytime-dgram: off
```

#### Remediation

Disable the `daytime-dgram` service by running the following command:

```
# chkconfig daytime-dgram off
```

<a id="rec-2-1-15"></a>

### 2.1.15 Disable daytime-stream (Scored)

*PDF pages 50-50*

#### Profile Applicability

  Level 1

#### Description

`daytime-stream` is a network service that responds with the server's current date and time. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list daytime-stream
daytime-stream: off
```

#### Remediation

Disable the `daytime-stream` service by running the following command:

```
# chkconfig daytime-stream off
```

<a id="rec-2-1-16"></a>

### 2.1.16 Disable echo-dgram (Scored)

*PDF pages 50-51*

#### Profile Applicability

  Level 1

#### Description

`echo-dgram` is a network service that responds to clients with the data sent to it by the client. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list echo-dgram
echo-dgram: off
```

#### Remediation

Disable the echo-dgram service by running the following command:

```
# chkconfig echo-dgram off
```

<a id="rec-2-1-17"></a>

### 2.1.17 Disable echo-stream (Scored)

*PDF pages 51-51*

#### Profile Applicability

  Level 1

#### Description

`echo-stream` is a network service that responds to clients with the data sent to it by the client. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

```
# chkconfig --list echo-stream
echo-stream: off
```

#### Remediation

Disable the echo-stream service by running the following command:

```
# chkconfig echo-stream off
```

<a id="rec-2-1-18"></a>

### 2.1.18 Disable tcpmux-server (Scored)

*PDF pages 51-52*

#### Profile Applicability

  Level 1

#### Description

`tcpmux-server` is a network service that allows a client to access other network services running on the server. It is recommended that this service be disabled.

#### Rationale

`tcpmux-server` can be abused to circumvent the server's host based firewall. Additionally, `tcpmux-server` can be leveraged by an attacker to effectively port scan the server.

#### Audit

```
# chkconfig --list tcpmux-server
tcpmux-server: off
```

#### Remediation

Disable the `tcpmux-server` service by running the following command:

```
# chkconfig tcpmux-server off
```
