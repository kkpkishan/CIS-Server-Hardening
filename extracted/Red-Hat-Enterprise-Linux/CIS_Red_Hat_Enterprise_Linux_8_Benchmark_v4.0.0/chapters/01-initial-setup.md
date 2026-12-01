# CIS Red Hat Enterprise Linux 8 Benchmark v4.0.0

[Back to index](../README.md)

## 1 Initial Setup

Items in this section are advised for all systems, but may be difficult or require extensive preparation after the initial setup of the system.

## 1.1 Filesystem

The file system is generally a built-in layer used to handle the data management of the storage.

## 1.1.1 Configure Filesystem Kernel Modules

Several uncommon filesystem types are supported under Linux. Removing support for unneeded filesystem types reduces the local attack surface of the system. If a filesystem type is not needed it should be disabled. Native Linux file systems are designed to ensure that built-in security controls function as expected. Non-native filesystems can lead to unexpected consequences to both the security and functionality of the system and should be used with caution. Many filesystems are created for niche use cases and are not maintained and supported as the operating systems are updated and patched. Users of non-native filesystems should ensure that there is attention and ongoing support for them, especially in light of frequent operating system changes.

Standard network connectivity and Internet access to cloud storage may make the use of non-standard filesystem formats to directly attach heterogeneous devices much less attractive.

**Note**: This should not be considered a comprehensive list of filesystems. You may wish to consider additions to those listed here for your environment. For the current available file system modules on the system see `ls /usr/lib/modules/**/kernel/fs | sort` `-u`.

**Start up scripts**

Kernel modules loaded directly via `insmod` will ignore what is configured in the relevant `/etc/modprobe.d/*.conf` files. If modules are still being loaded after a reboot whilst having the correctly configured `blacklist` and `install` command, check for `insmod` entries in start up scripts such as `.bashrc`.

**Return values**

Using `/bin/false` as the command in disabling a particular module serves two purposes; to convey the meaning of the entry to the user and cause a non-zero return value. The latter can be tested for in scripts. Please note that `insmod` will ignore what is configured in the relevant configuration files. The preferred way to load modules is with `modprobe`.

<a id="rec-1-1-1-1"></a>

### 1.1.1.1 Ensure cramfs kernel module is not available (Automated)

*PDF pages 24-27*

> **Derived for automation** (not CIS text): kernel modules: cramfs; STIG RHEL-08-040025

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `cramfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems. A `cramfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Verify the `cramfs` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `cramfs` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="cramfs" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `cramfs` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `cramfs` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. verify the `cramfs` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `cramfs` kernel module is not loaded:

```
# lsmod | grep 'cramfs'
```

Nothing should be returned.

Run the following command to verify the `cramfs` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+cramfs\b'
```

Verify the output includes:

```
blacklist cramfs
 -AND EITHER-
install cramfs /bin/false
 -OR-
install cramfs /bin/true
```

Example output:

```
blacklist cramfs
install cramfs /bin/false
```

#### Remediation

Unload and disable the `cramfs` kernel module.

1. Run the following commands to unload the `cramfs` kernel module:

```
# modprobe -r cramfs 2>/dev/null
# rmmod cramfs 2>/dev/null
```

2. Perform the following to disable the `cramfs` kernel module:

Create a file ending in `.conf` with `install cramfs /bin/false` in the `/etc/modprobe.d/` directory. Example:

```
# printf '%s\n' "" "install cramfs /bin/false" >> /etc/modprobe.d/60-cramfs.conf
```

Create a file ending in `.conf` with `blacklist cramfs` in the `/etc/modprobe.d/` directory.

Example:

```
# printf '%s\n' "" "blacklist cramfs" >> /etc/modprobe.d/60-cramfs.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53: CM-7 a

3. NIST SP 800-53A :: CM-7.1 (ii)

4. STIG ID: RHEL-08-040025 | RULE ID: SV-230498r1069314 | CAT III

5. STIG ID: OL08-00-040025 | RULE ID: SV-248833r958478 | CAT III

6. STIG ID: RHEL-09-231195 | RULE ID: SV-257880r1044951 | CAT III

7. STIG ID: ALMA-09-029940 | RULE ID: SV-269344r1050226 | CAT II

8. STIG ID: OL09-00-000045 | RULE ID: SV-271448r1091056 | CAT III

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-2"></a>

### 1.1.1.2 Ensure freevxfs kernel module is not available (Automated)

*PDF pages 28-30*

> **Derived for automation** (not CIS text): kernel modules: freevxfs

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `freevxfs` filesystem type is a free version of the Veritas type filesystem. This is the primary filesystem type for HP-UX operating systems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Verify the `freevxfs` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `freevxfs` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="freevxfs" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `freevxfs` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `freevxfs` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `freevxfs` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `freevxfs` kernel module is not loaded:

```
# lsmod | grep 'freevxfs'
```

Nothing should be returned.

Run the following command to verify the `freevxfs` kernel module is not loadable:

```
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+freevxfs\b'
```

Verify the output includes:

```
blacklist freevxfs
 -AND-
install freevxfs /bin/false
 -OR-
install freevxfs /bin/true
```

Example output:

```
blacklist freevxfs
install freevxfs /bin/false
```

#### Remediation

Unload and disable the `freevxfs` kernel module.

1. Run the following commands to unload the `freevxfs` kernel module:

```
# modprobe -r freevxfs 2>/dev/null
# rmmod freevxfs 2>/dev/null
```

2. Perform the following to disable the `freevxfs` kernel module:

Create a file ending in `.conf` with `install freevxfs /bin/false` in the `/etc/modprobe.d/` directory. Example:

```
# printf '%s\n' "" "install freevxfs /bin/false" >> /etc/modprobe.d/60-freevxfs.conf
```

Create a file ending in `.conf` with `blacklist freevxfs` in the `/etc/modprobe.d/` directory.

Example:

```
# printf '%s\n' "" "blacklist freevxfs" >> /etc/modprobe.d/60-freevxfs.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-3"></a>

### 1.1.1.3 Ensure hfs kernel module is not available (Automated)

*PDF pages 31-33*

> **Derived for automation** (not CIS text): kernel modules: hfs

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `hfs` filesystem type is a hierarchical filesystem that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Verify the `hfs` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `hfs` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="hfs" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `hfs` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `hfs` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `hfs` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `hfs` kernel module is not loaded:

```
# lsmod | grep 'hfs'
```

Nothing should be returned.

Run the following command to verify the `hfs` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+hfs\b'
```

Verify the output includes:

```
blacklist hfs
 -AND-
install hfs /bin/false
 -OR-
install hfs /bin/true
```

Example output:

```
blacklist hfs
install hfs /bin/false
```

#### Remediation

Unload and disable the `hfs` kernel module.

1. Run the following commands to unload the `hfs` kernel module:

```
modprobe -r hfs 2>/dev/null
rmmod hfs 2>/dev/null
```

2. Perform the following to disable the `hfs` kernel module:

Create a file ending in `.conf` with `install hfs /bin/false` in the `/etc/modprobe.d/` directory. Example:

```
# printf '%s\n' "" "install hfs /bin/false" >> /etc/modprobe.d/60-hfs.conf
```

Create a file ending in `.conf` with `blacklist hfs` in the `/etc/modprobe.d/` directory.

Example:

```
printf '%s\n' "" "blacklist hfs" >> /etc/modprobe.d/60-hfs.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-4"></a>

### 1.1.1.4 Ensure hfsplus kernel module is not available (Automated)

*PDF pages 34-36*

> **Derived for automation** (not CIS text): kernel modules: hfsplus

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `hfsplus` filesystem type is a hierarchical filesystem designed to replace `hfs` that allows you to mount Mac OS filesystems.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Verify the `hfsplus` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `hfsplus` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="hfsplus" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `hfsplus` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `hfsplus` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `hfsplus` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `hfsplus` kernel module is not loaded:

```
# lsmod | grep 'hfsplus'
```

Nothing should be returned.

Run the following command to verify the `hfsplus` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+hfsplus\b'
```

Verify the output includes:

```
blacklist hfsplus
 -AND-
install hfsplus /bin/false
 -OR-
install hfsplus /bin/true
```

Example output:

```
blacklist hfsplus
install hfsplus /bin/false
```

#### Remediation

Unload and disable the `hfsplus` kernel module.

1. Run the following commands to unload the `hfsplus` kernel module:

```
# modprobe -r hfsplus 2>/dev/null
# rmmod hfsplus 2>/dev/null
```

2. Perform the following to disable the `hfsplus` kernel module:

Create a file ending in `.conf` with `install hfsplus /bin/false` in the `/etc/modprobe.d/` directory. Example:

```
# printf '%s\n' "" "install hfsplus /bin/false" >> /etc/modprobe.d/60-hfsplus.conf
```

Create a file ending in `.conf` with `blacklist hfsplus` in the `/etc/modprobe.d/` directory.

Example:

```
# printf '%s\n' "" "blacklist hfsplus" >> /etc/modprobe.d/60-hfsplus.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-5"></a>

### 1.1.1.5 Ensure jffs2 kernel module is not available (Automated)

*PDF pages 37-39*

> **Derived for automation** (not CIS text): kernel modules: jffs2

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `jffs2` (journaling flash filesystem 2) filesystem type is a log-structured filesystem used in flash memory devices.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Audit

Verify the `jffs2` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `jffs2` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="jffs2" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `jffs2` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `jffs2` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `jffs2` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `jffs2` kernel module is not loaded:

```
lsmod | grep 'jffs2'
```

Nothing should be returned.

Run the following command to verify the `jffs2` kernel module is not loadable:

```
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+jffs2\b'
```

Verify the output includes:

```
blacklist jffs2
 -AND-
install jffs2 /bin/false
 -OR-
install jffs2 /bin/true
```

Example output:

```
blacklist jffs2
install jffs2 /bin/false
```

#### Remediation

Unload and disable the `jffs2` kernel module.

1. Run the following commands to unload the `jffs2` kernel module:

```
# modprobe -r jffs2 2>/dev/null
# rmmod jffs2 2>/dev/null
```

2. Perform the following to disable the `jffs2` kernel module:

Create a file ending in `.conf` with `install jffs2 /bin/false` in the `/etc/modprobe.d/` directory. Example:

```
# printf '%s\n' "" "install jffs2 /bin/false" >> /etc/modprobe.d/60-jffs2.conf
```

Create a file ending in `.conf` with `blacklist jffs2` in the `/etc/modprobe.d/` directory.

Example:

```
# printf '%s\n' "" "blacklist jffs2" >> /etc/modprobe.d/60-jffs2.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-6"></a>

### 1.1.1.6 Ensure overlay kernel module is not available (Automated)

*PDF pages 40-43*

> **Derived for automation** (not CIS text): kernel modules: overlay overlayfs

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The Linux `overlay` kernel module, commonly referred to as Overlayfs, is a union mount filesystem. It allows the user to overlay one file system on top of another, and creates a single, unified view.

#### Rationale

The `overlay` kernel module has known CVE's: CVE-2023-32629, CVE-2023-2640, and CVE-2023-0386. Disabling the `overlay` kernel module reduces the local attack surface by removing support for unnecessary filesystem types and mitigates potential risks associated with unauthorized execution of setuid files, enhancing the overall system security.

#### Impact

**WARNING: If Container applications such as Docker, Kubernetes, Podman, Linux** **Containers (LXC), etc. are in use proceed with caution and consider the impact on** **containerized workloads, as disabling the** `overlay` **may severely disrupt** **containerization.**

#### Audit

Verify the `overlay` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `overlay` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="overlayfs" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `overlay` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `overlay` kernel module as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `overlay` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `overlay` kernel module is not loaded:

```
# lsmod | grep 'overlay'
```

Nothing should be returned

Run the following command to verify the `overlay` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+overlay\b'
```

Verify the output includes:

```
blacklist overlay
 -AND-
install overlay /bin/false
 -OR-
install overlay /bin/true
```

Example output:

```
blacklist overlay
install overlay /bin/false
```

#### Remediation

Unload and disable the `overlay` kernel module.

1. Run the following commands to unload the `overlay` kernel module:

```
# modprobe -r overlay 2>/dev/null
# rmmod overlay 2>/dev/null
```

2. Perform the following to disable the `overlay` kernel module:

Create a file ending in `.conf` with `install overlay /bin/false` in the `/etc/modprobe.d/` directory Example:

```
# printf '%s\n' "" "install overlay /bin/false" >> /etc/modprobe.d/60-overlay.conf
```

Create a file ending in `.conf` with `blacklist overlay` in the `/etc/modprobe.d/` directory

Example:

```
# printf '%s\n' "" "blacklist overlay" >> /etc/modprobe.d/60-overlay.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

4. https://docs.kernel.org/filesystems/overlayfs.html

5. https://wiki.archlinux.org/title/Overlay_filesystem

6. https://cve.mitre.org/cgi-bin/cvekey.cgi?keyword=overlayfs

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-7"></a>

### 1.1.1.7 Ensure squashfs kernel module is not available (Automated)

*PDF pages 44-46*

> **Derived for automation** (not CIS text): kernel modules: squashfs; STIG ALMA-09-030160

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `squashfs` filesystem type is a compressed read-only Linux filesystem embedded in small footprint systems. A `squashfs` image can be used without having to first decompress the image.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Impact

As Snap packages utilize `squashfs` as a compressed filesystem, disabling `squashfs` will cause Snap packages to fail.

`Snap` application packages of software are self-contained and work across a range of Linux distributions. This is unlike traditional Linux package management approaches, like APT or RPM, which require specifically adapted packages per Linux distribution on an application update and delay therefore application deployment from developers to their software's end-user. Snaps themselves have no dependency on any external store ("App store"), can be obtained from any source and can be therefore used for upstream software deployment.

#### Audit

Verify the `squashfs` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `squashfs` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="squashfs" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `squashfs` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `squashfs` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `squashfs` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `squashfs` kernel module is not loaded:

```
# lsmod | grep 'squashfs'
```

Nothing should be returned.

Run the following command to verify the `squashfs` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+squashfs\b'
```

Verify the output includes:

```
blacklist squashfs
 -AND-
install squashfs /bin/false
 -OR-
install squashfs /bin/true
```

Example output:

```
blacklist squashfs
install squashfs /bin/false
```

#### Remediation

Unload and disable the `squashfs` kernel module.

1. Run the following commands to unload the `squashfs` kernel module:

```
# modprobe -r squashfs 2>/dev/null
# rmmod squashfs 2>/dev/null
```

2. Perform the following to disable the `squashfs` kernel module:

Create a file ending in `.conf` with `install squashfs /bin/false` in the `/etc/modprobe.d/` directory. Example:

```
# printf '%s\n' "" "install squashfs /bin/false" >> /etc/modprobe.d/60-squashfs.conf
```

Create a file ending in `.conf` with `blacklist squashfs` in the `/etc/modprobe.d/` directory.

Example:

```
# printf '%s\n' "" "blacklist squashfs" >> /etc/modprobe.d/60-squashfs.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

4. STIG ID: ALMA-09-030160 | RULE ID: SV-269346r1050228 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-8"></a>

### 1.1.1.8 Ensure udf kernel module is not available (Automated)

*PDF pages 47-49*

> **Derived for automation** (not CIS text): kernel modules: udf; STIG ALMA-09-030380

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `udf` filesystem type is the universal disk format used to implement ISO/IEC 13346 and ECMA-167 specifications. This is an open vendor filesystem type for data storage on a broad range of media. This filesystem type is necessary to support writing DVDs and newer optical disc formats.

#### Rationale

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it.

#### Impact

Microsoft Azure requires the usage of `udf`.

`udf` **should not** be disabled on systems run on Microsoft Azure.

#### Audit

Verify the `udf` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `udf` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="udf" l_mod_type="fs"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `udf` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `udf` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `udf` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `udf` kernel module is not loaded:

```
# lsmod | grep 'udf'
```

Nothing should be returned

Run the following command to verify the `udf` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+udf\b'
```

Verify the output includes:

```
blacklist udf
 -AND-
install udf /bin/false
 -OR-
install udf /bin/true
```

Example output:

```
blacklist udf
install udf /bin/false
```

#### Remediation

Unload and disable the `udf` kernel module.

1. Run the following commands to unload the `udf` kernel module:

```
# modprobe -r udf 2>/dev/null
# rmmod udf 2>/dev/null
```

2. Perform the following to disable the `udf` kernel module:

Create a file ending in `.conf` with `install udf /bin/false` in the `/etc/modprobe.d/` directory Example:

```
# printf '%s\n' "" "install udf /bin/false" >> /etc/modprobe.d/60-udf.conf
```

Create a file ending in `.conf` with `blacklist udf` in the `/etc/modprobe.d/` directory

Example:

```
# printf '%s\n' "" "blacklist udf" >> /etc/modprobe.d/60-udf.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

4. STIG ID: ALMA-09-030380 | RULE ID: SV-269348r1050230 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-9"></a>

### 1.1.1.9 Ensure firewire-core kernel module is not available (Automated)

*PDF pages 50-52*

> **Derived for automation** (not CIS text): kernel modules: firewire_core firewire-core firewire; STIG RHEL-08-040026

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The IEEE 1394 (FireWire) is a serial bus standard for high-speed real-time communication.

#### Rationale

Disabling FireWire protects the system against exploitation of any flaws in its implementation.

#### Audit

Verify the `firewire-core` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `firewire-core` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="firewire" l_mod_type="drivers"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `firewire-core` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `firewire-core` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `firewire-core` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `firewire-core` kernel module is not loaded:

```
# lsmod | grep -P -- 'firewire(_|-)core'
```

Nothing should be returned

Run the following command to verify the `firewire-core` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+firewire(_|-)core\b'
```

Verify the output includes:

```
blacklist firewire_core
 -AND-
install firewire_core /bin/false
 -OR-
install firewire_core /bin/true
```

Example output:

```
blacklist firewire_core
install firewire_core /bin/false
```

#### Remediation

Unload and disable the `firewire-core` kernel module.

1. Run the following commands to unload the `firewire-core` kernel module:

```
# modprobe -r firewire-core 2>/dev/null
# rmmod firewire-core 2>/dev/null
```

2. Perform the following to disable the `firewire-core` kernel module:

Create a file ending in `.conf` with `install firewire-core /bin/false` in the `/etc/modprobe.d/` directory Example:

```
# printf '%s\n' "" "install firewire-core /bin/false" >> /etc/modprobe.d/60-firewire-core.conf
```

Create a file ending in `.conf` with `blacklist firewire-core` in the `/etc/modprobe.d/` directory

Example:

```
# printf '%s\n' "" "blacklist firewire-core" >> /etc/modprobe.d/60-firewire-core.conf
```

#### References

1. CCI-000381

2. NIST SP 800-53 :: CM-7

3. NIST SP 800-53A :: CM-7.1 (ii)

4. STIG ID: RHEL-08-040026 | RULE ID: SV-230499r1069315 | CAT III

5. STIG ID: OL08-00-040026 | RULE ID: SV-248834r958478 | CAT III

6. STIG ID: RHEL-09-213055 | RULE ID: SV-257806r1044859 | CAT II

7. STIG ID: OL09-00-000042 | RULE ID: SV-271445r1091047 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-1-1-10"></a>

### 1.1.1.10 Ensure usb-storage kernel module is not available (Automated)

*PDF pages 53-56*

> **Derived for automation** (not CIS text): kernel modules: usb_storage usb-storage; STIG RHEL-08-040080

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

USB storage provides a means to transfer and store files ensuring persistence and availability of the files independent of network connection status. Its popularity and utility has led to USB-based malware being a simple and common means for network infiltration and a first step to establishing a persistent threat within a networked environment.

#### Rationale

Restricting USB access on the system will decrease the physical attack surface for a device and diminish the possible vectors to introduce malware.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163

#### Impact

Disabling the `usb-storage` module will disable any usage of USB storage devices.

If requirements and local site policy allow the use of such devices, other solutions should be configured accordingly instead. One example of a commonly used solution is `USBGuard`.

#### Audit

Verify the `usb-storage` kernel module is not available on the system or has been disabled.

1. Run the following script to determine if the `usb-storage` kernel module is available on the system:

```
#!/usr/bin/env bash

{
   l_mod_name="usb-storage" l_mod_type="drivers"
   while IFS= read -r l_mod_path; do
      if [ -d "$l_mod_path/${l_mod_name//-/\/}" ] &&  \
      [ -n "$(ls -A "$l_mod_path/${l_mod_name//-/\/}")" ]; then
         printf '%s\n' "$l_mod_name exists in $l_mod_path"
      fi
   done < <(readlink -e /usr/lib/modules/**/kernel/$l_mod_type \
   || readlink -e /lib/modules/**/kernel/$l_mod_type)
}
```

If nothing is returned, the `usb-storage` kernel module is not available on the system and no further audit steps are required.

**Note:** Some systems may include the `usb-storage` filesystem as part of the kernel opposed to being available as a kernel module. In this case, the above audit will not return anything. This is also considered a passing state.

**If anything is returned by the above script:**

2. Verify the `usb-storage` kernel module is not loaded and not loadable by performing the following:

Run the following command to verify the `usb-storage` kernel module is not loaded:

```
# lsmod | grep -P -- 'usb(_|-)storage'
```

Nothing should be returned Run the following command to verify the `usb-storage` kernel module is not loadable:

```
# modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+usb_storage\b'
```

Verify the output includes:

```
blacklist usb_storage
 -AND-
install usb_storage /bin/false
 -OR-
install usb_storage /bin/true
```

Example output:

```
blacklist usb_storage
install usb_storage /bin/false
```

#### Remediation

Unload and disable the `usb-storage` kernel module.

1. Run the following commands to unload the `usb-storage` kernel module:

```
# modprobe -r usb-storage 2>/dev/null
# rmmod usb-storage 2>/dev/null
```

2. Perform the following to disable the `usb-storage` kernel module:

Create a file ending in `.conf` with `install usb_storage /bin/false` in the `/etc/modprobe.d/` directory Example:

```
# printf '%s\n' "" "install usb_storage /bin/false" >> /etc/modprobe.d/60-usb-storage.conf
```

Create a file ending in `.conf` with `blacklist usb_storage` in the `/etc/modprobe.d/` directory

Example:

```
# printf '%s\n' "" "blacklist usb_storage" >> /etc/modprobe.d/60-usb-storage.conf
```

#### References

1. CCI-000778 | CCI-001958 | CCI-003959

2. NIST SP 800-53 :: IA-3 | NIST SP 800-53 :: CM-7 (9) (b)

3. NIST SP 800-53A :: IA-3.1 (ii)

4. STIG ID: RHEL-08-040080 | RULE ID: SV-230503r1069316 | CAT II

5. STIG ID: OL08-00-040080 | RULE ID: SV-248837r986386 | CAT II

6. STIG ID: RHEL-09-291010 | RULE ID: SV-258034r1051267 | CAT II

7. STIG ID: ALMA-09-031370 | RULE ID: SV-269357r1050240 | CAT II

8. STIG ID: OL09-00-000047 | RULE ID: SV-271450r1092466 | CAT II

9. STIG ID: OL09-00-002332 | RULE ID: SV-271702r1091818 | CAT II

10. STIG ID: UBTU-22-291010 | RULE ID: SV-260540r986276 | CAT II

11. STIG ID: UBTU-24-300039 | RULE ID: SV-270718r1067128 | CAT II

12. STIG ID: SLES-15-010480 | RULE ID: SV-234856r958820 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 13.7 Manage USB Devices<br>If USB storage devices are required, enterprise software should be used that can configure systems to allow the use of specific devices. An inventory of such devices should be maintained. |  | ● | ● |

#### Additional Information

An alternative solution to disabling the usb-storage module may be found in USBGuard.

Use of USBGuard and construction of USB device policies should be done in alignment with site policy.

<a id="rec-1-1-1-11"></a>

### 1.1.1.11 Ensure unused filesystems kernel modules are not available (Manual)

*PDF pages 57-63*

> **Derived for automation** (not CIS text): kernel modules: gfs2

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Filesystem kernel modules are pieces of code that can be dynamically loaded into the Linux kernel to extend its filesystem capabilities, or so-called base kernel, of an operating system. Filesystem kernel modules are typically used to add support for new hardware (as device drivers), or for adding system calls.

#### Rationale

While loadable filesystem kernel modules are a convenient method of modifying the running kernel, this can be abused by attackers on a compromised system to prevent detection of their processes or files, allowing them to maintain control over the system. Many rootkits make use of loadable filesystem kernel modules in this way.

Removing support for unneeded filesystem types reduces the local attack surface of the system. If this filesystem type is not needed, disable it. The following filesystem kernel modules have known CVE's and should be made unavailable if no dependencies exist:

- `ceph` - CVE-2022-0670

- `cifs` - CVE-2022-29869

- `exfat` CVE-2022-29973

- `ext` CVE-2022-1184

- `fat` CVE-2022-22043

- `fscache` CVE-2022-3630

- `fuse` CVE-2023-0386

- `gfs2` CVE-2023-3212

- `nfs_common` CVE-2023-6660

- `nfsd` CVE-2022-43945

- `smbfs_common` CVE-2022-2585

#### Impact

This list may be quite extensive and covering all edges cases is difficult. Therefore, it's crucial to carefully consider the implications and dependencies before making any changes to the filesystem kernel module configurations.

#### Audit

Verify filesystem kernel modules that are not in use on the system are disabled. Review currently loaded kernel modules to ensure they are needed and conform to local site policy.

**Note:** The "Audit script" included at the bottom of the "Audit Procedure" will perform the steps included below.

1. Run the following command to generate a list of filesystem types currently mounted on the system.

```
# findmnt -Dkerno fstype | sort -u
```

Review the output. These filesystem types should either be excluded from the audit or if no longer needed, unmounted and disabled.

Example output:

```
devtmpfs
ext4
tmpfs
vfat
```

2. Run the following script to generate a list of all file system kernel modules currently installed on the system:

```
#!/usr/bin/env bash

{
   l_search="$(readlink -e /usr/lib/modules/ || readlink -e /lib/modules/)"
   a_module=()
   while IFS= read -r -d $'\0' l_module_dir; do
      if [ ! "$(basename "$l_module_dir")" = "nls" ]; then
         while IFS= read -r -d $'\0' l_module_file; do
            l_mname="$(basename "$l_module_file" | cut -d'.' -f1)"
            if [ -f "$l_module_file" ] && ! grep -Psiq -- '\b'"$l_mname"'\b'
\
            <<< "${a_module[*]}"; then
               a_module+=("$l_mname")
            fi
         done < <(find -L "$l_module_dir" -mindepth 1 -maxdepth 1 -type f -print0)
      fi
   done < <(find "$l_search"/**/kernel/fs/ -mindepth 1 -maxdepth 1 -type d ! -empty -print0)
   printf '%s\n' "" "${a_module[@]}"
}
```

The output is a list of the kernel modules included in the `/usr/lib/modules/{KERNEL_VERSION}/kernel/fs/` or `/lib/modules/{KERNEL_VERSION}/kernel/fs/` directories. This list has been sorted to be unique values, ignore items in the `nls` directory, and added to an array called `a_module`.

3. Run the following command to generate a list of modules currently loaded into the kernel:

```
# lsmod
```

4. compare the output from the list generated in step 2 to the list of loaded modules generated by the `lsmod` command in step 3. Any module appearing in both lists is currently loaded into the kernel. Review these to verify they are needed and approved by local site policy

5. Run the following command to generate a list of modules that are set to be Deny Listed: `blacklist {MODULE_NAME}`, and/or set be be not loadable: `install` `{MODULE_NAME} /bin/false` or `install {MODULE_NAME} /bin/true`:

```
# modprobe --showconfig | grep -Pi -- '^\h*(blacklist|install)\h+'
```

6. Verify all modules in the output from the list generated in step 2 are both Deny Listed: `blacklist {MODULE_NAME}` and set to be not loadable: `install` `{MODULE_NAME} /bin/false` or `install {MODULE_NAME} /bin/true`.

**Audit Script below:**

```
#!/usr/bin/env bash

{
   a_check=() a_output=() a_module=() a_output2=() a_output3=()
   l_search="$(readlink -e /usr/lib/modules/ || readlink -e /lib/modules/)"
   IFS=$'\n' read -r -d '' -a a_mounted < <(findmnt -Dkerno fstype \
   | sort -u && printf '\0' )
   IFS=$'\n' read -r -d '' -a a_lsmod < <(lsmod | awk '{print $1}' && printf '\0' )
   IFS=$'\n' read -r -d '' -a a_showconfig < <(modprobe --showconfig | \
   grep -Pi -- '^\h*(blacklist|install)\h+' && printf '\0')
   while IFS= read -r -d $'\0' l_module_dir; do
      if [ ! "$(basename "$l_module_dir")" = "nls" ]; then
         while IFS= read -r -d $'\0' l_module_file; do
            l_mname="$(basename "$l_module_file" | cut -d'.' -f1)"
            if [ -f "$l_module_file" ] && ! grep -Psiq -- '\b'"$l_mname"'\b' <<< "${a_module[*]}"; then
               a_module+=("$l_mname")
            fi
         done < <(find -L "$l_module_dir" -mindepth 1 -maxdepth 1 -type f -print0)
      fi
   done < <(find "$l_search"/**/kernel/fs/ -mindepth 1 -maxdepth 1 -type d ! -empty -print0)
   for l_module in "${a_module[@]}"; do
      if grep -Psoiq -- '\b'"$l_module"'\b' <<< "${a_mounted[*]}"; then
         a_output+=("  - \"$l_module\"")
      elif grep -Psoiq -- '\b'"$l_module"'\b' <<< "${a_lsmod[*]}"; then
         a_output2+=("  - \"$l_module\"")
      elif ! grep -Psioq -- '\binstall\h+'"${l_module//-/_}"'\h+\H+\b' <<< "${a_showconfig[*]}" || \
      ! grep -Psioq -- '\bblacklist\h+'"${l_module//-/_}"'\b' <<< "${a_showconfig[*]}"; then
         a_output3+=("  - \"$l_module\"")
      fi
   done
   [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "" \
   "- There are \"${#a_output[@}]}\" kernel modules currently mounted:" "${a_output[@]}"
   [ "${#a_output2[@]}" -gt 0 ] && printf '%s\n' "" \
   "- There are \"${#a_output2[@]}\" kernel modules currently loaded:" "${a_output2[@]}"
   [ "${#a_output3[@]}" -gt 0 ] && printf '%s\n' "" \
   "- There are \"${#a_output3[@]}\" Kernel modules currently loadable:" "${a_output3[@]}"
}
```

**WARNING**: disabling or denylisting filesystem modules that are in use on the system may be FATAL. It is extremely important to thoroughly review this list.

#### Remediation

**- IF -** the module is available in the running kernel:

- Unload the filesystem kernel module from the kernel

- Create a file ending in `.conf` with install filesystem kernel modules `/bin/false` in the `/etc/modprobe.d/` directory

- Create a file ending in `.conf` with deny list filesystem kernel modules in the `/etc/modprobe.d/` directory

**WARNING**: unloading, disabling or denylisting filesystem modules that are in use on the system may be FATAL. It is extremely important to thoroughly review the filesystems returned by the audit before following the remediation procedure. Example of unloading the `gfs2`kernel module:

```
modprobe -r gfs2 2>/dev/null
rmmod gfs2 2>/dev/null
```

Example of fully disabling the `gfs2` kernel module:

```
printf '%s\n' "" "blacklist gfs2" "install gfs2 /bin/false" >> /etc/modprobe.d/gfs2.conf
```

**Note:**

- Disable a kernel module by modifying the command above for each unused filesystem kernel module

- The example `gfs2` must be updated with the appropriate module name for the command or example script bellow to run correctly.

**Below is an example script that can be modified to use on various filesystem** **kernel modules manual remediation process:**

Example Script

```
#!/usr/bin/env bash

{
   a_output2=(); a_output3=(); l_dl="" # Initialize arrays and clear
variables
   l_mod_name="gfs2" # set module name
   l_mod_type="fs" # set module type
   l_mod_path="$(readlink -f /usr/lib/modules/**/kernel/$l_mod_type || readlink -f /lib/modules/**/kernel/$l_mod_type)"
   f_module_fix()
   {
      l_dl="y" # Set to ignore duplicate checks
      a_showconfig=() # Create array with modprobe output
      while IFS= read -r l_showconfig; do
         a_showconfig+=("$l_showconfig")
      done < <(modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+'"${l_mod_name//-/_}"'\b')
      if  lsmod | grep "$l_mod_name" &> /dev/null; then # Check if the module is currently loaded
         a_output2+=(" - unloading kernel module: \"$l_mod_name\"")
         modprobe -r "$l_mod_name" 2>/dev/null; rmmod "$l_mod_name" 2>/dev/null
      fi
      if ! grep -Pq -- '\binstall\h+'"${l_mod_name//-/_}"'\h+(\/usr)?\/bin\/(true|false)\b' <<< "${a_showconfig[*]}"; then
         a_output2+=(" - setting kernel module: \"$l_mod_name\" to \"$(readlink -f /bin/false)\"")
         printf '%s\n' "install $l_mod_name $(readlink -f /bin/false)" >> /etc/modprobe.d/"$l_mod_name".conf
      fi
      if ! grep -Pq -- '\bblacklist\h+'"${l_mod_name//-/_}"'\b' <<< "${a_showconfig[*]}"; then
         a_output2+=(" - denylisting kernel module: \"$l_mod_name\"")
         printf '%s\n' "blacklist $l_mod_name" >> /etc/modprobe.d/"$l_mod_name".conf
      fi
   }
   for l_mod_base_directory in $l_mod_path; do # Check if the module exists
on the system
      if [ -d "$l_mod_base_directory/${l_mod_name/-/\/}" ] && [ -n "$(ls -A "$l_mod_base_directory/${l_mod_name/-/\/}")" ]; then
         a_output3+=("  - \"$l_mod_base_directory\"")
         [[ "$l_mod_name" =~ overlay ]] && l_mod_name="${l_mod_name::-2}"
         [ "$l_dl" != "y" ] && f_module_fix
      else
         echo -e " - kernel module: \"$l_mod_name\" doesn't exist in \"$l_mod_base_directory\""
      fi
   done
   [ "${#a_output3[@]}" -gt 0 ] && printf '%s\n' "" " -- INFO --" " - module: \"$l_mod_name\" exists in:" "${a_output3[@]}"
   [ "${#a_output2[@]}" -gt 0 ] && printf '%s\n' "" "${a_output2[@]}" || printf '%s\n' "" " - No changes needed"
   printf '%s\n' "" " - remediation of kernel module: \"$l_mod_name\" complete" ""
}
```

#### References

1. https://cve.mitre.org/cgi-bin/cvekey.cgi?keyword=filesystem

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 1.1.2 Configure Filesystem Partitions

Directories that are used for system-wide functions can be further protected by placing them on separate partitions. This provides protection for resource exhaustion and enables the use of mounting options that are applicable to the directory's intended use. Users' data can be stored on separate partitions and have stricter mount options. A user partition is a filesystem that has been established for use by the users and does not contain software for system operations.

The recommendations in this section are easier to perform during initial system installation. If the system is already installed, it is recommended that a full backup be performed before repartitioning the system.

**Note:**

**-IF-** you are repartitioning a system that has already been installed (This may require the system to be in single-user mode):

- Mount the new partition to a temporary mountpoint e.g. `mount /dev/sda2 /mnt`

- Copy data from the original partition to the new partition. e.g. `cp -a /var/tmp/*` `/mnt`

- Verify that all data is present on the new partition. e.g. `ls -la /mnt`

- Unmount the new partition. e.g. `umount /mnt`

- Remove the data from the original directory that was in the old partition. e.g. `rm` `-Rf /var/tmp/*` Otherwise it will still consume space in the old partition that will be masked when the new filesystem is mounted.

- Mount the new partition to the desired mountpoint. e.g. `mount /dev/sda2` `/var/tmp`

- Update `/etc/fstab` with the new mountpoint. e.g. `/dev/sda2 /var/tmp xfs` `defaults,rw,nosuid,nodev,noexec,relatime 0 0`

## 1.1.2.1 Configure /tmp

The `/tmp` directory is a world-writable directory used to store data used by the system and user applications for a short period of time. This data should have no expectation of surviving a reboot, as this directory is intended to be emptied after each reboot.

<a id="rec-1-1-2-1-1"></a>

### 1.1.2.1.1 Ensure /tmp is tmpfs or a separate partition (Automated)

*PDF pages 66-69*

> **Derived for automation** (not CIS text): systemctl is-enabled: tmp.mount; systemctl unmask: tmp.mount; STIG RHEL-08-010543

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/tmp` directory is a world-writable directory used for temporary storage by all users and some applications.

**Note:** If an entry for `/tmp` exists in `/etc/fstab` it will take precedence over entries in a systemd unit file. There is an exception to this when a system is diskless and connected to iSCSI, entries in `/etc/fstab` may not take precedence over a systemd unit file.

#### Rationale

Making `/tmp` its own file system allows an administrator to set additional mount options such as the `noexec` option on the mount, making `/tmp` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hard link to a system `setuid` program and wait for it to be updated. Once the program was updated, the hard link would be broken, and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

This can be accomplished by either mounting `tmpfs` to `/tmp`, or creating a separate partition for `/tmp`.

#### Impact

By design files saved to `/tmp` should have no expectation of surviving a reboot of the system. `tmpfs` is ram based and all files stored to `tmpfs` will be lost when the system is rebooted.

If files need to be persistent through a reboot, they should be saved to `/var/tmp` not `/tmp`.

Since the `/tmp` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to `tmpfs` or a separate partition.

Running out of `/tmp` space is a problem regardless of what kind of filesystem lies under it, but in a configuration where `/tmp` is not a separate file system it will essentially have the whole disk available, as the default installation only creates a single `/` partition. On the other hand, a RAM-based `/tmp` (as with `tmpfs`) will almost certainly be much smaller, which can lead to applications filling up the filesystem much more easily. Another alternative is to create a dedicated partition for `/tmp` from a separate volume or disk. One of the downsides of a disk-based dedicated partition is that it will be slower than `tmpfs` which is RAM-based.

#### Audit

Run the following command and verify the output shows that `/tmp` is mounted. Particular requirements pertaining to mount options are covered in ensuing sections.

```
# findmnt -kn /tmp
```

Example output:

```
/tmp   tmpfs  tmpfs  rw,nosuid,nodev,noexec
```

Ensure that systemd will mount the `/tmp` partition at boot time.

```
# systemctl is-enabled tmp.mount
```

Example output:

```
generated
```

Verify output is not `masked` or `disabled`.

**Note:** By default, systemd will output `generated` if there is an entry in `/etc/fstab` for `/tmp`. This just means systemd will use the entry in `/etc/fstab` instead of its default unit file configuration for `/tmp`.

#### Remediation

First ensure that systemd is correctly configured to ensure that `/tmp` will be mounted at boot time.

```
# systemctl unmask tmp.mount
```

For specific configuration requirements of the `/tmp` mount for your environment, modify `/etc/fstab`.

Example of using `tmpfs` with specific mount options:

```
tmpfs
        /tmp
               tmpfs     defaults,rw,nosuid,nodev,noexec,relatime,size=2G  0 0
```

**Note:** the `size=2G` is an example of setting a specific size for `tmpfs`.

Example of using a volume or disk with specific mount options. The source location of the volume or disk will vary depending on your environment:

```
<device> /tmp    <fstype>    defaults,nodev,nosuid,noexec   0 0
```

#### References

1. https://www.freedesktop.org/wiki/Software/systemd/APIFileSystems/

2. https://www.freedesktop.org/software/systemd/man/systemd-fstab-generator.html

3. https://www.kernel.org/doc/Documentation/filesystems/tmpfs.txt

4. CCI-000366

5. NIST SP 800-53 :: CM-6 b

6. NIST SP 800-53A :: CM-6.1 (iv)

7. STIG ID: RHEL-08-010543 | RULE ID: SV-230295r1017106 | CAT II

8. STIG ID: RHEL-09-231015 | RULE ID: SV-257844r1044918 | CAT II

9. STIG ID: ALMA-09-025540 | RULE ID: SV-269305r1050187 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

`/tmp` can be configured to use `tmpfs`.

`tmpfs` puts everything into the kernel internal caches and grows and shrinks to accommodate the files it contains and is able to swap unneeded pages out to swap space. It has maximum size limits which can be adjusted on the fly via `mount -o` `remount`.

Since `tmpfs` lives completely in the page cache and on swap, all `tmpfs` pages will be shown as "Shmem" in `/proc/meminfo` and "Shared" in `free`. Notice that these counters also include shared memory. The most reliable way to get the count is using `df` and `du`.

`tmpfs` has three mount options for sizing:

- `size`: The limit of allocated bytes for this `tmpfs` instance. The default is half of your physical RAM without swap. If you oversize your `tmpfs` instances the machine will deadlock since the OOM handler will not be able to free that memory.

- `nr_blocks`: The same as size, but in blocks of PAGE_SIZE.

- `nr_inodes`: The maximum number of inodes for this instance. The default is half of the number of your physical RAM pages, or (on a machine with highmem) the number of lowmem RAM pages, whichever is the lower.

These parameters accept a suffix k, m or g and can be changed on remount. The size parameter also accepts a suffix % to limit this `tmpfs` instance to that percentage of your physical RAM. The default, when neither `size` nor `nr_blocks` is specified, is `size=50%`.

<a id="rec-1-1-2-1-2"></a>

### 1.1.2.1.2 Ensure nodev option set on /tmp partition (Automated)

*PDF pages 70-71*

> **Derived for automation** (not CIS text): mount /tmp: nodev; STIG RHEL-08-040123

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in `/tmp`.

#### Audit

**- IF -** a separate partition exists for `/tmp`, verify that the `nodev` option is set.

Run the following command to verify that the `nodev` mount option is set.

Example:

```
# findmnt -kn /tmp | grep -v nodev

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/tmp`.

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/tmp` partition.

Example:

```
<device> /tmp    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/tmp` with the configured options:

```
# mount -o remount /tmp
```

#### References

1. CCI-001764

2. NIST SP 800-53 :: CM-7 (2)

3. STIG ID: RHEL-08-040123 | RULE ID: SV-230511r958804 | CAT II

4. STIG ID: RHEL-09-231125 | RULE ID: SV-257866r958804 | CAT II

5. STIG ID: ALMA-09-026860 | RULE ID: SV-269317r1050199 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

See the fstab(5) manual page for more information.

<a id="rec-1-1-2-1-3"></a>

### 1.1.2.1.3 Ensure nosuid option set on /tmp partition (Automated)

*PDF pages 72-73*

> **Derived for automation** (not CIS text): mount /tmp: nosuid; STIG RHEL-08-040124

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/tmp`.

#### Audit

**- IF -** a separate partition exists for `/tmp`, verify that the `nosuid` option is set.

Run the following command to verify that the `nosuid` mount option is set.

Example:

```
# findmnt -kn /tmp | grep -v nosuid

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/tmp`.

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/tmp` partition.

Example:

```
<device> /tmp    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/tmp` with the configured options:

```
# mount -o remount /tmp
```

#### References

1. CCI-001764

2. NIST SP 800-53 :: CM-7 (2)

3. STIG ID: RHEL-08-040124 | RULE ID: SV-230512r958804 | CAT II

4. STIG ID: RHEL-09-231135 | RULE ID: SV-257868r958804 | CAT II

5. STIG ID: ALMA-09-027080 | RULE ID: SV-269319r1050201 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

See the fstab(5) manual page for more information.

<a id="rec-1-1-2-1-4"></a>

### 1.1.2.1.4 Ensure noexec option set on /tmp partition (Automated)

*PDF pages 74-75*

> **Derived for automation** (not CIS text): mount /tmp: noexec; STIG RHEL-08-040125

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/tmp`.

#### Impact

Setting the `noexec` option on `/tmp` may prevent installation and/or updating of some 3rd party software.

#### Audit

**- IF -** a separate partition exists for `/tmp`, verify that the `noexec` option is set.

Run the following command to verify that the `noexec` mount option is set.

Example:

```
# findmnt -kn /tmp | grep -v noexec

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/tmp`.

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/tmp` partition.

Example:

```
<device> /tmp    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/tmp` with the configured options:

```
# mount -o remount /tmp
```

#### References

1. CCI-001764

2. NIST SP 800-53 :: CM-7 (2)

3. STIG ID: RHEL-08-040125 | RULE ID: SV-230513r958804 | CAT II

4. STIG ID: RHEL-09-231130 | RULE ID: SV-257867r958804 | CAT II

5. STIG ID: ALMA-09-026970 | RULE ID: SV-269318r1050200 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

See the fstab(5) manual page for more information.

## 1.1.2.2 Configure /dev/shm

The `/dev/shm` directory is a world-writable directory that can function as shared memory that facilitates inter process communication (IPC)

<a id="rec-1-1-2-2-1"></a>

### 1.1.2.2.1 Ensure /dev/shm is tmpfs (Automated)

*PDF pages 77-78*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/dev/shm` directory is a world-writable directory that can function as shared memory that facilitates inter process communication (IPC).

#### Rationale

Making `/dev/shm` its own file system as `tmpfs` allows an administrator to set additional mount options such as the `noexec` option on the mount, making `/dev/shm` useless for an attacker to install executable code. It would also prevent an attacker from establishing a hard link to a system `setuid` program and wait for it to be updated. Once the program was updated, the hard link would be broken and the attacker would have his own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Impact

Since the `/dev/shm` directory is intended to be world-writable, there is a risk of resource exhaustion if it is not bound to a separate partition.

`/dev/shm` utilizing `tmpfs` can be resized using the `size={size}` parameter in the relevant entry in `/etc/fstab`.

#### Audit

**- IF -** `/dev/shm` is to be used on the system, run the following command and verify the output shows that `/dev/shm` is mounted. Particular requirements pertaining to mount options are covered in ensuing sections.

```
# findmnt -kn /dev/shm
```

Example output:

```
/dev/shm   tmpfs  tmpfs  rw,nosuid,nodev,noexec,relatime,seclabel
```

#### Remediation

For specific configuration requirements of the `/dev/shm` mount for your environment, modify `/etc/fstab`.

Example:

```
tmpfs
        /dev/shm
                       tmpfs defaults,rw,nosuid,nodev,noexec,relatime,size=2G  0 0
```

#### References

1. https://www.freedesktop.org/wiki/Software/systemd/APIFileSystems/

2. https://www.freedesktop.org/software/systemd/man/systemd-fstab-generator.html

3. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-2-2"></a>

### 1.1.2.2.2 Ensure nodev option set on /dev/shm partition (Automated)

*PDF pages 79-80*

> **Derived for automation** (not CIS text): mount /dev/shm: nodev; STIG RHEL-08-040120

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/dev/shm` filesystem is not intended to support devices, set this option to ensure that users cannot attempt to create special devices in `/dev/shm` partitions.

#### Audit

**- IF -** a separate partition exists for `/dev/shm`, verify that the `nodev` option is set.

```
# findmnt -kn /dev/shm | grep -v 'nodev'

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/dev/shm`.

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information.

Example:

```
tmpfs /dev/shm    tmpfs     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/dev/shm` with the configured options:

```
# mount -o remount /dev/shm
```

**Note:** It is recommended to use `tmpfs` as the device/filesystem type as `/dev/shm` is used as shared memory space by applications.

#### References

1. CCI-001764

2. NIST SP 800-53 :: CM-7 (2)

3. STIG ID: RHEL-08-040120 | RULE ID: SV-230508r958804 | CAT II

4. STIG ID: RHEL-09-231110 | RULE ID: SV-257863r958804 | CAT II

5. STIG ID: ALMA-09-026530 | RULE ID: SV-269314r1050196 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

Some distributions mount `/dev/shm` through other means and require `/dev/shm` to be added to `/etc/fstab` even though it is already being mounted on boot. Others may configure `/dev/shm` in other locations and may override `/etc/fstab` configuration. Consult the documentation appropriate for your distribution.

<a id="rec-1-1-2-2-3"></a>

### 1.1.2.2.3 Ensure nosuid option set on /dev/shm partition (Automated)

*PDF pages 81-82*

> **Derived for automation** (not CIS text): mount /dev/shm: nosuid; STIG RHEL-08-040121

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.

#### Audit

**- IF -** a separate partition exists for `/dev/shm`, verify that the `nosuid` option is set.

```
# findmnt -kn /dev/shm | grep -v 'nosuid'

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/dev/shm`.

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/dev/shm` partition. See the `fstab(5)` manual page for more information.

Example:

```
tmpfs /dev/shm    tmpfs     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/dev/shm` with the configured options:

```
# mount -o remount /dev/shm
```

**Note:** It is recommended to use `tmpfs` as the device/filesystem type as `/dev/shm` is used as shared memory space by applications.

#### References

1. CCI-001764

2. NIST SP 800-53 :: CM-7 (2)

3. STIG ID: RHEL-08-040121 | RULE ID: SV-230509r958804 | CAT II

4. STIG ID: RHEL-09-231120 | RULE ID: SV-257865r1044946 | CAT II

5. STIG ID: ALMA-09-026750 | RULE ID: SV-269316r1050198 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

Some distributions mount `/dev/shm` through other means and require `/dev/shm` to be added to `/etc/fstab` even though it is already being mounted on boot. Others may configure `/dev/shm` in other locations and may override `/etc/fstab` configuration. Consult the documentation appropriate for your distribution.

<a id="rec-1-1-2-2-4"></a>

### 1.1.2.2.4 Ensure noexec option set on /dev/shm partition (Automated)

*PDF pages 83-84*

> **Derived for automation** (not CIS text): mount /dev/shm: noexec; STIG RHEL-08-040122

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Setting this option on a file system prevents users from executing programs from shared memory. This deters users from introducing potentially malicious software on the system.

#### Audit

**- IF -** a separate partition exists for `/dev/shm`, verify that the `noexec` option is set.

```
# findmnt -kn /dev/shm | grep -v 'noexec'

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/dev/shm`.

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/dev/shm` partition.

Example:

```
tmpfs /dev/shm    tmpfs     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/dev/shm` with the configured options:

```
# mount -o remount /dev/shm
```

**Note:** It is recommended to use `tmpfs` as the device/filesystem type as `/dev/shm` is used as shared memory space by applications.

#### References

1. CCI-001764

2. NIST SP 800-53 :: CM-7 (2)

3. STIG ID: RHEL-08-040122 | RULE ID: SV-230510r958804 | CAT II

4. STIG ID: RHEL-09-231115 | RULE ID: SV-257864r958804 | CAT II

5. STIG ID: ALMA-09-026640 | RULE ID: SV-269315r1050197 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.1.2.3 Configure /home

Please note that home directories can be mounted anywhere and are not necessarily restricted to `/home`, nor restricted to a single location, nor is the name restricted in any way.

Finding user home directories can be done by looking in `/etc/passwd`, looking over the mounted file systems with `mount` or querying the relevant database with `getent`.

The following script can be run to find user's home directories:

```
#!/usr/bin/env bash

{
 l_valid_shells="^($(awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
 awk -v pat="$l_valid_shells" -F: '($1!~/^(root|halt|sync|shutdown|nfsnobody)$/ && ($3>='"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' || $3 != 65534) && $(NF) ~ pat)
{print $1 " - " $6}' /etc/passwd
}
```

<a id="rec-1-1-2-3-1"></a>

### 1.1.2.3.1 Ensure separate partition exists for /home (Automated)

*PDF pages 86-87*

> **Derived for automation** (not CIS text): mount /home: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `/home` directory is used to support disk storage needs of local users.

#### Rationale

The default installation only creates a single `/` partition. Since the `/home` directory contains user generated data, there is a risk of resource exhaustion. It will essentially have the whole disk available to fill up and impact the system as a whole. In addition, other operations on the system could fill up the disk unrelated to `/home` and impact all local users.

Configuring `/home` as its own file system allows an administrator to set additional mount options such as `noexec/nosuid/nodev`. These options limit an attacker's ability to create exploits on the system. In the case of `/home` options such as `usrquota/grpquota` may be considered to limit the impact that users can have on each other with regards to disk resource exhaustion. Other options allow for specific behavior. See `man mount` for exact details regarding filesystem-independent and filesystem-specific options.

As `/home` contains user data, care should be taken to ensure the security and integrity of the data and mount point.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/home` is mounted:

```
# findmnt -kn /home

/home   /dev/sdb  ext4  rw,nosuid,nodev,relatime,seclabel
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/home`.

For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. NIST SP 800-53 Rev. 5: CM-7

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

When modifying `/home` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multi-user mode.

<a id="rec-1-1-2-3-2"></a>

### 1.1.2.3.2 Ensure nodev option set on /home partition (Automated)

*PDF pages 88-89*

> **Derived for automation** (not CIS text): mount /home: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/home` filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in `/home`.

#### Audit

**- IF -** a separate partition exists for `/home`, verify that the `nodev` option is set.

Run the following command to verify that the `nodev` mount option is set.

Example:

```
# findmnt -kn /home | grep -v nodev
```

Nothing should be returned

#### Remediation

**- IF -** a separate partition exists for `/home`.

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/home` partition.

Example:

```
<device> /home    <fstype>     defaults,rw,nosuid,nodev,relatime  0 0
```

Run the following command to remount `/home` with the configured options:

```
# mount -o remount /home
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-3-3"></a>

### 1.1.2.3.3 Ensure nosuid option set on /home partition (Automated)

*PDF pages 90-91*

> **Derived for automation** (not CIS text): mount /home: nosuid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/home` filesystem is only intended for user file storage, set this option to ensure that users cannot create `setuid` files in `/home`.

#### Audit

**- IF -** a separate partition exists for `/home`, verify that the `nosuid` option is set.

Run the following command to verify that the `nosuid` mount option is set.

Example:

```
# findmnt -kn /home | grep -v nosuid
```

Nothing should be returned

#### Remediation

**- IF -** a separate partition exists for `/home`.

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/home` partition.

Example:

```
<device> /home    <fstype>     defaults,rw,nosuid,nodev,relatime  0 0
```

Run the following command to remount `/home` with the configured options:

```
# mount -o remount /home
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.1.2.4 Configure /var

The `/var` directory is used by daemons and other system services to temporarily store dynamic data. Some directories created by these processes may be world-writable.

<a id="rec-1-1-2-4-1"></a>

### 1.1.2.4.1 Ensure separate partition exists for /var (Automated)

*PDF pages 93-94*

> **Derived for automation** (not CIS text): mount /var: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `/var` directory is used by daemons and other system services to temporarily store dynamic data. Some directories created by these processes may be world-writable.

#### Rationale

The reasoning for mounting `/var` on a separate partition is as follows.

The default installation only creates a single `/` partition. Since the `/var` directory may contain world writable files and directories, there is a risk of resource exhaustion. It will essentially have the whole disk available to fill up and impact the system. In addition, other operations on the system could fill up the disk unrelated to `/var` and cause unintended behavior across the system as the disk is full. See `man auditd.conf` for details.

Configuring `/var` as its own file system allows an administrator to set additional mount options such as `noexec/nosuid/nodev`. These options limit an attacker's ability to create exploits on the system. Other options allow for specific behavior. See `man mount` for exact details regarding filesystem-independent and filesystem-specific options.

An example of exploiting `/var` may be an attacker establishing a hard-link to a system `setuid` program and waiting for it to be updated. Once the program is updated, the hard-link can be broken and the attacker would have their own copy of the program. If the program happened to have a security vulnerability, the attacker could continue to exploit the known flaw.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var` is mounted.

Example:

```
# findmnt -kn /var

/var  /dev/sdb  ext4   rw,nosuid,nodev,relatime,seclabel
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var`.

For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. NIST SP 800-53 Rev. 5: CM-7

3. RHEL 8 STIG Vul ID: V-244529

4. RHEL 8 STIG Rule ID: SV-244529r902737

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

When modifying `/var` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multi-user mode.

<a id="rec-1-1-2-4-2"></a>

### 1.1.2.4.2 Ensure nodev option set on /var partition (Automated)

*PDF pages 95-96*

> **Derived for automation** (not CIS text): mount /var: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/var` filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in `/var`.

#### Audit

**- IF -** a separate partition exists for `/var`, verify that the `nodev` option is set.

Run the following command to verify that the `nodev` mount option is set.

Example:

```
# findmnt -kn /var | grep -v nodev
```

Nothing should be returned

#### Remediation

**- IF -** a separate partition exists for `/var`.

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/var` partition.

Example:

```
<device> /var    <fstype>     defaults,rw,nosuid,nodev,relatime  0 0
```

Run the following command to remount `/var` with the configured options:

```
# mount -o remount /var
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-4-3"></a>

### 1.1.2.4.3 Ensure nosuid option set on /var partition (Automated)

*PDF pages 97-98*

> **Derived for automation** (not CIS text): mount /var: nosuid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/var` filesystem is only intended for variable files such as logs, set this option to ensure that users cannot create `setuid` files in `/var`.

#### Audit

**- IF -** a separate partition exists for `/var`, verify that the `nosuid` option is set.

Run the following command to verify that the `nosuid` mount option is set.

Example:

```
# findmnt -kn /var | grep -v nosuid
```

Nothing should be returned

#### Remediation

**- IF -** a separate partition exists for `/var`.

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/var` partition.

Example:

```
<device> /var    <fstype>     defaults,rw,nosuid,nodev,relatime  0 0
```

Run the following command to remount `/var` with the configured options:

```
# mount -o remount /var
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.1.2.5 Configure /var/tmp

The `/var/tmp` directory is a world-writable directory used for temporary storage by all users and some applications. Temporary files residing in `/var/tmp` are to be preserved between reboots.

<a id="rec-1-1-2-5-1"></a>

### 1.1.2.5.1 Ensure separate partition exists for /var/tmp (Automated)

*PDF pages 100-101*

> **Derived for automation** (not CIS text): mount /var/tmp: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `/var/tmp` directory is a world-writable directory used for temporary storage by all users and some applications. Temporary files residing in `/var/tmp` are to be preserved between reboots.

#### Rationale

The default installation only creates a single `/` partition. Since the `/var/tmp` directory is world-writable, there is a risk of resource exhaustion. In addition, other operations on the system could fill up the disk unrelated to `/var/tmp` and cause potential disruption to daemons as the disk is full.

Configuring `/var/tmp` as its own file system allows an administrator to set additional mount options such as `noexec/nosuid/nodev`. These options limit an attacker's ability to create exploits on the system.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/tmp` is mounted.

Example:

```
# findmnt -kn /var/tmp

/var/tmp   /dev/sdb ext4   rw,nosuid,nodev,noexec,relatime,seclabel
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/tmp`.

For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. NIST SP 800-53 Rev. 5: CM-7

3. NIST SP 800-53A :: CM-6.1 (iv)

4. RHEL 8 STIG Vul ID: V-244529

5. RHEL 8 STIG Rule ID: SV-244529r902737

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

When modifying `/var/tmp` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multi-user mode.

<a id="rec-1-1-2-5-2"></a>

### 1.1.2.5.2 Ensure nodev option set on /var/tmp partition (Automated)

*PDF pages 102-103*

> **Derived for automation** (not CIS text): mount /var/tmp: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/var/tmp` filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in `/var/tmp`.

#### Audit

**- IF -** a separate partition exists for `/var/tmp`, verify that the `nodev` option is set.

Run the following command to verify that the `nodev` mount option is set.

Example:

```
# findmnt -kn /var/tmp | grep -v nodev

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/tmp`.

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/var/tmp` partition.

Example:

```
<device> /var/tmp    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/tmp` with the configured options:

```
# mount -o remount /var/tmp
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. RHEL 8 STIG Vul ID: V-230520

5. RHEL 8 STIG Rule ID: SV-230520r854061

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-5-3"></a>

### 1.1.2.5.3 Ensure nosuid option set on /var/tmp partition (Automated)

*PDF pages 104-105*

> **Derived for automation** (not CIS text): mount /var/tmp: nosuid; STIG RHEL-08-040133

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot create `setuid` files in `/var/tmp`.

#### Audit

**- IF -** a separate partition exists for `/var/tmp`, verify that the `nosuid` option is set.

Run the following command to verify that the `nosuid` mount option is set.

Example:

```
# findmnt -kn /var/tmp | grep -v nosuid

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/tmp`.

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/var/tmp` partition.

Example:

```
<device> /var/tmp    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/tmp` with the configured options:

```
# mount -o remount /var/tmp
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. RHEL 8 STIG Vul ID: V-230521

5. RHEL 8 STIG STIG ID: RHEL-08-040133

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-5-4"></a>

### 1.1.2.5.4 Ensure noexec option set on /var/tmp partition (Automated)

*PDF pages 106-107*

> **Derived for automation** (not CIS text): mount /var/tmp: noexec

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/var/tmp` filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from `/var/tmp`.

#### Audit

**- IF -** a separate partition exists for `/var/tmp`, verify that the `noexec` option is set.

Run the following command to verify that the `noexec` mount option is set.

Example:

```
# findmnt -kn /var/tmp | grep -v noexec

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/tmp`.

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/var/tmp` partition.

Example:

```
<device> /var/tmp    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/tmp` with the configured options:

```
# mount -o remount /var/tmp
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. RHEL 8 STIG Vul ID: V-230522

5. RHEL 8 STIG Rule ID: SV-230522r854063

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.1.2.6 Configure /var/log

The `/var/log` directory is used by system services to store log data.

<a id="rec-1-1-2-6-1"></a>

### 1.1.2.6.1 Ensure separate partition exists for /var/log (Automated)

*PDF pages 109-110*

> **Derived for automation** (not CIS text): mount /var/log: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `/var/log` directory is used by system services to store log data.

#### Rationale

The default installation only creates a single `/` partition. Since the `/var/log` directory contains log files which can grow quite large, there is a risk of resource exhaustion. It will essentially have the whole disk available to fill up and impact the system as a whole.

Configuring `/var/log` as its own file system allows an administrator to set additional mount options such as `noexec/nosuid/nodev`. These options limit an attackers ability to create exploits on the system. Other options allow for specific behavior. See `man` `mount` for exact details regarding filesystem-independent and filesystem-specific options.

As `/var/log` contains log files, care should be taken to ensure the security and integrity of the data and mount point.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/log` is mounted:

```
# findmnt -kn /var/log

/var/log /dev/sdb ext4   rw,nosuid,nodev,noexec,relatime,seclabel
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log` .

For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. NIST SP 800-53 Rev. 5:: CM-6 b CM-7

3. NIST SP 800-53A :: CM-6.1 (iv)

4. RHEL 8 STIG Vul ID: V-230293

5. RHEL 8 STIG Rule ID: SV-230293r902720

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

When modifying `/var/log` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multiuser mode.

<a id="rec-1-1-2-6-2"></a>

### 1.1.2.6.2 Ensure nodev option set on /var/log partition (Automated)

*PDF pages 111-112*

> **Derived for automation** (not CIS text): mount /var/log: nodev

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/var/log` filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in `/var/log`.

#### Audit

**- IF -** a separate partition exists for `/var/log`, verify that the `nodev` option is set.

Run the following command to verify that the `nodev` mount option is set.

Example:

```
# findmnt -kn /var/log | grep -v nodev

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/log`.

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/var/log` partition.

Example:

```
<device> /var/log    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/log` with the configured options:

```
# mount -o remount /var/log
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. RHEL 8 STIG Vul ID: V-230514

5. RHEL 8 STIG Rule ID: SV-230514r854055

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-6-3"></a>

### 1.1.2.6.3 Ensure nosuid option set on /var/log partition (Automated)

*PDF pages 113-114*

> **Derived for automation** (not CIS text): mount /var/log: nosuid

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/var/log` filesystem is only intended for log files, set this option to ensure that users cannot create `setuid` files in `/var/log`.

#### Audit

**- IF -** a separate partition exists for `/var/log`, verify that the `nosuid` option is set.

Run the following command to verify that the `nosuid` mount option is set.

Example:

```
# findmnt -kn /var/log | grep -v nosuid

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/log`.

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/var/log` partition.

Example:

```
<device> /var/log    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/log` with the configured options:

```
# mount -o remount /var/log
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. RHEL 8 STIG Vul ID: V-230515

5. RHEL 8 STIG Rule ID: SV-230515r854056

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-6-4"></a>

### 1.1.2.6.4 Ensure noexec option set on /var/log partition (Automated)

*PDF pages 115-116*

> **Derived for automation** (not CIS text): mount /var/log: noexec

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/var/log` filesystem is only intended for log files, set this option to ensure that users cannot run executable binaries from `/var/log`.

#### Audit

**- IF -** a separate partition exists for `/var/log`, verify that the `noexec` option is set.

Run the following command to verify that the `noexec` mount option is set.

Example:

```
# findmnt -kn /var/log | grep -v noexec

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/log`.

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/var/log` partition.

Example:

```
<device> /var/log    <fstype>     defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/log` with the configured options:

```
# mount -o remount /var/log
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. RHEL 8 STIG Vul ID: V-230516

5. RHEL 8 STIG Rule ID: SV-230516r854057

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.1.2.7 Configure /var/log/audit

The auditing daemon, `auditd`, stores log data in the `/var/log/audit` directory.

<a id="rec-1-1-2-7-1"></a>

### 1.1.2.7.1 Ensure separate partition exists for /var/log/audit (Automated)

*PDF pages 118-119*

> **Derived for automation** (not CIS text): mount /var/log/audit: separate partition

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The auditing daemon, `auditd`, stores log data in the `/var/log/audit` directory.

#### Rationale

The default installation only creates a single `/` partition. Since the `/var/log/audit` directory contains the `audit.log` file which can grow quite large, there is a risk of resource exhaustion. It will essentially have the whole disk available to fill up and impact the system as a whole. In addition, other operations on the system could fill up the disk unrelated to `/var/log/audit` and cause `auditd` to trigger its `space_left_action` as the disk is full. See `man auditd.conf` for details.

Configuring `/var/log/audit` as its own file system allows an administrator to set additional mount options such as `noexec/nosuid/nodev`. These options limit an attacker's ability to create exploits on the system. Other options allow for specific behavior. See `man mount` for exact details regarding filesystem-independent and filesystem-specific options.

As `/var/log/audit` contains audit logs, care should be taken to ensure the security and integrity of the data and mount point.

#### Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.

#### Audit

Run the following command and verify output shows `/var/log/audit` is mounted:

```
# findmnt -kn /var/log/audit

/var/log/audit /dev/sdb ext4   rw,nosuid,nodev,noexec,relatime,seclabel
```

#### Remediation

For new installations, during installation create a custom partition setup and specify a separate partition for `/var/log/audit`.

For systems that were previously installed, create a new partition and configure `/etc/fstab` as appropriate.

#### References

1. AJ Lewis, "LVM HOWTO", http://tldp.org/HOWTO/LVM-HOWTO/

2. NIST SP 800-53 Rev. 5: CM-7 CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. RHEL 8 STIG Vul ID: V-230294

5. RHEL 8 STIG Rule ID: SV-230294r627750

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.3 Ensure Adequate Audit Log Storage<br>Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process. | ● | ● | ● |
| v7 | 6.4 Ensure adequate storage for logs<br>Ensure that all systems that store logs have adequate storage space for the logs generated. |  | ● | ● |

#### Additional Information

When modifying `/var/log/audit` it is advisable to bring the system to emergency mode (so auditd is not running), rename the existing directory, mount the new file system, and migrate the data over before returning to multi-user mode.

<a id="rec-1-1-2-7-2"></a>

### 1.1.2.7.2 Ensure nodev option set on /var/log/audit partition (Automated)

*PDF pages 120-121*

> **Derived for automation** (not CIS text): mount /var/log/audit: nodev; STIG RHEL-08-040129

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nodev` mount option specifies that the filesystem cannot contain special devices.

#### Rationale

Since the `/var/log/audit` filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in `/var/log/audit`.

#### Audit

**- IF -** a separate partition exists for `/var/log/audit`, verify that the `nodev` option is set.

Run the following command to verify that the `nodev` mount option is set.

Example:

```
# findmnt -kn /var/log/audit | grep -v nodev

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/log/audit`.

Edit the `/etc/fstab` file and add `nodev` to the fourth field (mounting options) for the `/var/log/audit` partition.

Example:

```
<device> /var/log/audit    <fstype> defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/log/audit` with the configured options:

```
# mount -o remount /var/log/audit
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Revision 5 :: CM-7 (2)

3. STIG ID: RHEL-08-040129 | RULE ID: SV-230517r958804 | CAT II

4. STIG ID: RHEL-09-231175 | RULE ID: SV-257876r958804 | CAT II

5. STIG ID: ALMA-09-027190 | RULE ID: SV-269320r1050202 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-7-3"></a>

### 1.1.2.7.3 Ensure nosuid option set on /var/log/audit partition (Automated)

*PDF pages 122-123*

> **Derived for automation** (not CIS text): mount /var/log/audit: nosuid; STIG RHEL-08-040130

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `nosuid` mount option specifies that the filesystem cannot contain `setuid` files.

#### Rationale

Since the `/var/log/audit` filesystem is only intended for variable files such as logs, set this option to ensure that users cannot create `setuid` files in `/var/log/audit`.

#### Audit

**- IF -** a separate partition exists for `/var/log/audit`, verify that the `nosuid` option is set.

Run the following command to verify that the `nosuid` mount option is set.

Example:

```
# findmnt -kn /var/log/audit | grep -v nosuid

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/log/audit`.

Edit the `/etc/fstab` file and add `nosuid` to the fourth field (mounting options) for the `/var/log/audit` partition.

Example:

```
<device> /var/log/audit    <fstype> defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/log/audit` with the configured options:

```
# mount -o remount /var/log/audit
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. STIG ID: RHEL-08-040130 | RULE ID: SV-230518r958804 | CAT II

5. STIG ID: RHEL-09-231170 | RULE ID: SV-257875r958804 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-1-2-7-4"></a>

### 1.1.2.7.4 Ensure noexec option set on /var/log/audit partition (Automated)

*PDF pages 124-125*

> **Derived for automation** (not CIS text): mount /var/log/audit: noexec; STIG RHEL-08-040131

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `noexec` mount option specifies that the filesystem cannot contain executable binaries.

#### Rationale

Since the `/var/log/audit` filesystem is only intended for audit logs, set this option to ensure that users cannot run executable binaries from `/var/log/audit`.

#### Audit

**- IF -** a separate partition exists for `/var/log/audit`, verify that the `noexec` option is set.

Run the following command to verify that the `noexec` mount option is set.

Example:

```
# findmnt -kn /var/log/audit | grep -v noexec

Nothing should be returned
```

#### Remediation

**- IF -** a separate partition exists for `/var/log/audit`.

Edit the `/etc/fstab` file and add `noexec` to the fourth field (mounting options) for the `/var/log/audit` partition.

Example:

```
<device> /var/log/audit    <fstype> defaults,rw,nosuid,nodev,noexec,relatime  0 0
```

Run the following command to remount `/var/log/audit` with the configured options:

```
# mount -o remount /var/log/audit
```

#### References

1. See the fstab(5) manual page for more information.

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

3. NIST SP 800-53 Revision 5 :: CM-7 (2)

4. STIG ID: RHEL-08-040131 | RULE ID: SV-230519r958804 | CAT II

5. STIG ID: RHEL-09-231165 | RULE ID: SV-257874r958804 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.2 Package Management

Patch management procedures may vary widely between enterprises. Large enterprises may choose to install a local updates server that can be used in place of their distributions servers, whereas a single deployment of a system may prefer to get updates directly. Updates can be performed automatically or manually, depending on the site's policy for patch management. Organizations may prefer to test patches against their environment on a non-production system before rolling out to production.

Outdated software is vulnerable to cyber criminals and hackers. Software updates help reduce the risk to your organization. The release of software update notes often reveal the patched exploitable entry points to the public. Public knowledge of these exploits cans your organization more vulnerable to malicious actors attempting to gain entry to your system's data.

Software updates often offer new and improved features and speed enhancements

For the purpose of this benchmark, the requirement is to ensure that a patch management process is defined and maintained, the specifics of which are left to the organization.

## 1.2.1 Configure Package Repositories

Patch management procedures may vary widely between enterprises. Large enterprises may choose to install a local updates server that can be used in place of their distributions servers, whereas a single deployment of a system may prefer to get updates directly. Updates can be performed automatically or manually, depending on the site's policy for patch management. Organizations may prefer to test patches against their environment on a non-production system before rolling out to production.

Outdated software is vulnerable to cyber criminals and hackers. Software updates help reduce the risk to your organization. The release of software update notes often reveals the patched exploitable entry points to the public. Public knowledge of these exploits can leave your organization more vulnerable to malicious actors attempting to gain access to your system's data.

**Note:** Creation of an appropriate patch management policy is left to the organization.

<a id="rec-1-2-1-1"></a>

### 1.2.1.1 Ensure GPG keys are configured (Manual)

*PDF pages 128-131*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The RPM Package Manager implements GPG key signing to verify package integrity during and after installation.

#### Rationale

It is important to ensure that updates are obtained from a valid source to protect against spoofing that could lead to the inadvertent installation of malware on the system. To this end, verify that GPG keys are configured correctly for your system.

#### Audit

**List all GPG key URLs**

Each repository should have a `gpgkey` with a URL pointing to the location of the GPG key, either local or remote.

```
# grep -r gpgkey /etc/yum.repos.d/* /etc/dnf/dnf.conf
```

**List installed GPG keys**

Run the following script to list the currently installed keys. These are the active keys used for verification and installation of RPMs. The packages are fake, they are generated on the fly by `dnf` or `rpm` during the import of keys from the URL specified in the repository configuration.

Example:

```
# for RPM_PACKAGE in $(rpm -q gpg-pubkey); do
  echo "RPM: ${RPM_PACKAGE}"
  RPM_SUMMARY=$(rpm -q --queryformat "%{SUMMARY}" "${RPM_PACKAGE}")
  RPM_PACKAGER=$(rpm -q --queryformat "%{PACKAGER}" "${RPM_PACKAGE}")
  RPM_DATE=$(date +%Y-%m-%d -d "1970-1-1+$((0x$(rpm -q --queryformat "%{RELEASE}" "${RPM_PACKAGE}") ))sec")
  RPM_KEY_ID=$(rpm -q --queryformat "%{VERSION}" "${RPM_PACKAGE}")
  echo "Packager: ${RPM_PACKAGER}
Summary: ${RPM_SUMMARY}
Creation date: ${RPM_DATE}
Key ID: ${RPM_KEY_ID}
"
done
```

Example output:

```
RPM: gpg-pubkey-9db62fb1-59920156
Packager: Fedora 28 (28) <fedora-28@fedoraproject.org>
Summary: gpg(Fedora 28 (28) <fedora-28@fedoraproject.org>)
Creation date: 2017-08-14
Key ID: 9db62fb1

RPM: gpg-pubkey-09eab3f2-595fbba3
Packager: RPM Fusion free repository for Fedora (28) <rpmfusion-buildsys@lists.rpmfusion.org>
Summary: gpg(RPM Fusion free repository for Fedora (28) <rpmfusion-buildsys@lists.rpmfusion.org>)
Creation date: 2017-07-07
Key ID: 09eab3f2
```

The format of the package (`gpg-pubkey-9db62fb1-59920156`) is important to understand for verification. Using the above example, it consists of three parts:

1. The general prefix name for all imported GPG keys: `gpg-pubkey-`

2. The version, which is the GPG key ID: `9db62fb1`

3. The release is the date of the key in UNIX timestamp in hexadecimal: `59920156` With both the date and the GPG key ID, check the relevant repositories public key page to confirm that the keys are indeed correct. **Query locally available GPG keys** Repositories that store their respective GPG keys on disk should do so in `/etc/pki/rpm-gpg/`. These keys are available for immediate import either when `dnf` is asked to install a relevant package from the repository or when an administrator imports the key directly with the `rpm --import` command. To find where these keys come from run:

```
# for PACKAGE in $(find /etc/pki/rpm-gpg/ -type f -exec rpm -qf {} \; | sort -u); do rpm -q --queryformat "%{NAME}-%{VERSION} %{PACKAGER} %{SUMMARY}\\n" "${PACKAGE}"; done
```

#### Remediation

Update your package manager GPG keys in accordance with site policy.

#### References

1. NIST SP 800-53 Rev. 5: SI-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

Fedora public keys: https://getfedora.org/security/

<a id="rec-1-2-1-2"></a>

### 1.2.1.2 Ensure gpgcheck is configured (Automated)

*PDF pages 132-133*

> **Derived for automation** (not CIS text): STIG RHEL-08-010370

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `gpgcheck` option controls verifying package signatures after download. This option is configurable as a global option in the main section of `/etc/dnf/dnf.conf` and a per repository option in individual files in the `/etc/yum.repos.d/*` directory.

The option is enabled if `gpgcheck` is set to `1`, `true`, or `yes`. The option is disabled if `gpgcheck` is set to `0`, `false`, or `no`. If an invalid option is set, e.g. `gpgcheck=2`, the global option will be used.

Settings in files in the `/etc/yum.repos.d/` directory take precedence over the global configuration.

#### Rationale

It is important to ensure that an RPM's package signature is always checked prior to installation to ensure that the software is obtained from a trusted source.

#### Audit

Run the following command and verify that global configuration for `gpgcheck` is enabled:

```
# grep -Pi -- '^\h*gpgcheck\h*=\h*(1|true|yes)\b' /etc/dnf/dnf.conf
```

Verify the output is: `gpgcheck=1`, `gpgcheck=true`, or `gpgcheck=yes`.

Example output:

```
gpgcheck=1
```

Run the following command to verify `gpgcheck` is not disabled in a file in the `/etc/yum.repos.d/` directory:

```
# grep -Pris -- '^\h*gpgcheck\h*=\h*(0|[2-9]|[1-9][0-9]+|false|no)\b' /etc/yum.repos.d/
```

Nothing should be returned

#### Remediation

Edit `/etc/dnf/dnf.conf` and set `gpgcheck=1` in the `[main]` section.

Example

```
[main]
gpgcheck=1
```

Edit any failing files in `/etc/yum.repos.d/*` and set all instances starting with `gpgcheck` to `1`.

Example:

```
# find /etc/yum.repos.d/ -name "*.repo" -exec echo "Checking:" {} \; -exec
sed -i 's/^gpgcheck\s*=\s*.*/gpgcheck=1/' {} \;
```

#### Default Value

gpgcheck=1

#### References

1. NIST SP 800-53 Revision 5 :: CM-14

2. STIG ID: RHEL-08-010370 | RULE ID: SV-230264r1017377 | CAT I

3. STIG ID: RHEL-09-214015 | RULE ID: SV-257820r1044878 | CAT I

4. STIG ID: RHEL-09-214025 | RULE ID: SV-257822r1044880 | CAT I

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |

<a id="rec-1-2-1-3"></a>

### 1.2.1.3 Ensure repo_gpgcheck is globally activated (Manual)

*PDF pages 134-135*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The `repo_gpgcheck` option, found in the main section of the `/etc/dnf/dnf.conf` and individual `/etc/yum.repos.d/*` files, will perform a GPG signature check on the repodata.

#### Rationale

It is important to ensure that the repository data signature is always checked prior to installation to ensure that the software is not tampered with in any way.

#### Impact

Not all repositories, notably RedHat, support `repo_gpgcheck`. Take care to set this value to false (default) for particular repositories that do not support it. If enabled on repositories that do not support `repo_gpgcheck` installation of packages will fail.

Research is required by the user to determine which repositories are configured on the local system and, from that list, which support `repo_gpgcheck`.

#### Audit

**Global configuration**

Run the following command:

```
# grep ^repo_gpgcheck /etc/dnf/dnf.conf
```

Verify that `repo_gpgcheck` is set to `1`

**Per repository configuration**

Configuration in `/etc/yum.repos.d/` takes precedence over the global configuration.

As an example, to list all the configured repositories, excluding "fedoraproject.org", that specifically disables `repo_gpgcheck`, run the following command:

```
# REPO_URL="fedoraproject.org"
# for repo in $(grep -l "repo_gpgcheck=0" /etc/yum.repos.d/* ); do
  if ! grep "${REPO_URL}" "${repo}" &>/dev/null; then
    echo "${repo}"
  fi
done
```

Per the research that was done on which repositories do not support `repo_gpgcheck`, change the `REPO_URL` variable and run the test.

#### Remediation

**Global configuration**

Edit `/etc/dnf/dnf.conf` and set `repo_gpgcheck=1` in the `[main]` section.

Example:

```
[main]
repo_gpgcheck=1
```

**Per repository configuration**

First check that the particular repository support GPG checking on the repodata.

Edit any failing files in `/etc/yum.repos.d/*` and set all instances starting with `repo_gpgcheck` to `1`.

#### References

1. NIST SP 800-53 Rev. 5: SI-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |

<a id="rec-1-2-1-4"></a>

### 1.2.1.4 Ensure package manager repositories are configured (Manual)

*PDF pages 136-137*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Systems need to have the respective package manager repositories configured to ensure that the system is able to receive the latest patches and updates.

#### Rationale

If a system's package repositories are misconfigured, important patches may not be identified or a rogue repository could introduce compromised software.

#### Audit

Run the following command to verify repositories are configured correctly. The output may vary depending on which repositories are currently configured on the system.

Example:

```
# dnf repolist
Last metadata expiration check: 1:00:00 ago on Mon 1 Jan 2021 00:00:00 BST. repo id        repo name                        status
*fedora        Fedora 28 - x86_64               57,327
*updates       Fedora 28 - x86_64 - Updates     22,133
```

For the repositories in use, inspect the configuration file to ensure all settings are correctly applied according to site policy.

Example:

Depending on the distribution being used the repo file name might differ.

```
cat /etc/yum.repos.d/*.repo
```

#### Remediation

Configure your package manager repositories according to site policy.

#### References

1. NIST SP 800-53 Rev. 5: SI-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

#### Additional Information

For further information about Fedora repositories see: https://docs.fedoraproject.org/en-US/quick-docs/repositories/

<a id="rec-1-2-1-5"></a>

### 1.2.1.5 Ensure weak dependencies are configured (Automated)

*PDF pages 138-139*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The RPM packaging specification allows for 3 levels of dependencies to be declared:

- hard dependencies (`Requires` / `Provides`) for packages which must be installed for a minimal installation of the application to function

- weak dependencies (`Recommends` / `Supplements`) for packages which provide additional features, but which are not required for a minimal installation to function

- hints (`Suggests` / `Enhances`) for packages which offer add-ons which might be useful.

#### Rationale

Unless a system specifically requires the additional capabilities provides by the weak dependencies, it is recommended that the packages are not installed to reduce the potential attack surface.

#### Audit

Run the following command and verify that global configuration for `install_weak_deps` is disabled:

```
# grep -Pi -- '^\h*install_weak_deps\h*=\h*(0|false|no)\b' /etc/dnf/dnf.conf
```

Verify the output one of the following: `install_weak_deps=0`, `install_weak_deps=false`, or `install_weak_deps=no`.

Example output:

```
install_weak_deps=0
```

**Note**: If no output is returned, this should be considered a failure as the default value is enabled.

#### Remediation

Edit `/etc/dnf/dnf.conf` and set `install_weak_deps=0` in the `[main]` section.

```
[main]
install_weak_deps=0
```

Example script:

```
#!/usr/bin/env bash

{
   if grep -Pq '^install_weak_deps' /etc/dnf/dnf.conf; then
      sed -i 's/^install_weak_deps\s*=\s*.*/install_weak_deps=0/' /etc/dnf/dnf.conf
   else
      printf '%s\n' "" "install_weak_deps=0" >> /etc/dnf/dnf.conf
   fi
}
```

#### Default Value

```
install_weak_deps=True
```

#### References

1. https://docs.fedoraproject.org/en-US/packaging-guidelines/WeakDependencies/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

## 1.2.2 Configure Package Updates

<a id="rec-1-2-2-1"></a>

### 1.2.2.1 Ensure updates, patches, and additional security software are installed (Manual)

*PDF pages 141-142*

> **Derived for automation** (not CIS text): packages update: dnf

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Security vulnerabilities and functional improvements are regularly addressed through software updates and patches.

#### Rationale

Unpatched software can expose systems to known vulnerabilities that may be exploited by attackers. It is recommended that operating system updates be performed on enterprise assets through automated patch management on a monthly, or more frequent, basis.

#### Audit

Run the following command and verify there are no updates or patches to install:

```
# dnf check-update
```

Check to make sure no system reboot is required

```
dnf needs-restarting -r
```

#### Remediation

Use your package manager to update all packages on the system according to site policy.

The following command will install all available updates:

```
# dnf update
```

Once the update process is complete, verify if reboot is required to load changes.

```
dnf needs-restarting -r
```

#### References

1. NIST SP 800-53 Rev. 5: SI-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 7.3 Perform Automated Operating System Patch Management<br>Perform operating system updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v8 | 7.4 Perform Automated Application Patch Management<br>Perform application updates on enterprise assets through automated patch management on a monthly, or more frequent, basis. | ● | ● | ● |
| v7 | 3.4 Deploy Automated Operating System Patch Management Tools<br>Deploy automated software update tools in order to ensure that the operating systems are running the most recent security updates provided by the software vendor. | ● | ● | ● |
| v7 | 3.5 Deploy Automated Software Patch Management Tools<br>Deploy automated software update tools in order to ensure that third-party software on all systems is running the most recent security updates provided by the software vendor. | ● | ● | ● |

## 1.3 Mandatory Access Control

Mandatory Access Control (MAC) provides an additional layer of access restrictions to processes on top of the base Discretionary Access Controls. By restricting how processes can access files and resources on a system the potential impact from vulnerabilities in the processes can be reduced.

**Impact:** Mandatory Access Control limits the capabilities of applications and daemons on a system, while this can prevent unauthorized access the configuration of MAC can be complex and difficult to implement correctly preventing legitimate access from occurring.

## 1.3.1 Configure SELinux

SELinux implements Mandatory Access Control (MAC). Every process and system resource has a special security label called an SELinux context. An SELinux context, sometimes referred to as an SELinux label, is an identifier which abstracts away the system-level details and focuses on the security properties of the entity. Not only does this provide a consistent way of referencing objects in the SELinux policy, but it also removes any ambiguity that can be found in other identification methods. For example, a file can have multiple valid path names on a system that makes use of bind mounts.

The SELinux policy uses these contexts in a series of rules which define how processes can interact with each other and the various system resources. By default, the policy does not allow any interaction unless a rule explicitly grants access.

In Fedora Family Linux distributions, system services are controlled by the systemd daemon; systemd starts and stops all services, and users and processes communicate with systemd using the systemctl utility. The systemd daemon can consult the SELinux policy and check the label of the calling process and the label of the unit file that the caller tries to manage, and then ask SELinux whether or not the caller is allowed the access. This approach strengthens access control to critical system capabilities, which include starting and stopping system services.

This automatically limits the damage that the software can do to files accessible by the calling user. The user does not need to take any action to gain this benefit. For an action to occur, both the traditional DAC permissions must be satisfied as well as the SELinux MAC rules. The action will not be allowed if either one of these models does not permit the action. In this way, SELinux rules can only make a system's permissions more restrictive and secure. SELinux requires a complex policy to allow all the actions required of a system under normal operation.

Two such policies have been designed for use with Fedora Family Linux distributions and are included with the system:

- `targeted` - Targeted processes run in their own domain, called a confined domain. In a confined domain, the files that a targeted process has access to are limited. If a confined process is compromised by an attacker, the attacker’s access to resources and the possible damage they can do is also limited. SELinux denies access to these resources and logs the denial.

- `mls` - Implements Multi-Level Security (MLS), which introduces even more kinds of labels (sensitivity and category) and rules that govern access based on these.

This section provides guidance for the configuration of the `targeted` policy.

**Note:**

- Remember that SELinux policy rules are checked after DAC rules. SELinux policy rules are not used if DAC rules deny access first, which means that no SELinux denial is logged if the traditional DAC rules prevent the access.

- This section only applies if SELinux is in use on the system. Additional Mandatory Access Control systems exist.

- To avoid incorrect SELinux labeling and subsequent problems, ensure that you start services using a systemctl start command.

**References:**

- NSA SELinux resources: `o` https://www.nsa.gov/Research/Technical-Papers-Brochures/smdsearch14229/selinux

- Fedora SELinux resources: `o` Getting started with SELinux: https://docs.fedoraproject.org/en-US/quick-docs/getting-started-with-selinux `o` User Guide: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/using_selinux/index

- SELinux Project web page and wiki: `o` http://www.selinuxproject.org

<a id="rec-1-3-1-1"></a>

### 1.3.1.1 Ensure SELinux is installed (Automated)

*PDF pages 145-146*

> **Derived for automation** (not CIS text): packages query: libselinux; packages install: libselinux

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

SELinux provides Mandatory Access Control.

#### Rationale

Without a Mandatory Access Control system installed only the default Discretionary Access Control system will be available.

#### Audit

Verify SELinux is installed.

Run the following command:

```
# rpm -q libselinux

libselinux-<version>
```

#### Remediation

Run the following command to install `SELinux`:

```
# dnf install libselinux
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-3-1-2"></a>

### 1.3.1.2 Ensure SELinux is not disabled in bootloader configuration (Automated)

*PDF pages 147-149*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure SELINUX to be enabled at boot time and verify that it has not been overwritten by the grub boot parameters.

#### Rationale

SELinux must be enabled at boot time in your grub configuration to ensure that the controls it provides are not overridden.

#### Impact

Files created while SELinux is disabled are not labeled at all. This behavior causes problems when changing to enforcing mode because files are labeled incorrectly or are not labeled at all. To prevent incorrectly labeled and unlabeled files from causing problems, file systems are automatically relabeled when changing from the disabled state to permissive or enforcing mode. This can be a long running process that should be accounted for as it may extend downtime during initial re-boot.

#### Audit

Run the following command to verify that neither the `selinux=0` or `enforcing=0` parameters have been set:

```
# grubby --info=ALL | grep -Po '(selinux|enforcing)=0\b'
```

Nothing should be returned

Run the following command to verify the `selinux=0` and `enforcing=0` parameters were not configured by the deprecated `grub2-mkconfig` command:

```
# grep -Prs -- '^\h*([^#\n\r]+\h+)?kernelopts=([^#\n\r]+\h+)?(selinux|enforcing)=0\b' /boot/grub2 /boot/efi
```

Nothing should be returned

#### Remediation

Run the following command to remove the `selinux=0` and `enforcing=0` parameters:

```
grubby --update-kernel ALL --remove-args "selinux=0 enforcing=0"
```

Run the following command to remove the `selinux=0` and `enforcing=0` parameters if they were created by the deprecated `grub2-mkconfig` command:

```
# grep -Prsq -- '^\h*([^#\n\r]+\h+)?kernelopts=([^#\n\r]+\h+)?(selinux|enforcing)=0\b' /boot/grub2 /boot/efi && grub2-mkconfig -o "$(grep -Prl -- '\h*([^#\n\r]+\h+)?kernelopts=([^#\n\r]+\h+)?(selinux|enforcing)=0\b' /boot/grub2 /boot/efi)"
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

This recommendation is designed around the grub 2 bootloader, if another bootloader is in use in your environment enact equivalent settings.

`grubby` is a command line tool for updating and displaying information about the configuration files for the grub2 and zipl boot loaders. It is primarily designed to be used from scripts which install new kernels and need to find information about the current boot environment.

- All bootloaders define the boot entries as individual configuration fragments that are stored by default in `/boot/loader/entries`. The format for the config files is specified at https://systemd.io/BOOT_LOADER_SPECIFICATION. The grubby tool is used to update and display the configuration defined in the `BootLoaderSpec` fragment files.

- There are a number of ways to specify the kernel used for --info, --remove-kernel, and --update-kernel. Specifying DEFAULT or ALL selects the de‐fault entry and all of the entries, respectively. Also, the title of a boot entry may be specified by using TITLE=title as the argument; all entries with that title are used.

<a id="rec-1-3-1-3"></a>

### 1.3.1.3 Ensure SELinux policy is configured (Automated)

*PDF pages 150-151*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure SELinux to meet or exceed the default targeted policy, which constrains daemons and system software only.

#### Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that at least the default recommendations are met.

#### Audit

Run the following command to verify SELinux policy is set to `targeted` or `mls`:

```
# grep -Psi -- '^\h*SELINUXTYPE\h*=\h*(targeted|mls)\b' /etc/selinux/config
```

Example output:

```
SELINUXTYPE=targeted
```

#### Remediation

Edit `/etc/selinux/config` and add set the SELINUXTYPE line to `targeted` or `mls`:

Example:

```
SELINUXTYPE=targeted
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

If your organization requires stricter policies, ensure that they are set in the `/etc/selinux/config` file.

<a id="rec-1-3-1-4"></a>

### 1.3.1.4 Ensure the SELinux mode is not disabled (Automated)

*PDF pages 152-155*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

SELinux can run in one of three modes: disabled, permissive, or enforcing:

- `Enforcing` - Is the default, and recommended, mode of operation; in enforcing mode SELinux operates normally, enforcing the loaded security policy on the entire system.

- `Permissive` - The system acts as if SELinux is enforcing the loaded security policy, including labeling objects and emitting access denial entries in the logs, but it does not actually deny any operations. While not recommended for production systems, permissive mode can be helpful for SELinux policy development.

- `Disabled` - disables most of the SELinux kernel and application code, leaving the system running without any SELinux protection.

**Note:** You can set individual domains to permissive mode while the system runs in enforcing mode. For example, to make the httpd_t domain permissive:

```
# semanage permissive -a httpd_t
```

#### Rationale

Running SELinux in disabled mode is strongly discouraged; not only does the system avoid enforcing the SELinux policy, it also avoids labeling any persistent objects such as files, making it difficult to enable SELinux in the future.

#### Audit

1. Run the following command to verify SELinux's configured mode:

```
# grep -Pi -- '^\h*SELINUX=(enforcing|permissive)\b' /etc/selinux/config
```

Verify the output is:

```
SELINUX=enforcing
-OR-
SELINUX=permissive
```

2. Run the following command to verify SELinux's current running mode:

```
# getenforce
```

Verify the output is:

```
Enforcing
-OR-
Permissive
```

#### Remediation

1. Edit `/etc/selinux/config` and update the SELINUX parameter to either `SELINUX=enforcing` or `SELINUX=permissive`:

Example:

```
SELINUX=enforcing
```

2. Update the SELinux running state to either `enforcing` or `permissive`:

**If SELinux is currently disabled:**

Run the following command to create `/.autorelabel`:

```
# touch /.autorelabel
```

Run the following command to reboot the system:

```
# reboot
```

**WARNING:** The `autorelabel` may be a long running process and require significant downtime. This should be planed for before executing the reboot!

**If SELinux is not currently disabled:**

Run one of the following commands to set SELinux's running mode:

- Run the following command to set SELinux running mode to `Enforcing`:

```
# setenforce 1
```

**- OR -**

- Run the following command to set SELinux running mode to `Permissive`:

```
# setenforce 0
```

#### References

1. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/selinux_users_and_administrators_guide/sect-security-enhanced_linux-introduction-selinux_modes

2. NIST SP 800-53 :: SC-3

3. NIST SP 800-53A :: SC-3.1 (ii)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-3-1-5"></a>

### 1.3.1.5 Ensure the SELinux mode is enforcing (Automated)

*PDF pages 156-158*

> **Derived for automation** (not CIS text): STIG RHEL-08-010170

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

SELinux can run in one of three modes: disabled, permissive, or enforcing:

- `Enforcing` - Is the default, and recommended, mode of operation; in enforcing mode SELinux operates normally, enforcing the loaded security policy on the entire system.

- `Permissive` - The system acts as if SELinux is enforcing the loaded security policy, including labeling objects and emitting access denial entries in the logs, but it does not actually deny any operations. While not recommended for production systems, permissive mode can be helpful for SELinux policy development.

- `Disabled` - Is strongly discouraged; not only does the system avoid enforcing the SELinux policy, it also avoids labeling any persistent objects such as files, making it difficult to enable SELinux in the future

**Note:** You can set individual domains to permissive mode while the system runs in enforcing mode. For example, to make the httpd_t domain permissive:

```
# semanage permissive -a httpd_t
```

#### Rationale

Running SELinux in disabled mode the system not only avoids enforcing the SELinux policy, it also avoids labeling any persistent objects such as files, making it difficult to enable SELinux in the future.

Running SELinux in Permissive mode, though helpful for developing SELinux policy, only logs access denial entries, but does not deny any operations.

Satisfies: SRG-OS-000445-GPOS-00199, SRG-OS-000134-GPOS-00068

#### Impact

Running SELinux in Enforcing mode may block intended access to files or processes if the SELinux policy is not correctly configured. If this occurs, review the system logs for details and update labels or policy as appropriate.

#### Audit

1. Run the following command to verify SELinux's configured mode:

```
# grep -Pi -- '^\h*SELINUX=enforcing\b' /etc/selinux/config

SELINUX=enforcing
```

2. Run the following command to verify SELinux's current running mode:

```
# getenforce

Enforcing
```

#### Remediation

1. Edit `/etc/selinux/config` and update the SELINUX parameter to `SELINUX=enforcing`

Example:

```
SELINUX=enforcing
```

2. Update the SELinux running state to `enforcing`:

- 

**If SELinux is currently disabled:**

Run the following command to create `/.autorelabel`:

```
# touch /.autorelabel
```

Run the following command to reboot the system:

```
# reboot
```

**WARNING:** The `autorelabel` may be a long running process and require significant downtime. This should be planed for before executing the reboot!

- 

**If SELinux is not currently disabled:**

Run the following commands to set SELinux's running mode to `Enforcing`:

```
# setenforce 1
```

#### References

1. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/selinux_users_and_administrators_guide/sect-security-enhanced_linux-introduction-selinux_modes

2. CCI-001084 | CCI-002696

3. NIST SP 800-53 :: SC-3 | NIST SP 800-53 :: SI-6 a

4. NIST SP 800-53A :: SC-3.1 (ii)

5. STIG ID: RHEL-08-010170 | RULE ID: SV-230240r1017059 | CAT II

6. STIG ID: OL08-00-010170 | RULE ID: SV-248548r958518 | CAT II

7. STIG ID: RHEL-09-431010 | RULE ID: SV-258078r958944 | CAT I

8. STIG ID: ALMA-09-041930 | RULE ID: SV-269430r1050313 | CAT II

9. STIG ID: OL09-00-000060 | RULE ID: SV-271452r1091068 | CAT I

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-3-1-6"></a>

### 1.3.1.6 Ensure no unconfined services exist (Manual)

*PDF pages 159-161*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Unconfined processes run in unconfined domains

#### Rationale

For unconfined processes, SELinux policy rules are applied, but policy rules exist that allow processes running in unconfined domains almost all access. Processes running in unconfined domains fall back to using DAC rules exclusively. If an unconfined process is compromised, SELinux does not prevent an attacker from gaining access to system resources and data, but of course, DAC rules are still used. SELinux is a security enhancement on top of DAC rules – it does not replace them

#### Impact

Confining a service that inherently requires unconfined access to function may disrupt its intended operations. This restriction may lead to downtime, degraded performance, or loss in functionality. It is crucial to analyze and adjust SELinux policies in accordance with site security policies and operational requirements.

#### Audit

Run the following command and verify no output is produced:

```
# ps -eZ | grep unconfined_service_t
```

#### Remediation

Investigate any unconfined processes found during the audit action. If necessary create a customize SELinux policy to allow necessary actions for the service.

**Warning:** Knowledge about creating and configuring SELinux policies is needed. A Basic example on how to create a policy is included below.

1. Identify the unconfined service: determine the name and process of the service

2. Identify the functionality: determine if the functionality is required for operations

3. Create or add to the custom allow list in the SELinux policy configuration

Example SELinux policy configuration: service_allowlist_policy.te

```
# Example SELinux policy configuration for allowing access to specific
actions and resources for a service

module my_service 1.0;

require {
    type my_service_t;
    type system_resource_t;
    class file { read write execute };
    class dir { read write add_name };
    class tcp_socket name_connect;
}

allow my_service_t system_resource_t:file { read write execute }; # Allow my_service_t to read, write, and execute files with the system_resource_t context

allow my_service_t system_resource_t:dir { read write add_name }; # Allow my_service_t to read and write to directories with the system_resource_t context

allow my_service_t system_resource_t:tcp_socket name_connect; # Allow my_service_t to establish TCP connections
```

4. Compile the policy

```
# checkmodule -M -, -o service_allowlist_policy.mod service_allowlist_policy.te
```

5. Create the package

```
# semodule_package -o service_allowlist_policy.pp -m service_allowlist_policy.mod
```

6. Load the policy

```
# semodule -i service_allowlist_policy.pp
```

7. Apply the policy to the service

```
# chcon -t se service_allowlist_policy /path/to/service_binary
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

2. https://nb.fedorapeople.org/cvsfedora/web/html/docs/selinux-guide/f10/en-US/sect-Security-Enhanced_Linux-Targeted_Policy-Unconfined_Processes.html

3. https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/using_selinux/managing-confined-and-unconfined-users_using-selinux

4. https://access.redhat.com/documentation/id-id/red_hat_enterprise_linux/9/pdf/using_selinux/red_hat_enterprise_linux-9-using_selinux-en-us.pdf

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

Occasionally certain daemons such as backup or centralized management software may require running unconfined. Any such software should be carefully analyzed and documented before such an exception is made.

<a id="rec-1-3-1-7"></a>

### 1.3.1.7 Ensure the MCS Translation Service (mcstrans) is not installed (Automated)

*PDF pages 162-163*

> **Derived for automation** (not CIS text): packages query: mcstrans; packages remove: mcstrans

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `mcstransd` daemon provides category label information to client processes requesting information. The label translations are defined in `/etc/selinux/targeted/setrans.conf`

#### Rationale

Since this service is not used very often, remove it to reduce the amount of potentially vulnerable code running on the system.

#### Audit

Run the following command and verify `mcstrans` is not installed.

```
# rpm -q mcstrans

package mcstrans is not installed
```

#### Remediation

Run the following command to uninstall `mcstrans`:

```
# dnf remove mcstrans
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-3-1-8"></a>

### 1.3.1.8 Ensure SETroubleshoot is not installed (Automated)

*PDF pages 164-165*

> **Derived for automation** (not CIS text): packages query: setroubleshoot; packages remove: setroubleshoot

#### Profile Applicability

- Level 1 - Server

#### Description

The SETroubleshoot service notifies desktop users of SELinux denials through a user-friendly interface. The service provides important information around configuration errors, unauthorized intrusions, and other potential errors.

#### Rationale

The SETroubleshoot service is an unnecessary daemon to have running on a server, especially if X Windows is disabled.

#### Audit

Verify `setroubleshoot` is not installed.

Run the following command:

```
# rpm -q setroubleshoot

package setroubleshoot is not installed
```

#### Remediation

Run the following command to uninstall `setroubleshoot`:

```
# dnf remove setroubleshoot
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.4 Configure Bootloader

The recommendations in this section focus on securing the bootloader and settings involved in the boot process directly.

<a id="rec-1-4-1"></a>

### 1.4.1 Ensure bootloader password is set (Automated)

*PDF pages 167-168*

> **Derived for automation** (not CIS text): STIG RHEL-08-010140

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Setting the boot loader password will require that anyone rebooting the system must enter a password before being able to set command line boot parameters.

#### Rationale

Requiring a boot password upon execution of the boot loader will prevent an unauthorized user from entering boot parameters or changing the boot partition. This prevents users from weakening security (e.g. turning off SELinux at boot time).

#### Impact

If password protection is enabled, only the designated superuser can edit a GRUB 2 menu item by pressing `e` or access the GRUB 2 command line by pressing `c`

If GRUB 2 is set up to boot automatically to a password-protected menu entry the user has no option to back out of the password prompt to select another menu entry. Holding the SHIFT key will not display the menu in this case. The user must enter the correct username and password. If unable, the configuration files will have to be edited via the LiveCD or other means to fix the problem

#### Audit

Run the following script to verify the bootloader password has been set:

```
#!/usr/bin/env bash

{
   l_grub_password_file="$(find /boot -type f -name 'user.cfg' ! -empty)"
   if [ -f "$l_grub_password_file" ]; then
      awk -F. '/^\s*GRUB2_PASSWORD=\S+/ {print $1"."$2"."$3}' "$l_grub_password_file"
   fi
}
```

Output should be similar to:

```
GRUB2_PASSWORD=grub.pbkdf2.sha512
```

#### Remediation

Create an encrypted password with `grub2-setpassword`:

```
# grub2-setpassword

Enter password: <password>
Confirm password: <password>
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3

2. NIST SP 800-53A :: AC-3.1

3. STIG ID: RHEL-08-010140 | RULE ID: SV-230234r1017053 | CAT I

4. STIG ID: RHEL-08-010150 | RULE ID: SV-230235r1017054 | CAT I

5. STIG ID: RHEL-09-212010 | RULE ID: SV-257787r1044836 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

This recommendation is designed around the grub2 bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.

`grub2-setpassword` outputs the `user.cfg` file which contains the hashed GRUB bootloader password. This utility only supports configurations where there is a single root user.

<a id="rec-1-4-2"></a>

### 1.4.2 Ensure access to bootloader config is configured (Automated)

*PDF pages 169-172*

> **Derived for automation** (not CIS text): /boot/grub2/grub.cfg owner=root group=root; /boot/grub2/grub.cfg mode=u-x,go-rwx; /boot/grub2/grubenv owner=root group=root; STIG RHEL-09-212025

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The grub files contain information on boot settings and passwords for unlocking boot options.

#### Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.

#### Audit

Run the following script to verify grub configuration files:

- For Files located in `/boot/efi/EFI/*`: **Note:** This is a vFat filesystem `o` Mode is `0700` or more restrictive

- For Files located in `/boot/grub2/*`: `o` Mode is `0600` or more restrictive

- Owner is the user `root`

- Group owner is group `root`

```
#!/usr/bin/env bash

{
   a_output=() a_output2=()
   file_access_chk()
   {
      a_out=() a_out2=()
      [[ "$(dirname "$l_file")" =~ ^\/boot\/efi\/EFI ]] && l_pmask="0077" || l_pmask="0177"
      l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
      if [ $(( $l_mode & $l_pmask )) -gt 0 ]; then
         a_out2+=("   - Is mode \"$l_mode\" and should be mode:
\"$l_maxperm\" or more restrictive")
      else
         a_out+=("   - Is correctly mode: \"$l_mode\" which is mode: \"$l_maxperm\" or more restrictive")
      fi
      if [ "$l_user" = "root" ]; then
         a_out+=("   - Is correctly owned by user: \"$l_user\"")
      else
         a_out2+=("   - Is owned by user: \"$l_user\" and should be owned by user: \"root\"")
      fi
      if [ "$l_group" = "root" ]; then
         a_out+=("   - Is correctly group-owned by group: \"$l_user\"")
      else
         a_out2+=("   - Is group-owned by group: \"$l_user\" and should be group-owned by group: \"root\"")
      fi
      [ "${#a_out[@]}" -gt 0 ] && a_output+=("  - File: \"$l_file\"" "${a_out[@]}" "")
      [ "${#a_out2[@]}" -gt 0 ] && a_output2+=("  - File: \"$l_file\"" "${a_out2[@]}" "")
   }
   while IFS= read -r -d $'\0' l_gfile; do
      while IFS=: read -r l_file l_mode l_user l_group; do
         file_access_chk
      done <<< "$(stat -Lc '%n:%#a:%U:%G' "$l_gfile")"
   done < <(find /boot -type f \( -name 'grub*' -o -name 'user.cfg' \) -print0)
   if [ "${#a_output2[@]}" -le 0 ]; then
      printf '%s\n' "" "- Audit Result:" "  ** PASS **" "${a_output[@]}" ""
   else
      printf '%s\n' "" "- Audit Result:" "  ** FAIL **" " - Reason(s) for audit failure:" "${a_output2[@]}"
      [ "${#a_output[@]}" -gt 0 ] && printf '%s\n' "" "- Correctly set:" "${a_output[@]}" ""
   fi
}
```

#### Remediation

Run the following to update the mode, ownership, and group ownership of the grub configuration files:

**- IF -** Files are located in `/boot/efi/EFI/*` **Note:** This is a vFat filesystem

Edit `/etc/fstab` and add the `fmask=0077`, `uid=0`, and `gid=0` options:

Example:

```
<device> /boot/efi vfat defaults,umask=0027,fmask=0077,uid=0,gid=0 0 0
```

**Note:** This may require a re-boot to enable the change

**- OR -**

**- IF -** Files are located in `/boot/grub2/*`:

Run the following commands to set ownership and permissions on your grub configuration file(s):

```
# [ -f /boot/grub2/grub.cfg ] && chown root:root /boot/grub2/grub.cfg
# [ -f /boot/grub2/grub.cfg ] && chmod u-x,go-rwx /boot/grub2/grub.cfg

# [ -f /boot/grub2/grubenv ] && chown root:root /boot/grub2/grubenv
# [ -f /boot/grub2/grubenv ] && chmod u-x,go-rwx /boot/grub2/grubenv

# [ -f /boot/grub2/user.cfg ] && chown root:root /boot/grub2/user.cfg
# [ -f /boot/grub2/user.cfg ] && chmod u-x,go-rwx /boot/grub2/user.cfg
```

#### References

1. NIST SP 800-53 :: CM-6 b

2. NIST SP 800-53A :: CM-6.1 (iv)

3. STIG ID: RHEL-09-212025 | RULE ID: SV-257790r991589 | CAT II

4. STIG ID: RHEL-09-212030 | RULE ID: SV-257791r991589 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

This recommendation is designed around the grub bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.

## 1.5 Configure Additional Process Hardening

<a id="rec-1-5-1"></a>

### 1.5.1 Ensure core file size is configured (Automated)

*PDF pages 174-175*

> **Derived for automation** (not CIS text): STIG RHEL-08-010673

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`core` - limits the core file size

`hard` - for enforcing hard resource limits. These limits are set by the superuser and enforced by the Kernel. The user cannot raise their requirement of system resources above such values.

#### Rationale

Setting a hard limit on core dumps prevents users from overriding the soft variable.

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers trying to debug problems.

#### Audit

Run the following command to verify a hard limit for `core` is set to `0` for all users `*`:

```
# grep -Psi -- '^\h*\*\h+hard\h+core\b' /etc/security/limits.conf /etc/security/limits.d/*
```

Example output:

```
/etc/security/limits.d/60-limits.conf:* hard core 0
```

Verify no line are returned with a value greater than `0`.

#### Remediation

1. Run the following command to comment out any entries that include a `hard` value for `core` greater than `0` in `/etc/security/limits.conf` and any file(s) in the `/etc/security/limits.d/` directory.

Example:

```
# sed -ri '/^\s*[^#\n\r]+\s+hard\s+core\s+([1-9][0-9]*)/s/^/# /' /etc/security/limits.conf  /etc/security/limits.d/*
```

2. Create or edit a file in `/etc/security/limits.d/` and add the following line:

```
* hard core 0
```

Example:

```
# printf '%s\n' "" "* hard core 0" >> /etc/security/limits.d/60-limits.conf
```

#### Default Value

None

#### References

1. limits.conf(5)

2. CCI-000366

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. STIG ID: RHEL-08-010673 | RULE ID: SV-230313r1069304 | CAT II

6. STIG ID: RHEL-09-213095 | RULE ID: SV-257814r991589 | CAT II

7. STIG ID: ALMA-09-044900 | RULE ID: SV-269452r1050335 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-5-2"></a>

### 1.5.2 Ensure fs.protected_hardlinks is configured (Automated)

*PDF pages 176-180*

> **Derived for automation** (not CIS text): sysctl fs.protected_hardlinks=1; STIG RHEL-08-010374

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`fs.protected_hardlinks` Controls the creation of hard links to files.

By enabling the `fs.protected_hardlinks` kernel parameter, users can no longer create soft or hard links to files they do not own.

#### Rationale

Disallowing hardlinks mitigates vulnerabilities based on unsecure file systems accessed by privileged programs. This reduces the risk of an exploitation vector exploiting unsafe use of `open` or `creat`.

#### Audit

Verify `fs.protected_hardlinks` is set to `1`.

1. Run the following command to verify `fs.protected_hardlinks` is set to `1` in the running configuration:

```
# sysctl fs.protected_hardlinks
```

Verify output is:

```
fs.protected_hardlinks = 1
```

2. Run the following script to verify `fs.protected_hardlinks = 1` is set in a file being used by systemd sysctl to configure `fs.protected_hardlinks`:

```
#!/usr/bin/env bash

{
   l_parameter_name="fs.protected_hardlinks"
   l_grep="${l_parameter_name//./(\\.|\\/)}" a_output=() a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      l_opt="$(grep -Poi '^\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" | tail -n
1)"
      l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_parameter_name = $l_option_value\" is set in:" \
      "    \"$l_file\"")
   done
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
 - "fs.protected_hardlinks = 1" is set in: "/etc/sysctl.d/60-fs_sysctl.conf"
```

**Note:**

- This script looks at all files used by systemd sysctl.

- More information about these files and their location is available in the section overview.

- If multiple lines are returned: `o` The first line includes the value being used by `systemd sysctl`. If this is a correct value, this is considered a passing state. If the file listed is not in the `/etc/sysctl.d/` directory, it is highly recommended to follow the remediation procedure to create a `.conf` file in the `/etc/sysctl.d/` directory with the correct setting to prevent a potential change due to an update to the system.

- Any files in the `/etc/sysctl.d/` directory that include an incorrect value should be modified to comment out or change the incorrect value to minimize the potential of the incorrect value being used by `systemd sysctl` due to system configuration changes.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files being used by systemd sysctl and comment out or remove all `fs.protected_hardlinks` lines that are not `fs.protected_hardlinks=1`.

Example script:

```
#!/usr/bin/env bash

{
   l_option="fs.protected_hardlinks" l_value="1"
   l_grep="${l_option//./(\\.|\\/)}" a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio -- '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      grep -Poi -- '\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" \
      | grep -Pivq -- '^\h*'"$l_grep"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*'"$l_grep"'\s*=\s*(0|[2-9]|1[0-9]+)/s/^/# /' "$l_file"
   done
}
```

2. Create or edit a file in the `/etc/sysctl.d/` directory ending in `.conf` and edit or add the following line:

```
fs.protected_hardlinks = 1
```

Example:

```
# [ ! -d "/etc/sysctl.d/" ] && mkdir -p /etc/sysctl.d/
# printf '%s\n' "" "fs.protected_hardlinks = 1" >> /etc/sysctl.d/60-fs_sysctl.conf
```

**Note:** If the UFW file was the first file listed in the audit, the entry will be commented out as part of the first step, however updating Uncomplicated Firewall (UFW) may update this change. In this case the updated entry will supersede the entry being created as part of this step.

3. Run the following command to load all sysctl configuration filles:

```
# sysctl --system
```

#### Default Value

fs.protected_hardlinks = 0

#### References

1. CCI-002165 | CCI-002235

2. NIST SP 800-53 :: AC-3 (4) | NIST SP 800-53 :: AC-6 (10)

3. STIG ID: RHEL-08-010374 | RULE ID: SV-230268r1017086 | CAT II

4. STIG ID: OL08-00-010374 | RULE ID: SV-248578r958702 | CAT II

5. STIG ID: RHEL-09-213030 | RULE ID: SV-257801r958702 | CAT II

6. STIG ID: ALMA-09-007060 | RULE ID: SV-269144r1050026 | CAT II

7. STIG ID: OL09-00-002401 | RULE ID: SV-271740r1091932 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-5-3"></a>

### 1.5.3 Ensure fs.protected_symlinks is configured (Automated)

*PDF pages 181-185*

> **Derived for automation** (not CIS text): sysctl fs.protected_symlinks=1; STIG RHEL-08-010374

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

`fs.protected_symlinks` Controls how the kernel handles symbolic links

By enabling the `fs.protected_symlinks` kernel parameter, symbolic links are permitted to be followed only when outside a sticky world-writable directory, or when the user identifier (UID) of the link and follower match, or when the directory owner matches the symlink's owner.

#### Rationale

Disallowing symlinks mitigates vulnerabilities based on unsecure file systems accessed by privileged programs. This reduces the risk of an exploitation vector exploiting unsafe use of `open` or `creat`.

#### Audit

Verify `fs.protected_symlinks` is set to `1`.

1. Run the following command to verify `fs.protected_symlinks` is set to `1` in the running configuration:

```
# sysctl fs.protected_symlinks
```

Verify output is:

```
fs.protected_symlinks = 1
```

2. Run the following script to verify `fs.protected_symlinks = 1` is set in a file being used by systemd sysctl to configure `fs.protected_symlinks`:

```
#!/usr/bin/env bash

{
   l_parameter_name="fs.protected_symlinks"
   l_grep="${l_parameter_name//./(\\.|\\/)}" a_output=() a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      l_opt="$(grep -Poi '^\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" | tail -n
1)"
      l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_parameter_name = $l_option_value\" is set in:" \
      "    \"$l_file\"")
   done
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
 - "fs.protected_symlinks = 1" is set in: "/etc/sysctl.d/60-fs_sysctl.conf"
```

**Note:**

- This script looks at all files used by systemd sysctl.

- More information about these files and their location is available in the section overview.

- If multiple lines are returned: `o` The first line includes the value being used by `systemd sysctl`. If this is a correct value, this is considered a passing state. If the file listed is not in the `/etc/sysctl.d/` directory, it is highly recommended to follow the remediation procedure to create a `.conf` file in the `/etc/sysctl.d/` directory with the correct setting to prevent a potential change due to an update to the system.

- Any files in the `/etc/sysctl.d/` directory that include an incorrect value should be modified to comment out or change the incorrect value to minimize the potential of the incorrect value being used by `systemd sysctl` due to system configuration changes.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files being used by systemd sysctl and comment out or remove all `fs.protected_symlinks` lines that are not `fs.protected_symlinks=1`.

Example script:

```
#!/usr/bin/env bash

{
   l_option="fs.protected_symlinks" l_value="1"
   l_grep="${l_option//./(\\.|\\/)}" a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio -- '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      grep -Poi -- '\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" \
      | grep -Pivq -- '^\h*'"$l_grep"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*'"$l_grep"'\s*=\s*(0|[2-9]|1[0-9]+)/s/^/# /' "$l_file"
   done
}
```

2. Create or edit a file in the `/etc/sysctl.d/` directory ending in `.conf` and edit or add the following line:

```
fs.protected_symlinks = 1
```

Example:

```
# [ ! -d "/etc/sysctl.d/" ] && mkdir -p /etc/sysctl.d/
# printf '%s\n' "" "fs.protected_symlinks = 1" >> /etc/sysctl.d/60-fs_sysctl.conf
```

**Note:** If the UFW file was the first file listed in the audit, the entry will be commented out as part of the first step, however updating Uncomplicated Firewall (UFW) may update this change. In this case the updated entry will supersede the entry being created as part of this step.

3. Run the following command to load all sysctl configuration filles:

```
# sysctl --system
```

#### Default Value

fs.protected_symlinks = 0

#### References

1. CCI-002165 | CCI-002235

2. NIST SP 800-53 :: AC-3 (4) | NIST SP 800-53 :: AC-6 (10)

3. STIG ID: RHEL-08-010374 | RULE ID: SV-230268r1017086 | CAT II

4. STIG ID: OL08-00-010373 | RULE ID: SV-248577r958702 | CAT II

5. STIG ID: RHEL-09-213030 | RULE ID: SV-257801r958702 | CAT II

6. STIG ID: ALMA-09-007060 | RULE ID: SV-269144r1050026 | CAT II

7. STIG ID: OL09-00-002402 | RULE ID: SV-271741r1091935 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-5-4"></a>

### 1.5.4 Ensure fs.suid_dumpable is configured (Automated)

*PDF pages 186-190*

> **Derived for automation** (not CIS text): sysctl fs.suid_dumpable=0

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`fs.suid_dumpable` governs whether a privileged process (with the setuid bit) can generate a core dump, regardless of other configurations.

`fs.suid_dumpable` values:

- `0` (default) - Any process that has changed privilege levels (like SUID programs) or is execute-only will not dump core.

- `1` (debug) - All processes dump core if possible. The core dump is owned by the current user and security is not applied. This is primarily intended for system debugging.

- `2` (suidsafe) - Any binary that normally wouldn't be dumped is dumped, but only if the core_pattern is set to a pipe handler or a fully qualified path. This mode is suitable for administrators debugging in a production environment.

#### Rationale

core dumps may contain sensitive in-memory data like password hashes or keys. An attacker could potentially exploit this to gain access to such data.

#### Audit

Verify `fs.suid_dumpable` is set to `0`.

1. Run the following command to verify `fs.suid_dumpable` is set to `0` in the running configuration:

```
# sysctl fs.suid_dumpable
```

Verify output is:

```
fs.suid_dumpable = 0
```

2. Run the following script to verify `fs.suid_dumpable = 0` is set in a file being used by systemd sysctl to configure `fs.suid_dumpable`:

```
#!/usr/bin/env bash

{
   l_parameter_name="fs.suid_dumpable"
   l_grep="${l_parameter_name//./(\\.|\\/)}" a_output=() a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      l_opt="$(grep -Poi '^\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" | tail -n
1)"
      l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_parameter_name = $l_option_value\" is set in:" \
      "    \"$l_file\"")
   done
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
 - "fs.suid_dumpable = 0" is set in: "/etc/sysctl.d/60-fs_sysctl.conf"
```

**Note:**

- This script looks at all files used by systemd sysctl.

- More information about these files and their location is available in the section overview.

- If multiple lines are returned: `o` The first line includes the value being used by `systemd sysctl`. If this is a correct value, this is considered a passing state. If the file listed is not in the `/etc/sysctl.d/` directory, it is highly recommended to follow the remediation procedure to create a `.conf` file in the `/etc/sysctl.d/` directory with the correct setting to prevent a potential change due to an update to the system. `o` Any files in the `/etc/sysctl.d/` directory that include an incorrect value should be modified to comment out or change the incorrect value to minimize the potential of the incorrect value being used by `systemd` `sysctl` due to system configuration changes.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files being used by systemd sysctl and comment out or remove all `fs.suid_dumpable` lines that are not `fs.suid_dumpable=0`.

Example script:

```
#!/usr/bin/env bash

{
   l_option="fs.suid_dumpable" l_value="0"
   l_grep="${l_option//./(\\.|\\/)}" a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio -- '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      grep -Poi -- '\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" \
      | grep -Pivq -- '^\h*'"$l_grep"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*'"$l_grep"'\s*=\s*(1[0-9]*)/s/^/# /' "$l_file"
   done
}
```

2. Create or edit a file in the `/etc/sysctl.d/` directory ending in `.conf` and edit or add the following line:

```
fs.suid_dumpable = 0
```

Example:

```
# [ ! -d "/etc/sysctl.d/" ] && mkdir -p /etc/sysctl.d/
# printf '%s\n' "" "fs.suid_dumpable = 0" >> /etc/sysctl.d/60-fs_sysctl.conf
```

**Note:** If the UFW file was the first file listed in the audit, the entry will be commented out as part of the first step, however updating Uncomplicated Firewall (UFW) may update this change. In this case the updated entry will supersede the entry being created as part of this step.

3. Run the following command to load all sysctl configuration filles:

```
# sysctl --system
```

#### Default Value

fs.suid_dumpable = 0

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-5-5"></a>

### 1.5.5 Ensure kernel.dmesg_restrict is configured (Automated)

*PDF pages 191-195*

> **Derived for automation** (not CIS text): sysctl kernel.dmesg_restrict=1; STIG RHEL-08-010375

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`kernel.dmesg_restrict` can be used to configure the Linux kernel and prevent unprivileged users access to information from the kernel's log buffer.

#### Rationale

Restricting access to the kernel message buffer limits access to only root. This prevents attackers from gaining additional system information as a non-privileged user.

#### Audit

Verify `kernel.dmesg_restrict` is set to `1`.

1. Run the following command to verify `kernel.dmesg_restrict` is set to `1` in the running configuration:

```
# sysctl kernel.dmesg_restrict
```

Verify output is:

```
kernel.dmesg_restrict = 1
```

2. Run the following script to verify `kernel.dmesg_restrict = 1` is set in a file being used by systemd sysctl to configure `kernel.dmesg_restrict`:

```
#!/usr/bin/env bash

{
   l_parameter_name="kernel.dmesg_restrict"
   l_grep="${l_parameter_name//./(\\.|\\/)}" a_output=() a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      l_opt="$(grep -Poi '^\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" | tail -n
1)"
      l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      if [ -n "$l_option_value" ]; then
         [ "$l_file" = "$(readlink -e "$l_ufw_file")" ] && \
         a_output+=(" ** \"$l_file\" is UFW's IPT_SYSCTL file **")
         a_output+=(" - \"$l_parameter_name\" is set to: \"$l_option_value\" in: \"$l_file\"")
      fi
   done
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
 - "kernel.dmesg_restrict" is set to: "1" in: "/etc/sysctl.d/60-kernel_sysctl.conf"
```

**Note:**

- This script looks at all files used by systemd sysctl.

- More information about these files and their location is available in the section overview.

- If multiple lines are returned: `o` The first line includes the value being used by `systemd sysctl`. If this is a correct value, this is considered a passing state. If the file listed is not in the `/etc/sysctl.d/` directory, it is highly recommended to follow the remediation procedure to create a `.conf` file in the `/etc/sysctl.d/` directory with the correct setting to prevent a potential change due to an update to the system. `o` Any files in the `/etc/sysctl.d/` directory that include an incorrect value should be modified to comment out or change the incorrect value to minimize the potential of the incorrect value being used by `systemd` `sysctl` due to system configuration changes.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files being used by systemd sysctl and comment out or remove all `kernel.dmesg_restrict` lines that are not `kernel.dmesg_restrict=1`.

Example script:

```
#!/usr/bin/env bash

{
   l_option="kernel.dmesg_restrict" l_value="1"
   l_grep="${l_option//./(\\.|\\/)}" a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio -- '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      grep -Poi -- '\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" \
      | grep -Pivq -- '^\h*'"$l_grep"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*'"$l_grep"'\s*=\s*([01]|[3-9]|1[0-9]+)/s/^/# /' "$l_file"
   done
}
```

2. Create or edit a file in the `/etc/sysctl.d/` directory ending in `.conf` and edit or add the following line:

```
kernel.dmesg_restrict = 1
```

Example:

```
# [ ! -d "/etc/sysctl.d/" ] && mkdir -p /etc/sysctl.d/
# printf '%s\n' "" "kernel.dmesg_restrict = 1" >> /etc/sysctl.d/60-kernel_sysctl.conf
```

**Note:** If the UFW file was the first file listed in the audit, the entry will be commented out as part of the first step, however updating Uncomplicated Firewall (UFW) may update this change. In this case the updated entry will supersede the entry being created as part of this step.

3. Run the following command to load all system configuration filles:

```
# sysctl --system
```

#### Default Value

kernel.dmesg_restrict = 0

#### References

1. CCI-001082 | CCI-001090

2. NIST SP 800-53 :: SC-2 | NIST SP 800-53 :: SC-4

3. NIST SP 800-53A :: SC-2.1 | NIST SP 800-53A :: SC-4.1

4. STIG ID: RHEL-08-010375 | RULE ID: SV-230269r1017087 | CAT III

5. STIG ID: OL08-00-010375 | RULE ID: SV-248579r958524 | CAT III

6. STIG ID: RHEL-09-213010 | RULE ID: SV-257797r958514 | CAT II

7. STIG ID: ALMA-09-041050 | RULE ID: SV-269425r1050308 | CAT II

8. STIG ID: OL09-00-002406 | RULE ID: SV-271745r1091947 | CAT II

9. STIG ID: UBTU-22-213010 | RULE ID: SV-260472r958524 | CAT III

10. STIG ID: UBTU-24-600140 | RULE ID: SV-270749r1067179 | CAT III

11. STIG ID: SLES-15-010375 | RULE ID: SV-255921r958524 | CAT III

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-5-6"></a>

### 1.5.6 Ensure kernel.kptr_restrict is configured (Automated)

*PDF pages 196-200*

> **Derived for automation** (not CIS text): sysctl kernel.kptr_restrict=2\|{N}; STIG RHEL-08-040283

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`kernel.kptr_restrict` sets whether restrictions are placed on exposing kernel addresses via /proc and other interfaces.

- `kptr_restrict = 0` - The address is hashed before printing. (equivalent to %p.)

- `kptr_restrict = 1` - kernel pointers printed using the %pK format specifier will be replaced with `0`'s.

- `kptr_restrict = 2` - kernel pointers printed using %pK will be replaced with `0`'s regardless of privileges.

#### Rationale

Masking the kernel symbols in `/proc/kallsyms` reduces the ability of an attacker using them to learn more about what to attack on your system.

#### Audit

Verify `kernel.kptr_restrict` is set to a value of: `1` or `2`.

1. Run the following command to verify `kernel.kptr_restrict` is set to a value of: `1` or `2` in the running configuration:

```
# sysctl kernel.kptr_restrict
```

Example output:

```
kernel.kptr_restrict = 2
```

2. Run the following script to verify `kernel.kptr_restrict` is set to a value of: `1` or `2` in a sysctl conf file being used by systemd sysctl:

```
#!/usr/bin/env bash

{
   l_parameter_name="kernel.kptr_restrict"
   l_grep="${l_parameter_name//./(\\.|\\/)}" a_output=() a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      l_opt="$(grep -Poi '^\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" | tail -n
1)"
      l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_parameter_name = $l_option_value\" is set in:" \
      "    \"$l_file\"")
   done
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
- "kernel.kptr_restrict" is set to: "1" in: "/etc/sysctl.d/60-kernel_sysctl.conf"
```

**Note:**

- If the `UFW set` value is displayed, and is the correct value, this is considered a passing state. If this value is incorrect, it must be updated in the file shown in the audit script output.

- If multiple lines are returned: `o` The first line includes the value being used by `systemd sysctl`. If this is a correct value, this is considered a passing state. If the file listed is not in the `/etc/sysctl.d/` directory, it is highly recommended to follow the remediation procedure to create a `.conf` file in the `/etc/sysctl.d/` directory with the correct setting to prevent a potential change due to an update to the system. `o` Any files in the `/etc/sysctl.d/` directory that include an incorrect value should be modified to comment out or change the incorrect value to minimize the potential of the incorrect value being used by `systemd` `sysctl` due to system configuration changes.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files being used by systemd sysctl and comment out or remove all `kernel.kptr_restrict` lines that are not `kernel.kptr_restrict=1` or `kernel.kptr_restrict=2`.

Example script:

```
#!/usr/bin/env bash

{
   l_option="kernel.kptr_restrict" l_value="(1|2)"
   l_grep="${l_option//./(\\.|\\/)}" a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      grep -Poi '\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" \
      | grep -Pivq '^\h*'"$l_grep"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*'"$l_grep"'\s*=\s*(0|[3-9]|[1-9][0-9]+)/s/^/# /'
"$l_file"
   done
}
```

2. Create or edit a file in the `/etc/sysctl.d/` directory ending in `.conf` and edit or add the following line:

```
kernel.kptr_restrict = {N}
```

Example:

```
# [ ! -d "/etc/sysctl.d/" ] && mkdir -p /etc/sysctl.d/
# printf '%s\n' "" "kernel.kptr_restrict = 2" >> /etc/sysctl.d/60-kernel_sysctl.conf
```

**Note:** The example uses `kernel.kptr_restrict = 2` but value may be set to `1` or `2`

3. Run the following command to load all system configuration filles:

```
# sysctl --system
```

#### Default Value

kernel.kptr_restrict = 1

#### References

1. CCI-000366

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. STIG ID: RHEL-08-040283 | RULE ID: SV-230547r1017309 | CAT II

5. STIG ID: OL08-00-040283 | RULE ID: SV-248891r991589 | CAT II

6. STIG ID: RHEL-09-213025 | RULE ID: SV-257800r1044851 | CAT II

7. STIG ID: ALMA-09-040830 | RULE ID: SV-269423r1050306 | CAT II

8. STIG ID: OL09-00-002408 | RULE ID: SV-271747r1091953 | CAT II

9. STIG ID: SLES-15-010540 | RULE ID: SV-234861r958928 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 4.8 Log and Alert on Changes to Administrative Group Membership<br>Configure systems to issue a log entry and alert when an account is added to or removed from any group assigned administrative privileges. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-5-7"></a>

### 1.5.7 Ensure kernel.yama.ptrace_scope is configured (Automated)

*PDF pages 201-205*

> **Derived for automation** (not CIS text): sysctl kernel.yama.ptrace_scope=1\|{N}; STIG RHEL-08-040282

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `ptrace()` system call provides a means by which one process (the "tracer") may observe and control the execution of another process (the "tracee"), and examine and change the tracee's memory and registers.

The sysctl settings (writable only with CAP_SYS_PTRACE) are:

- `0` - classic ptrace permissions: a process can PTRACE_ATTACH to any other process running under the same uid, as long as it is dumpable (i.e. did not transition uids, start privileged, or have called prctl(PR_SET_DUMPABLE...) already). Similarly, PTRACE_TRACEME is unchanged.

- `1` - restricted ptrace: a process must have a predefined relationship with the inferior it wants to call PTRACE_ATTACH on. By default, this relationship is that of only its descendants when the above classic criteria is also met. To change the relationship, an inferior can call prctl(PR_SET_PTRACER, debugger, ...) to declare an allowed debugger PID to call PTRACE_ATTACH on the inferior. Using PTRACE_TRACEME is unchanged.

- `2` - admin-only attach: only processes with CAP_SYS_PTRACE may use ptrace with PTRACE_ATTACH, or through children calling PTRACE_TRACEME.

- `3` - no attach: no processes may use ptrace with PTRACE_ATTACH nor via PTRACE_TRACEME. Once set, this sysctl value cannot be changed.

#### Rationale

If one application is compromised, it would be possible for an attacker to attach to other running processes (e.g. Bash, Firefox, SSH sessions, GPG agent, etc) to extract additional credentials and continue to expand the scope of their attack.

Enabling restricted mode will limit the ability of a compromised process to PTRACE_ATTACH on other processes running under the same user. With restricted mode, ptrace will continue to work with root user.

#### Audit

Verify `kernel.yama.ptrace_scope` is set to a value of: `1`, `2`, or `3`.

1. Run the following command to verify `kernel.yama.ptrace_scope` is set to a value of: `1`, `2`, or `3` in the running configuration:

```
# sysctl kernel.yama.ptrace_scope
```

Example output:

```
kernel.yama.ptrace_scope = 1
```

2. Run the following script to verify `kernel.yama.ptrace_scope` is set to a value of: `1`, `2`, or `3` in a sysctl conf file being used by systemd sysctl:

```
#!/usr/bin/env bash

{
   l_parameter_name="kernel.yama.ptrace_scope"
   l_grep="${l_parameter_name//./(\\.|\\/)}" a_output=() a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      l_opt="$(grep -Poi '^\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" | tail -n
1)"
      l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_parameter_name = $l_option_value\" is set in:" \
      "    \"$l_file\"")
   done
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
- "kernel.yama.ptrace_scope" is set to: "1" in: "/etc/sysctl.d/60-kernel_sysctl.conf"
```

**Note:**

- If the `UFW set` value is displayed, and is the correct value, this is considered a passing state. If this value is incorrect, it must be updated in the file shown in the audit script output.

- If multiple lines are returned: `o` The first line includes the value being used by `systemd sysctl`. If this is a correct value, this is considered a passing state. If the file listed is not in the `/etc/sysctl.d/` directory, it is highly recommended to follow the remediation procedure to create a `.conf` file in the `/etc/sysctl.d/` directory with the correct setting to prevent a potential change due to an update to the system. `o` Any files in the `/etc/sysctl.d/` directory that include an incorrect value should be modified to comment out or change the incorrect value to minimize the potential of the incorrect value being used by `systemd` `sysctl` due to system configuration changes.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files being used by systemd sysctl and comment out or remove all `kernel.yama.ptrace_scope` lines that are not `kernel.yama.ptrace_scope=1`, `kernel.yama.ptrace_scope=2`, or `kernel.yama.ptrace_scope=3`.

Example script:

```
#!/usr/bin/env bash

{
   l_option="kernel.yama.ptrace_scope" l_value="(1|2|3)"
   l_grep="${l_option//./(\\.|\\/)}" a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      grep -Poi '\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" \
      | grep -Pivq '^\h*'"$l_grep"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*'"$l_grep"'\s*=\s*(0|4-9|1[0-9]+)/s/^/# /' "$l_file"
   done
}
```

2. Create or edit a file in the `/etc/sysctl.d/` directory ending in `.conf` and edit or add the following line:

```
kernel.yama.ptrace_scope = {N}
```

Example:

```
# [ ! -d "/etc/sysctl.d/" ] && mkdir -p /etc/sysctl.d/
# printf '%s\n' "" "kernel.yama.ptrace_scope = 1" >> /etc/sysctl.d/60-kernel_sysctl.conf
```

**Note:** The example uses `kernel.yama.ptrace_scope = 1` but value may be set to `1`, `2`, or `3`

3. Run the following command to load all system configuration filles:

```
# sysctl --system
```

#### Default Value

kernel.yama.ptrace_scope = 0

#### References

1. CCI-000366

2. NIST SP 800-53 :: CM-6 b

3. NIST SP 800-53A :: CM-6.1 (iv)

4. STIG ID: RHEL-08-040282 | RULE ID: SV-230546r1017308 | CAT II

5. STIG ID: OL08-00-040282 | RULE ID: SV-248890r991589 | CAT II

6. STIG ID: RHEL-09-213080 | RULE ID: SV-257811r1044872 | CAT II

7. STIG ID: ALMA-09-040940 | RULE ID: SV-269424r1050307 | CAT II

8. STIG ID: OL09-00-002410 | RULE ID: SV-271749r1091959 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### Additional Information

Ptrace is very rarely used by regular applications and is mostly used by debuggers such as `gdb` and `strace`.

<a id="rec-1-5-8"></a>

### 1.5.8 Ensure kernel.randomize_va_space is configured (Automated)

*PDF pages 206-210*

> **Derived for automation** (not CIS text): sysctl kernel.randomize_va_space=2; STIG RHEL-08-010430

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Address space layout randomization (ASLR) is an exploit mitigation technique which randomly arranges the address space of key data areas of a process.

#### Rationale

Randomly placing virtual memory regions will make it difficult to write memory page exploits as the memory placement will be consistently shifting.

#### Audit

Verify `kernel.randomize_va_space` is set to `2`.

1. Run the following command to verify `kernel.randomize_va_space` is set to `2` in the running configuration:

```
# sysctl kernel.randomize_va_space
```

Verify output is:

```
kernel.randomize_va_space = 2
```

2. Run the following script to verify `kernel.randomize_va_space = 2` is set in a file being used by systemd sysctl to configure `kernel.randomize_va_space`:

```
#!/usr/bin/env bash

{
   l_parameter_name="kernel.randomize_va_space"
   l_grep="${l_parameter_name//./(\\.|\\/)}" a_output=() a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      l_opt="$(grep -Poi '^\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" | tail -n
1)"
      l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      if [ -n "$l_option_value" ]; then
         [ "$l_file" = "$(readlink -e "$l_ufw_file")" ] && \
         a_output+=(" ** \"$l_file\" is UFW's IPT_SYSCTL file **")
         a_output+=(" - \"$l_parameter_name\" is set to: \"$l_option_value\" in: \"$l_file\"")
      fi
   done
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
 - "kernel.randomize_va_space" is set to: "2" in: "/etc/sysctl.d/60-kernel_sysctl.conf"
```

**Note:**

- This script looks at all files used by systemd sysctl.

- More information about these files and their location is available in the section overview.

- If multiple lines are returned: `o` The first line includes the value being used by `systemd sysctl`. If this is a correct value, this is considered a passing state. If the file listed is not in the `/etc/sysctl.d/` directory, it is highly recommended to follow the remediation procedure to create a `.conf` file in the `/etc/sysctl.d/` directory with the correct setting to prevent a potential change due to an update to the system. `o` Any files in the `/etc/sysctl.d/` directory that include an incorrect value should be modified to comment out or change the incorrect value to minimize the potential of the incorrect value being used by `systemd` `sysctl` due to system configuration changes.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files being used by systemd sysctl and comment out or remove all `kernel.randomize_va_space` lines that are not `kernel.randomize_va_space=2`.

Example script:

```
#!/usr/bin/env bash

{
   l_option="kernel.randomize_va_space" l_value="2"
   l_grep="${l_option//./(\\.|\\/)}" a_files=()
   l_systemdsysctl="$(readlink -e /lib/systemd/systemd-sysctl \
   || readlink -e /usr/lib/systemd/systemd-sysctl)"
   l_ufw_file="$([ -f /etc/default/ufw ] && \
   awk -F= '/^\s*IPT_SYSCTL=/ {print $2}' /etc/default/ufw)"
   [ -f "$(readlink -e "$l_ufw_file")" ] && \
   a_files+=("$l_ufw_file"); a_files+=("/etc/sysctl.conf")
   while IFS= read -r l_fname; do
      l_file="$(readlink -e "${l_fname//# /}")"
      [ -n "$l_file" ] && ! grep -Psiq -- '(^|\h+)'"$l_file"'\b' \
      <<< "${a_files[*]}" && a_files+=("$l_file")
   done < <("$l_systemdsysctl" --cat-config | tac | \
   grep -Pio -- '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   for l_file in "${a_files[@]}"; do
      grep -Poi -- '\h*'"$l_grep"'\h*=\h*\H+\b' "$l_file" \
      | grep -Pivq -- '^\h*'"$l_grep"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*'"$l_grep"'\s*=\s*([01]|[3-9]|1[0-9]+)/s/^/# /' "$l_file"
   done
}
```

2. Create or edit a file in the `/etc/sysctl.d/` directory ending in `.conf` and edit or add the following line:

```
kernel.randomize_va_space = 2
```

Example:

```
# [ ! -d "/etc/sysctl.d/" ] && mkdir -p /etc/sysctl.d/
# printf '%s\n' "" "kernel.randomize_va_space = 2" >> /etc/sysctl.d/60-kernel_sysctl.conf
```

**Note:** If the UFW file was the first file listed in the audit, the entry will be commented out as part of the first step, however updating Uncomplicated Firewall (UFW) may update this change. In this case the updated entry will supersede the entry being created as part of this step.

3. Run the following command to load all system configuration filles:

```
# sysctl --system
```

#### Default Value

kernel.randomize_va_space = 2

#### References

1. CCI-002824

2. NIST SP 800-53 :: SI-16

3. STIG ID: RHEL-08-010430 | RULE ID: SV-230280r1017093 | CAT II

4. STIG ID: OL08-00-010430 | RULE ID: SV-248594r958928 | CAT II

5. STIG ID: RHEL-09-213070 | RULE ID: SV-257809r1044866 | CAT II

6. STIG ID: ALMA-09-044900 | RULE ID: SV-269452r1050335 | CAT II

7. STIG ID: OL09-00-002423 | RULE ID: SV-271761r1091995 | CAT II

8. STIG ID: UBTU-22-213020 | RULE ID: SV-260474r958928 | CAT II

9. STIG ID: UBTU-24-700310 | RULE ID: SV-270772r1066805 | CAT II

10. STIG ID: SLES-15-010550 | RULE ID: SV-234862r958928 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.5 Enable Anti-Exploitation Features<br>Enable anti-exploitation features on enterprise assets and software, where possible, such as Microsoft® Data Execution Prevention (DEP), Windows® Defender Exploit Guard (WDEG), or Apple® System Integrity Protection (SIP) and Gatekeeper™. |  | ● | ● |
| v7 | 8.3 Enable Operating System Anti-Exploitation Features/ Deploy Anti-Exploit Technologies<br>Enable anti-exploitation features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR) that are available in an operating system or deploy appropriate toolkits that can be configured to apply protection to a broader set of applications and executables. |  | ● | ● |

<a id="rec-1-5-9"></a>

### 1.5.9 Ensure systemd-coredump ProcessSizeMax is configured (Automated)

*PDF pages 211-215*

> **Derived for automation** (not CIS text): systemctl reload: systemd-coredump.socket; STIG RHEL-08-010675

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file.

#### Rationale

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers trying to debug problems, increasing the risk to the system.

#### Audit

Run the following script to verify `systemd-coredump ProcessSizeMax` is set to `0`:

```
#!/usr/bin/env bash

{
   l_analyze_cmd="$(readlink -e /bin/systemd-analyze || \
   readlink -e /usr/bin/systemd-analyze)"
   l_conf_file="systemd/coredump.conf" l_block="Coredump"
   l_option="ProcessSizeMax" l_option_value="" a_output=()
   while IFS= read -r l_file; do
      l_file="${l_file//# /}"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poi '^\h*'"$l_option"'\h*=\h*\H+\b' | tail -n 1)"
         l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_option\" is set to: \"$l_option_value\"" \
      "    in: \"$l_file\"")
   done < <("$l_analyze_cmd" cat-config "$l_conf_file" | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   if [ "${#a_output[@]}" -le "0" ]; then
      l_file="/etc/$l_conf_file"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poim 1 '^(\h*#)?\h*'"$l_option"'\h*=\h*\H+\b')"
      l_option_value="$(cut -d= -f2 <<< "${l_opt//# /}" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - The default value: \"${l_opt//#/}\"" \
      "    is being used in the configuration")
   fi
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
 - "ProcessSizeMax" is set to: "0" in: "/etc/systemd/coredump.conf.d/60-coredump.conf"
```

**Note:**

- If multiple lines are returned: `o` The first line includes the value being used by `systemd-coredump`. If this is a correct value, this is considered a passing state. `o` Files that include an incorrect value should be modified to correct or comment out the incorrect value to minimize the potential of the incorrect value being used by `systemd-coredump` due to system configuration changes

- If the default value is displayed, and is the correct value, this is considered a passing state. However, it is recommended to follow the Remediation procedure to mitigate the potential of a system update changing the default value to an incorrect value.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files ending in `.conf` in the `/etc/systemd/coredump.conf.d/` directory and comment out or remove all `ProcessSizeMax=` lines in the `[Coredump]` block that are not `ProcessSizeMax=0`.

Example script:

```
#!/usr/bin/env bash

{
   l_block="Coredump" l_option="ProcessSizeMax" l_value="0"
   while IFS= read -r -d $'\0' l_file; do
      awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" 2>/dev/null | \
      grep -Poi '\h*'"$l_option"'\h*=\h*\H+\b' | \
      grep -Pivq '^\h*'"$l_option"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*[Pp]rocess[Ss]ize[Mm]ax\s*=/s/^/# /' "$l_file"
   done < <(find /etc/systemd/coredump.conf.d/ -type f -name '*.conf' -print0)
}
```

2. Create or edit a file in the `/etc/systemd/coredump.conf.d` directory ending in `.conf` and edit or add the following line to the `[Coredump]` section:

```
ProcessSizeMax=0
```

Example:

```
#!/usr/bin/env bash

{
   [ ! -d /etc/systemd/coredump.conf.d/ ] && mkdir /etc/systemd/coredump.conf.d/
   l_file="/etc/systemd/coredump.conf.d/60-coredump.conf"
   if grep -Psq -- '^\h*\[Coredump\]' "$l_file"; then
      sed -ri '/^\s*\[Coredump\]/a ProcessSizeMax=0' "$l_file"
   else
      printf '%s\n' "" "[Coredump]" "ProcessSizeMax=0" >> "$l_file"
   fi
}
```

3. Run the following command to load the updated configuration:

```
# systemctl reload-or-restart systemd-coredump.socket
```

#### Default Value

ProcessSizeMax=2G

#### References

1. COREDUMP.CONF(5)

2. CCI-000366

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. STIG ID: RHEL-08-010675 | RULE ID: SV-230315r1017126 | CAT II

6. STIG ID: OL08-00-010675 | RULE ID: SV-248633r991589 | CAT II

7. STIG ID: RHEL-09-213085 | RULE ID: SV-257812r1051005 | CAT II

8. STIG ID: ALMA-09-011570 | RULE ID: SV-269181r1050063 | CAT II

9. STIG ID: OL09-00-002381 | RULE ID: SV-271729r1091899 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-5-10"></a>

### 1.5.10 Ensure systemd-coredump Storage is configured (Automated)

*PDF pages 216-220*

> **Derived for automation** (not CIS text): systemctl reload: systemd-coredump.socket; STIG RHEL-08-010674

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file.

#### Rationale

A core dump includes a memory image taken at the time the operating system terminates an application. The memory image could contain sensitive data and is generally useful only for developers trying to debug problems.

#### Audit

Run the following script to verify `systemd-coredump Storage` is set to `none`:

```
#!/usr/bin/env bash

{
   l_analyze_cmd="$(readlink -e /bin/systemd-analyze || \
   readlink -e /usr/bin/systemd-analyze)"
   l_conf_file="systemd/coredump.conf" l_block="Coredump"
   l_option="Storage" l_option_value="" a_output=()
   while IFS= read -r l_file; do
      l_file="${l_file//# /}"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poi '^\h*'"$l_option"'\h*=\h*\H+\b' | tail -n 1)"
         l_option_value="$(cut -d= -f2 <<< "$l_opt" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - \"$l_option\" is set to: \"$l_option_value\"" \
      "    in: \"$l_file\"")
   done < <("$l_analyze_cmd" cat-config "$l_conf_file" | tac | \
   grep -Pio '^\h*#\h*\/[^#\n\r\h]+\.conf\b')
   if [ "${#a_output[@]}" -le "0" ]; then
      l_file="/etc/$l_conf_file"
      l_opt="$(awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" \
      2>/dev/null | grep -Poim 1 '^(\h*#)?\h*'"$l_option"'\h*=\h*\H+\b')"
      l_option_value="$(cut -d= -f2 <<< "${l_opt//# /}" | xargs)"
      [ -n "$l_option_value" ] && \
      a_output+=(" - The default value: \"${l_opt//#/}\"" \
      "    is being used in the configuration")
   fi
   [ "${#a_output[@]}" -gt "0" ] && printf '%s\n' "" "${a_output[@]}" ""
}
```

Example output:

```
 - "Storage" is set to: "none" in: "/etc/systemd/coredump.conf.d/60-coredump.conf"
```

**Note:**

- If multiple lines are returned: `o` The first line includes the value being used by `systemd-coredump`. If this is a correct value, this is considered a passing state. `o` Files that include an incorrect value should be modified to correct or comment out the incorrect value to minimize the potential of the incorrect value being used by `systemd-coredump` due to system configuration changes

- If the default value is displayed, and is the correct value, this is considered a passing state. However, it is recommended to follow the Remediation procedure to mitigate the potential of a system update changing the default value to an incorrect value.

- **SYSTEM FILE PRECEDENCE** `o` When using the `--system` option, `sysctl` will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored. `o /etc/sysctl.d/*.conf /run/sysctl.d/*.conf` `/usr/local/lib/sysctl.d/*.conf /usr/lib/sysctl.d/*.conf` `/lib/sysctl.d/*.conf /etc/sysctl.conf` `o` All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later)--

#### Remediation

1. Review all files ending in `.conf` in the `/etc/systemd/coredump.conf.d/` directory and comment out or remove all `Storage=` lines in the `[Coredump]` block that are not `Storage=none`.

Example script:

```
#!/usr/bin/env bash

{
   l_block="Coredump" l_option="Storage" l_value="none"
   while IFS= read -r -d $'\0' l_file; do
      awk '/\['"$l_block"'\]/{a=1;next}/\[/{a=0}a' "$l_file" 2>/dev/null | \
      grep -Poi '\h*'"$l_option"'\h*=\h*\H+\b' | \
      grep -Pivq '^\h*'"$l_option"'\h*=\h*'"$l_value"'\b' && \
      sed -ri '/^\s*[Ss]torage\s*=/s/^/# /' "$l_file"
   done < <(find /etc/systemd/coredump.conf.d/ -type f -name '*.conf' -print0)
}
```

2. Create or edit a file in the `/etc/systemd/coredump.conf.d` directory ending in `.conf` and edit or add the following line to the `[Coredump]` section:

```
Storage=none
```

Example:

```
#!/usr/bin/env bash

{
   [ ! -d /etc/systemd/coredump.conf.d/ ] && mkdir /etc/systemd/coredump.conf.d/
   l_file="/etc/systemd/coredump.conf.d/60-coredump.conf"
   if grep -Psq -- '^\h*\[Coredump\]' "$l_file"; then
      sed -ri '/^\s*\[Coredump\]/a Storage=none' "$l_file"
   else
      printf '%s\n' "" "[Coredump]" "Storage=none" >> "$l_file"
   fi
}
```

3. Run the following command to load the updated configuration:

```
# systemctl reload-or-restart systemd-coredump.socket
```

#### Default Value

Storage=external

#### References

1. COREDUMP.CONF(5)

2. CCI-000366

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. STIG ID: RHEL-08-010674 | RULE ID: SV-230314r1017125 | CAT II

6. STIG ID: OL08-00-010674 | RULE ID: SV-248632r991589 | CAT II

7. STIG ID: RHEL-09-213090 | RULE ID: SV-257813r991589 | CAT II

8. STIG ID: ALMA-09-011460 | RULE ID: SV-269180r1050062 | CAT II

9. STIG ID: OL09-00-002382 | RULE ID: SV-271730r1091902 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

## 1.6 Configure system wide crypto policy

crypto-policy files:

- `/etc/crypto-policies/back-ends` - The individual cryptographical back-end configuration files. Usually linked to the configuration shipped in the crypto-policies package unless a configuration from `local.d` is added.

- `/etc/crypto-policies/config` - A file containing the name of the active crypto-policy set on the system.

- `/etc/crypto-policies/local.d` - Additional configuration shipped by other packages or created by the system administrator. The contents of the -file.config is appended to the configuration from the policy back end as shipped in the crypto-policies package.

- `/usr/share/crypto-policies/policies` - System policy definition files.

- `/usr/share/crypto-policies/policies/modules` - System subpolicy definition files.

- `/etc/crypto-policies/policies` - Custom policy definition files as configured by the system administrator.

- `/etc/crypto-policies/policies/modules` - Custom subpolicy definition files as configured by the system administrator.

- `/usr/share/crypto-policies/<'POLICYNAME'>` - Pre-generated back-end configurations for policy POLICYNAME.

The crypto policy definition files have a simple syntax following an INI file key = value syntax

Full policy definition files have suffix `.pol`, subpolicy files have suffix `.pmod`. Subpolicies do not have to have values set for all the keys.

The effective configuration of a policy with subpolicies applied is the same as a configuration from a single policy obtained by concatenating the policy and the subpolicies in question.

The policy files shipped in packages are placed in `/usr/share/crypto-``policies/policies` and the subpolicies in `/usr/share/crypto-``policies/policies/modules`.

Locally configured policy files should be placed in `/etc/crypto-policies/policies` and subpolicies in `/etc/crypto-policies/policies/modules`.

The policy and subpolicy files must have names in upper-case except for the `.pol` and `.pmod` suffix as the update-crypto-policies command always converts the policy name to upper-case before searching for the policy on the filesystem.

The following predefined policies are included:

- `DEFAULT` - The default system-wide cryptographic policy level offers secure settings for current threat models. It allows the TLS 1.2 and 1.3 protocols, as well as the IKEv2 and SSH2 protocols. The RSA keys and Diffie-Hellman parameters are accepted if they are at least 2048 bits long.

- `LEGACY` - This policy ensures maximum compatibility with Red Hat Enterprise Linux 5 and earlier; it is less secure due to an increased attack surface. In addition to the DEFAULT level algorithms and protocols, it includes support for the TLS 1.0 and 1.1 protocols. The algorithms DSA, 3DES, and RC4 are allowed, while RSA keys and Diffie-Hellman parameters are accepted if they are at least 1023 bits long.

- `FUTURE` - A stricter forward-looking security level intended for testing a possible future policy. This policy does not allow the use of SHA-1 in signature algorithms. It allows the TLS 1.2 and 1.3 protocols, as well as the IKEv2 and SSH2 protocols. The RSA keys and Diffie-Hellman parameters are accepted if they are at least 3072 bits long. If your system communicates on the public internet, you might face interoperability problems.

- `FIPS` - A policy level that conforms with the FIPS 140 requirements. The fips-mode-setup tool, which switches the RHEL system into FIPS mode, uses this policy internally. Switching to the FIPS policy does not guarantee compliance with the FIPS 140 standard. You also must re-generate all cryptographic keys after you set the system to FIPS mode. This is not possible in many scenarios.

**Note:** Additional information is available in the `crypto-policies`, `update-crypto-``policies`, and `fips-mode-setup` man pages.

<a id="rec-1-6-1"></a>

### 1.6.1 Ensure system wide crypto policy is not set to legacy (Automated)

*PDF pages 223-225*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

When a system-wide policy is set up, the default behavior of applications will be to follow the policy. Applications will be unable to use algorithms and protocols that do not meet the policy, unless you explicitly request the application to do so.

The system-wide crypto-policies followed by the crypto core components allow consistently deprecating and disabling algorithms system-wide.

The `LEGACY` policy ensures maximum compatibility with version 5 of the operating system and earlier; it is less secure due to an increased attack surface. In addition to the `DEFAULT` level algorithms and protocols, it includes support for the `TLS 1.0` and `1.1` protocols. The algorithms `DSA`, `3DES`, and `RC4` are allowed, while `RSA keys` and `Diffie-Hellman` parameters are accepted if they are at least 1023 bits long.

#### Rationale

If the `LEGACY` system-wide crypto policy is selected, it includes support for TLS 1.0, TLS 1.1, and SSH2 protocols or later. The algorithms DSA, 3DES, and RC4 are allowed, while RSA and Diffie-Hellman parameters are accepted if larger than 1023-bits.

These legacy protocols and algorithms can make the system vulnerable to attacks, including those listed in RFC 7457

#### Impact

Environments that require compatibility with older insecure protocols may require the use of the less secure `LEGACY` policy level.

#### Audit

Run the following command to verify that the system-wide crypto policy is not `LEGACY`

```
# grep -Pi '^\h*LEGACY\b' /etc/crypto-policies/config
```

Verify that no lines are returned

#### Remediation

Run the following command to change the system-wide crypto policy

```
# update-crypto-policies --set <CRYPTO POLICY>
```

Example:

```
# update-crypto-policies --set DEFAULT
```

Run the following to make the updated system-wide crypto policy active

```
# update-crypto-policies
```

#### Default Value

DEFAULT

#### References

1. CRYPTO-POLICIES(7)

2. https://access.redhat.com/articles/3642912#what-polices-are-provided-1

3. fips-mode-setup(8)

4. NIST SP 800-53 Rev. 5: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

**- IF -** FIPS is required by local site policy:

The system-wide cryptographic policies contain a policy level that enables cryptographic algorithms in accordance with the requirements by the Federal Information Processing Standard (FIPS) Publication 140. The fips-mode-setup tool that enables or disables FIPS mode internally uses the FIPS systemwide cryptographic policy. Switching the system to FIPS mode by using the FIPS system-wide cryptographic policy does not guarantee compliance with the FIPS 140 standard. Re-generating all cryptographic keys after setting the system to FIPS mode may not be possible. For example, in the case of an existing IdM realm with users' cryptographic keys you cannot re-generate all the keys. The fips-mode-setup tool uses the FIPS policy internally. But on top of what the `update-crypto-policies` command with the `--set FIPS` option does, `fips-mode-``setup` ensures the installation of the FIPS `dracut` module by using the `fips-finish-``install` tool, it also adds the `fips=1` boot option to the kernel command line and regenerates the initial ramdisk.

**IMPORTANT:** Only enabling FIPS mode during installation ensures that the system generates all keys with FIPS-approved algorithms and continuous monitoring tests in place.

Run the following command to switch the system to FIPS mode:

```
# fips-mode-setup --enable
```

Output:

```
Kernel initramdisks are being regenerated. This might take some time.
Setting system policy to FIPS
Note: System-wide crypto policies are applied on application start-up.
It is recommended to restart the system for the change of policies
to fully take place.
FIPS mode will be enabled.
Please reboot the system for the setting to take effect.
```

Run the following command to restart the system:

```
# reboot
```

After the reboot has completed, run the following command to verify FIPS mode:

```
# fips-mode-setup --check
```

Output:

```
FIPS mode is enabled.
```

<a id="rec-1-6-2"></a>

### 1.6.2 Ensure system wide crypto policy disables sha1 hash and signature support (Automated)

*PDF pages 226-228*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

SHA-1 (Secure Hash Algorithm) is a cryptographic hash function that produces a 160 bit hash value.

#### Rationale

The SHA-1 hash function has an inherently weak design, and advancing cryptanalysis has made it vulnerable to attacks. The most significant danger for a hash algorithm is when a "collision" which happens when two different pieces of data produce the same hash value occurs. This hashing algorithm has been considered weak since 2005.

**Note:** The use of SHA-1 with hashbased message authentication codes (HMAC) do not rely on the collision resistance of the corresponding hash function, and therefore the recent attacks on SHA-1 have a significantly lower impact on the use of SHA-1 for HMAC. Because of this, the recommendation does not disable the hmac-sha1 MAC.

#### Audit

Run the following commands to verify `SHA1` hash and signature support has been disabled:

Run the following command to verify that the `hash` and `sign` lines do not include the `SHA1` hash:

```
# gawk -F= '($1~/^\s*(hash|sign)\s*$/ && $2~/SHA1/ && $2!~/^\s*\-\s*([^#\n\r]+)?SHA1/){print}' /etc/crypto-policies/state/CURRENT.pol
```

Nothing should be returned

Run the following command to verify that `sha1_in_certs` is set to `0` (disabled):

```
# grep -Psi -- '^\h*sha1_in_certs\h*=\h*' /etc/crypto-policies/state/CURRENT.pol

sha1_in_certs = 0
```

#### Remediation

**Note:**

- The commands below are written for the included `DEFAULT` system-wide crypto policy. If another policy is in use and follows local site policy, replace `DEFAULT` with the name of your system-wide crypto policy.

- Multiple subpolicies may be assigned to a policy as a colon separated list. e.g. `DEFAULT:NO-SHA1:NO-SSHCBC`

- Subpolicies: `o` Not included in the `update-crypto-policies --set` command will **not** be applied to the system wide crypto policy. `o` **must exist** before they can be applied to the system wide crypto policy. `o .pmod` file filenames must be in all upper case, upper case, e.g. `NO-``SHA1.pmod`, or they will **not** be read by the `update-crypto-policies --``set` command.

Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify the following lines:

```
hash = -SHA1
sign = -*-SHA1
sha1_in_certs = 0
```

Example:

```
# printf '%s\n' "# This is a subpolicy dropping the SHA1 hash and signature support" "hash = -SHA1" "sign = -*-SHA1" "sha1_in_certs = 0" >> /etc/crypto-policies/policies/modules/NO-SHA1.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
update-crypto-policies --set DEFAULT:NO-SHA1
```

Run the following command to reboot the system to make your cryptographic settings effective for already running services and applications:

```
# reboot
```

#### References

1. crypto-policies(7)

2. update-crypto-policies(8)

3. Red Hat Enterprise 8 security hardening

4. https://www.redhat.com/en/blog/how-customize-crypto-policies-rhel-82

5. https://access.redhat.com/articles/3642912

6. NIST SP 800-53 Rev. 5: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-1-6-3"></a>

### 1.6.3 Ensure system wide crypto policy macs are configured (Automated)

*PDF pages 229-231*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Message Authentication Code (MAC) algorithm is a family of cryptographic functions that is parameterized by a symmetric key. Each of the functions can act on input data (called a “message”) of variable length to produce an output value of a specified length. The output value is called the MAC of the input message.

A MAC algorithm can be used to provide data-origin authentication and data-integrity protection

#### Rationale

Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the tunnel and capture credentials and information.

A MAC algorithm must be computationally infeasible to determine the MAC of a message without knowledge of the key, even if one has already seen the results of using that key to compute the MAC's of other messages.

#### Audit

Run the following script to verify weak MACs are disabled:

```
# grep -Pi -- '^\h*mac\h*=\h*([^#\n\r]+)?-128\b' /etc/crypto-policies/state/CURRENT.pol
```

Nothing should be returned

#### Remediation

**Note:**

- The commands below are written for the included `DEFAULT` system-wide crypto policy. If another policy is in use and follows local site policy, replace `DEFAULT` with the name of your system-wide crypto policy.

- Multiple subpolicies may be assigned to a policy as a colon separated list. e.g. `DEFAULT:NO-SHA1:NO-SSHCBC`

- Subpolicies: `o` Not included in the `update-crypto-policies --set` command will **not** be applied to the system wide crypto policy. `o` **must exist** before they can be applied to the system wide crypto policy. `o .pmod` file filenames must be in all upper case, upper case, e.g. `NO-``WEAKMAC.pmod`, or they will **not** be read by the `update-crypto-policies` `--set` command.

Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify **one** of the following lines:

```
mac = -*-128* # Disables weak macs
```

Example:

```
# printf '%s\n' "# This is a subpolicy to disable weak macs" "mac = -*-128"
>> /etc/crypto-policies/policies/modules/NO-WEAKMAC.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
update-crypto-policies --set DEFAULT:NO-SHA1:NO-WEAKMAC
```

Run the following command to reboot the system to make your cryptographic settings effective for already running services and applications:

```
# reboot
```

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2008-5161

2. crypto-policies(7)

3. update-crypto-policies(8)

4. Red Hat Enterprise 8 security hardening

5. https://www.redhat.com/en/blog/how-customize-crypto-policies-rhel-82

6. https://csrc.nist.gov/glossary/term/message_authentication_code_algorithm

7. NIST SP 800-53 Rev. 5: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-1-6-4"></a>

### 1.6.4 Ensure system wide crypto policy disables cbc for ssh (Automated)

*PDF pages 232-235*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Cypher Block Chaining (CBC) is an algorithm that uses a block cipher.

#### Rationale

A vulnerability exists in SSH messages that employ CBC mode that may allow an attacker to recover plaintext from a block of ciphertext. If exploited, this attack can potentially allow an attacker to recover up to 32 bits of plaintext from an arbitrary block of ciphertext from a connection secured using the SSH protocol.

#### Impact

CBC ciphers might be the only common cyphers when connecting to older SSH clients and servers

#### Audit

Run the following script to verify `CBC` is disabled for `SSH`:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   if grep -Piq -- '^\h*cipher\h*=\h*([^#\n\r]+)?-CBC\b' /etc/crypto-policies/state/CURRENT.pol; then
      if grep -Piq -- '^\h*cipher@(lib|open)ssh(-server|-client)?\h*=\h*' /etc/crypto-policies/state/CURRENT.pol; then
         if ! grep -Piq -- '^\h*cipher@(lib|open)ssh(-server|-client)?\h*=\h*([^#\n\r]+)?-CBC\b' /etc/crypto-policies/state/CURRENT.pol; then
            l_output="$l_output\n - Cipher Block Chaining (CBC) is disabled for SSH"
         else
            l_output2="$l_output2\n - Cipher Block Chaining (CBC) is enabled for SSH"
         fi
      else
         l_output2="$l_output2\n - Cipher Block Chaining (CBC) is enabled for SSH"
      fi
   else
      l_output=" - Cipher Block Chaining (CBC) is disabled"
   fi
   if [ -z "$l_output2" ]; then # Provide output from checks
      echo -e "\n- Audit Result:\n  ** PASS **\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - Reason(s) for audit failure:\n$l_output2\n"
      [ -n "$l_output" ] && echo -e "\n- Correctly set:\n$l_output\n"
   fi
}
```

#### Remediation

**Note:**

- The commands below are written for the included `DEFAULT` system-wide crypto policy. If another policy is in use and follows local site policy, replace `DEFAULT` with the name of your system-wide crypto policy.

- `CBC` can be turned off globally by using the argument `cipher` opposed to `cipher@SSH`

- Multiple subpolicies may be assigned to a policy as a colon separated list. e.g. `DEFAULT:NO-SHA1:NO-SSHCBC`

- Subpolicies: `o` Not included in the `update-crypto-policies --set` command will **not** be applied to the system wide crypto policy. `o` **must exist** before they can be applied to the system wide crypto policy. `o .pmod` file filenames must be in all upper case, upper case, e.g. `NO-``SSHCBC.pmod`, or they will **not** be read by the `update-crypto-policies` `--set` command. `o` Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify **one** of the the following lines:

```
cipher@SSH = -*-CBC # Disables the CBC cipher for SSH
```

Example:

```
# printf '%s\n' "# This is a subpolicy to disable all CBC mode ciphers" "#
for the SSH protocol (libssh and OpenSSH)" "cipher@SSH = -*-CBC" >> /etc/crypto-policies/policies/modules/NO-SSHCBC.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
update-crypto-policies --set DEFAULT:NO-SHA1:NO-WEAKMAC:NO-SSHCBC
```

Run the following command to reboot the system to make your cryptographic settings effective for already running services and applications:

```
# reboot
```

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2008-5161

2. crypto-policies(7)

3. update-crypto-policies(8)

4. Red Hat Enterprise 8 security hardening

5. https://www.redhat.com/en/blog/how-customize-crypto-policies-rhel-82

6. NIST SP 800-53 Rev. 5: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-1-6-5"></a>

### 1.6.5 Ensure system wide crypto policy disables chacha20- poly1305 for ssh (Manual)

*PDF pages 236-239*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

ChaCha20-Poly1305 is an authenticated encryption with additional data (AEAD) algorithm, that combines the ChaCha20 stream cipher with the Poly1305 message authentication code. Its usage in IETF protocols is standardized in RFC 8439.

**Note: If** `CVE-2023-48795` **(Terrapin SSH Attack) has been addressed this** **recommendation is not applicable.**

#### Rationale

A vulnerability exists in ChaCha20-Poly1305 as referenced in `CVE-2023-48795`

#### Audit

**- IF -** `CVE-2023-48795` has been addressed, and it meets local site policy, this recommendation may be skipped.

Run the following script to verify `chacha20-poly1305` is disabled for `SSH`:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   if grep -Piq -- '^\h*cipher\h*=\h*([^#\n\r]+)?-CBC\b' /etc/crypto-policies/state/CURRENT.pol; then
      if grep -Piq -- '^\h*cipher@(lib|open)ssh(-server|-client)?\h*=\h*' /etc/crypto-policies/state/CURRENT.pol; then
         if ! grep -Piq -- '^\h*cipher@(lib|open)ssh(-server|-client)?\h*=\h*([^#\n\r]+)?\bchacha20-poly1305\b' /etc/crypto-policies/state/CURRENT.pol; then
            l_output="$l_output\n - chacha20-poly1305 is disabled for SSH"
         else
            l_output2="$l_output2\n - chacha20-poly1305 is enabled for SSH"
         fi
      else
         l_output2="$l_output2\n - chacha20-poly1305 is enabled for SSH"
      fi
   else
      l_output=" - chacha20-poly1305 is disabled"
   fi
   if [ -z "$l_output2" ]; then # Provide output from checks
      echo -e "\n- Audit Result:\n  ** PASS **\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - Reason(s) for audit failure:\n$l_output2\n"
      [ -n "$l_output" ] && echo -e "\n- Correctly set:\n$l_output\n"
   fi
}
```

#### Remediation

**Note:**

- The commands below are written for the included `DEFAULT` system-wide crypto policy. If another policy is in use and follows local site policy, replace `DEFAULT` with the name of your system-wide crypto policy.

- `chacha20-poly1305` can be turned off globally by using the argument `cipher` opposed to `cipher@SSH`

- Multiple subpolicies may be assigned to a policy as a colon separated list. e.g. `DEFAULT:NO-SHA1:NO-SSHCBC`

- Subpolicies: `o` Not included in the `update-crypto-policies --set` command will **not** be applied to the system wide crypto policy. `o` **must exist** before they can be applied to the system wide crypto policy. `o .pmod` file filenames must be in all upper case, upper case, e.g. `NO-``SSHCHACHA20.pmod`, or they will **not** be read by the `update-crypto-``policies --set` command.

**- IF -** `CVE-2023-48795` has been addressed, and it meets local site policy, this recommendation may be skipped. Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify **one** of the the following lines:

```
cipher@SSH = -CHACHA20-POLY1305 # Disables the chacha20-poly1305 cipher for SSH
```

Example:

```
# printf '%s\n' "# This is a subpolicy to disable the chacha20-poly1305 ciphers" "# for the SSH protocol (libssh and OpenSSH)" "cipher@SSH = -CHACHA20-POLY1305" >> /etc/crypto-policies/policies/modules/NO-SSHCHACHA20.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
# update-crypto-policies --set DEFAULT:NO-SHA1:NO-WEAKMAC:NO-SSHCBC:NO-SSHCHACHA20
```

Run the following command to reboot the system to make your cryptographic settings effective for already running services and applications:

```
# reboot
```

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

2. crypto-policies(7)

3. update-crypto-policies(8)

4. Red Hat Enterprise 8 security hardening

5. https://www.redhat.com/en/blog/how-customize-crypto-policies-rhel-82

6. NIST SP 800-53 Rev. 5: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

<a id="rec-1-6-6"></a>

### 1.6.6 Ensure system wide crypto policy disables EtM for ssh (Manual)

*PDF pages 240-242*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Encrypt-then-MAC (EtM) - The ciphertext is generated by encrypting the plaintext and then appending a MAC of the encrypted plaintext

`ssh_etm` - Controls if OpenSSH EtM (encrypt-then-mac) extension is allowed.

`Terrapin` is a prefix truncation attack targeting the SSH protocol.

**Note: If CVE-2023-48795 (Terrapin SSH Attack) has been addressed this** **recommendation is not applicable.**

#### Rationale

There is an effective attack against SSH's use of Cypher-Block-Chaining (CBC) with Encrypt-then-MAC as referenced in `CVE-2023-48795`

#### Audit

**- IF -** `CVE-2023-48795` **(Terrapin SSH Attack) has been addressed this** **recommendation is not applicable.**

Run the following command to verify `EtM` is disabled for `SSH`:

```
# grep -Psi -- '^\h*ssh_etm\h*=\h*\d+\b' /etc/crypto-policies/state/CURRENT.pol
```

Verify output is:

```
ssh_etm = 0
```

#### Remediation

**Note:**

- The commands below are written for the included `DEFAULT` system-wide crypto policy. If another policy is in use and follows local site policy, replace `DEFAULT` with the name of your system-wide crypto policy.

- Multiple subpolicies may be assigned to a policy as a colon separated list. e.g. `DEFAULT:NO-SHA1:NO-SSHCBC`

- Subpolicies: `o` Not included in the `update-crypto-policies --set` command will **not** be applied to the system wide crypto policy. `o` **must exist** before they can be applied to the system wide crypto policy. `o .pmod` file filenames must be in all upper case, upper case, e.g. `NO-``SSHCHACHA20.pmod`, or they will **not** be read by the `update-crypto-``policies --set` command.

**- IF -** `CVE-2023-48795` has been addressed, and it meets local site policy, this recommendation is not applicable. Create or edit a file in `/etc/crypto-policies/policies/modules/` ending in `.pmod` and add or modify the following line:

```
ssh_etm = 0 # This disables EtM for openSSH and libssh
```

Example:

```
# printf '%s\n' "# This is a subpolicy to disable Encrypt then MAC" "# for
the SSH protocol (libssh and OpenSSH)" "ssh_etm = 0" >> /etc/crypto-policies/policies/modules/NO-SSHETM.pmod
```

Run the following command to update the system-wide cryptographic policy

```
# update-crypto-policies --set <CRYPTO_POLICY>:<CRYPTO_SUBPOLICY1>:<CRYPTO_SUBPOLICY2>:<CRYPTO_SUBPOLICY3>
```

Example:

```
# update-crypto-policies --set DEFAULT:NO-SHA1:NO-WEAKMAC:NO-SSHCBC:NO-SSHCHACHA20:NO-SSHETM
```

Run the following command to reboot the system to make your cryptographic settings effective for already running services and applications:

```
# reboot
```

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

2. crypto-policies(7)

3. update-crypto-policies(8)

4. Red Hat Enterprise 8 security hardening

5. https://www.redhat.com/en/blog/how-customize-crypto-policies-rhel-82

6. NIST SP 800-53 Rev. 5: SC-8

7. https://access.redhat.com/errata/RHSA-2024:0499

8. https://terrapin-attack.com/

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

## 1.7 Configure Command Line Warning Banners

Presenting a warning message prior to the normal user login may assist in the prosecution of trespassers on the computer system. Changing some of these login banners also has the side effect of hiding OS version information and other detailed system information from attackers attempting to target specific exploits at a system.

Guidelines published by the US Department of Defense require that warning messages include at least the name of the organization that owns the system, the fact that the system is subject to monitoring and that such monitoring is in compliance with local statutes, and that use of the system implies consent to such monitoring. It is important that the organization's legal counsel review the content of all messages before any system modifications are made, as these warning messages are inherently site-specific. More information (including citations of relevant case law) can be found at http://www.justice.gov/criminal/cybercrime/

The `/etc/motd`, `/etc/issue`, and `/etc/issue.net` files govern warning banners for standard command line logins for both local and remote users.

**Note:** The text provided in the remediation actions for these items is intended as an example only. Please edit to include the specific text for your organization as approved by your legal department.

<a id="rec-1-7-1"></a>

### 1.7.1 Ensure /etc/motd is configured (Automated)

*PDF pages 244-247*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/motd` file are displayed to users after login and function as a message of the day for authenticated users.

Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If `mingetty(8)` supports the following options, they display operating system information: `\m` - machine architecture `\r` - operating system release `\s` - operating system name `\v` - operating system version

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " `uname -a` " command once they have logged in.

#### Audit

Run the following script to verify `MOTD` files do not contain system information:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   a_files=()
   for l_file in /etc/motd{,.d/*}; do
      if grep -Psqi -- "(\\\v|\\\r|\\\m|\\\s|\b$(grep ^ID= /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" "$l_file"; then
         l_output2="$l_output2\n - File: \"$l_file\" includes system information"
      else
         a_files+=("$l_file")
      fi
   done
   if [ "${#a_files[@]}" -gt 0 ]; then
      echo -e "\n-  ** Please review the following files and verify their contents follow local site policy **\n"
      printf '%s\n' "${a_files[@]}"
   elif [ -z "$l_output2" ]; then
      echo -e "- ** No MOTD files with any size were found. Please verify
this conforms to local site policy ** -"
   fi
   if [ -z "$l_output2" ]; then
      l_output=" - No MOTD files include system information"
      echo -e "\n- Audit Result:\n  ** PASS **\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - Reason(s) for audit failure:\n$l_output2\n"
   fi
}
```

Review any files returned and verify that they follow local site policy

#### Remediation

Edit the file found in `/etc/motd.d/*` with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform`

**- OR -**

**- IF -** the `motd` is not used, this file can be removed.

Run the following command to remove the `motd` file:

```
# rm /etc/motd
```

Run the following script and review and/or update all returned files' contents to:

- Remove all system information (`\v`, `\r`; `\m`, `\s`)

- Remove any refence to the operating system

- Ensure contents follow local site policy

```
#!/usr/bin/env bash

{
   a_files=()
   for l_file in /etc/motd{,.d/*}; do
      if grep -Psqi -- "(\\\v|\\\r|\\\m|\\\s|\b$(grep ^ID= /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" "$l_file"; then
         echo -e "\n - File: \"$l_file\" includes system information. Edit this file to remove these entries"
      else
      a_files+=("$l_file")
      fi
   done
   if [ "${#a_files[@]}" -gt 0 ]; then
      echo -e "\n-  ** Please review the following files and verify their contents follow local site policy **\n"
      printf '%s\n' "${a_files[@]}"
   fi
}
```

#### References

1. NIST SP 800-53 Rev. 5: CM-6, CM-1, CM-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-7-2"></a>

### 1.7.2 Ensure /etc/issue is configured (Automated)

*PDF pages 248-249*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/issue` file are displayed to users prior to login for local terminals.

Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If `mingetty(8)` supports the following options, they display operating system information: `\m` - machine architecture `\r` - operating system release `\s` - operating system name `\v` - operating system version - or the operating system's name

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " `uname -a` " command once they have logged in.

#### Audit

Run the following command and verify that the contents match site policy:

```
# cat /etc/issue
```

Run the following command and verify no results are returned:

```
# grep -E -i "(\\\v|\\\r|\\\m|\\\s|$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g'))" /etc/issue
```

#### Remediation

Edit the `/etc/issue` file with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform`

Example:

```
# echo "Authorized users only. All activity may be monitored and reported." > /etc/issue
```

#### References

1. NIST SP 800-53 Rev. 5: CM-6, CM-1, CM-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-7-3"></a>

### 1.7.3 Ensure /etc/issue.net is configured (Automated)

*PDF pages 250-251*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/issue.net` file are displayed to users prior to login for remote connections from configured services.

Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If `mingetty(8)` supports the following options, they display operating system information: `\m` - machine architecture `\r` - operating system release `\s` - operating system name `\v` - operating system version

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " `uname -a` " command once they have logged in.

#### Audit

Run the following command and verify that the contents match site policy:

```
# cat /etc/issue.net
```

Run the following command and verify no results are returned:

```
# grep -E -i "(\\\v|\\\r|\\\m|\\\s|$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g'))" /etc/issue.net
```

#### Remediation

Edit the `/etc/issue.net` file with the appropriate contents according to your site policy, remove any instances of `\m` , `\r` , `\s` , `\v` or references to the `OS platform`

Example:

```
# echo "Authorized users only. All activity may be monitored and reported." > /etc/issue.net
```

#### References

1. NIST SP 800-53 Rev. 5: CM-6, CM-1, CM-3

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

<a id="rec-1-7-4"></a>

### 1.7.4 Ensure access to /etc/motd is configured (Automated)

*PDF pages 252-253*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/motd` file are displayed to users after login and function as a message of the day for authenticated users.

#### Rationale

**- IF -** the `/etc/motd` file does not have the correct access configured, it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify that if `/etc/motd` exists, `Access` is `644` or more restrictive, `Uid` and `Gid` are both `0/root`:

```
# [ -e /etc/motd ] && stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/motd

Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
  -- OR --
Nothing is returned
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/motd`:

```
# chown root:root $(readlink -e /etc/motd)
# chmod u-x,go-wx $(readlink -e /etc/motd)
```

**- OR -**

Run the following command to remove the `/etc/motd` file:

```
# rm /etc/motd
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-5"></a>

### 1.7.5 Ensure access to /etc/issue is configured (Automated)

*PDF pages 254-255*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/issue` file are displayed to users prior to login for local terminals.

#### Rationale

**- IF -** the `/etc/issue` file does not have the correct access configured, it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Access` is `644` or more restrictive and `Uid` and `Gid` are both `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/issue

Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: { 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/issue`:

```
# chown root:root $(readlink -e /etc/issue)
# chmod u-x,go-wx $(readlink -e /etc/issue)
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

<a id="rec-1-7-6"></a>

### 1.7.6 Ensure access to /etc/issue.net is configured (Automated)

*PDF pages 256-257*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The contents of the `/etc/issue.net` file are displayed to users prior to login for remote connections from configured services.

#### Rationale

**- IF -** the `/etc/issue.net` file does not have the correct access configured, it could be modified by unauthorized users with incorrect or misleading information.

#### Audit

Run the following command and verify `Access` is `644` or more restrictive and `Uid` and `Gid` are both `0/root`:

```
# stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/issue.net

Access: (0644/-rw-r--r--)  Uid: ( 0/ root)   Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set mode, owner, and group on `/etc/issue.net`:

```
# chown root:root $(readlink -e /etc/issue.net)
# chmod u-x,go-wx $(readlink -e /etc/issue.net)
```

#### Default Value

Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

## 1.8 Configure GNOME Display Manager

The GNOME Display Manager (GDM) is a program that manages graphical display servers and handles graphical user logins.

**Note:** If GDM is not installed on the system, this section can be skipped

<a id="rec-1-8-1"></a>

### 1.8.1 Ensure GDM login banner is configured (Automated)

*PDF pages 259-264*

> **Derived for automation** (not CIS text): STIG RHEL-08-010049

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

GDM is the GNOME Display Manager which handles graphical login for GNOME based systems.

By using the lockdown mode in dconf, you can prevent users from changing specific settings.

#### Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place.

Without locking down the system settings, user settings take precedence over the system settings.

#### Audit

1. Run the following commands to verify the login banner configuration is locked:

Run the following command to verify the text banner on the login screen can not be disabled by users:

```
# gsettings writable org.gnome.login-screen banner-message-enable

false
```

Run the following command to verify the text banner on the login screen can not be modified by local users:

```
# gsettings writable org.gnome.login-screen banner-message-text

false
```

**Note:** If the settings are not locked, the values generated by the `gsettings get` commands below may be user level opposed to system-wide settings. These setting will need to be validated and potentially remediated after they are locked in accordance with the Remediation procedure.

2. Run the following commands to verify the login banner is enabled and meets local site policy.

Run the following command to verify that the system-wide text banner on the login screen is enabled:

```
# gsettings get org.gnome.login-screen banner-message-enable

true
```

Run the following command to verify the system-wide text banner on the login screen meets local site policy:

```
# gsettings get org.gnome.login-screen banner-message-text
```

Example output:

```
'Authorized uses only. All activity may be monitored and reported'
```

#### Remediation

1. Create or edit the file `/etc/dconf/profile/user` and add the following lines if they do not exist:

```
user-db:user
system-db:local
```

Example:

```
#!/usr/bin/env bash

{
   l_dir="/etc/dconf/profile/"
   [ ! -d "$l_dir" ] && mkdir /etc/dconf/profile/
   ! grep -Psq '^\h*user-db:user\b' "$l_dir/user" && \
   printf '%s\n' "" "user-db:user" >> "$l_dir/user"
   ! grep -Psq '^\h*system-db:local\b' "$l_dir/user" && \
   sed -ri '/^\s*user-db:user/a system-db:local' "$l_dir/user"
}
```

2. Run the following command to create the `/etc/dconf/db/local.d/` and `/etc/dconf/db/local.d/locks/` directories if either does not exist:

```
# [ ! -d "/etc/dconf/db/local.d/locks/" ] && mkdir -p /etc/dconf/db/local.d/locks/
```

3. Create or edit a file in `/etc/dconf/db/local.d/locks/` and add the following lines to lock the login banner configuration:

```
/org/gnome/login-screen/banner-message-enable /org/gnome/login-screen/banner-message-text
```

Example:

```
# printf '%s\n' "" "/org/gnome/login-screen/banner-message-enable" \ "/org/gnome/login-screen/banner-message-text" >> /etc/dconf/db/local.d/locks/60-banner-message
```

4. Run the following script to comment out any incorrect settings in a local system-wide database keyfile:

```
#!/usr/bin/env bash

{
   f_key_file_fix()
   {
      while IFS= read -r -d $'\0' l_file; do
         grep -Psiq -- "^\h*$l_parameter$l_value(\b|\h*$)" "$l_file" && \
         sed -ri '/^\s*'"$l_parameter"'/s/^/# /g' "$l_file"
      done < <(find /etc/dconf/db -mindepth 2 -maxdepth 2 -type f -print0)
   }
   l_parameter="banner-message-enable=" l_value="false"; f_key_file_fix
   l_parameter="banner-message-text=" l_value="(['\"]{2})?"; f_key_file_fix
}
```

5. Create or edit a local keyfile for machine-wide settings in '/etc/dconf/db/local.d/` with the following lines to set the login banner configuration:

```
[org/gnome/login-screen]
banner-message-enable=true
banner-message-text='Type the banner message here.'
```

Example script:

```
#!/usr/bin/env bash

{
   l_file="/etc/dconf/db/local.d/60-banner-message"
   l_banner="'Authorized uses only. All activity may be monitored and reported'"
   a_keyfile=("[org/gnome/login-screen]" "banner-message-enable=true" \
   "banner-message-text=$l_banner")
   if grep -Psq -- '^\h*\[org\/gnome\/login-screen\]' "$l_file"; then
      ! grep -Psiq -- '^\h*banner-message-enable=true\b' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/login-screen\]/a banner-message-enable=true' "$l_file"
      ! grep -Psiq -- '^\h*banner-message-text=[^#\n\r]+' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/login-screen\]/a banner-message-text='"$l_banner"'' "$l_file"
   else
      printf '%s\n' "" "${a_keyfile[@]}" >> "$l_file"
   fi
}
```

6. Run the following command to update the dconf database:

```
# dconf update
```

**Note:**

- `banner-message-text` should be set in accordance with local site policy

- Users must log out and back in again before the system-wide settings take effect.

- There is no character limit for the banner message. gnome-shell autodetects longer stretches of text and enters two column mode.

- The banner message cannot be read from an external file

#### Default Value

disabled

#### References

1. https://help.gnome.org/admin/system-admin-guide/stable/login-banner.html.en

2. CCI-000048 | CCI-001384 | CCI-001385 | CCI-001386 | CCI-001387 | CCI-001388

3. NIST SP 800-53 :: AC-8 a | NIST SP 800-53 :: AC-8 c

4. NIST SP 800-53A :: AC-8.1 (ii) | NIST SP 800-53A :: AC-8.2 (i) | NIST SP 800-53A :: AC-8.2 (ii)

5. STIG ID: RHEL-08-010049 | RULE ID: SV-244519r1017326 | CAT II

6. STIG ID: RHEL-08-010050 | RULE ID: SV-230226r1069298 | CAT II

7. STIG ID: RHEL-09-271010 | RULE ID: SV-258012r1014855 | CAT II

8. STIG ID: RHEL-09-171011 | RULE ID: SV-270174r1044831 | CAT II

9. STIG ID: RHEL-09-271015 | RULE ID: SV-258013r1045082 | CAT II

10. STIG ID: ALMA-09-008490 | RULE ID: SV-269156r1050038 | CAT II

11. STIG ID: ALMA-09-008600 | RULE ID: SV-269157r1050039 | CAT II

12. STIG ID: UBTU-22-271010 | RULE ID: SV-260535r958390 | CAT II

13. STIG ID: UBTU-22-271015 | RULE ID: SV-260536r958390 | CAT II

14. STIG ID: UBTU-24-200650 | RULE ID: SV-270692r1066565 | CAT II

15. STIG ID: UBTU-24-200660 | RULE ID: SV-270693r1066568 | CAT II

16. STIG ID: SLES-15-010080 | RULE ID: SV-234808r958586 | CAT II

17. STIG ID: SLES-15-010090 | RULE ID: SV-234809r958586 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |
| v7 | 0.0 Explicitly Not Mapped<br>Explicitly Not Mapped |  |  |  |

#### Additional Information

Additional options and sections may appear in the `/etc/dconf/db/gdm.d/01-banner-``message` file.

If a different GUI login service is in use, consult your documentation and apply an equivalent banner.

<a id="rec-1-8-2"></a>

### 1.8.2 Ensure GDM disable-user-list is configured (Automated)

*PDF pages 265-268*

> **Derived for automation** (not CIS text): STIG RHEL-08-020032

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

GNOME Display Manager (GDM) handles graphical login for GNOME based systems.

The `disable-user-list` option controls if a list of users is displayed on the login screen

By using the lockdown mode in dconf, you can prevent users from changing specific settings.

#### Rationale

Displaying the user list eliminates half of the Userid/Password equation that an unauthorized person would need to log on.

Without locking down the system settings, user settings take precedence over the system settings.

#### Audit

1. Run the following command to verify the `disable-user-list` option is locked:

```
# gsettings writable org.gnome.login-screen disable-user-list

false
```

**Note:** If the setting is not locked, the value generated by the `gsettings get` command below may be user level opposed to system-wide settings. This setting will need to be validated and potentially remediated after it is locked in accordance with the Remediation procedure.

2. Run the following command and to verify that the `disable-user-list` option is enabled:

```
# gsettings get org.gnome.login-screen disable-user-list

true
```

#### Remediation

1. Create or edit the file `/etc/dconf/profile/user` and add the following lines if they do not exist:

```
user-db:user
system-db:local
```

Example:

```
#!/usr/bin/env bash

{
   l_dir="/etc/dconf/profile/"
   [ ! -d "$l_dir" ] && mkdir /etc/dconf/profile/
   ! grep -Psq '^\h*user-db:user\b' "$l_dir/user" && \
   printf '%s\n' "" "user-db:user" >> "$l_dir/user"
   ! grep -Psq '^\h*system-db:local\b' "$l_dir/user" && \
   sed -ri '/^\s*user-db:user/a system-db:local' "$l_dir/user"
}
```

2. Run the following command to create the `/etc/dconf/db/local.d/` and `/etc/dconf/db/local.d/locks/` directories if either does not exist:

```
# [ ! -d "/etc/dconf/db/local.d/locks/" ] && mkdir -p /etc/dconf/db/local.d/locks/
```

3. Create or edit a file in `/etc/dconf/db/local.d/locks/` and add the following lines:

```
/org/gnome/login-screen/disable-user-list
```

Example:

```
# printf '%s\n' "" "/org/gnome/login-screen/disable-user-list" >> /etc/dconf/db/local.d/locks/60-login-screen
```

4. Run the following script to comment out any incorrect settings in a local system-wide database keyfile:

```
#!/usr/bin/env bash

{
   l_parameter="disable-user-list=" l_value="false"
   while IFS= read -r -d $'\0' l_file; do
      grep -Psiq -- "^\h*$l_parameter$l_value(\b|\h*$)" "$l_file" && \
      sed -ri '/^\s*'"$l_parameter"'/s/^/# /g' "$l_file"
   done < <(find /etc/dconf/db -mindepth 2 -maxdepth 2 -type f -print0)
}
```

5. Create or edit a local keyfile for machine-wide settings in '/etc/dconf/db/local.d/` with the following lines:

```
[org/gnome/login-screen]
disable-user-list=true
```

Example script:

```
#!/usr/bin/env bash

{
   l_file="/etc/dconf/db/local.d/60-login-screen"
   a_keyfile=("[org/gnome/login-screen]" "disable-user-list=true")
   if grep -Psq -- '^\h*\[org\/gnome\/login-screen\]' "$l_file"; then
      ! grep -Psiq -- '^\h*disable-user-list=true\b' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/login-screen\]/a disable-user-list=true' "$l_file"
      grep -Psiq -- '^\h*disable-user-list=false\b' "$l_file" && \
      sed -ri 's/^\s*(disable-user-list=)(false).*$/\1true/' "$l_file"
   else
      printf '%s\n' "" "${a_keyfile[@]}" >> "$l_file"
   fi
}
```

6. Run the following command to update the dconf databases:

```
# dconf update
```

**Note:** Users must log out and back in again before the system-wide settings take effect.

#### Default Value

false

#### References

1. https://help.gnome.org/admin/system-admin-guide/stable/login-userlist-disable.html.en

2. CCI-000366

3. NIST SP 800-53 :: CM-6 b

4. NIST SP 800-53A :: CM-6.1 (iv)

5. STIG ID: RHEL-08-020032 | RULE ID: SV-244536r1017343 | CAT II

6. STIG ID: RHEL-09-271115 | RULE ID: SV-258033r1045120 | CAT II

7. STIG ID: ALMA-09-014430 | RULE ID: SV-269207r1050089 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

If a different GUI login service is in use and required on the system, consult your documentation to disable displaying the user list

<a id="rec-1-8-3"></a>

### 1.8.3 Ensure GDM screen lock is configured (Automated)

*PDF pages 269-273*

> **Derived for automation** (not CIS text): STIG RHEL-08-020031

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

GNOME Desktop Manager can make the screen lock automatically whenever the user is idle for some amount of time.

- `idle-delay=uint32 {n}` - Number of seconds of inactivity before the screen goes blank

- `lock-delay=uint32 {n}` - Number of seconds after the screen is blank before locking the screen

By using the lockdown mode in dconf, you can prevent users from changing specific settings.

#### Rationale

Setting a lock-out value reduces the window of opportunity for unauthorized user access to another user's session that has been left unattended.

Without locking down the system settings, user settings take precedence over the system settings.

Satisfies: SRG-OS-000029-GPOS-00010, SRG-OS-000031-GPOS-00012, SRG-OS-000480-GPOS-00227

#### Audit

1. Run the following commands to verify the screen lock settings are locked:

Run the following command to verify `idle-delay` is locked:

```
# gsettings writable org.gnome.desktop.session idle-delay

false
```

Run the following command to verify `lock-delay` is locked:

```
# gsettings writable org.gnome.desktop.screensaver lock-delay

false
```

**Note:** If the setting is not locked, the value generated by the gsettings get command below may be user level opposed to system-wide settings. This setting will need to be validated and potentially remediated after it is locked in accordance with the Remediation procedure.

2. Run the following commands to verify the screen lock settings are configured:

Run the following commands to verify that `lock-delay` is set to `5` or less:

```
# gsettings get org.gnome.desktop.screensaver lock-delay
```

Example output:

```
uint32 5
```

Run the following command to verify `idle-delay` is set to `900` (15 minutes) or less and not `0`:

```
# gsettings get org.gnome.desktop.session idle-delay
```

Example output:

```
uint32 900
```

#### Remediation

1. Create or edit the file `/etc/dconf/profile/user` and add the following lines if they do not exist:

```
user-db:user
system-db:local
```

Example:

```
#!/usr/bin/env bash

{
   l_dir="/etc/dconf/profile/"
   [ ! -d "$l_dir" ] && mkdir /etc/dconf/profile/
   ! grep -Psq '^\h*user-db:user\b' "$l_dir/user" && \
   printf '%s\n' "" "user-db:user" >> "$l_dir/user"
   ! grep -Psq '^\h*system-db:local\b' "$l_dir/user" && \
   sed -ri '/^\s*user-db:user/a system-db:local' "$l_dir/user"
}
```

2. Run the following command to create the `/etc/dconf/db/local.d/` and `/etc/dconf/db/local.d/locks/` directories if either does not exist:

```
# [ ! -d "/etc/dconf/db/local.d/locks/" ] && mkdir -p /etc/dconf/db/local.d/locks/
```

3. Create or edit a file in `/etc/dconf/db/local.d/locks/` and add the following lines to lock the login banner configuration:

```
/org/gnome/desktop/session/idle-delay /org/gnome/desktop/screensaver/lock-delay
```

Example:

```
# printf '%s\n' "" "/org/gnome/desktop/session/idle-delay" \ "/org/gnome/desktop/screensaver/lock-delay" >> /etc/dconf/db/local.d/locks/60-screensaver
```

4. Run the following script to comment out any incorrect settings in a local system-wide database keyfile:

```
#!/usr/bin/env bash

{
   f_key_file_fix()
   {
      while IFS= read -r -d $'\0' l_file; do
         grep -Psiq -- "^\h*$l_parameter\h+$l_value(\b|\h*$)" "$l_file" && \
         sed -ri '/^\s*'"$l_parameter"'/s/^/# /g' "$l_file"
      done < <(find /etc/dconf/db -mindepth 2 -maxdepth 2 -type f -print0)
   }
   l_parameter="idle-delay=uint32" l_value="(0|90[1-9]|9[1-9][0-9]|1[0-9]{3,})"; f_key_file_fix
   l_parameter="lock-delay=uint32" l_value="([6-9]|[1-9][0-9]+)"; f_key_file_fix
}
```

5. Create or edit a local keyfile for machine-wide settings in '/etc/dconf/db/local.d/` with the following lines:

```
[org/gnome/desktop/session]
idle-delay=uint32 900

[org/gnome/desktop/screensaver]
lock-delay=uint32 5
```

- idle-delay=uint32 {n} - Number of seconds of inactivity before the screen goes blank. Should be '900' (15 minutes) or less, and not `0` (disabled)

- lock-delay=uint32 {n} - Number of seconds after the screen is blank before locking the screen. Should be `5` or less Example script:

```
#!/usr/bin/env bash

{
   l_file="/etc/dconf/db/local.d/60-screensaver"
   a_keyfile1=("[org/gnome/desktop/session]" "idle-delay=uint32 900")
   a_keyfile2=("[org/gnome/desktop/screensaver]" "lock-delay=uint32 5")
   if grep -Psq -- '^\h*\[org\/gnome\/desktop\/session\]' "$l_file"; then
      ! grep -Psiq -- '^\h*idle-delay=' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/desktop\/session\]/a idle-delay=uint32 900' "$l_file"
      grep -Psiq -- '^\h*idle-delay=uint32\h+(0|90[1-9]|9[1-9][0-9]|[1-9][0-9]{3,})\b' \
      "$l_file" && sed -ri 's/^\s*(idle-delay=uint32)\s+([0-9]|[1-9][0-9]+).*$/\1 900/' "$l_file"
   else
      printf '%s\n' "" "${a_keyfile1[@]}" >> "$l_file"
   fi
   if grep -Psq -- '^\h*\[org\/gnome\/desktop\/screensaver\]' "$l_file"; then
      ! grep -Psiq -- '^\h*lock-delay=' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/desktop\/screensaver\]/a lock-delay=uint32 5' "$l_file"
      grep -Psiq -- '^\h*lock-delay=uint32\h+([6-9]|[1-9][0-9]+)\b' "$l_file" && \
      sed -ri 's/^\s*(lock-delay=uint32)\s+([6-9]|[1-9][0-9]+).*$/\1 5/' "$l_file"
   else
      printf '%s\n' "" "${a_keyfile2[@]}" >> "$l_file"
   fi
}
```

6. Run the following command to update the dconf database:

```
# dconf update
```

**Note:** Users must log out and back in again before the system-wide settings take effect.

#### References

1. https://help.gnome.org/admin/system-admin-guide/stable/desktop-lockscreen.html.en

2. CCI-000057

3. NIST SP 800-53 :: AC-11 a

4. NIST SP 800-53A :: AC-11.1 (ii)

5. STIG ID: RHEL-08-020031 | RULE ID: SV-244535r1017342 | CAT II

6. STIG ID: RHEL-08-020060 | RULE ID: SV-230352r1017165 | CAT II

7. STIG ID: RHEL-08-020080 | RULE ID: SV-230354r1069323 | CAT II

8. STIG ID: RHEL-08-020081 | RULE ID: SV-244538r1069324 | CAT II

9. STIG ID: RHEL-09-271065 | RULE ID: SV-258023r958402 | CAT II

10. STIG ID: RHEL-09-271070 | RULE ID: SV-258024r1045100 CAT II

11. STIG ID: RHEL-09-271075 | RULE ID: SV-258025r958402 | CAT II

12. STIG ID: RHEL-09-271080 | RULE ID: SV-258026r1045103 | CAT II

13. STIG ID: ALMA-09-001120 | RULE ID: SV-269103r1049985 | CAT II

14. STIG ID: ALMA-09-001340 | RULE ID: SV-269105r1049987 | CAT II

15. STIG ID: ALMA-09-001450 | RULE ID: SV-269106r1049988 | CAT II

16. STIG ID: ALMA-09-001560 | RULE ID: SV-269107r1049989 | CAT II

17. STIG ID: UBTU-22-271025 | RULE ID: SV-260538r958402 | CAT II

18. STIG ID: UBTU-24-200020 | RULE ID: SV-270678r1066523 | CAT II

19. STIG ID: SLES-15-010120 | RULE ID: SV-234812r958402 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

<a id="rec-1-8-4"></a>

### 1.8.4 Ensure GDM automount is configured (Automated)

*PDF pages 274-278*

> **Derived for automation** (not CIS text): STIG RHEL-09-271020

#### Profile Applicability

- Level 1 - Server

- Level 2 - Workstation

#### Description

By default GNOME automatically mounts removable media when inserted as a convenience to the user.

By using the lockdown mode in dconf, you can prevent users from changing specific settings.

#### Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in system even if they lacked permissions to mount it themselves.

Without locking down the system settings, user settings take precedence over the system settings.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations is considered adequate there is little value add in turning off automounting.

#### Audit

1. Run the following commands to verify automount settings are locked:

Run the following command to verify `automount` is locked:

```
# gsettings writable org.gnome.desktop.media-handling automount

false
```

Run the following command to verify `automount-open` is locked:

```
# gsettings writable org.gnome.desktop.media-handling automount-open

false
```

2. Run the following commands to verify the automount settings are disabled:

Run the following command to verify `automount` is disabled:

```
# gsettings get org.gnome.desktop.media-handling automount

false
```

Run the following command to verify `automount-open` is disabled:

```
# gsettings get org.gnome.desktop.media-handling automount-open

false
```

#### Remediation

1. Create or edit the file `/etc/dconf/profile/user` and add the following lines if they do not exist:

```
user-db:user
system-db:local
```

Example:

```
#!/usr/bin/env bash

{
   l_dir="/etc/dconf/profile/"
   [ ! -d "$l_dir" ] && mkdir /etc/dconf/profile/
   ! grep -Psq '^\h*user-db:user\b' "$l_dir/user" && \
   printf '%s\n' "" "user-db:user" >> "$l_dir/user"
   ! grep -Psq '^\h*system-db:local\b' "$l_dir/user" && \
   sed -ri '/^\s*user-db:user/a system-db:local' "$l_dir/user"
}
```

2. Run the following command to create the `/etc/dconf/db/local.d/` and `/etc/dconf/db/local.d/locks/` directories if either does not exist:

```
# [ ! -d "/etc/dconf/db/local.d/locks/" ] && mkdir -p /etc/dconf/db/local.d/locks/
```

3. Create or edit a file in `/etc/dconf/db/local.d/locks/` and add the following lines:

```
/org/gnome/desktop/media-handling/automount /org/gnome/desktop/media-handling/automount-open
```

Example:

```
# printf '%s\n' "" "/org/gnome/desktop/media-handling/automount" \ "/org/gnome/desktop/media-handling/automount-open" >> \ /etc/dconf/db/local.d/locks/60-media-automount
```

4. Run the following script to comment out any incorrect settings in a local system-wide database keyfile:

```
#!/usr/bin/env bash

{
   f_key_file_fix()
   {
      while IFS= read -r -d $'\0' l_file; do
         grep -Psiq -- "^\h*$l_parameter$l_value(\b|\h*$)" "$l_file" && \
         sed -ri '/^\s*'"$l_parameter"'/s/^/# /g' "$l_file"
      done < <(find /etc/dconf/db -mindepth 2 -maxdepth 2 -type f -print0)
   }
   l_parameter="automount=" l_value="true"; f_key_file_fix
   l_parameter="automount-open=" l_value="true"; f_key_file_fix
}
```

5. Create or edit a local keyfile for machine-wide settings in '/etc/dconf/db/local.d/` with the following lines:

```
[org/gnome/desktop/media-handling]
automount=false
automount-open=false
```

Example script:

```
#!/usr/bin/env bash

{
   l_file="/etc/dconf/db/local.d/60-media-automount"
   a_keyfile=("[org/gnome/desktop/media-handling]" "automount=false" "automount-open=false")
   if grep -Psq -- '^\h*\[org\/gnome\/desktop\/media-handling\]' "$l_file"; then
      ! grep -Psiq -- '^\h*automount-open=false\b' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/desktop\/media-handling\]/a automount-open=false' "$l_file"
      ! grep -Psiq -- '^\h*automount=false\b' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/desktop\/media-handling\]/a
automount=false' "$l_file"
      grep -Psiq -- '^\h*automount=true\b' "$l_file" && \
      sed -ri 's/^\s*(automount=)(true).*$/\1fales/' "$l_file"
      grep -Psiq -- '^\h*automount-open=true\b' "$l_file" && \
      sed -ri 's/^\s*(automount-open=)(true).*$/\1fales/' "$l_file"
   else
      printf '%s\n' "" "${a_keyfile[@]}" >> "$l_file"
   fi
}
```

6. Run the following command to update the dconf databases:

```
# dconf update
```

**Note:** Users must log out and back in again before the system-wide settings take effect.

#### References

1. https://access.redhat.com/solutions/20107

2. CCI-000778 | CCI-001958

3. NIST SP 800-53 :: IA-3

4. NIST SP 800-53A :: IA-3.1 (ii)

5. STIG ID: RHEL-09-271020 | RULE ID: SV-258014r1045084 | CAT II

6. STIG ID: RHEL-09-271025 | RULE ID: SV-258015r1045086 | CAT II

7. STIG ID: ALMA-09-034890 | RULE ID: SV-269377r1050260 | CAT II

8. STIG ID: ALMA-09-035000 | RULE ID: SV-269378r1050261 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

<a id="rec-1-8-5"></a>

### 1.8.5 Ensure GDM autorun-never is configured (Automated)

*PDF pages 279-282*

> **Derived for automation** (not CIS text): STIG RHEL-09-271030

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `autorun-never` setting allows the GNOME Desktop Display Manager to disable autorun through GDM.

By using the lockdown mode in dconf, you can prevent users from changing specific settings.

#### Rationale

Malware on removable media may take advantage of Autorun features when the media is inserted into a system and execute.

Without locking down the system settings, user settings take precedence over the system settings.

Satisfies: SRG-OS-000114-GPOS-00059, SRG-OS-000378-GPOS-00163, SRG-OS-000480-GPOS-00227

#### Audit

1. Run the following command to verify the `autorun-never` option is locked:

```
# gsettings writable org.gnome.desktop.media-handling autorun-never

false
```

**Note:** If the setting is not locked, the value generated by the `gsettings get` command below may be user level opposed to system-wide settings. This setting will need to be validated and potentially remediated after it is locked in accordance with the Remediation procedure.

2. Run the following command and to verify that the `autorun-never` option is enabled:

```
# gsettings get org.gnome.desktop.media-handling autorun-never

true
```

#### Remediation

1. Create or edit the file `/etc/dconf/profile/user` and add the following lines if they do not exist:

```
user-db:user
system-db:local
```

Example:

```
#!/usr/bin/env bash

{
   l_dir="/etc/dconf/profile/"
   [ ! -d "$l_dir" ] && mkdir /etc/dconf/profile/
   ! grep -Psq '^\h*user-db:user\b' "$l_dir/user" && \
   printf '%s\n' "" "user-db:user" >> "$l_dir/user"
   ! grep -Psq '^\h*system-db:local\b' "$l_dir/user" && \
   sed -ri '/^\s*user-db:user/a system-db:local' "$l_dir/user"
}
```

2. Run the following command to create the `/etc/dconf/db/local.d/` and `/etc/dconf/db/local.d/locks/` directories if either does not exist:

```
# [ ! -d "/etc/dconf/db/local.d/locks/" ] && mkdir -p /etc/dconf/db/local.d/locks/
```

3. Create or edit a file in `/etc/dconf/db/local.d/locks/` and add the following lines:

```
/org/gnome/desktop/media-handling/autorun-never
```

Example:

```
# printf '%s\n' "" "/org/gnome/desktop/media-handling/autorun-never" >> \ /etc/dconf/db/local.d/locks/60-media-autorun
```

4. Run the following script to comment out any incorrect settings in a local system-wide database keyfile:

```
#!/usr/bin/env bash

{
   l_parameter="autorun-never=" l_value="false"
   while IFS= read -r -d $'\0' l_file; do
      grep -Psiq -- "^\h*$l_parameter$l_value(\b|\h*$)" "$l_file" && \
      sed -ri '/^\s*'"$l_parameter"'/s/^/# /g' "$l_file"
   done < <(find /etc/dconf/db -mindepth 2 -maxdepth 2 -type f -print0)
}
```

5. Create or edit a local keyfile for machine-wide settings in '/etc/dconf/db/local.d/` with the following lines:

```
[org/gnome/desktop/media-handling]
autorun-never=true
```

Example script:

```
#!/usr/bin/env bash

{
   l_file="/etc/dconf/db/local.d/60-media-autorun"
   a_keyfile=("[org/gnome/desktop/media-handling]" "autorun-never=true")
   if grep -Psq -- '^\h*\[org\/gnome\/desktop\/media-handling\]' "$l_file"; then
      ! grep -Psiq -- '^\h*autorun-never=true\b' "$l_file" && \
      sed -ri '/^\s*\[org\/gnome\/desktop\/media-handling\]/a autorun-never=true' "$l_file"
      grep -Psiq -- '^\h*autorun-never=false\b' "$l_file" && \
      sed -ri 's/^\s*(autorun-never=)(false).*$/\1true/' "$l_file"
   else
      printf '%s\n' "" "${a_keyfile[@]}" >> "$l_file"
   fi
}
```

6. Run the following command to update the dconf databases:

```
# dconf update
```

**Note:** Users must log out and back in again before the system-wide settings take effect.

#### Default Value

false

#### References

1. CCI-001764

2. NIST SP 800-53 :: CM-7 (2)

3. STIG ID: RHEL-09-271030 | RULE ID: SV-258016r958804 | CAT II

4. STIG ID: RHEL-09-271035 | RULE ID: SV-258017r1045088 | CAT II

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 10.3 Disable Autorun and Autoplay for Removable Media<br>Disable autorun and autoplay auto-execute functionality for removable media. | ● | ● | ● |
| v7 | 8.5 Configure Devices Not To Auto-run Content<br>Configure devices to not auto-run content from removable media. | ● | ● | ● |

<a id="rec-1-8-6"></a>

### 1.8.6 Ensure XDMCP is not enabled (Automated)

*PDF pages 283-284*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

X Display Manager Control Protocol (XDMCP) is designed to provide authenticated access to display management services for remote displays

#### Rationale

XDMCP is inherently insecure.

- XDMCP is not a ciphered protocol. This may allow an attacker to capture keystrokes entered by a user

- XDMCP is vulnerable to man-in-the-middle attacks. This may allow an attacker to steal the credentials of legitimate users by impersonating the XDMCP server.

#### Audit

Run the following command and verify the output:

```
# sed -n '/\[xdmcp\]/,/\[/p' /etc/gdm/custom.conf | grep -Psi -- '^\h*Enable\h*=\h*true\b'

Nothing should be returned
```

#### Remediation

Edit the file `/etc/gdm/custom.conf` and remove the line from the `[xdmcp]` block:

```
Enable=true
```

Example:

```
# GDM configuration storage

[daemon]
WaylandEnable=false

[security]

[xdmcp]

[chooser]

[debug]
# Uncomment the line below to turn on debugging
#Enable=true
```

#### Default Value

false

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

<a id="rec-1-8-7"></a>

### 1.8.7 Ensure Xwayland is configured (Automated)

*PDF pages 285-286*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

Xwayland is a compatibility layer that allows legacy X11 applications to run within a Wayland environment. It's effectively an X server that runs as a Wayland client, enabling existing X11 software to be displayed on a Wayland compositor.

#### Rationale

Wayland's security benefits from not relying on X11's network listener. Without X11, there's no network listener, making it harder for malicious actors to exploit vulnerabilities in X11. However, enabling Xwayland (running X11 applications on Wayland) introduces X11's security concerns.

All X vulnerabilities apply to Xwayland, including keylogging, but they only affect X windows and interactions with them.

Malware can potentially exploit Xwayland vulnerabilities to keylog or intercept other input events

#### Impact

Many applications haven't been ported to Wayland yet, and Xwayland makes it possible to run these applications without requiring a full switch back to X11. Disabling Xwayland functionality may cause these applications to fail.

#### Audit

Run the following command to verify Xwayland is not enabled:

```
# sed -n '/\[daemon\]/,/\[/p' /etc/gdm/custom.conf | grep -Psi '^\h*waylandenable\b'
```

Verify output includes:

```
WaylandEnable=false
```

#### Remediation

Edit the file `/etc/gdm/custom.conf` and uncomment or add the following line in the `[daemon]` block:

```
WaylandEnable=false
```

Example:

```
# GDM configuration storage

[daemon]
WaylandEnable=false

[security]

[xdmcp]

[chooser]

[debug]
# Uncomment the line below to turn on debugging
#Enable=true
```

#### Default Value

Enabled

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |
