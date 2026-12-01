# CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0

[Back to index](../README.md)

## 5 OS Services

While applying system updates and patches helps correct known vulnerabilities, one of the best ways to protect the system against as yet unreported vulnerabilities is to disable all services that are not required for normal system operation.  This prevents the exploitation of vulnerabilities discovered at a later date. If a service is not enabled, it cannot be exploited.  The actions in this section of the document provide guidance on what services can be safely disabled and under which circumstances, greatly reducing the number of possible threats to the resulting system.

## 5.1 Ensure Legacy Services are Not Enabled

The items in this section are intended to ensure that legacy services are not active on the system.  This guidance recommends disabling the software however removal is also an acceptable remediation.

**Note:** The audit items in the section check to see if the packages are listed in the package management database and installed. It could be argued that someone may have installed them separately. However, this is also true for any other type of rogue software. It is beyond the scope of this benchmark to address software that is installed using nonstandard methods and installation directories.

<a id="rec-5-1-1"></a>

### 5.1.1 Ensure NIS is not installed (Scored)

*PDF pages 33-34*

> **Derived for automation** (not CIS text): packages query: nis; packages remove: nis

#### Profile Applicability

Level 1

#### Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a client-server directory service protocol used to distribute system configuration files.

#### Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.

#### Audit

Run the following command:

```
# dpkg -s nis
```

Ensure package status is not-installed or dpkg returns no info is available.

#### Remediation

Uninstall the `nis` package:

```
# apt-get purge nis
```

<a id="rec-5-1-2"></a>

### 5.1.2 Ensure rsh server is not enabled (Scored)

*PDF pages 34-34*

#### Profile Applicability

Level 1

#### Description

The Berkeley `rsh-server` (`rsh`, `rlogin`, `rcp`) package contains legacy services that exchange credentials in clear-text.

#### Rationale

These legacy service contain numerous security exposures and have been replaced with the more secure SSH package.

#### Audit

Ensure the `rsh` services are not enabled:

```
# grep ^shell /etc/inetd.conf
# grep ^login /etc/inetd.conf
# grep ^exec /etc/inetd.conf
```

No results should be returned.

#### Remediation

Remove or comment out any `shell`, `login`, or `exec` lines in /etc/inetd.conf:

```
#shell           stream  tcp     nowait  root    /usr/sbin/tcpd  /usr/sbin/in.rshd #login           stream  tcp     nowait  root    /usr/sbin/tcpd  /usr/sbin/in.rlogind #exec            stream  tcp     nowait  root    /usr/sbin/tcpd  /usr/sbin/in.rexecd
```

<a id="rec-5-1-3"></a>

### 5.1.3 Ensure rsh client is not installed (Scored)

*PDF pages 34-35*

> **Derived for automation** (not CIS text): packages query: rsh-client rsh-redone-client; packages remove: rsh-client rsh-reload-client

#### Profile Applicability

Level 1

#### Description

The `rsh` package contains the client commands for the rsh services.

#### Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the `rsh` package removes the clients for `rsh`, `rcp` and `rlogin`.

#### Audit

Run the following commands:

```
# dpkg -s rsh-client
# dpkg -s rsh-redone-client
```

Ensure package status is not-installed or dpkg returns no info is available for both.

#### Remediation

Uninstall the `rsh-client` and `rsh-reload-client` packages:

```
# apt-get purge rsh-client rsh-reload-client
```

<a id="rec-5-1-4"></a>

### 5.1.4 Ensure talk server is not enabled (Scored)

*PDF pages 35-36*

#### Profile Applicability

Level 1

#### Description

The talk software makes it possible for users to send and receive messages across systems through a terminal session. The talk client (allows initiate of talk sessions) is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Ensure the `talk` services are not enabled:

```
# grep ^talk /etc/inetd.conf
# grep ^ntalk /etc/inetd.conf
```

No results should be returned.

#### Remediation

Remove or comment out any `talk` or `ntalk` lines in `/etc/inetd.conf`:

```
#talk            dgram   udp     wait    nobody.tty      /usr/sbin/in.talkd      in.ta lkd
#ntalk           dgram   udp     wait    nobody.tty      /usr/sbin/in.ntalkd     in.nt alkd
```

<a id="rec-5-1-5"></a>

### 5.1.5 Ensure talk client is not installed (Scored)

*PDF pages 36-36*

> **Derived for automation** (not CIS text): packages query: talk; packages remove: talk

#### Profile Applicability

Level 1

#### Description

The `talk` software makes it possible for users to send and receive messages across systems through a terminal session. The `talk` client (allows initialization of talk sessions) is installed by default.

#### Rationale

The software presents a security risk as it uses unencrypted protocols for communication.

#### Audit

Run the following command:

```
# dpkg -s talk
```

Ensure package status is not-installed or dpkg returns no info is available.

#### Remediation

Uninstall the `talk` package:

```
# apt-get purge talk
```

<a id="rec-5-1-6"></a>

### 5.1.6 Ensure telnet server is not enabled (Scored)

*PDF pages 36-37*

#### Profile Applicability

Level 1

#### Description

The `telnet-server` package contains the `telnet` daemon, which accepts connections from users from other systems via the `telnet` protocol.

#### Rationale

The `telnet` protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow a user with access to sniff network traffic the ability to steal credentials.  The `ssh` package provides an encrypted session and stronger security.

#### Audit

Ensure the `telnet` services is not enabled:

```
# grep ^telnet /etc/inetd.conf
```

No results should be returned.

#### Remediation

Remove or comment out any `telnet` lines in `/etc/inetd.conf`:

```
#telnet stream tcp nowait telnetd /usr/sbin/tcpd /usr/sbin/in.telnetd
```

<a id="rec-5-1-7"></a>

### 5.1.7 Ensure tftp-server is not enabled (Scored)

*PDF pages 37-38*

#### Profile Applicability

Level 1

#### Description

Trivial File Transfer Protocol (TFTP) is a simple file transfer protocol, typically used to automatically transfer configuration or boot machines from a boot server. The packages `tftp` and `atftp` are both used to define and support a TFTP server.

#### Rationale

TFTP does not support authentication nor does it ensure the confidentiality or integrity of data. It is recommended that TFTP be removed, unless there is a specific need for TFTP. In that case, extreme caution must be used when configuring the services.

#### Audit

Ensure the `tftp` service is not enabled:

```
# grep ^tftp /etc/inetd.conf
```

No results should be returned.

#### Remediation

Remove or comment out any `tftp` lines in `/etc/inetd.conf`:

#tftp stream tcp nowait root internal

<a id="rec-5-1-8"></a>

### 5.1.8 Ensure xinetd is not enabled (Scored)

*PDF pages 38-38*

#### Profile Applicability

Level 1

#### Description

The eXtended InterNET Daemon (`xinetd`) is an open source super daemon that replaced the original `inetd` daemon. The `xinetd` daemon listens for well known services and dispatches the appropriate daemon to properly respond to service requests.

**Note:** Several other services recommended to be disabled in this benchmark have xinetd versions as well, if xinetd is required in your environment ensure they are disabled in xinetd configuration as well.

#### Rationale

If there are no `xinetd` services required, it is recommended that the daemon be disabled.

#### Audit

Ensure no start conditions listed for `xinetd`:

```
# initctl show-config xinetd xinetd
```

#### Remediation

Remove or comment out start lines in `/etc/init/xinetd.conf`:

```
#start on runlevel [2345]
```

<a id="rec-5-2"></a>

### 5.2 Ensure chargen is not enabled (Scored)

*PDF pages 38-39*

#### Profile Applicability

Level 1

#### Description

`chargen` is a network service that responds with 0 to 512 ASCII characters for each connection it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Ensure the `chargen` services are not enabled:

```
# grep ^chargen /etc/inetd.conf
```

No results should be returned.

#### Remediation

Remove or comment out any `chargen` lines in /etc/inetd.conf:

#chargen stream tcp nowait root internal

<a id="rec-5-3"></a>

### 5.3 Ensure daytime is not enabled (Scored)

*PDF pages 39-40*

#### Profile Applicability

Level 1

Level 1

#### Description

`daytime` is a network service that responds with the server's current date and time. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

`echo` is a network service that responds to clients with the data sent to it by the client. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Ensure the `daytime` services are not enabled:

```
# grep ^daytime /etc/inetd.conf
```

No results should be returned.

Ensure the `echo` services are not enabled:

```
# grep ^echo /etc/inetd.conf
```

No results should be returned.

#### Remediation

Remove or comment out any `daytime` lines in /etc/inetd.conf:

#daytime stream tcp nowait root internal 5.4

Ensure echo is not enabled (Scored)

Remove or comment out any `echo` lines in /etc/inetd.conf:

#echo stream tcp nowait root internal

<a id="rec-5-5"></a>

### 5.5 Ensure discard is not enabled (Scored)

*PDF pages 40-41*

#### Profile Applicability

Level 1

Level 1

#### Description

`discard` is a network service that simply discards all data it receives. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

`time` is a network service that responds with the server's current date and time as a 32 bit integer. This service is intended for debugging and testing purposes. It is recommended that this service be disabled.

#### Rationale

Disabling this service will reduce the remote attack surface of the system.

Disabling this service will reduce the remote attack surface of the system.

#### Audit

Ensure the `discard` services are not enabled:

```
# grep ^discard /etc/inetd.conf
```

No results should be returned.

Ensure the `time` services are not enabled:

```
# grep ^time /etc/inetd.conf
```

No results should be returned.

#### Remediation

Remove or comment out any `discard` lines in /etc/inetd.conf:

#discard stream tcp nowait root internal 5.6

Ensure time is not enabled (Scored)

Remove or comment out any `time` lines in /etc/inetd.conf:

#time stream tcp nowait root internal
