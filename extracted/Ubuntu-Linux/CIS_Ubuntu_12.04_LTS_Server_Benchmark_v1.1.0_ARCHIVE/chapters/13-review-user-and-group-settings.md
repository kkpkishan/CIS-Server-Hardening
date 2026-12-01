# CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0

[Back to index](../README.md)

## 13 Review User and Group Settings

This section provides guidance on securing aspects of the users and groups.

<a id="rec-13-1"></a>

### 13.1 Ensure Password Fields are Not Empty (Scored)

*PDF pages 136-136*

#### Profile Applicability

Level 1

#### Description

An account with an empty password field means that anybody may log in as that user without providing a password.

#### Rationale

All accounts must have passwords or be locked to prevent the account from being used by an unauthorized user.

#### Audit

Run the following command and verify that no output is returned:

```
# /bin/cat /etc/shadow | /usr/bin/awk -F: '($2 == "" ) { print $1 " does not have a password "}'
```

#### Remediation

If any accounts in the `/etc/shadow` file do not have a password, run the following command to lock the account until it can be determined why it does not have a password:

```
# /usr/bin/passwd -l <username>
```

Also, check to see if the account is logged in and investigate what it is being used for to determine if it needs to be forced off.

<a id="rec-13-2"></a>

### 13.2 Verify No Legacy "+" Entries Exist in /etc/passwd File (Scored)

*PDF pages 136-137*

#### Profile Applicability

Level 1

#### Description

The character + in various files used to be markers for systems to insert data from NIS maps at a certain point in a system configuration file. These entries are no longer required on most systems, but may exist in files that have been imported from other platforms.

#### Rationale

These entries may provide an avenue for attackers to gain privileged access on the system.

#### Audit

Run the following command and verify that no output is returned:

```
# /bin/grep '^+:' /etc/passwd
```

#### Remediation

Delete these entries if they exist.

<a id="rec-13-3"></a>

### 13.3 Verify No Legacy "+" Entries Exist in /etc/shadow File (Scored)

*PDF pages 137-137*

#### Profile Applicability

Level 1

#### Description

The character + in various files used to be markers for systems to insert data from NIS maps at a certain point in a system configuration file. These entries are no longer required on most systems, but may exist in files that have been imported from other platforms.

#### Rationale

These entries may provide an avenue for attackers to gain privileged access on the system.

#### Audit

Run the following command and verify that no output is returned:

```
# /bin/grep '^+:' /etc/shadow
```

#### Remediation

Delete these entries if they exist.

<a id="rec-13-4"></a>

### 13.4 Verify No Legacy "+" Entries Exist in /etc/group File (Scored)

*PDF pages 137-138*

#### Profile Applicability

Level 1

#### Description

The character + in various files used to be markers for systems to insert data from NIS maps at a certain point in a system configuration file. These entries are no longer required on most systems, but may exist in files that have been imported from other platforms.

#### Rationale

These entries may provide an avenue for attackers to gain privileged access on the system.

#### Audit

Run the following command and verify that no output is returned:

```
# /bin/grep '^+:' /etc/group
```

#### Remediation

Delete these entries if they exist.

<a id="rec-13-5"></a>

### 13.5 Verify No UID 0 Accounts Exist Other Than root (Scored)

*PDF pages 138-140*

#### Profile Applicability

Level 1

Level 1

#### Description

Any account with UID 0 has superuser privileges on the system.

The `root` user can execute any command on the system and could be fooled into executing programs unintentionally if the `PATH` is not set correctly.

#### Rationale

This access must be limited to only the default `root` account and only from the system console. Administrative access must be through an unprivileged account using an approved mechanism as noted in Item 9.4 Restrict root Login to System Console.

Including the current working directory (.) or other writable directory in `root`'s executable path makes it likely that an attacker can gain superuser access by forcing an administrator operating as `root` to execute a Trojan horse program.

#### Audit

Run the following command and verify that only the word "root" is returned:

```
# /bin/cat /etc/passwd | /usr/bin/awk -F: '($3 == 0) { print $1 }' root
```

```
#!/bin/bash
if [ "`echo $PATH | grep :: `" != "" ];
then echo "Empty Directory in PATH (::)" fi
if [ "`echo $PATH | bin/grep :$`" != "" ]; then
echo "Trailing : in PATH" fi
p=`echo $PATH | sed -e 's/::/:/' -e 's/:$//' -e 's/:/ /g'`
set -- $p while [ "$1" != "" ]; do if [ "$1" = "." ]; then
echo "PATH contains ." shift continue fi
if [ -d $1 ]; then
dirperm=`ls -ldH $1 | cut -f1 -d" "` if [ `echo
$dirperm | cut -c6 ` != "-" ]; then echo "Group
Write permission set on directory $1" fi if [
`echo $dirperm | cut -c9 ` != "-" ]; then echo
"Other Write permission set on directory $1" fi
dirown=`ls -ldH $1 | awk '{print $3}'` if [
"$dirown" != "root" ] ; then echo $1 is not owned
by root fi else
echo $1 is not a directory fi
```

```
shift done
```

#### Remediation

Delete any other entries that are displayed. 13.6

Ensure root PATH Integrity (Scored)

Correct or justify any items discovered in the Audit step.

<a id="rec-13-7"></a>

### 13.7 Check Permissions on User Home Directories (Scored)

*PDF pages 140-140*

#### Profile Applicability

Level 1

#### Description

While the system administrator can establish secure permissions for users' home directories, the users can easily override these.

#### Rationale

Group or world-writable user home directories may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd  | /bin/egrep -v '(root|halt|sync|shutdown)' | /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do if
[ -d $dir ]; then
        dirperm=`/bin/ls -ld $dir | /usr/bin/cut -f1 -d" "`
if [ `echo $dirperm | /usr/bin/cut -c6 ` != "-" ]; then
echo "Group Write permission set on directory $dir"         fi
        if [ `echo $dirperm | /usr/bin/cut -c8 ` != "-" ]; then
echo "Other Read permission set on directory $dir"         fi
        if [ `echo $dirperm | /usr/bin/cut -c9 ` != "-" ]; then
echo "Other Write permission set on directory $dir"         fi
        if [ `echo $dirperm | /usr/bin/cut -c10 ` != "-" ]; then
echo "Other Execute permission set on directory $dir"         fi
fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd  | /bin/egrep -v '(root|halt|sync|shutdown)' | /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do if
[ -d $dir ]; then
        dirperm=`/bin/ls -ld $dir | /usr/bin/cut -f1 -d" "`
if [ `echo $dirperm | /usr/bin/cut -c6 ` != "-" ]; then
echo "Group Write permission set on directory $dir";         fi
        if [ `echo $dirperm | /usr/bin/cut -c8 ` != "-" ]; then
echo "Other Read permission set on directory $dir";         fi
        if [ `echo $dirperm | /usr/bin/cut -c9 ` != "-" ]; then
echo "Other Write permission set on directory $dir";         fi
        if [ `echo $dirperm | /usr/bin/cut -c10 ` != "-" ]; then
echo "Other Execute permission set on directory $dir";         fi
fi; done
```

</details>

#### Remediation

Making global modifications to user home directories without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user file permissions and determine the action to be taken in accordance with site policy.

<a id="rec-13-8"></a>

### 13.8 Check User Dot File Permissions (Scored)

*PDF pages 140-141*

#### Profile Applicability

Level 1

#### Description

While the system administrator can establish secure permissions for users' "dot" files, the users can easily override these.

#### Rationale

Group or world-writable user configuration files may enable malicious users to steal or modify other users' data or to gain another user's system privileges.

#### Audit

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd | /bin/egrep -v '(root|sync|halt|shutdown)' | /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do
for file in $dir/.[A-Za-z0-9]*; do         if [ ! -h "$file" -a
-f "$file" ]; then
            fileperm=`/bin/ls -ld $file | /usr/bin/cut -f1 -d" "`
if [ `echo $fileperm | /usr/bin/cut -c6 ` != "-" ]; then
echo "Group Write permission set on file $file"             fi
            if [ `echo $fileperm | /usr/bin/cut -c9 ` != "-" ]; then echo "Other Write permission set on file $file"             fi
fi     done done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd | /bin/egrep -v '(root|sync|halt|shutdown)' | /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do
for file in $dir/.[A-Za-z0-9]*; do         if [ ! -h "$file" -a
-f "$file" ]; then
            fileperm=`/bin/ls -ld $file | /usr/bin/cut -f1 -d" "`
if [ `echo $fileperm | /usr/bin/cut -c6 ` != "-" ]; then
echo "Group Write permission set on file $file";             fi
            if [ `echo $fileperm | /usr/bin/cut -c9 ` != "-" ]; then echo "Other Write permission set on file $file";             fi
fi;     done; done
```

</details>

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user dot file permissions and determine the action to be taken in accordance with site policy.

<a id="rec-13-9"></a>

### 13.9 Check Permissions on User .netrc Files (Scored)

*PDF pages 141-142*

#### Profile Applicability

Level 1

#### Description

While the system administrator can establish secure permissions for users' `.netrc` files, the users can easily override these.

#### Rationale

`.netrc` files may contain unencrypted passwords that may be used to attack other systems.

#### Audit

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd | /bin/egrep -v '(root|sync|halt|shutdown)' |\
    /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do
for file in $dir/.netrc; do
        if [ ! -h "$file" -a -f "$file" ]; then
            fileperm=`/bin/ls -ld $file | /usr/bin/cut -f1 -d" "`
if [ `echo $fileperm | /usr/bin/cut -c5 ` != "-" ]             then
                echo "Group Read set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c6 ` != "-" ]
then
                echo "Group Write set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c7 ` != "-" ]
then
                echo "Group Execute set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c8 ` != "-" ]
then
                echo "Other Read  set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c9 ` != "-" ]
then
                echo "Other Write set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c10 ` != "-" ]
then
                echo "Other Execute set on $file"
fi         fi     done done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd | /bin/egrep -v '(root|sync|halt|shutdown)' |\
    /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do
for file in $dir/.netrc; do
        if [ ! -h "$file" -a -f "$file" ]; then
            fileperm=`/bin/ls -ld $file | /usr/bin/cut -f1 -d" "`
if [ `echo $fileperm | /usr/bin/cut -c5 ` != "-" ];             then
                echo "Group Read set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c6 ` != "-" ]
then
                echo "Group Write set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c7 ` != "-" ]
then
                echo "Group Execute set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c8 ` != "-" ]
then
                echo "Other Read  set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c9 ` != "-" ]
then
                echo "Other Write set on $file"
fi
            if [ `echo $fileperm | /usr/bin/cut -c10 ` != "-" ]
then
                echo "Other Execute set on $file"
fi;         fi;     done; done
```

</details>

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.netrc` file permissions and determine the action to be taken in accordance with site policy.

<a id="rec-13-10"></a>

### 13.10 Check for Presence of User .rhosts Files (Scored)

*PDF pages 142-143*

#### Profile Applicability

Level 1

#### Description

While no `.rhosts` files are shipped by default, users can easily create them.

#### Rationale

This action is only meaningful if `.rhosts` support is permitted in the file `/etc/pam.conf`. Even though the `.rhosts` files are ineffective if support is disabled in `/etc/pam.conf`, they may have been brought over from other systems and could contain information useful to an attacker for those other systems.

#### Audit

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd | /bin/egrep -v '(root|halt|sync|shutdown)' |\
    /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do
for file in $dir/.rhosts; do
        if [ ! -h "$file" -a -f "$file" ]; then
echo ".rhosts file in $dir"         fi    done
done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd | /bin/egrep -v '(root|halt|sync|shutdown)' |\
    /usr/bin/awk -F: '($7 != "/usr/sbin/nologin") { print $6 }'`; do
for file in $dir/.rhosts; do
        if [ ! -h "$file" -a -f "$file" ]; then
echo ".rhosts file in $dir";         fi;    done
done
```

</details>

#### Remediation

If any users have `.rhosts` files determine why they have them.

<a id="rec-13-11"></a>

### 13.11 Check Groups in /etc/passwd (Scored)

*PDF pages 143-143*

#### Profile Applicability

Level 1

#### Description

Over time, system administration errors and changes can lead to groups being defined in `/etc/passwd` but not in `/etc/group`.

#### Rationale

Groups defined in the `/etc/passwd` file but not in the `/etc/group` file pose a threat to system security since group permissions are not properly managed.

#### Audit

Create a script as shown below and run it:

```
#!/bin/bash
for i in $(cut -s -d: -f4 /etc/passwd | sort -u ); do
grep -q -P "^.*?:[^:]*:$i:" /etc/group if [ $? -ne 0
]; then
echo "Group $i is referenced by /etc/passwd but does not exist in
/etc/group" fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
for i in $(cut -s -d: -f4 /etc/passwd | sort -u ); do
grep -q -P "^.*?:[^:]*:$i:" /etc/group; if [ $? -ne 0 ]; then
echo "Group $i is referenced by /etc/passwd but does not exist in
/etc/group"; fi; done
```

</details>

#### Remediation

Analyze the output of the Audit step above and perform the appropriate action to correct any discrepancies found.

<a id="rec-13-12"></a>

### 13.12 Check That Users Are Assigned Valid Home Directories (Scored)

*PDF pages 144-144*

#### Profile Applicability

Level 1

#### Description

Users can be defined in `/etc/passwd` without a home directory or with a home directory that does not actually exist.

#### Rationale

If the user's home directory does not exist or is unassigned, the user will be placed in "/" and will not be able to write any files or have local environment variables set.

#### Audit

This script checks to make sure that home directories assigned in the `/etc/passwd` file exist.

```
#!/bin/bash
cat /etc/passwd | awk -F: '{ print $1 " " $3 " " $6 }' | while read user uid dir; do if [ $uid -ge 500 -a ! -d "$dir" -a $user != "nfsnobody" -a $user != "nobody" ]; then echo "The home directory ($dir) of user $user does not exist." fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
cat /etc/passwd | awk -F: '{ print $1 " " $3 " " $6 }' | while read user uid dir; do if [ $uid -ge 500 -a ! -d "$dir" -a $user != "nfsnobody" -a $user != "nobody" ]; then echo "The home directory ($dir) of user $user does not exist."; fi; done
```

</details>

#### Remediation

If any users' home directories do not exist, create them and make sure the respective user owns the directory.  Users without an assigned home directory should be removed or assigned a home directory as appropriate.

<a id="rec-13-13"></a>

### 13.13 Check User Home Directory Ownership (Scored)

*PDF pages 144-145*

#### Profile Applicability

Level 1

#### Description

The user home directory is space defined for the particular user to set local environment variables and to store personal files.

#### Rationale

Since the user is accountable for files stored in the user home directory, the user must be the owner of the directory.

#### Audit

This script checks to make sure users own the home directory they are assigned to in the `/etc/passwd` file.

```
#!/bin/bash
cat /etc/passwd | awk -F: '{ print $1 " " $3 " " $6 }' | while read user uid dir; do if [ $uid -ge 500 -a -d "$dir" -a $user != "nfsnobody" ]; then owner=$(stat -L -c
"%U" "$dir") if [ "$owner" != "$user" ]; then
echo "The home directory ($dir) of user $user is owned by
$owner." fi fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
cat /etc/passwd | awk -F: '{ print $1 " " $3 " " $6 }' | while read user uid dir; do if [ $uid -ge 500 -a -d "$dir" -a $user != "nfsnobody" ]; then owner=$(stat -L -c
"%U" "$dir"); if [ "$owner" != "$user" ]; then
echo "The home directory ($dir) of user $user is owned by
$owner."; fi; fi; done
```

</details>

#### Remediation

Change the ownership of any home directories that are not owned by the defined user to the correct user.

<a id="rec-13-14"></a>

### 13.14 Check for Duplicate UIDs (Scored)

*PDF pages 145-146*

#### Profile Applicability

Level 1

#### Description

Although the `useradd` program will not let you create a duplicate User ID (UID), it is possible for an administrator to manually edit the `/etc/passwd` file and change the UID field.

#### Rationale

Users must be assigned unique UIDs for accountability and to ensure appropriate access protections.

#### Audit

This script checks to make sure all UIDs in the `/etc/passwd` file are unique.

```
#!/bin/bash
/bin/cat /etc/passwd | /usr/bin/cut -f3 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c |\ while read x ; do     [ -z "${x}" ] && break     set - $x
    if [ $1 -gt 1 ]; then
        users=`/usr/bin/awk -F: '($3 == n) { print $1 }' n=$2 \
            /etc/passwd | /usr/bin/xargs`
echo "Duplicate UID ($2): ${users}"     fi
done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
/bin/cat /etc/passwd | /usr/bin/cut -f3 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c | while read x ; do     [ -z "${x}" ] && break;     set - $x
    if [ $1 -gt 1 ]; then
        users=`/usr/bin/awk -F: '($3 == n) { print $1 }' n=$2 \
            /etc/passwd | /usr/bin/xargs`
echo "Duplicate UID ($2): ${users}";     fi
done
```

</details>

#### Remediation

Based on the results of the script, establish unique UIDs and review all files owned by the shared UID to determine which UID they are supposed to belong to.

<a id="rec-13-15"></a>

### 13.15 Check for Duplicate GIDs (Scored)

*PDF pages 146-146*

#### Profile Applicability

Level 1

#### Description

Although the `groupadd` program will not let you create a duplicate Group ID (GID), it is possible for an administrator to manually edit the `/etc/group` file and change the GID field.

#### Rationale

User groups must be assigned unique GIDs for accountability and to ensure appropriate access protections.

#### Audit

This script checks to make sure all UIDs in the `/etc/group` file are unique. You can also use the `/usr/sbin/grpck` command to check for other inconsistencies in the `/etc/group` file.

```
#!/bin/bash
/bin/cat /etc/group | /usr/bin/cut -f3 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c |\ while read x ; do
    [ -z "${x}" ] && break
set - $x
    if [ $1 -gt 1 ]; then
        grps=`/usr/bin/awk -F: '($3 == n) { print $1 }' n=$2 \
            /etc/group | xargs`
        echo "Duplicate GID ($2): ${grps}"
fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
/bin/cat /etc/group | /usr/bin/cut -f3 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c | while read x ; do
    [ -z "${x}" ] && break
set - $x
    if [ $1 -gt 1 ]; then
        grps=`/usr/bin/awk -F: '($3 == n) { print $1 }' n=$2 \
            /etc/group | xargs`
        echo "Duplicate GID ($2): ${grps}"
fi; done
```

</details>

#### Remediation

Based on the results of the script, establish unique GIDs and review all files owned by the shared GID to determine which group they are supposed to belong to.

<a id="rec-13-16"></a>

### 13.16 Check for Duplicate User Names (Scored)

*PDF pages 146-147*

#### Profile Applicability

Level 1

#### Description

Although the `useradd` program will not let you create a duplicate user name, it is possible for an administrator to manually edit the `/etc/passwd` file and change the user name.

#### Rationale

If a user is assigned a duplicate user name, it will create and have access to files with the first UID for that username in `/etc/passwd`. For example, if "test4" has a UID of 1000 and a subsequent "test4" entry has a UID of 2000, logging in as "test4" will use UID 1000. Effectively, the UID is shared, which is a security problem.

#### Audit

This script checks to make sure all user names in the `/etc/passwd` file are unique.

```
#!/bin/bash
cat /etc/passwd | /usr/bin/cut -f1 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c |\ while read x ; do     [ -z "${x}" ] && break     set - $x
    if [ $1 -gt 1 ]; then
        uids=`/usr/bin/awk -F: '($1 == n) { print $3 }' n=$2 \
            /etc/passwd | xargs`
        echo "Duplicate User Name ($2): ${uids}"
fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
cat /etc/passwd | /usr/bin/cut -f1 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c | while read x ; do     [ -z "${x}" ] && break;     set - $x
    if [ $1 -gt 1 ]; then
        uids=`/usr/bin/awk -F: '($1 == n) { print $3 }' n=$2 \
            /etc/passwd | xargs`
        echo "Duplicate User Name ($2): ${uids}"
fi; done
```

</details>

#### Remediation

Based on the results of the script, establish unique user names for the users. File ownerships will automatically reflect the change as long as the users have unique UIDs.

<a id="rec-13-17"></a>

### 13.17 Check for Duplicate Group Names (Scored)

*PDF pages 147-148*

#### Profile Applicability

Level 1

#### Description

Although the `groupadd` program will not let you create a duplicate group name, it is possible for an administrator to manually edit the `/etc/group` file and change the group name.

#### Rationale

If a group is assigned a duplicate group name, it will create and have access to files with the first GID for that group in `/etc/group`. Effectively, the GID is shared, which is a security problem.

#### Audit

This script checks to make sure all group names in the `/etc/group` file are unique.

```
#!/bin/bash
cat /etc/group | /usr/bin/cut -f1 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c |\ while read x ; do     [ -z "${x}" ] && break     set - $x
    if [ $1 -gt 1 ]; then
        gids=`/usr/bin/awk -F: '($1 == n) { print $3 }' n=$2 \
            /etc/group | xargs`
        echo "Duplicate Group Name ($2): ${gids}"
fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
cat /etc/group | /usr/bin/cut -f1 -d":" | /usr/bin/sort -n | /usr/bin/uniq -c | while read x ; do     [ -z "${x}" ] && break;     set - $x
    if [ $1 -gt 1 ]; then
        gids=`/usr/bin/awk -F: '($1 == n) { print $3 }' n=$2 \
            /etc/group | xargs`
        echo "Duplicate Group Name ($2): ${gids}"
fi; done
```

</details>

#### Remediation

Based on the results of the script, establish unique names for the user groups. File group ownerships will automatically reflect the change as long as the groups have unique GIDs.

<a id="rec-13-18"></a>

### 13.18 Check for Presence of User .netrc Files (Scored)

*PDF pages 148-148*

#### Profile Applicability

Level 1

#### Description

The `.netrc` file contains data for logging into a remote host for file transfers via FTP.

#### Rationale

The `.netrc` file presents a significant security risk since it stores passwords in unencrypted form. Even if FTP is disabled, user accounts may have brought over `.netrc` files from other systems which could pose a risk to those systems.

#### Audit

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd |\
/usr/bin/awk -F: '{ print $6 }'`; do
    if [ ! -h "$dir/.netrc" -a -f "$dir/.netrc" ]; then
echo ".netrc file $dir/.netrc exists"     fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd |\
/usr/bin/awk -F: '{ print $6 }'`; do
    if [ ! -h "$dir/.netrc" -a -f "$dir/.netrc" ]; then
echo ".netrc file $dir/.netrc exists";     fi; done
```

</details>

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.netrc` files and determine the action to be taken in accordance with site policy.

<a id="rec-13-19"></a>

### 13.19 Check for Presence of User .forward Files (Scored)

*PDF pages 149-149*

#### Profile Applicability

Level 1

#### Description

The `.forward` file specifies an email address to forward the user's mail to.

#### Rationale

Use of the `.forward` file poses a security risk in that sensitive data may be inadvertently transferred outside the organization. The `.forward` file also poses a risk as it can be used to execute commands that may perform unintended actions.

#### Audit

This script checks for the presence of `.forward` files that may be in violation of the site security policy.

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd |\
/usr/bin/awk -F: '{ print $6 }'`; do
    if [ ! -h "$dir/.forward" -a -f "$dir/.forward" ]; then
echo ".forward file $dir/.forward exists"     fi done
```

<details><summary>Corrected copy (not CIS text): line breaks lost in the PDF; `;` restored before shell keywords</summary>

```
#!/bin/bash
for dir in `/bin/cat /etc/passwd |\
/usr/bin/awk -F: '{ print $6 }'`; do
    if [ ! -h "$dir/.forward" -a -f "$dir/.forward" ]; then
echo ".forward file $dir/.forward exists";     fi; done
```

</details>

#### Remediation

Making global modifications to users' files without alerting the user community can result in unexpected outages and unhappy users. Therefore, it is recommended that a monitoring policy be established to report user `.forward` files and determine the action to be taken in accordance with site policy.

<a id="rec-13-20"></a>

### 13.20 Ensure shadow group is empty (Scored)

*PDF pages 149-150*

#### Profile Applicability

Level 1

#### Description

The shadow group allows system programs which require access the ability to read the /etc/shadow file.  No users should be assigned to the shadow group.

#### Rationale

Any users assigned to the shadow group would be granted read access to the /etc/shadow file.  If attackers can gain read access to the `/etc/shadow` file, they can easily run a password cracking program against the hashed passwords to break them. Other security information that is stored in the `/etc/shadow` file (such as expiration) could also be useful to subvert additional user accounts.

#### Audit

Ensure there are no user in the shadow group:

```
grep ^shadow /etc/group
```

Ensure no users have shadow as their primary group:

```
awk -F: '($4 == "<shadow-gid>") { print }' /etc/passwd
```

#### Remediation

Remove all users from the shadow group, and change the primary group of any users with shadow as their primary group.
