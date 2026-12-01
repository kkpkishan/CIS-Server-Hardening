# CIS Ubuntu Linux 18.04 LTS Benchmark v2.2.0

[Back to index](../README.md)

## 4 Access, Authentication and Authorization

## 4.1 Configure time-based job schedulers

`cron` is a time-based job scheduler used to schedule jobs, commands or shell scripts, to run periodically at fixed times, dates, or intervals.

`at` provides the ability to execute a command or shell script at a specified date and hour, or after a given interval of time.

Notes:

- Other methods exist for scheduling jobs, such as `systemd timers`. If another method is used, it should be secured in accordance with local site policy

- `systemd timers` are systemd unit files whose name ends in `.timer` that control `.service` files or events `o` Timers can be used as an alternative to `cron` and `at` `o` Timers have built-in support for calendar time events, monotonic time events, and can be run asynchronously

- If `cron` and `at` are not installed, this section can be skipped

<a id="rec-4-1-1"></a>

### 4.1.1 Ensure cron daemon is enabled and active (Automated)

*PDF pages 471-471*

> **Derived for automation** (not CIS text): systemctl is-enabled: cron; systemctl is-active: cron; systemctl unmask: cron; systemctl enable --now: cron

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `cron` daemon is used to execute batch jobs on the system.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run, and `cron` is used to execute them.

#### Audit

Run the following command to verify `cron` is enabled:

```
# systemctl is-enabled cron

enabled
```

Run the following command to verify that `cron` is active:

```
# systemctl is-active cron

active
```

#### Remediation

Run the following command to enable and start `cron`:

```
# systemctl unmask cron
# systemctl --now enable cron
```

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.001 TA0005 M1018

<a id="rec-4-1-2"></a>

### 4.1.2 Ensure permissions on /etc/crontab are configured (Automated)

*PDF pages 472-473*

> **Derived for automation** (not CIS text): /etc/crontab owner=root group=root; /etc/crontab mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/crontab` file is used by `cron` to control its own jobs. The commands in this item make sure that root is the user and group owner of the file and that only the owner can access the file.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

This file contains information on what system jobs are run by cron. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other` :

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/crontab

Access: (600/-rw-------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set ownership and permissions on `/etc/crontab` :

```
# chown root:root /etc/crontab
# chmod og-rwx /etc/crontab
```

#### Default Value

Access: (644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-4-1-3"></a>

### 4.1.3 Ensure permissions on /etc/cron.hourly are configured (Automated)

*PDF pages 474-475*

> **Derived for automation** (not CIS text): /etc/cron.hourly/ owner=root group=root; /etc/cron.hourly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This directory contains system `cron` jobs that need to run on an hourly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.hourly/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set ownership and permissions on the `/etc/cron.hourly` directory:

```
# chown root:root /etc/cron.hourly/
# chmod og-rwx /etc/cron.hourly/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-4-1-4"></a>

### 4.1.4 Ensure permissions on /etc/cron.daily are configured (Automated)

*PDF pages 476-477*

> **Derived for automation** (not CIS text): /etc/cron.daily/ owner=root group=root; /etc/cron.daily/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.daily` directory contains system cron jobs that need to run on a daily basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.daily/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set ownership and permissions on the `/etc/cron.daily` directory:

```
# chown root:root /etc/cron.daily/
# chmod og-rwx /etc/cron.daily/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-4-1-5"></a>

### 4.1.5 Ensure permissions on /etc/cron.weekly are configured (Automated)

*PDF pages 478-479*

> **Derived for automation** (not CIS text): /etc/cron.weekly/ owner=root group=root; /etc/cron.weekly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.weekly` directory contains system cron jobs that need to run on a weekly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.weekly/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set ownership and permissions on the `/etc/cron.weekly` directory:

```
# chown root:root /etc/cron.weekly/
# chmod og-rwx /etc/cron.weekly/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-4-1-6"></a>

### 4.1.6 Ensure permissions on /etc/cron.monthly are configured (Automated)

*PDF pages 480-481*

> **Derived for automation** (not CIS text): /etc/cron.monthly/ owner=root group=root; /etc/cron.monthly/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.monthly` directory contains system cron jobs that need to run on a monthly basis. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.monthly/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set ownership and permissions on the `/etc/cron.monthly` directory:

```
# chown root:root /etc/cron.monthly/
# chmod og-rwx /etc/cron.monthly/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-4-1-7"></a>

### 4.1.7 Ensure permissions on /etc/cron.d are configured (Automated)

*PDF pages 482-483*

> **Derived for automation** (not CIS text): /etc/cron.d/ owner=root group=root; /etc/cron.d/ mode=og-rwx

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/cron.d` directory contains system `cron` jobs that need to run in a similar manner to the hourly, daily weekly and monthly jobs from `/etc/crontab`, but require more granular control as to when they run. The files in this directory cannot be manipulated by the `crontab` command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.

#### Audit

Run the following command and verify `Uid` and `Gid` are both `0/root` and `Access` does not grant permissions to `group` or `other`:

```
# stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.d/

Access: (700/drwx------) Uid: ( 0/ root) Gid: ( 0/ root)
```

#### Remediation

Run the following commands to set ownership and permissions on the `/etc/cron.d` directory:

```
# chown root:root /etc/cron.d/
# chmod og-rwx /etc/cron.d/
```

#### Default Value

Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002, TA0007 M1018

<a id="rec-4-1-8"></a>

### 4.1.8 Ensure cron is restricted to authorized users (Automated)

*PDF pages 484-487*

> **Derived for automation** (not CIS text): packages query: cron

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure `/etc/cron.allow` to allow specific users to use this service. If `/etc/cron.allow` does not exist, then `/etc/cron.deny` is checked. Any user not specifically defined in this file is allowed to use cron. By removing the file, only users in `/etc/cron.allow` are allowed to use cron.

**Note:**

- Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `cron` should be removed, and the alternate method should be secured in accordance with local site policy

- Even though a given user is not listed in `cron.allow`, cron jobs can still be run as that user

- The `cron.allow` file only controls administrative access to the crontab command for scheduling and modifying cron jobs

#### Rationale

On many systems, only the system administrator is authorized to schedule `cron` jobs. Using the `cron.allow` file to control who can run `cron` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

Run the following script to verify:

- `/etc/cron.deny` does not exist

- `/etc/cron.allow` does exist

- `/etc/cron.allow` is mode `0640` or more restrictive

- `/etc/cron.allow` is owned by the user `root`

- `/etc/cron.allow` is group owned by the group `crontab`

**-OR-**

- `cron` is not installed on the system

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   if dpkg-query -W cron > /dev/null 2>&1; then
      l_file="/etc/cron.allow"
      [ -e /etc/cron.deny ] && l_output2="$l_output2\n  - cron.deny exists"
      if [ ! -e /etc/cron.allow ]; then
         l_output2="$l_output2\n  - cron.allow doesn't exist"
      else
         l_mask='0137'
         l_maxperm="$( printf '%o' $(( 0777 & ~$l_mask)) )"
         while read l_mode l_fown l_fgroup; do
            if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
               l_output2="$l_output2\n  - \"$l_file\" is mode: \"$l_mode\" (should be mode: \"$l_maxperm\" or more restrictive)"
            else
               l_output="$l_output\n  - \"$l_file\" is correctly set to mode: \"$l_mode\""
            fi
            if [ "$l_fown" != "root" ]; then
               l_output2="$l_output2\n  - \"$l_file\" is owned by user \"$l_fown\" (should be owned by \"root\")"
            else
               l_output="$l_output\n  - \"$l_file\" is correctly owned by user: \"$l_fown\""
            fi
            if [  "$l_fgroup" != "crontab" ]; then
               l_output2="$l_output2\n  - \"$l_file\" is owned by group: \"$l_fgroup\" (should be owned by group: \"crontab\")"
            else
               l_output="$l_output\n  - \"$l_file\" is correctly owned by group: \"$l_fgroup\""
            fi
         done < <(stat -Lc '%#a %U %G' "$l_file")
      fi
   else
      l_output="$l_output\n  - cron is not installed on the system"
   fi
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - Reason(s) for audit failure:$l_output2\n"
   fi
}
```

#### Remediation

Run the following script to:

- Remove `/etc/cron.deny` if it exists

- Create `/etc/cron.allow` if it doesn't exist

- Change ownership of `/etc/cron.allow` to the `root` user

- Change group ownership of `/etc/cron.allow` to the group `crontab`

```
#!/usr/bin/env bash

{
   if dpkg-query -W cron > /dev/null 2>&1; then
      l_file="/etc/cron.allow"
      l_mask='0137'
      l_maxperm="$( printf '%o' $(( 0777 & ~$l_mask)) )"
      if [ -e /etc/cron.deny ]; then
         echo -e " - Removing \"/etc/cron.deny\""
         rm -f /etc/cron.deny
      fi
      if [ ! -e /etc/cron.allow ]; then
         echo -e " - creating \"$l_file\""
         touch "$l_file"
      fi
      while read l_mode l_fown l_fgroup; do
         if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
            echo -e " - Removing excessive permissions from \"$l_file\""
            chmod u-x,g-wx,o-rwx "$l_file"
         fi
         if [ "$l_fown" != "root" ]; then
            echo -e " - Changing owner on \"$l_file\" from: \"$l_fown\" to: \"root\""
            chown root "$l_file"
         fi
         if [ "$l_fgroup" != "crontab" ]; then
            echo -e " - Changing group owner on \"$l_file\" from: \"$l_fgroup\" to: \"crontab\""
            chgrp crontab "$l_file"
         fi
      done < <(stat -Lc '%#a %U %G' "$l_file")
   else
      echo -e  "- cron is not installed on the system, no remediation required\n"
   fi
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002 M1018

<a id="rec-4-1-9"></a>

### 4.1.9 Ensure at is restricted to authorized users (Automated)

*PDF pages 488-491*

> **Derived for automation** (not CIS text): packages query: at

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Configure `/etc/at.allow` to allow specific users to use this service. If `/etc/at.allow` does not exist, then `/etc/at.deny` is checked. Any user not specifically defined in this file is allowed to use `at`. By removing the file, only users in `/etc/at.allow` are allowed to use `at`.

**Note:** Other methods, such as `systemd timers`, exist for scheduling jobs. If another method is used, `at` should be removed, and the alternate method should be secured in accordance with local site policy

#### Rationale

On many systems, only the system administrator is authorized to schedule `at` jobs. Using the `at.allow` file to control who can run `at` jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.

#### Audit

Run the following script to verify:

- `/etc/at.deny` does not exist

- `/etc/at.allow` does exist

- `/etc/at.allow` is mode `0640` or more restrictive

- `/etc/at.allow` is owned by the user `root`

- `/etc/at.allow` is group owned by the group `root`

**-OR-**

- `at` is not installed on the system

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   if dpkg-query -W at > /dev/null 2>&1; then
      l_file="/etc/at.allow"
      [ -e /etc/at.deny ] && l_output2="$l_output2\n  - at.deny exists"
      if [ ! -e /etc/at.allow ]; then
         l_output2="$l_output2\n  - at.allow doesn't exist"
      else
         l_mask='0137'
         l_maxperm="$( printf '%o' $(( 0777 & ~$l_mask)) )"
         while read l_mode l_fown l_fgroup; do
            if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
               l_output2="$l_output2\n  - \"$l_file\" is mode: \"$l_mode\" (should be mode: \"$l_maxperm\" or more restrictive)"
            else
               l_output="$l_output\n  - \"$l_file\" is correctly set to mode: \"$l_mode\""
            fi
            if [ "$l_fown" != "root" ]; then
               l_output2="$l_output2\n  - \"$l_file\" is owned by user \"$l_fown\" (should be owned by \"root\")"
            else
               l_output="$l_output\n  - \"$l_file\" is correctly owned by user: \"$l_fown\""
            fi
            if [ "$l_fgroup" != "root" ]; then
               l_output2="$l_output2\n  - \"$l_file\" is owned by group: \"$l_fgroup\" (should be owned by group: \"root\")"
            else
               l_output="$l_output\n  - \"$l_file\" is correctly owned by group: \"$l_fgroup\""
            fi
         done < <(stat -Lc '%#a %U %G' "$l_file")
      fi
   else
      l_output="$l_output\n  - at is not installed on the system"
   fi
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - Reason(s) for audit failure:$l_output2\n"
   fi
}
```

#### Remediation

Run the following script to:

- Remove `/etc/at.deny` if it exists

- Create `/etc/at.allow` if it doesn't exist

- Change ownership of `/etc/at.allow` to the `root` user

- Change group ownership of `/etc/at.allow` to the group `root`

```
#!/usr/bin/env bash

{
   if dpkg-query -W at > /dev/null 2>&1; then
      l_file="/etc/at.allow"
      l_mask='0137'
      l_maxperm="$( printf '%o' $(( 0777 & ~$l_mask)) )"
      if [ -e /etc/at.deny ]; then
         echo -e " - Removing \"/etc/at.deny\""
         rm -f /etc/at.deny
      fi
      if [ ! -e /etc/at.allow ]; then
         echo -e " - creating \"$l_file\""
         touch "$l_file"
      fi
      while read l_mode l_fown l_fgroup; do
         if [ $(( $l_mode & $l_mask )) -gt 0 ]; then
            echo -e " - Removing excessive permissions from \"$l_file\""
            chmod u-x,g-wx,o-rwx "$l_file"
         fi
         if [ "$l_fown" != "root" ]; then
            echo -e " - Changing owner on \"$l_file\" from: \"$l_fown\" to: \"root\""
            chown root "$l_file"
         fi
         if [ "$l_fgroup" != "root" ]; then
            echo -e " - Changing group owner on \"$l_file\" from: \"$l_fgroup\" to: \"root\""
            chgrp root "$l_file"
         fi
      done < <(stat -Lc '%#a %U %G' "$l_file")
   else
      echo -e  "- cron is not installed on the system, no remediation required\n"
   fi
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1053, T1053.003 TA0002 M1018

## 4.2 Configure SSH Server

SSH is a secure, encrypted replacement for common login services such as `telnet`, `ftp`, `rlogin`, `rsh`, and `rcp`. It is strongly recommended that sites abandon older clear-text login protocols and use SSH to prevent session hijacking and sniffing of sensitive data off the network.

**Note:**

- The recommendations in this section only apply if the SSH daemon is installed on the system, if remote access is **not** required the SSH daemon can be removed and this section skipped.

- The openSSH daemon configuration option `Match`, may cause the audits in this section's recommendations to report incorrectly. It is recommended that this option only be used if it's needed and fully understood. If this option is configured in accordance with local site policy, it should be accounted for when following the recommendations in this section.

- The audits of the configuration in this section are run in the context of the root user, the local host name, and the local host's IP address. If a `Match` block exists that matches one of these criteria, the output of the audit will be from the match block. The respective matched criteria should be replaced with a non-matching substitution.

- Once all configuration changes have been made to `/etc/ssh/sshd_config` the `sshd` configuration must be reloaded

- `Match`: `o` Introduces a conditional block. `o` If all of the criteria on the Match line are satisfied, the keywords on the following lines override those set in the global section of the config file, until either another Match line or the end of the file. `o` If a keyword appears in multiple Match blocks that are satisfied, only the first instance of the keyword is applied. `o` The arguments to Match are one or more criteria-pattern pairs or the single token All which matches all criteria. The available criteria are User, Group, Host, LocalAddress, LocalPort, RDomain, and Address (with RDomain representing the rdomain(4) on which the connection was received). `o` The match patterns may consist of single entries or comma-separated lists and may use the wildcard and negation operators described in the PATTERNS section of ssh_config(5). `o` The patterns in an Address criteria may additionally contain addresses to match in CIDR address/masklen format, such as 192.0.2.0/24 or 2001:db8::/32. Note that the mask length provided must be consistent with the address - it is an error to specify a mask length that is too long for the address or one with bits set in this host portion of the address. For example, 192.0.2.0/33 and 192.0.2.0/8, respectively.

`o` Only a subset of keywords may be used on the lines following a Match keyword. `o` Available keywords are: `AcceptEnv`, `AllowAgentForwarding`, `AllowGroups`, `AllowStreamLocalForwarding`, `AllowTcpForwarding`, `AllowUsers`, `AuthenticationMethods`, `AuthorizedKeysCommand`, `AuthorizedKeysCommandUser`, `AuthorizedKeysFile`, `AuthorizedPrincipalsCommand`, `AuthorizedPrincipalsCommandUser`, `AuthorizedPrincipalsFile`, `Banner`, `ChrootDirectory`, `ClientAliveCountMax`, `ClientAliveInterval`, `DenyGroups`, `DenyUsers`, `ForceCommand`, `GatewayPorts`, `GSSAPIAuthentication`, `HostbasedAcceptedKeyTypes`, `HostbasedAuthentication`, `HostbasedUsesNameFromPacketOnly`, `IPQoS`, `KbdInteractiveAuthentication`, `KerberosAuthentication`, `KerberosUseKuserok`, `MaxAuthTries`, `MaxSessions`, `PasswordAuthentication`, `PermitEmptyPasswords`, `PermitOpen`, `PermitRootLogin`, `PermitTTY`, `PermitTunnel`, `PermitUserRC`, `PubkeyAcceptedKeyTypes`, `PubkeyAuthentication`, `RekeyLimit`, `RevokedKeys`, `StreamLocalBindMask`, `StreamLocalBindUnlink`, `TrustedUserCAKeys`, `X11DisplayOffset`, `X11MaxDisplays`, `X11Forwarding` and `X11UseLocalhost`.

Command to re-load the SSH daemon configuration:

```
# systemctl reload-or-restart sshd
```

<a id="rec-4-2-1"></a>

### 4.2.1 Ensure permissions on /etc/ssh/sshd_config are configured (Automated)

*PDF pages 494-496*

> **Derived for automation** (not CIS text): /etc/ssh/sshd_config mode=u-x,og-rwx; /etc/ssh/sshd_config owner=root group=root

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The file `/etc/ssh/sshd_config`, and files ending in `.conf` in the `/etc/ssh/sshd_config.d` directory, contain configuration specifications for `sshd`.

#### Rationale

configuration specifications for `sshd` need to be protected from unauthorized changes by non-privileged users.

#### Audit

Run the following script and verify `/etc/ssh/sshd_config` and files ending in `.conf` in the `/etc/ssh/sshd_config.d` directory are:

- Mode `0600` or more restrictive

- Owned by the `root` user

- Group owned by the group `root`.

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   perm_mask='0177' && maxperm="$( printf '%o' $(( 0777 & ~$perm_mask)) )"
   SSHD_FILES_CHK()
   {
      while IFS=: read -r l_mode l_user l_group; do
         l_out2=""
         [ $(( $l_mode & $perm_mask )) -gt 0 ] && l_out2="$l_out2\n  - Is mode: \"$l_mode\" should be: \"$maxperm\" or more restrictive"
         [ "$l_user" != "root" ] && l_out2="$l_out2\n  - Is owned by \"$l_user\" should be owned by \"root\""
         [ "$l_group" != "root" ] && l_out2="$l_out2\n  - Is group owned by \"$l_user\" should be group owned by \"root\""
         if [ -n "$l_out2" ]; then
            l_output2="$l_output2\n - File: \"$l_file\":$l_out2"
         else
            l_output="$l_output\n - File: \"$l_file\":\n  - Correct: mode ($l_mode), owner ($l_user), and group owner ($l_group) configured"
         fi
      done < <(stat -Lc '%#a:%U:%G' "$l_file")
   }
   [ -e "/etc/ssh/sshd_config" ] && l_file="/etc/ssh/sshd_config" && SSHD_FILES_CHK
   while IFS= read -r -d $'\0' l_file; do
      [ -e "$l_file" ] && SSHD_FILES_CHK
   done < <(find -L /etc/ssh/sshd_config.d -type f  \( -perm /077 -o ! -user root -o ! -group root \) -print0 2>/dev/null)
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  *** PASS ***\n- * Correctly set * :\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2\n"
      [ -n "$l_output" ] && echo -e " - * Correctly set * :\n$l_output\n"
   fi
}
```

#### Remediation

Run the following script to set ownership and permissions on `/etc/ssh/sshd_config` and files ending in `.conf` in the `/etc/ssh/sshd_config.d` directory:

```
#!/usr/bin/env bash

{
   chmod u-x,og-rwx /etc/ssh/sshd_config
   chown root:root /etc/ssh/sshd_config
   while IFS= read -r -d $'\0' l_file; do
      if [ -e "$l_file" ]; then
         chmod u-x,og-rwx "$l_file"
         chown root:root "$l_file"
      fi
   done < <(find /etc/ssh/sshd_config.d -type f -print0 2>/dev/null)
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1098, T1098.004, T1543, T1543.002 TA0005 M1022

<a id="rec-4-2-2"></a>

### 4.2.2 Ensure access to SSH key files is configured (Automated)

*PDF pages 497-501*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Two files are used in SSH public key authentication. In this authentication method:

- The possession of the private key is proof of identity. Only a private key that corresponds to a public key will be able to authenticate successfully. The private keys need to be stored and handled carefully, and no copies of the private key should be distributed.

- A public key is a key that can be used for verifying digital signatures generated using a corresponding private key. Only a public key that corresponds to a private key will be able to authenticate successfully.

#### Rationale

If a public host key file is modified by an unauthorized user, the SSH service may be compromised. If an unauthorized user obtains the private SSH host key file, the host could be impersonated.

#### Impact

Incorrectly configured access to the SSH key files may prevent the ssh daemon from starting, preventing remote access to the system.

#### Audit

Run the following script to verify:

- SSH public host key files are: `o` mode `0644` or more restrictive `o` owned by the `root` user `o` group owner by the group `root`

- SSH private host key files are: `o` owned by the `root` user `o` group owned by the group `root` and mode `0600` or more restrictive

**- OR -** `o` owned by the group designated to own openSSH private keys and mode `0640` or more restrictive

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_count="0"
   if command -v ssh-keygen &>/dev/null; then
      if [ -d /etc/ssh ]; then
         l_ssh_key_group_name="$(grep -Po -- '^(ssh_keys|_?ssh)\b' /etc/group)" # Group designated to own openSSH keys
         f_key_chk()
         {
            l_out2=""
            while IFS=: read -r l_mode l_owner l_group; do
               if [ "$l_key_type" = "public" ]; then
                  l_pmask="0133"
                  l_auth_group="root"
               else
                  [ "$l_ssh_key_group_name" = "$l_group" ] && l_pmask="0137" || l_pmask="0177"
                  [ -n "$l_ssh_key_group_name" ] && l_auth_group="(root|$l_ssh_key_group_name)" || l_auth_group="root"
               fi
               l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
               if [ $(( $l_mode & $l_pmask )) -gt 0 ]; then
                  l_out2="$l_out2\n  - Mode: \"$l_mode\" should be mode: \"$l_maxperm\" or more restrictive"
               fi
               if [ "$l_owner" != "root" ]; then
                  l_out2="$l_out2\n  - Owned by: \"$l_owner\" should be owned by \"root\""
               fi
               if [[ ! "$l_group" =~ $l_auth_group ]]; then
                  l_out2="$l_out2\n  - Owned by group \"$l_group\" should be group owned by: \" ${l_auth_group//|/ or } \""
               fi
               if [ -n "$l_out2" ]; then
                  l_output2="$l_output2\n - $l_key_type key file: \"$l_file\"$l_out2"
               else
                  l_output="$l_output\n - $l_key_type key file: \"$l_file\"\n  - Correct: mode ($l_mode), owner ($l_owner), and group owner ($l_group) configured"
               fi
            done < <(stat -Lc '%#a:%U:%G' "$l_file")
         }
         while IFS= read -r -d $'\0' l_file; do # Loop to populate array
            if ssh-keygen -l -f "$l_file" &>/dev/null; then
               (( l_count++ ))
               if grep -Pq -- '\.pub$' <<< "$l_file"; then
                  l_key_type="public"
               else
                  l_key_type="private"
               fi
               f_key_chk
            fi
         done < <(find /etc/ssh -xdev -type f -print0)
         [ "$l_count" = "0" ] && l_output="  - No ssh keys found in \"/etc/ssh\""
      else
         l_output="  - ssh directory: \"/etc/ssh\" not found on the system"
      fi
   else
      l_output2="  - ssh-keygen command not found\n  - manual check may be required"
   fi
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  *** PASS ***\n- * Correctly set * :\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2\n"
      [ -n "$l_output" ] && echo -e " - * Correctly set * :\n$l_output\n"
   fi
}
```

#### Remediation

Run the following script to set mode, ownership, and group on the SSH key files:

```
#!/usr/bin/env bash

{
   l_output="" l_output2="" l_count="0"
   if command -v ssh-keygen &>/dev/null; then
      if [ -d /etc/ssh ]; then
         l_ssh_key_group_name="$(grep -Po -- '^(ssh_keys|_?ssh)\b' /etc/group)" # Group designated to own openSSH keys
         f_key_fix()
         {
            while IFS=: read -r l_mode l_owner l_group; do
               if [ "$l_key_type" = "public" ]; then
                  l_pmask="0133" && l_mode_fix="u-x,go-wx"
                  l_auth_group="root" && l_group_fix="root"
               else
                  if [ "$l_ssh_key_group_name" = "$l_group" ]; then
                     l_pmask="0137" && l_mode_fix="u-x,g-wx,o-rwx"
                  else
                     l_pmask="0177" && l_mode_fix="u-x,go-rwx"
                  fi
                  if [ -n "$l_ssh_key_group_name" ]; then
                     l_auth_group="(root|$l_ssh_key_group_name)" && l_group_fix="$l_ssh_key_group_name"
                  else
                     l_auth_group="root" && l_group_fix="root"
                  fi
               fi
               if [ "$l_owner" != "root" ]; then
                  echo -e "\n - $l_key_type key file: \"$l_file\"  - Owned by: \"$l_owner\" changing owner to: \"root\""
                  chown root "$l_file"
               fi
               if [[ ! "$l_group" =~ $l_auth_group ]]; then
                  echo -e "\n - $l_key_type key file: \"$l_file\"\n  - Owned by group \"$l_group\" changing group owner to: \"$l_group_fix\""
                  chgrp "$l_group_fix" "$l_file"
               fi
               l_maxperm="$( printf '%o' $(( 0777 & ~$l_pmask )) )"
               if [ $(( $l_mode & $l_pmask )) -gt 0 ]; then
                  echo -e "\n - $l_key_type key file: \"$l_file\"\n  - Mode: \"$l_mode\" removing excessive permissions"
                  chmod "$l_mode_fix" "$l_file"
               fi
            done < <(stat -Lc '%#a:%U:%G' "$l_file")
         }
         while IFS= read -r -d $'\0' l_file; do # Loop to populate array
            if ssh-keygen -l -f "$l_file" &>/dev/null; then
               (( l_count++ ))
               if grep -Pq -- '\.pub$' <<< "$l_file"; then
                  l_key_type="public"
               else
                  l_key_type="private"
               fi
               f_key_fix
            fi
         done < <(find /etc/ssh -xdev -type f -print0)
         [ "$l_count" = "0" ] && echo "  - No ssh keys found in \"/etc/ssh\""
      else
         echo "  - ssh directory: \"/etc/ssh\" not found on the system"
      fi
   else
      echo -e "  - ssh-keygen command not found\n  - manual remediation may be required"
   fi
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1552, T1552.004 TA0003, TA0006 M1022

<a id="rec-4-2-3"></a>

### 4.2.3 Ensure sshd access is configured (Automated)

*PDF pages 502-504*

> **Derived for automation** (not CIS text): systemctl reload: sshd.service; sshd allowusers=<userlist> allowgroups=<grouplist> denyusers=<userlist> denygroups=<grouplist>

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least one of the following options be leveraged:

- `AllowUsers`: `o` The `AllowUsers` variable gives the system administrator the option of allowing specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host.

- `AllowGroups`: `o` The `AllowGroups` variable gives the system administrator the option of allowing specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

- `DenyUsers`: `o` The `DenyUsers` variable gives the system administrator the option of denying specific users to `ssh` into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host.

- `DenyGroups`: `o` The `DenyGroups` variable gives the system administrator the option of denying specific groups of users to `ssh` into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.

#### Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.

#### Audit

Run the following command and verify the output:

```
# sshd -T  | grep -Pi -- '^\h*(allow|deny)(users|groups)\h+\H+'
```

Verify that the output matches at least one of the following lines:

```
allowusers <userlist>
-OR-
allowgroups <grouplist>
-OR-
denyusers <userlist>
-OR-
denygroups <grouplist>
```

Review the list(s) to ensure included users and/or groups follow local site policy

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -Pi '^\h*allow(users|groups)\h+\H+'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain).

#### Remediation

Edit `/etc/ssh/sshd_config` and set one or more of the parameters above any `Match` set statements as follows:

```
AllowUsers <userlist>
-OR-
AllowGroups <grouplist>
-OR-
DenyUsers <userlist>
-OR-
DenyGroups <grouplist>
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding. Run the following command to reload the openSSH server daemon configuration:

```
# systemctl reload-or-try-restart sshd.service
```

#### Default Value

None

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021, T1021.004 TA0008 M1018

<a id="rec-4-2-4"></a>

### 4.2.4 Ensure sshd Banner is configured (Automated)

*PDF pages 505-506*

> **Derived for automation** (not CIS text): sshd banner=/etc/issue.net

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `Banner` parameter specifies a file whose contents must be sent to the remote user before authentication is permitted. By default, no banner is displayed.

#### Rationale

Banners are used to warn connecting users of the particular site's policy regarding connection. Presenting a warning message prior to the normal user login may assist the prosecution of trespassers on the computer system.

#### Audit

Run the following command to verify `Banner` is set:

```
# sshd -T | grep -Pi -- '^banner\h+\/\H+'
```

Example:

```
banner /etc/issue.net
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -Pi -- '^banner\h+\/\H+'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain).

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter above any `Match` entries as follows:

```
Banner /etc/issue.net
```

**Note:** First occurrence of a option takes precedence, Match set statements withstanding.

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

2. SSHD(8)

3. SSHD_CONFIG(5)

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

TA0001, TA0007 M1035

<a id="rec-4-2-5"></a>

### 4.2.5 Ensure sshd Ciphers are configured (Automated)

*PDF pages 507-509*

> **Derived for automation** (not CIS text): sshd ciphers=-3des-cbc,aes128-cbc,aes192-cbc,aes256-cbc,chacha20-poly1305@openssh.com

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This variable limits the ciphers that SSH can use during communication.

**Notes:**

- Some organizations may have stricter requirements for approved ciphers.

- Ensure that ciphers used are in compliance with site policy.

- The only "strong" ciphers currently FIPS 140 compliant are: `o` aes256-gcm@openssh.com `o` aes128-gcm@openssh.com `o` aes256-ctr `o` aes192-ctr `o` aes128-ctr

#### Rationale

Weak ciphers that are used for authentication to the cryptographic module cannot be relied upon to provide confidentiality or integrity, and system data may be compromised.

- The Triple DES ciphers, as used in SSH, have a birthday bound of approximately four billion blocks, which makes it easier for remote attackers to obtain clear text data via a birthday attack against a long-duration encrypted session, aka a "Sweet32" attack.

- Error handling in the SSH protocol; Client and Server, when using a block cipher algorithm in Cipher Block Chaining (CBC) mode, makes it easier for remote attackers to recover certain plain text data from an arbitrary block of cipher text in an SSH session via unknown vectors.

#### Audit

Run the following command to verify none of the "weak" ciphers are being used:

```
# sshd -T | grep -Pi -- '^ciphers\h+\"?([^#\n\r]+,)?((3des|blowfish|cast128|aes(128|192|256))-cbc|arcfour(128|256)?|rijndael-cbc@lysator\.liu\.se|chacha20-poly1305@openssh\.com)\b'
```

**- IF -** a line is returned, review the list of ciphers. If the line includes `chacha20-``poly1305@openssh.com`, review `CVE-2023-48795` and verify the system has been patched. No ciphers in the list below should be returned as they're considered "weak":

```
3des-cbc
aes128-cbc
aes192-cbc
aes256-cbc
arcfour
arcfour128
arcfour256
blowfish-cbc
cast128-cbc
rijndael-cbc@lysator.liu.se
```

#### Remediation

Edit the /etc/ssh/sshd_config file and add/modify the `Ciphers` line to contain a comma separated list of the site unapproved (weak) Ciphers preceded with a `-`: Example:

```
Ciphers -3des-cbc,aes128-cbc,aes192-cbc,aes256-cbc,chacha20-poly1305@openssh.com
```

**- IF -** `CVE-2023-48795` has been addressed, and it meets local site policy, `chacha20-``poly1305@openssh.com` may be removed from the list of excluded ciphers.

**Note:** First occurrence of an option takes precedence.

#### Default Value

Ciphers chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com, aes128-cbc,aes192-cbc,aes256-cbc,blowfish-cbc,cast128-cbc,3des-cbc

#### References

1. https://nvd.nist.gov/vuln/detail/CVE-2016-2183

2. https://www.openssh.com/txt/cbc.adv

3. https://nvd.nist.gov/vuln/detail/CVE-2008-5161

4. https://www.openssh.com/txt/cbc.adv

5. SSHD_CONFIG(5)

6. NIST SP 800-53 Rev. 5: SC-8

7. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

8. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1040, T1040.000, T1557 TA0006 M1041

<a id="rec-4-2-6"></a>

### 4.2.6 Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured (Automated)

*PDF pages 510-512*

> **Derived for automation** (not CIS text): sshd clientaliveinterval=15 clientalivecountmax=3

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

**Note:** To clarify, the two settings described below are only meant for idle connections from a protocol perspective and are not meant to check if the user is active or not. An idle user does not mean an idle connection. SSH does not and never had, intentionally, the capability to drop idle users. In SSH versions before `8.2p1` there was a bug that caused these values to behave in such a manner that they were abused to disconnect idle users. This bug has been resolved in `8.2p1` and thus it can no longer be abused disconnect idle users.

The two options `ClientAliveInterval` and `ClientAliveCountMax` control the timeout of SSH sessions. Taken directly from `man 5 sshd_config`:

- `ClientAliveInterval` Sets a timeout interval in seconds after which if no data has been received from the client, sshd(8) will send a message through the encrypted channel to request a response from the client. The default is 0, indicating that these messages will not be sent to the client.

- `ClientAliveCountMax` Sets the number of client alive messages which may be sent without sshd(8) receiving any messages back from the client. If this threshold is reached while client alive messages are being sent, sshd will disconnect the client, terminating the session. It is important to note that the use of client alive messages is very different from TCPKeepAlive. The client alive messages are sent through the encrypted channel and therefore will not be spoofable. The TCP keepalive option en‐abled by TCPKeepAlive is spoofable. The client alive mechanism is valuable when the client or server depend on knowing when a connection has become unresponsive. The default value is 3. If ClientAliveInterval is set to 15, and ClientAliveCountMax is left at the default, unresponsive SSH clients will be disconnected after approximately 45 seconds. Setting a zero ClientAliveCountMax disables connection termination.

#### Rationale

In order to prevent resource exhaustion, appropriate values should be set for both `ClientAliveInterval` and `ClientAliveCountMax`. Specifically, looking at the source code, `ClientAliveCountMax` must be greater than zero in order to utilize the ability of SSH to drop idle connections. If connections are allowed to stay open indefinitely, this can potentially be used as a DDOS attack or simple resource exhaustion could occur over unreliable networks.

The example set here is a 45 second timeout. Consult your site policy for network timeouts and apply as appropriate.

#### Audit

Run the following command and verify `ClientAliveInterval` and `ClientAliveCountMax` is greater than zero:

```
# sshd -T | grep -Pi -- 'clientalive(interval|countmax)'
```

Example Output:

```
clientaliveinterval 15
clientalivecountmax 3
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -Pi -- 'clientalive(interval|countmax)'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain).

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `ClientAliveInterval` and `ClientAliveCountMax` parameters above any `Match` entries according to site policy. Example:

```
ClientAliveInterval 15
ClientAliveCountMax 3
```

**Note:** First occurrence of a option takes precedence, Match set statements withstanding.

#### Default Value

ClientAliveInterval 0

ClientAliveCountMax 3

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### Additional Information

https://bugzilla.redhat.com/show_bug.cgi?id=1873547

https://github.com/openssh/openssh-portable/blob/V_8_9/serverloop.c#L137

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003 TA0001 M1026

<a id="rec-4-2-7"></a>

### 4.2.7 Ensure sshd DisableForwarding is enabled (Automated)

*PDF pages 513-515*

> **Derived for automation** (not CIS text): sshd disableforwarding=yes

#### Profile Applicability

- Level 1 - Workstation

- Level 2 - Server

#### Description

The `DisableForwarding` parameter disables all forwarding features, including X11, ssh-agent(1), TCP and StreamLocal. This option overrides all other forwarding-related options and may simplify restricted configurations.

- X11Forwarding provides the ability to tunnel X11 traffic through the connection to enable remote graphic connections.

- ssh-agent is a program to hold private keys used for public key authentication. Through use of environment variables the agent can be located and automatically used for authentication when logging in to other machines using ssh.

- SSH port forwarding is a mechanism in SSH for tunneling application ports from the client to the server, or servers to clients. It can be used for adding encryption to legacy applications, going through firewalls, and some system administrators and IT professionals use it for opening backdoors into the internal network from their home machines.

#### Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.

anyone with root privilege on the the intermediate server can make free use of ssh-agent to authenticate them to other servers

Leaving port forwarding enabled can expose the organization to security risks and backdoors. SSH connections are protected with strong encryption. This makes their contents invisible to most deployed network monitoring and traffic filtering solutions. This invisibility carries considerable risk potential if it is used for malicious purposes such as data exfiltration. Cybercriminals or malware could exploit SSH to hide their unauthorized communications, or to exfiltrate stolen data from the target network.

#### Impact

SSH tunnels are widely used in many corporate environments. In some environments the applications themselves may have very limited native support for security. By utilizing tunneling, compliance with SOX, HIPAA, PCI-DSS, and other standards can be achieved without having to modify the applications.

#### Audit

Run the following command to verify `DisableForwarding` is set to `yes`:

```
# sshd -T | grep -i disableforwarding

disableforwarding yes
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep -i -- 'disableforwarding'
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `DisableForwarding` parameter to `yes` above any `Match` entries as follows:

```
DisableForwarding yes
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding.

#### Default Value

DisableForwarding no

#### References

1. sshd_config(5)

2. NIST SP 800-53 Rev. 5: CM-7

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function. |  | ● | ● |
| v7 | 9.2 Ensure Only Approved Ports, Protocols and Services Are Running<br>Ensure that only network ports, protocols, and services listening on a system with validated business needs, are running on each system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1210, T1210.000 TA0008 M1042

<a id="rec-4-2-8"></a>

### 4.2.8 Ensure sshd GSSAPIAuthentication is disabled (Automated)

*PDF pages 516-517*

> **Derived for automation** (not CIS text): sshd gssapiauthentication=no

#### Profile Applicability

- Level 1 - Workstation

- Level 2 - Server

#### Description

The `GSSAPIAuthentication` parameter specifies whether user authentication based on GSSAPI is allowed

#### Rationale

Allowing GSSAPI authentication through SSH exposes the system's GSSAPI to remote hosts, and should be disabled to reduce the attack surface of the system

#### Audit

Run the following command to verify `GSSAPIAuthentication` is set to `no`:

```
# sshd -T | grep gssapiauthentication

gssapiauthentication no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep gssapiauthentication
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `GSSAPIAuthentication` parameter to `no` above any `Match` entries as follows:

```
GSSAPIAuthentication no
```

**Note:** First occurrence of an option takes precedence, `Match` set statements withstanding.

#### Default Value

GSSAPIAuthentication no

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0001 M1042

<a id="rec-4-2-9"></a>

### 4.2.9 Ensure sshd HostbasedAuthentication is disabled (Automated)

*PDF pages 518-519*

> **Derived for automation** (not CIS text): sshd hostbasedauthentication=no

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `HostbasedAuthentication` parameter specifies if authentication is allowed through trusted hosts via the user of `.rhosts`, or `/etc/hosts.equiv`, along with successful public key client host authentication.

#### Rationale

Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, disabling the ability to use `.rhosts` files in SSH provides an additional layer of protection.

#### Audit

Run the following command to verify `HostbasedAuthentication` is set to `no`:

```
# sshd -T | grep hostbasedauthentication

hostbasedauthentication no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep hostbasedauthentication
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `HostbasedAuthentication` parameter to `no` above any `Match` entries as follows:

```
HostbasedAuthentication no
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding.

#### Default Value

HostbasedAuthentication no

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0001 M1042

<a id="rec-4-2-10"></a>

### 4.2.10 Ensure sshd IgnoreRhosts is enabled (Automated)

*PDF pages 520-521*

> **Derived for automation** (not CIS text): sshd ignorerhosts=yes

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `IgnoreRhosts` parameter specifies that `.rhosts` and `.shosts` files will not be used in `RhostsRSAAuthentication` or `HostbasedAuthentication`.

#### Rationale

Setting this parameter forces users to enter a password when authenticating with SSH.

#### Audit

Run the following command to verify `IgnoreRhosts` is set to `yes`:

```
# sshd -T | grep ignorerhosts

ignorerhosts yes
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `IgnoreRhosts` parameter to `yes` as follows:

```
IgnoreRhosts yes
```

#### Default Value

IgnoreRhosts yes

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1,CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0001 M1027

<a id="rec-4-2-11"></a>

### 4.2.11 Ensure sshd KexAlgorithms is configured (Automated)

*PDF pages 522-524*

> **Derived for automation** (not CIS text): sshd kexalgorithms=-diffie-hellman-group1-sha1,diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Key exchange is any method in cryptography by which cryptographic keys are exchanged between two parties, allowing use of a cryptographic algorithm. If the sender and receiver wish to exchange encrypted messages, each must be equipped to encrypt messages to be sent and decrypt messages received

**Notes:**

- Kex algorithms have a higher preference the earlier they appear in the list

- Some organizations may have stricter requirements for approved Key exchange algorithms

- Ensure that Key exchange algorithms used are in compliance with site policy

- The only Key Exchange Algorithms currently FIPS 140 approved are: `o` ecdh-sha2-nistp256 `o` ecdh-sha2-nistp384 `o` ecdh-sha2-nistp521 `o` diffie-hellman-group-exchange-sha256 `o` diffie-hellman-group16-sha512 `o` diffie-hellman-group18-sha512 `o` diffie-hellman-group14-sha256

#### Rationale

Key exchange methods that are considered weak should be removed. A key exchange method may be weak because too few bits are used, or the hashing algorithm is considered too weak. Using weak algorithms could expose connections to man-in-the-middle attacks

#### Audit

Run the following command to verify none of the "weak" Key Exchange algorithms are being used:

```
# sshd -T | grep -Pi 'kexalgorithms\h+([^#\n\r]+,)?(diffie-hellman-group1-sha1|diffie-hellman-group14-sha1|diffie-hellman-group-exchange-sha1)\b'

Nothing should be returned
```

The following are considered "weak" Key Exchange Algorithms, and should not be used:

```
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
```

#### Remediation

Edit the /etc/ssh/sshd_config file and add/modify the `KexAlgorithms` line to contain a comma separated list of the site unapproved (weak) Ciphers preceded with a `-` Example:

```
KexAlgorithms -diffie-hellman-group1-sha1,diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1
```

**Note:** First occurrence of an option takes precedence.

#### Default Value

KexAlgorithms curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521, diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha1,diffie-hellman-group1-sha1

#### References

1. NIST SP 800-53 Rev. 5: SC-8

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |

#### Additional Information

The supported algorithms are:

```
curve25519-sha256
curve25519-sha256@libssh.org
diffie-hellman-group1-sha1
diffie-hellman-group14-sha1
diffie-hellman-group-exchange-sha1
diffie-hellman-group-exchange-sha256
ecdh-sha2-nistp256
ecdh-sha2-nistp384
ecdh-sha2-nistp521
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1040, T1040.000, T1557, T1557.000 TA0006 M1041

<a id="rec-4-2-12"></a>

### 4.2.12 Ensure sshd LoginGraceTime is configured (Automated)

*PDF pages 525-526*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `LoginGraceTime` parameter specifies the time allowed for successful authentication to the SSH server. The longer the Grace period is the more open unauthenticated connections can exist. Like other session controls in this session the Grace Period should be limited to appropriate organizational limits to ensure the service is available for needed access.

#### Rationale

Setting the `LoginGraceTime` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. It will also limit the number of concurrent unauthenticated connections While the recommended setting is 60 seconds (1 Minute), set the number based on site policy.

#### Audit

Run the following command and verify that output `LoginGraceTime` is between `1` and `60` seconds:

```
# sshd -T | grep logingracetime

logingracetime 60
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `LoginGraceTime` parameter to a value of `60` seconds (`1m`) or less: Example:

```
LoginGraceTime 60
```

**Note:** First occurrence of a option takes precedence.

#### Default Value

LoginGraceTime 120

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-6

3. SSHD(8)

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1110, T1110.001, T1110.003, T1110.004 TA0006 M1036

<a id="rec-4-2-13"></a>

### 4.2.13 Ensure sshd LogLevel is configured (Automated)

*PDF pages 527-529*

> **Derived for automation** (not CIS text): sshd loglevel=VERBOSE\|INFO

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`LogLevel` gives the verbosity level that is used when logging messages from sshd. The possible values are: `QUIET`, `FATAL`, `ERROR`, `INFO`, `VERBOSE`, `DEBUG`, `DEBUG1`, `DEBUG2`, and `DEBUG3`. The default is INFO. `DEBUG` and `DEBUG1` are equivalent. `DEBUG2` and `DEBUG3` each specify higher levels of debugging output.

**Note:** Logging with a DEBUG level violates the privacy of users and is not recommended.

#### Rationale

SSH provides several logging levels with varying amounts of verbosity. The `DEBUG` options are specifically **not** recommended other than strictly for debugging SSH communications. These levels provide so much data that it is difficult to identify important security information, and may violate the privacy of users.

The `INFO` level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field.

The `VERBOSE` level specifies that login and logout activity as well as the key fingerprint for any SSH key used for login will be logged. This information is important for SSH key management, especially in legacy environments.

#### Audit

Run the following command and verify that output matches `loglevel VERBOSE` or `loglevel INFO`:

```
# sshd -T | grep loglevel

loglevel VERBOSE
   - OR -
loglevel INFO
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block

Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep ignorerhosts
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `LogLevel` parameter above any `Match` entries as follows:

```
LogLevel VERBOSE
   - OR -
LogLevel INFO
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding.

#### Default Value

LogLevel INFO

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: AU-3, AU-12, SI-5

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.2 Collect Audit Logs<br>Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets. | ● | ● | ● |
| v7 | 6.2 Activate audit logging<br>Ensure that local logging has been enabled on all systems and networking devices. | ● | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.006 TA0005

<a id="rec-4-2-14"></a>

### 4.2.14 Ensure sshd MACs are configured (Automated)

*PDF pages 530-533*

> **Derived for automation** (not CIS text): sshd macs=-hmac-md5,hmac-md5-96,hmac-ripemd160,hmac-sha1-96,umac-64@openssh.com,hmac-md5-etm@openssh.com,hmac-md5-96-etm@openssh.com,hmac-ripemd160-etm@openssh.com,hmac-sha1-96-etm@openssh.com,umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha1-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

This variable limits the types of MAC algorithms that SSH can use during communication.

**Note:**

- Some organizations may have stricter requirements for approved MACs.

- Ensure that MACs used are in compliance with site policy.

- The only "strong" MACs currently FIPS 140 approved are: `o` HMAC-SHA1 `o` HMAC-SHA2-256 `o` HMAC-SHA2-384 `o` HMAC-SHA2-512

#### Rationale

MD5 and 96-bit MAC algorithms are considered weak and have been shown to increase exploitability in SSH downgrade attacks. Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the SSH tunnel and capture credentials and information.

#### Audit

Run the following command to verify none of the "weak" MACs are being used:

```
# sshd -T | grep -Pi -- 'macs\h+([^#\n\r]+,)?(hmac-md5|hmac-md5-96|hmac-ripemd160|hmac-sha1-96|umac-64@openssh\.com|hmac-md5-etm@openssh\.com|hmac-md5-96-etm@openssh\.com|hmac-ripemd160-etm@openssh\.com|hmac-sha1-96-etm@openssh\.com|umac-64-etm@openssh\.com|umac-128-etm@openssh\.com)\b'

Nothing should be returned
```

The following are considered "weak" MACs, and should not be used:

```
hmac-md5
hmac-md5-96
hmac-ripemd160
hmac-sha1-96
umac-64@openssh.com
hmac-md5-etm@openssh.com
hmac-md5-96-etm@openssh.com
hmac-ripemd160-etm@openssh.com
hmac-sha1-96-etm@openssh.com
umac-64-etm@openssh.com
umac-128-etm@openssh.com
```

**IMPORTANT:** Review `CVE-2023-48795` and verify the system has been patched. If the system has not been patched, review the use of the Encrypt Then Mac (etm) MACs. Run the following command to determine if the the Encrypt Then Mac (etm) MACs are in use:

```
# sshd -T | grep -Pi -- 'macs\h+([^#\n\r]+,)?(hmac-sha1-etm@openssh.com|hmac-sha2-256-etm@openssh.com|hmac-sha2-512-etm@openssh.com)\b'
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file and add/modify the `MACs` line to contain a comma separated list of the site unapproved (weak) MACs preceded with a `-` above any `Include` entries: Example:

```
MACs -hmac-md5,hmac-md5-96,hmac-ripemd160,hmac-sha1-96,umac-64@openssh.com,hmac-md5-etm@openssh.com,hmac-md5-96-etm@openssh.com,hmac-ripemd160-etm@openssh.com,hmac-sha1-96-etm@openssh.com,umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha1-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com
```

**- IF -** `CVE-2023-48795` has been reviewed and addressed, the following `etm` MACs may be dropped from the exclude list: hmac-sha1-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com **Note:** First occurrence of an option takes precedence.

#### Default Value

MACs umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1,hmac-sha1-etm@openssh.com

#### References

1. More information on SSH downgrade attacks can be found here: http://www.mitls.org/pages/attacks/SLOTH

2. SSHD_CONFIG(5)

3. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

4. https://nvd.nist.gov/vuln/detail/CVE-2023-48795

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.10 Encrypt Sensitive Data in Transit<br>Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH). |  | ● | ● |
| v7 | 14.4 Encrypt All Sensitive Information in Transit<br>Encrypt all sensitive information in transit. |  | ● | ● |
| v7 | 16.5 Encrypt Transmittal of Username and Authentication Credentials<br>Ensure that all account usernames and authentication credentials are transmitted across networks using encrypted channels. |  | ● | ● |

#### Additional Information

The supported MACs are:

```
hmac-md5
hmac-md5-96
hmac-ripemd160
hmac-sha1
hmac-sha1-96
hmac-sha2-256
hmac-sha2-512
umac-64@openssh.com
umac-128@openssh.com
hmac-md5-etm@openssh.com
hmac-md5-96-etm@openssh.com
hmac-ripemd160-etm@openssh.com
hmac-sha1-etm@openssh.com
hmac-sha1-96-etm@openssh.com
hmac-sha2-256-etm@openssh.com
hmac-sha2-512-etm@openssh.com
umac-64-etm@openssh.com
umac-128-etm@openssh.com
```

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1040, T1040.000, T1557, T1557.000 TA0006 M1041

<a id="rec-4-2-15"></a>

### 4.2.15 Ensure sshd MaxAuthTries is configured (Automated)

*PDF pages 534-535*

> **Derived for automation** (not CIS text): sshd maxauthtries=4

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `MaxAuthTries` parameter specifies the maximum number of authentication attempts permitted per connection. When the login failure count reaches half the number, error messages will be written to the `syslog` file detailing the login failure.

#### Rationale

Setting the `MaxAuthTries` parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. While the recommended setting is 4, set the number based on site policy.

#### Audit

Run the following command and verify that `MaxAuthTries` is `4` or less:

```
# sshd -T | grep maxauthtries

maxauthtries 4
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep maxauthtries
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxAuthTries` parameter to `4` or less above any `Match` entries as follows:

```
MaxAuthTries 4
```

**Note:** First occurrence of a option takes precedence, Match set statements withstanding.

#### Default Value

MaxAuthTries 6

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: AU-3

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 16.13 Alert on Account Login Behavior Deviation<br>Alert when users deviate from normal login behavior, such as time-of-day, workstation location and duration. |  |  | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1110, T1110.001, T1110.003 TA0006 M1036

<a id="rec-4-2-16"></a>

### 4.2.16 Ensure sshd MaxSessions is configured (Automated)

*PDF pages 536-537*

> **Derived for automation** (not CIS text): sshd maxsessions=10

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `MaxSessions` parameter specifies the maximum number of open sessions permitted from a given connection.

#### Rationale

To protect a system from denial of service due to a large number of concurrent sessions, use the rate limiting function of MaxSessions to protect availability of sshd logins and prevent overwhelming the daemon.

#### Audit

Run the following command and verify that `MaxSessions` is `10` or less:

```
# sshd -T | grep -i maxsessions

maxsessions 10
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep maxsessions
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxSessions` parameter to `10` or less above any `Match` entries as follows:

```
MaxSessions 10
```

**Note:** First occurrence of a option takes precedence, Match set statements withstanding.

#### Default Value

MaxSessions 10

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1499, T1499.002 TA0040

<a id="rec-4-2-17"></a>

### 4.2.17 Ensure sshd MaxStartups is configured (Automated)

*PDF pages 538-539*

> **Derived for automation** (not CIS text): sshd maxstartups=10:30:60

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `MaxStartups` parameter specifies the maximum number of concurrent unauthenticated connections to the SSH daemon.

#### Rationale

To protect a system from denial of service due to a large number of pending authentication connection attempts, use the rate limiting function of MaxStartups to protect availability of sshd logins and prevent overwhelming the daemon.

#### Audit

Run the following command to verify `MaxStartups` is `10:30:60` or more restrictive:

```
# sshd -T | grep -i maxstartups

maxstartups 10:30:60
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `MaxStartups` parameter to `10:30:60` or more restrictive:

```
MaxStartups 10:30:60
```

**Note:** First occurrence of a option takes precedence.

#### Default Value

MaxStartups 10:30:100

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.1 Establish and Maintain a Secure Configuration Process<br>Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1499, T1499.002 TA0040

<a id="rec-4-2-18"></a>

### 4.2.18 Ensure sshd PermitEmptyPasswords is disabled (Automated)

*PDF pages 540-541*

> **Derived for automation** (not CIS text): sshd permitemptypasswords=no

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PermitEmptyPasswords` parameter specifies if the SSH server allows login to accounts with empty password strings.

#### Rationale

Disallowing remote shell access to accounts that have an empty password reduces the probability of unauthorized access to the system.

#### Audit

Run the following command to verify `PermitEmptyPasswords` is set to `no`:

```
# sshd -T | grep permitemptypasswords

permitemptypasswords no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep permitemptypasswords
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit `/etc/ssh/sshd_config` and set the `PermitEmptyPasswords` parameter to `no` above any `Match` entries:

```
PermitEmptyPasswords no
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding.

#### Default Value

PermitEmptyPasswords no

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1,CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021 TA0008 M1042

<a id="rec-4-2-19"></a>

### 4.2.19 Ensure sshd PermitRootLogin is disabled (Automated)

*PDF pages 542-543*

> **Derived for automation** (not CIS text): sshd permitrootlogin=no

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PermitRootLogin` parameter specifies if the root user can log in using SSH. The default is `prohibit-password`.

#### Rationale

Disallowing `root` logins over SSH requires system admins to authenticate using their own individual account, then escalating to `root`. This limits opportunity for non-repudiation and provides a clear audit trail in the event of a security incident.

#### Audit

Run the following command to verify `PermitRootLogin` is set to `no`:

```
# sshd -T | grep permitrootlogin

permitrootlogin no
```

**- IF -** `Match` set statements are used in your environment, specify the connection parameters to use for the `-T` extended test mode and run the audit to verify the setting is not incorrectly configured in a match block Example additional audit needed for a match block for the user `sshuser`:

```
# sshd -T -C user=sshuser | grep permitrootlogin
```

**Note:** If provided, any Match directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple `-C` options or as a comma-separated list. The keywords are `addr` (source address), `user` (user), `host` (resolved source host name), `laddr` (local address), `lport` (local port number), and `rdomain` (routing domain)

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `PermitRootLogin` parameter to `no` above any `Match` entries as follows:

```
PermitRootLogin no
```

**Note:** First occurrence of a option takes precedence, `Match` set statements withstanding.

#### Default Value

PermitRootLogin without-password

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5:AC-6

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021 TA0008 M1042

<a id="rec-4-2-20"></a>

### 4.2.20 Ensure sshd PermitUserEnvironment is disabled (Automated)

*PDF pages 544-545*

> **Derived for automation** (not CIS text): sshd permituserenvironment=no

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PermitUserEnvironment` option allows users to present environment options to the SSH daemon.

#### Rationale

Permitting users the ability to set environment variables through the SSH daemon could potentially allow users to bypass security controls (e.g. setting an execution path that has SSH executing trojan'd programs)

#### Audit

Run the following command to verify `PermitUserEnviroment` is set to `no`:

```
# sshd -T | grep permituserenvironment

permituserenvironment no
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the parameter `PermitUserEnvironment` to `no`:

```
PermitUserEnvironment no
```

**Note:** First occurrence of a option takes precedence.

#### Default Value

PermitUserEnvironment no

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1,CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021 TA0008 M1042

<a id="rec-4-2-21"></a>

### 4.2.21 Ensure sshd UsePAM is enabled (Automated)

*PDF pages 546-547*

> **Derived for automation** (not CIS text): sshd usepam=yes

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `UsePAM` directive enables the Pluggable Authentication Module (PAM) interface. If set to `yes` this will enable PAM authentication using `ChallengeResponseAuthentication` and `PasswordAuthentication` directives in addition to PAM account and session module processing for all authentication types.

#### Rationale

When `usePAM` is set to `yes`, PAM runs through account and session types properly. This is important if you want to restrict access to services based off of IP, time or other factors of the account. Additionally, you can make sure users inherit certain environment variables on login or disallow access to the server

#### Audit

Run the following command to verify `UsePAM` is set to `yes`:

```
# sshd -T | grep -i usepam

usepam yes
```

#### Remediation

Edit the `/etc/ssh/sshd_config` file to set the `UsePAM` parameter to `yes`:

```
UsePAM yes
```

**Note:** First occurrence of a option takes precedence.

#### Default Value

UsePAM yes

#### References

1. SSHD_CONFIG(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

3. SSHD(8)

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1021, T1021.004 TA0001 M1035

## 4.3 Configure privilege escalation

There are various tools which allows a permitted user to execute a command as the superuser or another user, as specified by the security policy.

**sudo**

sudo documentation

The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

`sudo` supports a plug-in architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plug-ins to work seamlessly with the `sudo` front end. The default security policy is `sudoers`, which is configured via the file `/etc/sudoers` and any entries in `/etc/sudoers.d`.

**pkexec**

pkexec documentation

`pkexec` allows an authorized user to execute PROGRAM as another user. If username is not specified, then the program will be executed as the administrative super user, `root`.

<a id="rec-4-3-1"></a>

### 4.3.1 Ensure sudo is installed (Automated)

*PDF pages 549-550*

> **Derived for automation** (not CIS text): packages query: sudo sudo-ldap; packages install: sudo

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`sudo` allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.

#### Rationale

`sudo` supports a plug-in architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plug-ins to work seamlessly with the `sudo` front end. The default security policy is `sudoers`, which is configured via the file `/etc/sudoers` and any entries in `/etc/sudoers.d`.

The security policy determines what privileges, if any, a user has to run `sudo`. The policy may require that users authenticate themselves with a password or another authentication mechanism. If authentication is required, `sudo` will exit if the user's password is not entered within a configurable time limit. This limit is policy-specific.

#### Audit

Run the following command to verify that either `sudo` or `sudo-ldap` is installed:

```
# dpkg-query -W sudo sudo-ldap > /dev/null 2>&1 && dpkg-query -W -f='${binary:Package}\t${Status}\t${db:Status-Status}\n' sudo sudo-ldap | awk '($4=="installed" && $NF=="installed") {print "\n""PASS:""\n""Package ""\""$1"\""" is installed""\n"}' || echo -e "\nFAIL:\nneither \"sudo\" or \"sudo-ldap\" package is installed\n"
```

#### Remediation

First determine is LDAP functionality is required. If so, then install `sudo-ldap`, else install `sudo`. Example:

```
# apt install sudo
```

#### References

1. SUDO(8)

2. NIST SP 800-53 Rev. 5: AC-2, AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.003 TA0001 M1026

<a id="rec-4-3-2"></a>

### 4.3.2 Ensure sudo commands use pty (Automated)

*PDF pages 551-552*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`sudo` can be configured to run only from a pseudo terminal (`pseudo-pty`).

#### Rationale

Attackers can run a malicious program using `sudo` which would fork a background process that remains even when the main program has finished executing.

#### Impact

**WARNING:** Editing the `sudo` configuration incorrectly can cause `sudo` to stop functioning. Always use `visudo` to modify `sudo` configuration files.

#### Audit

Verify that `sudo` can only run other commands from a pseudo terminal. Run the following command:

```
# grep -rPi '^\h*Defaults\h+([^#\n\r]+,)?use_pty(,\h*\h+\h*)*\h*(#.*)?$' /etc/sudoers*
```

Verify the output matches:

```
/etc/sudoers:Defaults use_pty
```

#### Remediation

Edit the file `/etc/sudoers` with `visudo` or a file in `/etc/sudoers.d/` with `visudo -f <PATH` `TO FILE>` and add the following line:

```
Defaults use_pty
```

**Note:**

- sudo will read each file in `/etc/sudoers.d`, skipping file names that end in `~` or contain a `.` character to avoid causing problems with package manager or editor temporary/backup files.

- Files are parsed in sorted lexical order. That is, `/etc/sudoers.d/01_first` will be parsed before `/etc/sudoers.d/10_second`.

- Be aware that because the sorting is lexical, not numeric, `/etc/sudoers.d/1_whoops` would be loaded after `/etc/sudoers.d/10_second`.

- Using a consistent number of leading zeroes in the file names can be used to avoid such problems.

#### References

1. SUDO(8)

2. VISUDO(8)

3. sudoers(5)

4. NIST SP 800-53 Rev. 5: AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 5.1 Establish Secure Configurations<br>Maintain documented, standard security configuration standards for all authorized operating systems and software. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.003, T1548, T1548.003 TA0001, TA0003 M1026, M1038

<a id="rec-4-3-3"></a>

### 4.3.3 Ensure sudo log file exists (Automated)

*PDF pages 553-554*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

sudo can use a custom log file

#### Rationale

A sudo log file simplifies auditing of sudo commands

#### Impact

**WARNING:** Editing the `sudo` configuration incorrectly can cause `sudo` to stop functioning. Always use `visudo` to modify `sudo` configuration files.

#### Audit

Run the following command to verify that sudo has a custom log file configured:

```
# grep -rPsi "^\h*Defaults\h+([^#]+,\h*)?logfile\h*=\h*(\"|\')?\H+(\"|\')?(,\h*\H+\h*)*\h*(#.*)?$" /etc/sudoers*
```

Verify the output matches:

```
Defaults logfile="/var/log/sudo.log"
```

#### Remediation

Edit the file `/etc/sudoers` or a file in `/etc/sudoers.d/` with `visudo` or `visudo -f <PATH` `TO FILE>` and add the following line: Example:

```
Defaults logfile="/var/log/sudo.log"
```

**Note:**

- sudo will read each file in `/etc/sudoers.d`, skipping file names that end in `~` or contain a `.` character to avoid causing problems with package manager or editor temporary/backup files.

- Files are parsed in sorted lexical order. That is, `/etc/sudoers.d/01_first` will be parsed before `/etc/sudoers.d/10_second`.

- Be aware that because the sorting is lexical, not numeric, `/etc/sudoers.d/1_whoops` would be loaded after `/etc/sudoers.d/10_second`.

- Using a consistent number of leading zeroes in the file names can be used to avoid such problems.

#### References

1. SUDO(8)

2. VISUDO(8)

3. sudoers(5)

4. NIST SP 800-53 Rev. 5: AU-3, AU-12

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 8.5 Collect Detailed Audit Logs<br>Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation. |  | ● | ● |
| v7 | 6.3 Enable Detailed Logging<br>Enable system logging to include detailed information such as an event source, date, user, timestamp, source addresses, destination addresses, and other useful elements. |  | ● | ● |

#### Additional Information

visudo edits the sudoers file in a safe fashion, analogous to vipw(8). visudo locks the sudoers file against multiple simultaneous edits, provides basic sanity checks, and checks for parse errors. If the sudoers file is currently being edited you will receive a message to try again later.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1562, T1562.006 TA0004 M1026

<a id="rec-4-3-4"></a>

### 4.3.4 Ensure users must provide password for privilege escalation (Automated)

*PDF pages 555-556*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

The operating system must be configured so that users must provide a password for privilege escalation.

#### Rationale

Without (re-)authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user (re-)authenticate.

#### Impact

This will prevent automated processes from being able to elevate privileges.

#### Audit

**Note:** If passwords are not being used for authentication, this is not applicable. Verify the operating system requires users to supply a password for privilege escalation. Check the configuration of the `/etc/sudoers` and `/etc/sudoers.d/*` files with the following command:

```
# grep -r "^[^#].*NOPASSWD" /etc/sudoers*
```

If any line is found refer to the remediation procedure below.

#### Remediation

Based on the outcome of the audit procedure, use `visudo -f <PATH TO FILE>` to edit the relevant sudoers file. Remove any line with occurrences of `NOPASSWD` tags in the file.

#### References

1. NIST SP 800-53 Rev. 5: AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1548 TA0005 M1026

<a id="rec-4-3-5"></a>

### 4.3.5 Ensure re-authentication for privilege escalation is not disabled globally (Automated)

*PDF pages 557-558*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The operating system must be configured so that users must re-authenticate for privilege escalation.

#### Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization.

When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.

#### Audit

Verify the operating system requires users to re-authenticate for privilege escalation. Check the configuration of the `/etc/sudoers` and `/etc/sudoers.d/*` files with the following command:

```
# grep -r "^[^#].*\!authenticate" /etc/sudoers*
```

If any line is found with a `!authenticate` tag, refer to the remediation procedure below.

#### Remediation

Configure the operating system to require users to reauthenticate for privilege escalation. Based on the outcome of the audit procedure, use `visudo -f <PATH TO FILE>` to edit the relevant sudoers file. Remove any occurrences of `!authenticate` tags in the file(s).

#### References

1. NIST SP 800-53 Rev. 5: AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548 TA0004 M1026

<a id="rec-4-3-6"></a>

### 4.3.6 Ensure sudo authentication timeout is configured correctly (Automated)

*PDF pages 559-560*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`sudo` caches used credentials for a default of 15 minutes. This is for ease of use when there are multiple administrative tasks to perform. The timeout can be modified to suit local security policies.

This default is distribution specific. See audit section for further information.

#### Rationale

Setting a timeout value reduces the window of opportunity for unauthorized privileged access to another user.

#### Audit

Ensure that the caching timeout is no more than 15 minutes. Example:

```
# grep -roP "timestamp_timeout=\K[0-9]*" /etc/sudoers*
```

If there is no `timestamp_timeout` configured in `/etc/sudoers*` then the default is 15 minutes. This default can be checked with:

```
# sudo -V | grep "Authentication timestamp timeout:"
```

**NOTE:** A value of `-1` means that the timeout is disabled. Depending on the configuration of the `timestamp_type`, this could mean for all terminals / processes of that user and not just that one single terminal session.

#### Remediation

If the currently configured timeout is larger than 15 minutes, edit the file listed in the audit section with `visudo -f <PATH TO FILE>` and modify the entry `timestamp_timeout=` to 15 minutes or less as per your site policy. The value is in minutes. This particular entry may appear on it's own, or on the same line as `env_reset`. See the following two examples:

```
Defaults    env_reset, timestamp_timeout=15
Defaults    timestamp_timeout=15
Defaults    env_reset
```

#### References

1. https://www.sudo.ws/man/1.9.0/sudoers.man.html

2. NIST SP 800-53 Rev. 5: AC-6

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts<br>Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account. | ● | ● | ● |
| v7 | 4.3 Ensure the Use of Dedicated Administrative Accounts<br>Ensure that all users with administrative account access use a dedicated or secondary account for elevated activities. This account should only be used for administrative activities and not internet browsing, email, or similar activities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548 TA0004 M1026

<a id="rec-4-3-7"></a>

### 4.3.7 Ensure access to the su command is restricted (Automated)

*PDF pages 561-562*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `su` command allows a user to run a command or shell as another user. The program has been superseded by `sudo`, which allows for more granular control over privileged access. Normally, the `su` command can be executed by any user. By uncommenting the `pam_wheel.so` statement in `/etc/pam.d/su`, the `su` command will only allow users in a specific groups to execute `su`. This group should be empty to reinforce the use of `sudo` for privileged access.

#### Rationale

Restricting the use of `su` , and using `sudo` in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via `sudo` , whereas `su` can only record that a user executed the `su` program.

#### Audit

Run the following command:

```
# grep -Pi '^\h*auth\h+(?:required|requisite)\h+pam_wheel\.so\h+(?:[^#\n\r]+\h+)?((?!\2)(use_uid\b|group=\H+\b))\h+(?:[^#\n\r]+\h+)?((?!\1)(use_uid\b|group=\H+\b))(\h+.*)?$' /etc/pam.d/su
```

Verify the output matches:

```
auth required pam_wheel.so use_uid group=<group_name>
```

Run the following command and verify that the group specified in `<group_name>` contains no users:

```
# grep <group_name> /etc/group
```

Verify the output does not contain any users in the relevant group:

```
<group_name>:x:<GID>:
```

#### Remediation

Create an empty group that will be specified for use of the `su` command. The group should be named according to site policy. Example:

```
# groupadd sugroup
```

Add the following line to the `/etc/pam.d/su` file, specifying the empty group:

```
auth required pam_wheel.so use_uid group=sugroup
```

#### References

1. NIST SP 800-53 Rev. 5: AC-3. MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.000 TA0005 M1026

## 4.4 Configure PAM

PAM (Pluggable Authentication Modules) is a service that implements modular authentication modules on UNIX systems. PAM is implemented as a set of shared objects that are loaded and executed when a program needs to authenticate a user. Files for PAM are typically located in the `/etc/pam.d` directory. PAM must be carefully configured to secure system authentication. While this section covers some of PAM, please consult other PAM resources to fully understand the configuration capabilities.

**Note:** The usage of `pam-auth-update`:

- As of this writing, the management of PAM via `pam-auth-update` does not offer all the required functionality implemented by the benchmark. As such, the usage of `pam-auth-update` is not recommended at present.

<a id="rec-4-4-1"></a>

### 4.4.1 Ensure password creation requirements are configured (Automated)

*PDF pages 564-567*

> **Derived for automation** (not CIS text): packages install: libpam-pwquality

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `pam_pwquality.so` module checks the strength of passwords. It performs checks such as making sure a password is not a dictionary word, it is a certain length, contains a mix of characters (e.g. alphabet, numeric, other) and more.

The following options are set in the `/etc/security/pwquality.conf` file:

- Password Length:

```
o
```

`minlen = 14` - password must be 14 characters or more

- Password complexity:

```
o
```

`minclass = 4` - The minimum number of required classes of characters for the new password (digits, uppercase, lowercase, others)

OR

```
o
```

`dcredit = -1` - provide at least one digit

```
o
```

`ucredit = -1` - provide at least one uppercase character

```
o
```

`ocredit = -1` - provide at least one special character

```
o
```

`lcredit = -1` - provide at least one lowercase character

#### Rationale

Strong passwords protect systems from being hacked through brute force methods.

#### Audit

Verify password creation requirements conform to organization policy.

**Password length**

Run the following command:

```
# grep '^\s*minlen\s*' /etc/security/pwquality.conf
```

Verify the output matches:

```
minlen = 14
```

**Password complexity**

**Option 1** Run the following command:

```
# grep '^\s*minclass\s*' /etc/security/pwquality.conf
```

Verify the output matches:

```
minclass = 4
```

**Option 2** Run the following command:

```
# grep -E '^\s*[duol]credit\s*' /etc/security/pwquality.conf
```

Verify the output matches:

```
dcredit = -1
ucredit = -1
lcredit = -1
ocredit = -1
```

**pam_pwquality.so enabled**

Run the following command to verify `pam_pwquality.so` is enabled

```
grep -P '^\h*password\h+[^#\n\r]+\h+pam_pwquality\.so\b' /etc/pam.d/common-password
```

Example output:

```
password        requisite                       pam_pwquality.so retry=3
```

#### Remediation

The following setting is a recommend example policy. Alter these values to conform to your own organization's password policies. Run the following command to install the `pam_pwquality` module:

```
# apt install libpam-pwquality
```

Edit the file `/etc/security/pwquality.conf` and add or modify the following line for password length to conform to site policy:

```
minlen = 14
```

Edit the file `/etc/security/pwquality.conf` and add or modify the following line for password complexity to conform to site policy: **Option 1**

```
minclass = 4
```

**Option 2**

```
dcredit = -1
ucredit = -1
ocredit = -1
lcredit = -1
```

Edit the `/etc/pam.d/common-password` file to include `pam_pwquality.so` and to conform to site policy:

```
password requisite pam_pwquality.so retry=3
```

#### References

1. NIST SP 800-53 Rev. 5: IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

Additional module options may be set, recommendation requirements only cover including `try_first_pass` and `minlen` set to 14 or more.

**NOTE:** As of this writing it is not possible to customize the maximum number of retries for the creation of a password within recommended methods. The command `pam-auth-``update` is used to manage certain PAM configurations via profiles, such as `/etc/pam.d/common-password`. Making a manual change to this file will cause `pam-auth-``update` to overwrite it on the next run and is thus against recommendations. Alternatively, `pam_pwquality` (via `/etc/security/pwquality.conf`) fully supports the configuration of the maximum number of retries for a password change with the configuration entry `retry = XXX`. The issue is that the template `/usr/share/pam-``configs/pwquality` contains `retry=3` which will override any retry setting in `/etc/security/pwquality.conf` as PAM entries takes precedence. This template file should not be modified as any package update will overwrite the change. Thus it is not possible, in any recommended way, to modify password retries.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003 TA0006 M1027

<a id="rec-4-4-2"></a>

### 4.4.2 Ensure lockout for failed password attempts is configured (Automated)

*PDF pages 568-570*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Lock out users after n unsuccessful consecutive login attempts. The first sets of changes are made to the PAM configuration files. The second set of changes are applied to the program specific PAM configuration file. The second set of changes must be applied to each program that will lock out users. Check the documentation for each secondary program for instructions on how to configure them to work with PAM.

- deny=`n` - `n` represents the number of failed attempts before the account is locked

- unlock_time=`n` - `n` represents the number of seconds before the account is unlocked

- audit - Will log the user name into the system log if the user is not found.

- silent - Don't print informative messages. Set the lockout number and unlock time in accordance with local site policy.

#### Rationale

Locking out user IDs after `n` unsuccessful consecutive login attempts mitigates brute force password attacks against your systems.

#### Audit

Verify password lockouts are configured. These settings are commonly configured with the `pam_tally2.so` modules found in `/etc/pam.d/common-auth`: Run the following command to verify that `pam_tally2.so` includes `deny=` exists and is set to 5 or less in `/etc/pam.d/common-auth`:

```
# grep 'pam_tally2' /etc/pam.d/common-auth
```

Example output:

```
auth required pam_tally2.so onerr=fail audit silent deny=5 unlock_time=900
```

Run the following command to verify the pam_deny.so module and pam_tally2.so modules are included in `/etc/pam.d/common-account`:

```
# grep -E 'pam_(tally2|deny)\.so' /etc/pam.d/common-account

account requisite                       pam_deny.so
account required                        pam_tally2.so
```

#### Remediation

Edit the `/etc/pam.d/common-auth` file and add the auth line below:

```
auth required pam_tally2.so onerr=fail audit silent deny=5 unlock_time=900
```

Edit the `/etc/pam.d/common-account` file and add the account lines bellow:

```
account     requisite    pam_deny.so
account     required     pam_tally2.so
```

#### References

1. NIST SP 800-53 Rev. 5: AC-1, AC-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v7 | 16.7 Establish Process for Revoking Access<br>Establish and follow an automated process for revoking system access by disabling accounts immediately upon termination or change of responsibilities of an employee or contractor . Disabling these accounts, instead of deleting accounts, allows preservation of audit trails. |  | ● | ● |

#### Additional Information

- Add pam_tally2 to the account section `account required pam_tally2.so` for the counter to reset to 0 when using sudo

- Use of the "audit" keyword may log credentials in the case of user error during authentication. This risk should be evaluated in the context of the site policies of your organization.

- If a user has been locked out because they have reached the maximum consecutive failure count defined by `deny=` in the `pam_tally2.so` module, the user can be unlocked by issuing the command `/sbin/pam_tally2 -u <username> --``reset`. This command sets the failed count to 0, effectively unlocking the user.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1110, T1110.001, T1110.003 TA0006 M1027

<a id="rec-4-4-3"></a>

### 4.4.3 Ensure password reuse is limited (Automated)

*PDF pages 571-572*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `/etc/security/opasswd` file stores the users' old passwords and can be checked to ensure that users are not recycling recent passwords.

#### Rationale

Forcing users not to reuse their past 5 passwords make it less likely that an attacker will be able to guess the password.

#### Audit

Run the following command to verify the following in `/etc/pam.d/common-password`:

- The `pam_unix.so` line includes `use_authtok`

- The `pam_pwhistory.so` line includes `remember=` and a value no less than `5`

- The `pam_pwhistory.so` line occurs before the `pam_unix.so` line

```
# grep -P -- '^\h*password\h+([^#\n\r]+\h+)?(pam_pwhistory\.so|pam_unix\.so)\b' /etc/pam.d/common-password

password     required                         pam_pwhistory.so   remember=5
password     [success=1 default=ignore]       pam_unix.so        obscure sha512  use_authtok
```

#### Remediation

**NOTE:** Pay special attention to the configuration. Incorrect configuration can cause system lock outs or unexpected behavior. This is example configuration. You configuration may differ based on previous changes to the files. Edit the `/etc/pam.d/common-password` file to include:

- 

```
password required pam_pwhistory.so remember=5
```

- `use_authtok` on the `pam_unix.so` line

Example:

```
password     required       pam_pwhistory.so   remember=5
password     [success=1 default=ignore]       pam_unix.so        obscure sha512  use_authtok
```

#### References

1. https://manpages.ubuntu.com/manpages/focal/man8/pam_pwhistory.8.html

2. https://bugs.launchpad.net/ubuntu/+source/pam/+bug/1989731

3. NIST SP 800-53 Rev. 5: AC-2, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

Changes only apply to accounts configured on the local system.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.004 TA0005 M1028

<a id="rec-4-4-4"></a>

### 4.4.4 Ensure strong password hashing algorithm is configured (Automated)

*PDF pages 573-575*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Hash functions behave as one-way functions by using mathematical operations that are extremely difficult and cumbersome to revert

When a user is created, the password is run through a one-way hashing algorithm before being stored. When the user logs in, the password sent is run through the same one-way hashing algorithm and compared to the hash connected with the provided username. If the hashed password and the stored hash match, the login is valid.

#### Rationale

The `SHA512` hashing algorithm provides stronger hashing than previous available algorithms like `MD5`, thus providing additional protection to the system by increasing the level of effort for an attacker to successfully determine passwords.

#### Audit

Run the following command to verify that `pam_unix.so` includes `sha512` in `/etc/pam.d/common-password`:

```
# grep -Pi -- '^\h*password\h+[^#\n\r]+\h+pam_unix.so([^#\n\r]+\h+)?(sha512|yescrypt)\b' /etc/pam.d/common-password
```

Example Output

```
password   [success=1 default=ignore]   pam_unix.so obscure sha512 use_authtok
```

Run the following command to verify that `ENCRYPT_METHOD` is set to `SHA512` in `/etc/login.defs`:

```
# grep -Pi -- '^\h*ENCRYPT_METHOD\h+"?(sha512|yescrypt)\b' /etc/login.defs
```

Verify the output matches:

```
ENCRYPT_METHOD SHA512
```

#### Remediation

**Note:**

- Pay special attention to the configuration. Incorrect configuration can cause system lock outs.

- This is an example configuration. Your configuration may differ based on previous changes to the files.

- The encryption method on the password success line for `pam_unix.so` and the `ENCRYPT_METHOD` line in `/etc/login.defs` should match.

Edit the `/etc/pam.d/common-password` file and ensure that `sha512` is included and the `pam_unix.so` success line: Example:

```
password   [success=1 default=ignore]   pam_unix.so obscure sha512 use_authtok
```

Edit `/etc/login.defs` and ensure that `ENCRYPT_METHOD` is set to `SHA512`.

```
ENCRYPT_METHOD SHA512
```

#### Default Value

sha512

#### References

1. NIST SP 800-53 Rev. 5: IA-5, SC-28

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### Additional Information

Additional module options may be set, recommendation only covers those listed here.

`yescrypt` has been included in the audit commands. This hashing algorithm is not currently supported, but it will be acceptable as an alternative to `sha512` if future updates enable its support.

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1110, T1110.002 TA0006 M1041

<a id="rec-4-4-5"></a>

### 4.4.5 Ensure all current passwords uses the configured hashing algorithm (Manual)

*PDF pages 576-577*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

Currently used passwords with out of date hashing algorithms may pose a security risk to the system.

#### Rationale

In use passwords should always match the configured hashing algorithm for the system.

#### Impact

If the administrator forces a password change, this could cause a large spike in CPU usage if a large number of users change their password during the same time.

#### Audit

Run the following script to get a list of users that are not using the currently configured hashing algorithm:

```
#!/usr/bin/env bash

{
   declare -A HASH_MAP=( ["y"]="yescrypt" ["1"]="md5" ["2"]="blowfish" ["5"]="SHA256" ["6"]="SHA512" ["g"]="gost-yescrypt" )

   CONFIGURED_HASH=$(sed -n "s/^\s*ENCRYPT_METHOD\s*\(.*\)\s*$/\1/p" /etc/login.defs)

   for MY_USER in $(sed -n "s/^\(.*\):\\$.*/\1/p" /etc/shadow)
   do
     CURRENT_HASH=$(sed -n "s/${MY_USER}:\\$\(.\).*/\1/p" /etc/shadow)
     if [[ "${HASH_MAP["${CURRENT_HASH}"]^^}" != "${CONFIGURED_HASH^^}" ]]; then
        echo "The password for '${MY_USER}' is using '${HASH_MAP["${CURRENT_HASH}"]}' instead of the configured '${CONFIGURED_HASH}'."
     fi
   done
}
```

Nothing should be returned Any system accounts that need to be expired should be carefully done separately by the system administrator to prevent any potential problems.

#### Remediation

If the administrator wish to force an immediate change on all users as per the output of the audit, execute:

```
#!/usr/bin/env bash

{
   UID_MIN=$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)
   awk -F: -v UID_MIN="${UID_MIN}" '( $3 >= UID_MIN && $1 != "nfsnobody" ) { print $1 }' /etc/passwd | xargs -n 1 chage -d 0
}
```

**NOTE:** This could cause significant temporary CPU load on the system if a large number of users reset their passwords at the same time.

#### References

1. NIST SP 800-53 Rev. 5: IA-5, SC-28

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.11 Encrypt Sensitive Data at Rest<br>Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data. |  | ● | ● |
| v7 | 16.4 Encrypt or Hash all Authentication Credentials<br>Encrypt or hash with a salt all authentication credentials when stored. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1003, T1003.008, T1110, T1110.002 TA0006 M1041

## 4.5 User Accounts and Environment

This section provides guidance on setting up secure defaults for system and user accounts and their environment.

## 4.5.1 Set Shadow Password Suite Parameters

While a majority of the password control parameters have been moved to PAM, some parameters are still available through the shadow password suite. Any changes made to `/etc/login.defs` will only be applied if the `usermod` command is used. If user IDs are added a different way, use the `chage` command to effect changes to individual user IDs.

<a id="rec-4-5-1-1"></a>

### 4.5.1.1 Ensure minimum days between password changes is configured (Automated)

*PDF pages 580-581*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_MIN_DAYS` parameter in `/etc/login.defs` allows an administrator to prevent users from changing their password until a minimum number of days have passed since the last time the user changed their password. It is recommended that `PASS_MIN_DAYS` parameter be set to 1 or more days.

#### Rationale

By restricting the frequency of password changes, an administrator can prevent users from repeatedly changing their password in an attempt to circumvent password reuse controls.

#### Audit

Run the following command and verify `PASS_MIN_DAYS` conforms to site policy (no less than 1 day):

```
# grep PASS_MIN_DAYS /etc/login.defs

PASS_MIN_DAYS 1
```

Run the following command and Review list of users and PAS_MIN_DAYS to Verify that all users' PAS_MIN_DAYS conforms to site policy (no less than 1 day):

```
# awk -F : '(/^[^:]+:[^!*]/ && $4 < 1){print $1 " " $4}' /etc/shadow

No <user>:<PASS_MIN_DAYS> should be returned
```

#### Remediation

Set the `PASS_MIN_DAYS` parameter to 1 in `/etc/login.defs`:

```
PASS_MIN_DAYS 1
```

Modify user parameters for all users with a password set to match:

```
# chage --mindays 1 <user>
```

#### Default Value

PASS_MIN_DAYS 0

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003, T1110.004 TA0006 M1027

<a id="rec-4-5-1-2"></a>

### 4.5.1.2 Ensure password expiration is 365 days or less (Automated)

*PDF pages 582-583*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_MAX_DAYS` parameter in `/etc/login.defs` allows an administrator to force passwords to expire once they reach a defined age.

#### Rationale

The window of opportunity for an attacker to leverage compromised credentials or successfully compromise credentials via an online brute force attack is limited by the age of the password. Therefore, reducing the maximum age of a password also reduces an attacker's window of opportunity. It is recommended that the `PASS_MAX_DAYS` parameter does not exceed `365` days and is greater than the value of `PASS_MIN_DAYS`.

#### Audit

Run the following command and verify `PASS_MAX_DAYS` conforms to site policy, does not exceed 365 days, and is greater than `PASS_MIN_DAYS`:

```
# grep PASS_MAX_DAYS /etc/login.defs

PASS_MAX_DAYS 365
```

Run the following command and Review list of users and `PASS_MAX_DAYS` to verify that all users' `PASS_MAX_DAYS` conforms to site policy, does not exceed 365 days, and is no less than `PASS_MIN_DAYS`

```
# awk -F: '(/^[^:]+:[^!*]/ && ($5>365 || $5~/([0-1]|-1|\s*)/)){print $1 " " $5}' /etc/shadow

No <user>:<PASS_MAX_DAYS> should be returned
```

#### Remediation

Set the `PASS_MAX_DAYS` parameter to conform to site policy in `/etc/login.defs` :

```
PASS_MAX_DAYS 365
```

Modify user parameters for all users with a password set to match:

```
# chage --maxdays 365 <user>
```

#### Default Value

PASS_MAX_DAYS 99999

#### References

1. https://www.cisecurity.org/white-papers/cis-password-policy-guide/

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

A value of -1 will disable password expiration

The password expiration **must be greater than the minimum days between** **password changes** or users will be unable to change their password

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003, T1110.004 TA0006 M1027

<a id="rec-4-5-1-3"></a>

### 4.5.1.3 Ensure password expiration warning days is 7 or more (Automated)

*PDF pages 584-585*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `PASS_WARN_AGE` parameter in `/etc/login.defs` allows an administrator to notify users that their password will expire in a defined number of days. It is recommended that the `PASS_WARN_AGE` parameter be set to 7 or more days.

#### Rationale

Providing an advance warning that a password will be expiring gives users time to think of a secure password. Users caught unaware may choose a simple password or write it down where it may be discovered.

#### Audit

Run the following command and verify `PASS_WARN_AGE` conforms to site policy (No less than 7 days):

```
# grep PASS_WARN_AGE /etc/login.defs

PASS_WARN_AGE 7
```

Verify all users with a password have their number of days of warning before password expires set to 7 or more: Run the following command and Review list of users and `PASS_WARN_AGE` to verify that all users' `PASS_WARN_AGE` conforms to site policy (No less than 7 days):

```
# awk -F: '(/^[^:]+:[^!*]/ && $6<7){print $1 " " $6}' /etc/shadow

No <user>:<PASS_WARN_AGE> should be returned
```

#### Remediation

Set the `PASS_WARN_AGE` parameter to 7 in `/etc/login.defs`:

```
PASS_WARN_AGE 7
```

Modify user parameters for all users with a password set to match:

```
# chage --warndays 7 <user>
```

#### Default Value

PASS_WARN_AGE 7

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003, T1110.004 TA0006 M1027

<a id="rec-4-5-1-4"></a>

### 4.5.1.4 Ensure inactive password lock is 30 days or less (Automated)

*PDF pages 586-587*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

User accounts that have been inactive for over a given period of time can be automatically disabled. It is recommended that accounts that are inactive for 30 days after password expiration be disabled.

#### Rationale

Inactive accounts pose a threat to system security since the users are not logging in to notice failed login attempts or other anomalies.

#### Audit

Run the following command and verify `INACTIVE` conforms to site policy (no more than 30 days):

```
# useradd -D | grep INACTIVE

INACTIVE=30
```

Verify all users with a password have Password inactive no more than 30 days after password expires: Run the following command and Review list of users and INACTIVE to verify that all users' INACTIVE conforms to site policy (no more than 30 days):

```
# awk -F: '(/^[^:]+:[^!*]/ && ($7~/(\s*|-1)/ || $7>30)){print $1 " " $7}' /etc/shadow

No <user>:<INACTIVE> should be returned
```

#### Remediation

Run the following command to set the default password inactivity period to 30 days:

```
# useradd -D -f 30
```

Modify user parameters for all users with a password set to match:

```
# chage --inactive 30 <user>
```

#### Default Value

INACTIVE=-1

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### Additional Information

A value of -1 would disable this setting

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.002, T1078.003 TA0001 M1027

<a id="rec-4-5-1-5"></a>

### 4.5.1.5 Ensure all users last password change date is in the past (Automated)

*PDF pages 588-589*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

All users should have a password change date in the past.

#### Rationale

If a users recorded password change date is in the future then they could bypass any set password expiration.

#### Audit

Run the following script to verify all users last password change was in the past:

```
#!/usr/bin/env bash

{
   l_output2=""
   while read -r l_user; do
      l_change="$(chage --list $l_user | awk -F: '($1 ~ /^\s*Last\s+password\s+change/ && $2 !~ /never/){print $2}' | xargs)"
      if [[ "$(date -d "$l_change" +%s)" -gt "$(date +%s)" ]]; then
         l_output2="$l_output2\n  - User: \"$l_user\" last password change is in the future \"$l_change\""
      fi
   done < <(awk -F: '($2 ~ /^[^*!xX\n\r][^\n\r]+/){print $1}' /etc/shadow)
   if [ -z "$l_output2" ]; then # If l_output2 is empty, we pass
      echo -e "\n- Audit Result:\n  ** PASS **\n - All user password changes are in the past \n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :$l_output2\n"
   fi
}
```

#### Remediation

Investigate any users with a password change date in the future and correct them. Locking the account, expiring the password, or resetting the password manually may be appropriate.

#### References

1. NIST SP 800-53 Rev. 5: IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003, T1110.004 TA0006 M1027

<a id="rec-4-5-1-6"></a>

### 4.5.1.6 Ensure the number of changed characters in a new password is configured (Automated)

*PDF pages 590-591*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `pwquality difok` option sets the number of characters in a password that must not be present in the old password.

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Run the following command to verify that the `difok` option in `/etc/security/pwquality.conf` is set to `2` or more:

```
# grep -P '^\h*difok\h*=\h*([2-9]|[1-9][0-9]+)\b' /etc/security/pwquality.conf

difok = 2
```

#### Remediation

Edit or add the following line in `/etc/security/pwquality.conf` to a value of `2` or more:

```
difok = 2
```

#### Default Value

difok = 1

#### References

1. NIST SP 800-53 Rev. 5: IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1110 TA0001, TA0006 M1027

<a id="rec-4-5-1-7"></a>

### 4.5.1.7 Ensure password dictionary check is enabled (Automated)

*PDF pages 592-593*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `pwquality dictcheck` option sets whether to check for the words from the `cracklib` dictionary.

#### Rationale

If the operating system allows the user to select passwords based on dictionary words, this increases the chances of password compromise by increasing the opportunity for successful guesses, and brute-force attacks.

#### Audit

Run the following command to verify that the `dictcheck` option in `/etc/security/pwquality.conf` is not set to `0`:

```
# grep -Pi -- '^\h*dictcheck\h*=\h*0\b' /etc/security/pwquality.conf

Nothing should be returned
```

#### Remediation

Edit or add the following line in `/etc/security/pwquality.conf` to a value of `1`:

```
dictcheck = 1
```

#### Default Value

dictcheck = 1

#### References

1. NIST SP 800-53 Rev. 5: IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1110 TA0001, TA0006 M1027

<a id="rec-4-5-2"></a>

### 4.5.2 Ensure system accounts are secured (Automated)

*PDF pages 594-597*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

There are a number of accounts provided with most distributions that are used to manage applications and are not intended to provide an interactive shell.

#### Rationale

It is important to make sure that accounts that are not being used by regular users are prevented from being used to provide an interactive shell. By default, most distributions set the password field for these accounts to an invalid string, but it is also recommended that the shell field in the password file be set to the `nologin` shell. This prevents the account from potentially being used to run any commands.

#### Audit

Run the following script to verify all local system accounts:

- Do not have a valid login shell

- Are locked

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   a_users=(); a_ulock=() # initialize arrays
   while read -r l_user; do # Populate array with system accounts that have a valid login shell
      a_users+=("$l_user")
   done < <(awk -v pat="$l_valid_shells" -F: '($1!~/(root|sync|shutdown|halt|^\+)/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $(NF) ~ pat) { print $1 }' /etc/passwd)
   while read -r l_ulock; do # Populate array with system accounts that aren't locked
      a_ulock+=("$l_ulock")
   done < <(awk -v pat="$l_valid_shells" -F: '($1!~/(root|^\+)/ && $2!~/LK?/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $(NF) ~ pat) { print $1 }' /etc/passwd)
   if ! (( ${#a_users[@]} > 0 )); then
      l_output="$l_output\n  - local system accounts login is disabled"
   else
      l_output2="$l_output2\n  - There are \"$(printf '%s' "${#a_users[@]}")\" system accounts with login enabled\n   - List of accounts:\n$(printf '%s\n' "${a_users[@]:0:$l_limit}")\n   - end of list\n"
   fi
   if ! (( ${#a_ulock[@]} > 0 )); then
      l_output="$l_output\n  - local system accounts are locked"
   else
      l_output2="$l_output2\n  - There are \"$(printf '%s' "${#a_ulock[@]}")\" system accounts that are not locked\n   - List of accounts:\n$(printf '%s\n' "${a_ulock[@]:0:$l_limit}")\n   - end of list\n"
   fi
   unset a_users; unset a_ulock # Remove arrays
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2"
      [ -n "$l_output" ] && echo -e "- * Correctly configured * :\n$l_output\n"
   fi
}
```

**Note:**

- The `root`, `sync`, `shutdown`, and `halt` users are exempted from requiring a non-login shell

- `root` is exempt from being locked

#### Remediation

Set the shell for any accounts returned by the audit to nologin:

```
# usermod -s $(which nologin) <user>
```

Lock any non root accounts returned by the audit:

```
# usermod -L <user>
```

The following script will:

- Set the shell for any accounts returned by the audit to nologin

- Lock any non root system accounts returned by the audit:

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   l_valid_shells="^($( awk -F\/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\\\/,g;p}' | paste -s -d '|' - ))$"
   a_users=(); a_ulock=() # initialize arrays
   while read -r l_user; do # change system accounts that have a valid login shell to nolog shell
      echo -e " - System account \"$l_user\" has a valid logon shell, changing shell to \"$(which nologin)\""
      usermod -s "$(which nologin)" "$l_user"
   done < <(awk -v pat="$l_valid_shells" -F: '($1!~/(root|sync|shutdown|halt|^\+)/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $(NF) ~ pat) { print $1 }' /etc/passwd)
   while read -r l_ulock; do # Lock system accounts that aren't locked
      echo -e " - System account \"$l_ulock\" is not locked, locking account"
      usermod -L "$l_ulock"
   done < <(awk -v pat="$l_valid_shells" -F: '($1!~/(root|^\+)/ && $2!~/LK?/ && $3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' && $(NF) ~ pat) { print $1 }' /etc/passwd)
}
```

#### References

1. NIST SP 800-53 Rev. 5: AC-2. AC-3, AC-5, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1026

<a id="rec-4-5-3"></a>

### 4.5.3 Ensure default group for the root account is GID 0 (Automated)

*PDF pages 598-599*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The usermod command can be used to specify which group the root user belongs to. This affects permissions of files that are created by the root user.

#### Rationale

Using GID 0 for the `root` account helps prevent `root` -owned files from accidentally becoming accessible to non-privileged users.

#### Audit

Run the following command and verify the result is `0` :

```
# grep "^root:" /etc/passwd | cut -f4 -d:
0
```

#### Remediation

Run the following command to set the `root` user default group to GID `0` :

```
# usermod -g 0 root
```

#### References

1. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1548, T1548.000 TA0005 M1026

<a id="rec-4-5-4"></a>

### 4.5.4 Ensure default user umask is 027 or more restrictive (Automated)

*PDF pages 600-604*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The user file-creation mode mask (`umask`) is use to determine the file permission for newly created directories and files. In Linux, the default permissions for any newly created directory is 0777 (rwxrwxrwx), and for any newly created file it is 0666 (rw-rw-rw-). The `umask` modifies the default Linux permissions by restricting (masking) these permissions. The `umask` is not simply subtracted, but is processed bitwise. Bits set in the `umask` are cleared in the resulting file mode.

`umask` can be set with either `octal` or `Symbolic` values

- `Octal` (Numeric) Value - Represented by either three or four digits. ie `umask 0027` or `umask 027`. If a four digit umask is used, the first digit is ignored. The remaining three digits effect the resulting permissions for user, group, and world/other respectively.

- `Symbolic` Value - Represented by a comma separated list for User `u`, group `g`, and world/other `o`. The permissions listed are not masked by `umask`. ie a `umask` set by `umask u=rwx,g=rx,o=` is the `Symbolic` equivalent of the `Octal umask 027`. This `umask` would set a newly created directory with file mode `drwxr-x---` and a newly created file with file mode `rw-r-----`.

Setting the default `umask`:

- `pam_umask` module: `o` will set the umask according to the system default in `/etc/login.defs` and user settings, solving the problem of different `umask` settings with different shells, display managers, remote sessions etc.

```
o
```

`umask=<mask>` value in the `/etc/login.defs` file is interpreted as Octal `o` Setting `USERGROUPS_ENAB` to `yes` in `/etc/login.defs` (default):

- will enable setting of the umask group bits to be the same as owner bits. (examples: 022 -> 002, 077 -> 007) for non-root users, if the uid is the same as gid, and username is the same as the primary group name

- userdel will remove the user's group if it contains no more members, and useradd will create by default a group with the name of the user

- `System Wide Shell Configuration File`:

```
o
```

`/etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. is only executed for interactive `login` shells, or shells executed with the --login parameter

```
o
```

`/etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables.

```
o
```

`/etc/bash.bashrc` - System wide version of `.bashrc`. `etc/bashrc` also invokes `/etc/profile.d/*.sh` if `non-login` shell, but redirects output to `/dev/null` if `non-interactive.` Is only executed for `interactive` shells or if `BASH_ENV` is set to `/etc/bash.bashrc`

User Shell Configuration Files:

- `~/.profile` - Is executed to configure your shell before the initial command prompt. Is only read by login shells.

- `~/.bashrc` - Is executed for interactive shells. only read by a shell that's both interactive and non-login

#### Rationale

Setting a very secure default value for `umask` ensures that users make a conscious choice about their file permissions. A default `umask` setting of `077` causes files and directories created by users to not be readable by any other user on the system. A `umask` of `027` would make files and directories readable by users in the same Unix group, while a `umask` of `022` would make files readable by every user on the system.

#### Impact

Setting `USERGROUPS_ENAB no` in `/etc/login.defs` may change the expected behavior of `useradd` and `userdel`.

Setting `USERGROUPS_ENAB yes` in `/etc/login.defs`

- `userdel` will remove the user's group if it contains no more members

- `useradd` will create by default a group with the name of the user.

#### Audit

Run the following to verify:

- A default user umask is set to enforce a newly created directories's permissions to be 750 (drwxr-x---), and a newly created file's permissions be 640 (rw-r-----), or more restrictive

- No less restrictive System Wide `umask` is set

Run the following script to verify that a default user umask is set enforcing a newly created directories's permissions to be 750 (drwxr-x---), and a newly created file's permissions be 640 (rw-r-----), or more restrictive:

```
#!/bin/bash

passing=""
grep -Eiq '^\s*UMASK\s+(0[0-7][2-7]7|[0-7][2-7]7)\b' /etc/login.defs && grep -Eqi '^\s*USERGROUPS_ENAB\s*"?no"?\b' /etc/login.defs && grep -Eq '^\s*session\s+(optional|requisite|required)\s+pam_umask\.so\b' /etc/pam.d/common-session && passing=true
grep -REiq '^\s*UMASK\s+\s*(0[0-7][2-7]7|[0-7][2-7]7|u=(r?|w?|x?)(r?|w?|x?)(r?|w?|x?),g=(r?x?|x?r?),o=)\b' /etc/profile* /etc/bash.bashrc* && passing=true
[ "$passing" = true ] && echo "Default user umask is set"
```

Verify output is: "Default user umask is set" Run the following to verify that no less restrictive system wide umask is set:

```
# grep -RPi '(^|^[^#]*)\s*umask\s+([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b|[0-7][01][0-7]\b|[0-7][0-7][0-6]\b|(u=[rwx]{0,3},)?(g=[rwx]{0,3},)?o=[rwx]+\b|(u=[rwx]{1,3},)?g=[^rx]{1,3}(,o=[rwx]{0,3})?\b)' /etc/login.defs /etc/profile* /etc/bash.bashrc*

No file should be returned
```

#### Remediation

Run the following command and remove or modify the `umask` of any returned files:

```
# grep -RPi '(^|^[^#]*)\s*umask\s+([0-7][0-7][01][0-7]\b|[0-7][0-7][0-7][0-6]\b|[0-7][01][0-7]\b|[0-7][0-7][0-6]\b|(u=[rwx]{0,3},)?(g=[rwx]{0,3},)?o=[rwx]+\b|(u=[rwx]{1,3},)?g=[^rx]{1,3}(,o=[rwx]{0,3})?\b)' /etc/login.defs /etc/profile* /etc/bash.bashrc*
```

Follow **one** of the following methods to set the default user umask: Edit `/etc/login.defs` and edit the `UMASK` and `USERGROUPS_ENAB` lines as follows:

```
UMASK 027

USERGROUPS_ENAB no
```

Edit `/etc/pam.d/common-session` and add or edit the following:

```
session optional                        pam_umask.so
```

**OR** Configure umask in one of the following files:

- A file in the `/etc/profile.d/` directory ending in .sh

- 

```
/etc/profile
```

- 

```
/etc/bash.bashrc
```

Example: `/etc/profile.d/set_umask.sh`

```
umask 027
```

**Note:** this method only applies to bash and shell. If other shells are supported on the system, it is recommended that their configuration files also are checked.

#### Default Value

UMASK 022

#### References

1. pam_umask(8)

2. NIST SP 800-53 Rev. 5: AC-3, MP-2

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 3.3 Configure Data Access Control Lists<br>Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications. | ● | ● | ● |
| v7 | 14.6 Protect Information through Access Control Lists<br>Protect all information stored on systems with file system, network share, claims, application, or database specific access control lists. These controls will enforce the principle that only authorized individuals should have access to the information based on their need to access the information as a part of their responsibilities. | ● | ● | ● |

#### Additional Information

- Other methods of setting a default user `umask` exist

- If other methods are in use in your environment they should be audited

- The default user `umask` can be overridden with a user specific `umask`

- The user creating the directories or files has the discretion of changing the permissions: `o` Using the `chmod` command `o` Setting a different default `umask` by adding the `umask` command into a `User` `Shell Configuration File`, (`.bashrc`), in their home directory `o` Manually changing the umask for the duration of a login session by running the `umask` command

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1565, T1565.001 TA0007 M1022

<a id="rec-4-5-5"></a>

### 4.5.5 Ensure default user shell timeout is configured (Automated)

*PDF pages 605-608*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

`TMOUT` is an environmental setting that determines the timeout of a shell in seconds.

- TMOUT=n - Sets the shell timeout to n seconds. A setting of `TMOUT=0` disables timeout.

- readonly TMOUT- Sets the TMOUT environmental variable as readonly, preventing unwanted modification during run-time.

- export TMOUT - exports the TMOUT variable

```
System Wide Shell Configuration Files:
```

- `/etc/profile` - used to set system wide environmental variables on users shells. The variables are sometimes the same ones that are in the `.bash_profile`, however this file is used to set an initial PATH or PS1 for all shell users of the system. **Is only executed for interactive login shells, or shells executed with** **the --login parameter.**

- `/etc/profile.d` - `/etc/profile` will execute the scripts within `/etc/profile.d/*.sh`. It is recommended to place your configuration in a shell script within `/etc/profile.d` to set your own system wide environmental variables.

- `/etc/bash.bashrc` - System wide version of `bash.bashrc`. `etc/bash.bashrc` also invokes `/etc/profile.d/*.sh` if non-login shell, but redirects output to `/dev/null` if non-interactive. **Is only executed for interactive shells or if** `BASH_ENV` **is set** **to** `/etc/bash.bashrc`**.**

#### Rationale

Setting a timeout value reduces the window of opportunity for unauthorized user access to another user's shell session that has been left unattended. It also ends the inactive session and releases the resources associated with that session.

#### Audit

Run the following script to verify `TMOUT` is configured:

- as multiple lines, or a single line

- once, and only once

- in **one and only one** of the following locations: `o` A file in the `/etc/profile.d/` directory ending in `.sh`

```
o
   /etc/profile
o
   /etc/bash.bashrc
```

- Follows local site policy: `o` Not to exceed `900` `o` Not equal to `0`

- to be readonly

- to be exported

```
#!/usr/bin/env bash

{
   l_output="" l_output2=""
   l_tmv_max="900"
   l_searchloc="/etc/bashrc /etc/bash.bashrc /etc/profile /etc/profile.d/*.sh"
   a_tmofile=()
   while read -r l_file; do
      [ -e "$l_file" ] && a_tmofile+=("$(readlink -f $l_file)")
   done < <(grep -PRils '^\h*([^#\n\r]+\h+)?TMOUT=\d+\b' $l_searchloc)
   if ! (( ${#a_tmofile[@]} > 0 )); then
      l_output2="$l_output2\n - TMOUT is not set"
   elif (( ${#a_tmofile[@]} > 1 )); then
      l_output2="$l_output2\n - TMOUT is set in multiple locations.\n  - List of files where TMOUT is set:\n$(printf '%s\n' "${a_tmofile[@]}")\n  - end of list\n"
   else
      for l_file in ${a_tmofile[@]}; do
         if (( "$(grep -Pci '^\h*([^#\n\r]+\h+)?TMOUT=\d+' "$l_file")" > 1 )); then
            l_output2="$l_output2\n - TMOUT is set multiple times in \"$l_file\""
         else
            l_tmv="$(grep -Pi '^\h*([^#\n\r]+\h+)?TMOUT=\d+' "$l_file" | grep -Po '\d+')"
            if (( "$l_tmv" > "$l_tmv_max" )); then
               l_output2="$l_output\n - TMOUT is \"$l_tmv\" in \"$l_file\"\n  - Should be \"$l_tmv_max\" or less and not \"0\""
            else
               l_output="$l_output\n- TMOUT is correctly set to \"$l_tmv\" in \"$l_file\""
               if grep -Piq '^\h*([^#\n\r]+\h+)?readonly\h+TMOUT\b' "$l_file"; then
                  l_output="$l_output\n- TMOUT is correctly set to \"readonly\" in \"$l_file\""
               else
                  l_output2="$l_output2\n- TMOUT is not set to \"readonly\""
               fi
               if grep -Piq '^(\h*|\h*[^#\n\r]+\h*;\h*)export\h+TMOUT\b' "$l_file"; then
                  l_output="$l_output\n- TMOUT is correctly set to \"export\" in \"$l_file\""
               else
                  l_output2="$l_output2\n- TMOUT is not set to \"export\""
               fi
            fi
         fi
      done
   fi
   unset a_tmofile # Remove array
   if [ -z "$l_output2" ]; then
      echo -e "\n- Audit Result:\n  ** PASS **\n - * Correctly configured * :\n$l_output\n"
   else
      echo -e "\n- Audit Result:\n  ** FAIL **\n - * Reasons for audit failure * :\n$l_output2"
      [ -n "$l_output" ] && echo -e "- * Correctly configured * :\n$l_output\n"
   fi
}
```

#### Remediation

Review `/etc/bash.bashrc`, `/etc/profile`, and all files ending in `*.sh` in the `/etc/profile.d/` directory and remove or edit all `TMOUT=_n_` entries to follow local site policy. `TMOUT` should:

- Be configured once, as multiple lines, or a single line, in **one and only one** of the following locations: `o` A file in the `/etc/profile.d/` directory ending in `.sh`

```
o
   /etc/profile
o
   /etc/bash.bashrc
```

- Not exceed `900`

- Not be equal to `0`

Multiple line example:

```
TMOUT=900
readonly TMOUT
export TMOUT
```

Single line example:

```
readonly TMOUT=900 ; export TMOUT
```

#### References

1. NIST SP 800-53 Rev. 5: AC-11

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 4.3 Configure Automatic Session Locking on Enterprise Assets<br>Configure automatic session locking on enterprise assets after a defined period of inactivity. For general purpose operating systems, the period must not exceed | ● | ● | ● |
| v8 | 15 minutes. For mobile end-user devices, the period must not exceed 2 minutes. |  |  |  |
| v7 | 16.11 Lock Workstation Sessions After Inactivity<br>Automatically lock workstation sessions after a standard period of inactivity. | ● | ● | ● |

#### Additional Information

The audit and remediation in this recommendation apply to bash and shell. If other shells are supported on the system, it is recommended that their configuration files are also checked

Other methods of setting a timeout exist not covered here

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.002, T1078.003 TA0005 M1026

<a id="rec-4-5-6"></a>

### 4.5.6 Ensure nologin is not listed in /etc/shells (Automated)

*PDF pages 609-610*

#### Profile Applicability

- Level 2 - Server

- Level 2 - Workstation

#### Description

`/etc/shells` is a text file which contains the full pathnames of valid login shells. This file is consulted by `chsh` and available to be queried by other programs.

Be aware that there are programs which consult this file to find out if a user is a normal user; for example, FTP daemons traditionally disallow access to users with shells not included in this file.

#### Rationale

A user can use `chsh` to change their configured shell.

If a user has a shell configured that isn't in in `/etc/shells`, then the system assumes that they're somehow restricted. In the case of `chsh` it means that the user cannot change that value.

Other programs might query that list and apply similar restrictions.

By putting `nologin` in `/etc/shells`, any user that has `nologin` as its shell is considered a full, unrestricted user. This is not the expected behavior for `nologin`.

#### Audit

Run the following command to verify that `nologin` is not listed in the `/etc/shells` file:

```
# grep '/nologin\b' /etc/shells
```

Nothing should be returned

#### Remediation

Edit `/etc/shells` and remove any lines that include `nologin`

#### References

1. shells(5)

2. NIST SP 800-53 Rev. 5: CM-1, CM-2, CM-6, CM-7, IA-5

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1078.001, T1078.003 TA0005 M1026

<a id="rec-4-5-7"></a>

### 4.5.7 Ensure maximum number of same consecutive characters in a password is configured (Automated)

*PDF pages 611-612*

#### Profile Applicability

- Level 1 - Server

- Level 1 - Workstation

#### Description

The `pwquality maxrepeat` option sets the maximum number of allowed same consecutive characters in a new password.

#### Rationale

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determines how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

#### Audit

Run the following command to verify that the `maxrepeat` option in `/etc/security/pwquality.conf` is set to `3` or less, and not `0`:

```
# grep -Pi '^\h*maxrepeat\h*=\h*[1-3]\b' /etc/security/pwquality.conf

maxrepeat = 3
```

**Note:** The check is disabled if the value is 0

#### Remediation

Edit or add the following line in `/etc/security/pwquality.conf` to a value of `3` or less and not `0`:

```
maxrepeat = 3
```

#### Default Value

maxrepeat = 0

#### References

1. NIST SP 800-53 Rev. 5: IA-5

#### CIS Controls

| Version | Control | IG1 | IG2 | IG3 |
|---|---|---|---|---|
| v8 | 5.2 Use Unique Passwords<br>Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA. | ● | ● | ● |
| v7 | 4.4 Use Unique Passwords<br>Where multi-factor authentication is not supported (such as local administrator, root, or service accounts), accounts will use passwords that are unique to that system. |  | ● | ● |

#### MITRE ATT&CK Mappings

**Techniques / Sub-****techniques** **Tactics** **Mitigations**

T1078, T1110 TA0001, TA0006 M1027
