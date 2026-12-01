# CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0

[Back to index](../README.md)

## 4 Additional Process Hardening

<a id="rec-4-1"></a>

### 4.1 Restrict Core Dumps (Scored)

*PDF pages 28-29*

> **Derived for automation** (not CIS text): sysctl fs.suid_dumpable=0

#### Profile Applicability

Level 1

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file. The system provides the ability to set a soft limit for core dumps, but this can be overridden by the user.

#### Rationale

Setting a hard limit on core dumps prevents users from overriding the soft variable. If core dumps are required, consider setting limits for user groups (see `limits.conf(5)`). In addition, setting the `fs.suid_dumpable` variable to 0 will prevent setuid programs from dumping core.  The `apport` service if active will override the `fs.suid_dumpable` variable setting and automatically create core dump reports.  The `whoopsie` service monitors `apport` core dump reports and transmits them to Canonical.

#### Audit

Perform the following to determine if core dumps are restricted.

```
# grep "hard core" /etc/security/limits.conf
* hard core 0
# sysctl fs.suid_dumpable fs.suid_dumpable
= 0
```

Ensure no start conditions are listed for the apport or whoopsie services:

```
# initctl show-config apport apport
# initctl show-config whoopsie
whoopsie
```

#### Remediation

Add the following line to the `/etc/security/limits.conf` file.

```
* hard core 0
```

Add the following line to the `/etc/sysctl.conf` file.

```
fs.suid_dumpable = 0
```

Uninstall the `apport` and `whoopsie` packages or comment out any start lines in `/etc/init/apport.conf` and `/etc/init/whoopsie.conf` files:

```
#start on runlevel [2345]
```

<a id="rec-4-2"></a>

### 4.2 Enable XD/NX Support on 32-bit x86 Systems (Not Scored)

*PDF pages 29-30*

#### Profile Applicability

Level 1

#### Description

Recent processors in the x86 family support the ability to prevent code execution on a per memory page basis. Generically and on AMD processors, this ability is called No Execute (NX), while on Intel processors it is called Execute Disable (XD). This ability can help prevent exploitation of buffer overflow vulnerabilities and should be activated whenever possible. Extra steps must be taken to ensure that this protection is enabled, particularly on 32-bit x86 systems. Other processors, such as Itanium and POWER, have included such support since inception and the standard kernel for those platforms supports the feature.

#### Rationale

Enabling any feature that can protect against buffer overflow attacks enhances the security of the system.

#### Audit

Run the following to see if your kernel has identified and activated NX/XD protection.

```
# dmesg | grep NX
NX (Execute Disable) protection: active
```

#### Remediation

On 32 bit systems install a kernel with PAE support, no installation is required on 64 bit systems:

If necessary configure your bootloader to load the new kernel and reboot the system.

You may need to enable NX or XD support in your bios.

<a id="rec-4-3"></a>

### 4.3 Enable Randomized Virtual Memory Region Placement (Scored)

*PDF pages 30-31*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2

#### Profile Applicability

Level 1

#### Description

Set the system flag to force randomized virtual memory region placement.

#### Rationale

Randomly placing virtual memory regions will make it difficult to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Perform the following to determine if virtual memory is randomized.

```
# sysctl kernel.randomize_va_space kernel.randomize_va_space
= 2
```

#### Remediation

Add the following line to the `/etc/sysctl.conf` file.

```
kernel.randomize_va_space = 2
```

<a id="rec-4-4"></a>

### 4.4 Disable Prelink (Scored)

*PDF pages 31-31*

> **Derived for automation** (not CIS text): packages query: prelink; packages remove: prelink

#### Profile Applicability

Level 1

#### Description

The prelinking feature changes binaries in an attempt to decrease their startup time.

#### Rationale

The prelinking feature can interfere with the operation of AIDE, because it changes binaries. Prelinking can also increase the vulnerability of the system if a malicious user is able to compromise a common library such as libc.

#### Audit

Run the following command:

```
# dpkg -s prelink
```

Ensure package status is not-installed or dpkg returns no info is available.

#### Remediation

Run the command:

```
# /usr/sbin/prelink -ua
```

to restore binaries to a normal, non-prelinked state, then remove prelink:

```
# apt-get purge prelink
```

<a id="rec-4-5"></a>

### 4.5 Activate AppArmor (Scored)

*PDF pages 31-33*

> **Derived for automation** (not CIS text): packages install: apparmor apparmor-utils

#### Profile Applicability

Level 2

#### Description

AppArmor provides a Mandatory Access Control (MAC) system that greatly augments the default Discretionary Access Control (DAC) model.

#### Rationale

For an action to occur, both the traditional DAC permissions must be satisfied as well as the AppArmor MAC rules. The action will not be allowed if either one of these models does not permit the action. In this way, AppArmor rules can only make a system's permissions more restrictive and secure.

#### Audit

Check the status of AppArmor:

```
# apparmor_status  apparmor
module is loaded.
18 profiles are loaded.
18 profiles are in enforce mode.
/sbin/dhclient
/usr/bin/evince
/usr/bin/evince-previewer
/usr/bin/evince-previewer//launchpad_integration /usr/bin/evince-previewer//sanitized_helper
/usr/bin/evince-thumbnailer
/usr/bin/evince-thumbnailer//sanitized_helper
/usr/bin/evince//launchpad_integration
/usr/bin/evince//sanitized_helper
/usr/lib/NetworkManager/nm-dhcp-client.action /usr/lib/connman/scripts/dhclient-script
/usr/lib/cups/backend/cups-pdf
/usr/lib/lightdm/lightdm/lightdm-guest-session-wrapper /usr/lib/lightdm/lightdm/lightdm-guest-session-wrapper//chromium_browser /usr/lib/telepathy/mission-control-5
/usr/lib/telepathy/telepathy-*
/usr/sbin/cupsd
/usr/sbin/tcpdump
0 profiles are in complain mode.
2 processes have profiles defined.
2 processes are in enforce mode.
/sbin/dhclient (779)
/usr/lib/telepathy/mission-control-5 (2022)
0 processes are in complain mode.
0 processes are unconfined but have a profile defined
```

Ensure profiles are loaded, no profiles are in complain mode, and no processes are unconfined.

#### Remediation

Install `apparmor` and `apparmor-utils` if missing (additional profiles can be found in the `apparmor-profiles` package):

```
# apt-get install apparmor apparmor-utils
```

Remove `apparmor=0` from all kernels in `/boot/grub/menu.lst`:

```
kernel /boot/vmlinuz-3.0.80-0.7-ec2 root=/dev/sda1 xencons=xvc0 console=xvc0 splash=silent showopts
```

Set all profiles to enforce mode:

```
# aa-enforce /etc/apparmor.d/*
```

Any unconfined processes may need to have a profile created or activated for them and then be restarted.
