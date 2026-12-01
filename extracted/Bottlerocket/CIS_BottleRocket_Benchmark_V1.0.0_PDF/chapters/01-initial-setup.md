# CIS Bottlerocket Benchmark v1.0.0

[Back to index](../README.md)

## 1 Initial Setup

Items in this section are advised for all systems but may be difficult or require extensive preparation after the initial setup of the system.

## 1.1 Filesystem Configuration

Directories that are used for system-wide functions can be further protected by placing them on separate partitions. This provides protection for resource exhaustion and enables the use of mounting options that are applicable to the directory's intended use.

Bottlerocket has a specialized partition layout that provides two logical sets of partitions to support image-based updates. Modifications to the partition layout are not recommended and could interfere with software updates.

Bottlerocket makes extensive use of temporary, memory-backed filesystems in addition to the immutable root filesystem and the mutable data filesystem. Filesystems are automatically mounted with secure options such as `nosuid`, `nodev`, and `noexec` where possible. Additional mitigations against the execution of arbitrary code are applied through the mandatory SELinux policy. Modifications to filesystem mount options are not recommended and could interfere with system functionality.

## 1.1.1 Disable unused filesystems

A number of uncommon filesystem types are supported under Linux. Removing support for unneeded filesystem types reduces the local attack surface of the system. If a filesystem type is not needed it should be disabled. Native Linux file systems are designed to ensure that built-in security controls function as expected. Non-native filesystems can lead to unexpected consequences to both the security and functionality of the system and should be used with caution. Many filesystems are created for niche use cases and are not maintained and supported as the operating systems are updated and patched. Users of non-native filesystems should ensure that there is attention and ongoing support for them, especially in light of frequent operating system changes.

Standard network connectivity and Internet access to cloud storage may make the use of non-standard filesystem formats to directly attach heterogeneous devices much less attractive.

**Note**: This should not be considered a comprehensive list of filesystems. You may wish to consider additions to those listed here for your environment.

<a id="rec-1-1-1-1"></a>

### 1.1.1.1 Ensure mounting of udf filesystems is disabled (Automated)

*PDF pages 16-17*

> **Derived for automation** (not CIS text): kernel modules: udf

#### Profile Applicability

- Level 2 - Server

#### Description

The `udf` filesystem type is the universal disk format used to implement ISO/IEC 13346 and ECMA-167 specifications. This is an open vendor filesystem type for data storage on a broad range of media. This filesystem type is necessary to support writing DVDs and newer optical disc formats.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Run the following commands and verify the output is as indicated:

```
# modprobe -n -v udf
install /bin/true

# grep -Fw udf /proc/modules
<No output>
```

#### Remediation

Run the following command to disable the `udf` module:

```
# apiclient set kernel.modules.udf.allowed=false
```

Run the following command to unload the `udf` module:

```
# rmmod udf
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 1.2 Configure Software Updates

Update management procedures may vary widely between enterprises. Large enterprises may choose to install a local updates server that can be used in place of the distribution servers, whereas a single deployment of a system may prefer to get updates directly. Updates can be performed automatically or manually, depending on the site's policy for update management. Many large enterprises prefer to test updates on a non-production system before rolling out to production.

For the purpose of this benchmark, the requirement is to ensure that an update management system is configured and maintained. The specifics on update procedures are left to the organization.

<a id="rec-1-2-1"></a>

### 1.2.1 Ensure software update repositories are configured (Manual)

*PDF pages 19-20*

#### Profile Applicability

- Level 1 - Server

#### Description

Systems need to have software update repositories configured to ensure they receive the latest updates.

#### Rationale

If a system's software update repositories are misconfigured, important updates may not be identified.

#### Audit

Verify software update repositories are configured correctly. This command should display a list of available updates and return without error:

```
# apiclient update check
```

#### Remediation

Configure your software update repositories according to site policy.

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

## 1.3 Filesystem Integrity Checking

dm-verity provides transparent integrity checking of an underlying block device using a cryptographic digest.

Bottlerocket uses dm-verity for its root filesystem image. The root filesystem is marked as read-only and cannot be directly modified by userspace processes. The kernel is configured to restart if corruption is detected. That allows the system to fail closed if the underlying block device is unexpectedly modified.

<a id="rec-1-3-1"></a>

### 1.3.1 Ensure dm-verity is configured (Automated)

*PDF pages 22-22*

#### Profile Applicability

- Level 1 - Server

#### Description

dm-verity provides transparent integrity checking of block devices using a cryptographic digest. Because dm-verity devices are read-only, filesystems mounted from the devices are also read-only.

#### Rationale

Using dm-verity prevents direct modification of the root filesystem. Indirect modifications, whether accidental or malicious, can be detected by rebooting the system if corrupt blocks are found.

#### Audit

Verify that the root filesystem is using dm-verity, and that the kernel is configured to restart if corruption is detected.

```
# grep -Fw "dm-mod.create=root,,,ro,0" /proc/cmdline
# grep -Fw "root=/dev/dm-0" /proc/cmdline
# grep -Fw "restart_on_corruption" /proc/cmdline
```

#### Remediation

Replace the system or reinstall the distribution.

#### References

1. dm-verity: https://www.kernel.org/doc/html/latest/admin-guide/device-mapper/verity.html

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 1.4 Additional Process Hardening

<a id="rec-1-4-1"></a>

### 1.4.1 Ensure setuid programs do not create core dumps (Automated)

*PDF pages 25-25*

> **Derived for automation** (not CIS text): sysctl fs.suid_dumpable=0

#### Profile Applicability

- Level 1 - Server

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file.

#### Rationale

Setting the `fs.suid_dumpable` variable to 0 will prevent setuid programs from dumping core.

#### Audit

Run the following command and verify output matches:

```
# sysctl fs.suid_dumpable
fs.suid_dumpable = 0
```

#### Remediation

Run the following command to set the active kernel parameter and persist the setting:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"fs.suid_dumpable" = "0"
EOF
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-4-2"></a>

### 1.4.2 Ensure address space layout randomization (ASLR) is enabled (Automated)

*PDF pages 26-26*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2

#### Profile Applicability

- Level 1 - Server

#### Description

Address space layout randomization (ASLR) is an exploit mitigation technique which randomly arranges the address space of key data areas of a process.

#### Rationale

Randomly placing virtual memory regions will make it difficult to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Run the following command and verify output matches:

```
# sysctl kernel.randomize_va_space
kernel.randomize_va_space = 2
```

#### Remediation

Run the following command to set the active kernel parameter and persist the setting:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"kernel.randomize_va_space" = "2"
EOF
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-1-4-3"></a>

### 1.4.3 Ensure unprivileged eBPF is disabled (Automated)

*PDF pages 27-27*

> **Derived for automation** (not CIS text): sysctl kernel.unprivileged_bpf_disabled=1

#### Profile Applicability

- Level 1 - Server

#### Description

Unprivileged users should not have access to eBPF.

#### Rationale

eBPF requires complex verification and JIT compilation procedures, and any bugs in this logic can compromise kernel security. Access to eBPF can also facilitate speculative execution attacks.

#### Audit

Run the following command and verify output matches:

```
# sysctl kernel.unprivileged_bpf_disabled
kernel.unprivileged_bpf_disabled = 1
```

#### Remediation

Run the following command to set the active kernel parameter and persist the setting:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"kernel.unprivileged_bpf_disabled" = "1"
EOF
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-4-4"></a>

### 1.4.4 Ensure user namespaces are disabled (Automated)

*PDF pages 28-28*

> **Derived for automation** (not CIS text): sysctl user.max_user_namespaces=0

#### Profile Applicability

- Level 2 - Server

#### Description

User namespaces should be disabled unless required.

Note that user namespaces can be necessary in environments where containers running as unprivileged users are meant to run other containers. These are often referred to as "rootless" containers.

#### Rationale

If user namespaces are enabled, then an unprivileged user can create a new user namespace where their processes have capabilities such as `CAP_SYS_ADMIN`. This opens a large attack surface within the kernel that would otherwise be unreachable.

#### Audit

Run the following command and verify output matches:

```
# sysctl user.max_user_namespaces
user.max_user_namespaces = 0
```

#### Remediation

Run the following command to set the active kernel parameter and persist the setting:

```
# apiclient apply <<EOF
[settings.kernel.sysctl]
"user.max_user_namespaces" = "0"
EOF
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

## 1.5 Mandatory Access Control

SELinux is a Linux Security Module (LSM) that provides a mechanism for Mandatory Access Control (MAC). Processes that run as root with full capabilities are still subject to the mandatory policy restrictions.

Lockdown is an additional LSM that attempts to protect against unauthorized modification of the running kernel.

Bottlerocket enables SELinux by default, sets it to enforcing mode, and loads the policy during boot. There is no way to disable it.

Bottlerocket enables Lockdown by default in most configurations. It can be disabled if necessary to allow unsigned kernel modules to be loaded.

<a id="rec-1-5-1"></a>

### 1.5.1 Ensure SELinux is configured (Automated)

*PDF pages 30-31*

#### Profile Applicability

- Level 1 - Server

#### Description

SELinux must be enabled and in enforcing mode.

#### Rationale

The mandatory access controls provided by the default SELinux policy are a critical mechanism to prevent containers from accessing sensitive data or modifying system files that belong to the host or to other containers.

#### Audit

Verify that SELinux is enabled, that it is set to enforcing mode, and that the expected policy is loaded.

```
# sestatus
SELinux status:                 enabled
Loaded policy name:             fortified
Current mode:                   enforcing
Mode from config file:          enforcing
Policy MLS status:              enabled
Policy deny_unknown status:     denied
Memory protection checking:     actual (secure)
```

#### Remediation

Replace the system or reinstall the distribution.

#### References

1. SELinux Project: https://github.com/SELinuxProject

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-5-2"></a>

### 1.5.2 Ensure Lockdown is configured (Automated)

*PDF pages 32-32*

#### Profile Applicability

- Level 2 - Server

#### Description

Lockdown must be enabled in integrity mode.

Note that this prevents unsigned kernel modules from being loaded. This could interfere with the operation of hardware or third-party software that depends on these modules.

#### Rationale

Many security mechanisms ultimately depend on the kernel for enforcement. This includes access controls such as capabilities and SELinux, and integrity checks such as dm-verity. Modifications to the running kernel could bypass or subvert these mechanisms.

#### Audit

Verify that Lockdown is enabled in integrity mode.

```
# grep -Fw '[integrity]' /sys/kernel/security/lockdown
none [integrity] confidentiality
```

#### Remediation

Run the following command to enable Lockdown in integrity mode:

```
# apiclient set kernel.lockdown=integrity
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

<a id="rec-1-6"></a>

### 1.6 Ensure updates, patches, and additional security software are installed (Manual)

*PDF pages 33-34*

#### Profile Applicability

- Level 1 - Server

#### Description

Periodically updates are released for included software either due to security flaws or to include additional functionality.

#### Rationale

It is recommended that the latest software updates be used to take advantage of the latest functionality and security enhancements. As with any software installation, organizations need to determine if a given update meets their requirements and verify the compatibility and supportability of any additional software against the update revision that is selected.

#### Audit

Verify there are no updates to install. This command should display a list of available updates and return without error:

```
# apiclient update check
```

#### Remediation

Update the software on the system according to site policy. This command will apply the latest available update and reboot the system to apply it if necessary:

```
# apiclient update apply --check --reboot
```

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

Site policy may mandate a testing period before install onto production systems for available updates.
