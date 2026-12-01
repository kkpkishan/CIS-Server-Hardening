# CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0

[Back to index](../README.md)

## 3 Secure Boot Settings

<a id="rec-3-1"></a>

### 3.1 Set User/Group Owner on bootloader config (Scored)

*PDF pages 25-26*

> **Derived for automation** (not CIS text): /boot/grub/grub.cfg owner=root group=root

#### Profile Applicability

Level 1

#### Description

Set the owner and group of your boot loaders config file to the root user.  These instructions default to GRUB stored at `/boot/grub/grub.cfg`.

#### Rationale

Setting the owner and group to root prevents non-root users from changing the file.

#### Audit

Perform the following to determine if the `/boot/grub/grub.cfg` file has the correct ownership:

```
# stat -c "%u %g" /boot/grub/grub.cfg | egrep "^0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

Run the following to change ownership of `/boot/grub/grub.cfg`:

```
# chown root:root /boot/grub/grub.cfg
```

<a id="rec-3-2"></a>

### 3.2 Set Permissions on bootloader config (Scored)

*PDF pages 26-27*

> **Derived for automation** (not CIS text): /boot/grub/grub.cfg mode=og-rwx

#### Profile Applicability

Level 1

#### Description

Set permission on the your boot loaders config file to read and write for root only.

#### Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.

#### Audit

Perform the following to determine if the `/boot/grub/grub.cfg` file permissions are correct:

```
# stat -L -c "%a" /boot/grub/grub.cfg | egrep ".00"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

Run the following to set the permissions fro `/boot/grub/grub.cfg`:

```
# chmod og-rwx /boot/grub/grub.cfg
```

<a id="rec-3-3"></a>

### 3.3 Set Boot Loader Password (Scored)

*PDF pages 27-28*

#### Profile Applicability

Level 1

#### Description

Setting the boot loader password will require that anyone rebooting the system must enter a password before being able to set command line boot parameters

#### Rationale

Requiring a boot password upon execution of the boot loader will prevent an unauthorized user from entering boot parameters or changing the boot partition. This prevents users from weakening security (e.g. turning off SELinux at boot time).

#### Audit

Perform the following to determine if a password is required to set command line boot parameters:

```
# grep "^set superusers" /boot/grub/grub.cfg set
superusers="<user-list>"
# grep "^password" /boot/grub/grub.cfg
password_pbkdf2 <user> <encrypted password>
```

At least one user must be specified as a super user and have a password assigned.

#### Remediation

Create an encrypted password with grub-md5-crypt:

```
# grub-mkpasswd-pbkdf2
Enter password: <password>
Reenter password: <password>
Your PBKDF2 is <encrypted-password>
```

Add the following into `/etc/grub.d/00_header` or a custom `/etc/grub.d` configuration file:

cat <<EOF set superusers="<user-list>" password_pbkdf2 <user> <encrypted-password> EOF Run the following to update the grub configuration:

```
# update-grub
```

<a id="rec-3-4"></a>

### 3.4 Require Authentication for Single-User Mode (Scored)

*PDF pages 28-28*

#### Profile Applicability

Level 1

#### Description

Setting a password for the `root` user will force authentication in single user mode.

#### Rationale

Requiring authentication in single user mode prevents an unauthorized user from rebooting the system into single user to gain root privileges without credentials.

#### Audit

Perform the following to determine if a password is set for the `root` user:

```
# grep ^root:[*\!]: /etc/shadow
```

No results should be returned.

#### Remediation

Run the following command and follow the prompts to set a password for the `root` user:

```
# passwd root
```
