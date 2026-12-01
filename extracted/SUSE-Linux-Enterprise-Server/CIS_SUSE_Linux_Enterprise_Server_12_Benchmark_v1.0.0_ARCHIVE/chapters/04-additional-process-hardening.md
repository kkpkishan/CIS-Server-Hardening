# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 4 Additional Process Hardening

<a id="rec-4-1"></a>

### 4.1 Restrict Core Dumps (Scored)

*PDF pages 32-32*

> **Derived for automation** (not CIS text): sysctl fs.suid_dumpable=0

#### Profile Applicability

  Level 1

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file. The system provides the ability to set a soft limit for core dumps, but this can be overridden by the user.

#### Rationale

Setting a hard limit on core dumps prevents users from overriding the soft variable. If core dumps are required, consider setting limits for user groups (see `limits.conf(5)`). In addition, setting the `fs.suid_dumpable` variable to 0 will prevent setuid programs from dumping core.

#### Audit

Perform the following to determine if core dumps are restricted.

```
# grep "hard core" /etc/security/limits.conf
* hard core 0
# sysctl fs.suid_dumpable
fs.suid_dumpable = 0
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

<a id="rec-4-2"></a>

### 4.2 Enable XD/NX Support on 32-bit x86 Systems (Not Scored)

*PDF pages 32-33*

> **Derived for automation** (not CIS text): packages install: kernel-pae

#### Profile Applicability

  Level 1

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

On 32 bit systems install the kernel-pae package, no installation is required on 64 bit systems:

```
# zypper install kernel-pae
```

If necessary configure `/boot/grub2/grub.cfg` to load the new kernel and reboot the system.

You may need to enable NX or XD support in your bios.

<a id="rec-4-3"></a>

### 4.3 Enable Randomized Virtual Memory Region Placement (Scored)

*PDF pages 33-34*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2

#### Profile Applicability

  Level 1

#### Description

Set the system flag to force randomized virtual memory region placement.

#### Rationale

Randomly placing virtual memory regions will make it difficult for to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Perform the following to determine if virtual memory is randomized.

```
# sysctl kernel.randomize_va_space
kernel.randomize_va_space = 2
```

#### Remediation

Add the following line to the `/etc/sysctl.conf` file.

```
kernel.randomize_va_space = 2
```

<a id="rec-4-4"></a>

### 4.4 Disable Prelink (Scored)

*PDF pages 34-35*

> **Derived for automation** (not CIS text): packages query: prelink; packages remove: prelink

#### Profile Applicability

  Level 1

#### Description

The prelinking feature changes binaries in an attempt to decrease their startup time.

#### Rationale

The prelinking feature can interfere with the operation of AIDE, because it changes binaries.  Prelinking can also increase the vulnerability of the system if a malicious user is able to compromise a common library such as libc.

#### Audit

```
# rpm -q prelink
package prelink is not installed
```

#### Remediation

Run the command:

```
# /usr/sbin/prelink -ua
```

to restore binaries to a normal, non-prelinked state, then remove prelink:

```
# zypper remove prelink
```

<a id="rec-4-5"></a>

### 4.5 Activate AppArmor (Scored)

*PDF pages 35-36*

> **Derived for automation** (not CIS text): packages install: apparmor

#### Profile Applicability

  Level 2

#### Description

AppArmor provides a Mandatory Access Control (MAC) system that greatly augments the default Discretionary Access Control (DAC) model.

#### Rationale

For an action to occur, both the traditional DAC permissions must be satisfied as well as the AppArmor MAC rules. The action will not be allowed if either one of these models does not permit the action. In this way, AppArmor rules can only make a system's permissions more restrictive and secure.

#### Audit

Check the status of AppArmor:

```
# apparmor_status
apparmor module is loaded.
17 profiles are loaded.
17 profiles are in enforce mode.
/bin/ping
/sbin/klogd
/sbin/syslog-ng
/sbin/syslogd
/usr/lib/PolicyKit/polkit-explicit-grant-helper /usr/lib/PolicyKit/polkit-grant-helper
/usr/lib/PolicyKit/polkit-grant-helper-pam
/usr/lib/PolicyKit/polkit-read-auth-helper /usr/lib/PolicyKit/polkit-resolve-exe-helper
/usr/lib/PolicyKit/polkit-revoke-helper
/usr/lib/PolicyKit/polkitd
/usr/sbin/avahi-daemon
/usr/sbin/identd
/usr/sbin/mdnsd
/usr/sbin/nscd
/usr/sbin/ntpd
/usr/sbin/traceroute
0 profiles are in complain mode.
1 processes have profiles defined.
1 processes are in enforce mode :
/usr/sbin/nscd (3979)
0 processes are in complain mode.
0 processes are unconfined but have a profile defined.
```

Ensure profiles are loaded, no profiles are in complain mode, and no processes are unconfined.

#### Remediation

Install apparmor if missing:

```
# zypper install -t pattern apparmor
```

Remove apparmor=0 from all kernels in `/boot/grub2/grub.cfg`:

```
linux /boot/vmlinuz-3.12.28-4-default root=UUID=00d6581e-e4cb-439e-903f-6e90169bf7b6 root=/dev/hda1 disk=/dev/hda resume=swap console=ttyS0,115200n8 multipath=off net.ifnames=0 NON_PERSISTENT_DEVICE_NAMES=1 quiet
```

Set all profiles to enforce mode:

```
# enforce /etc/apparmor.d/*
```

Any unconfined processes may need to have a profile created or activated for them and then be restarted.
