# CIS SUSE Linux Enterprise Server 12 v1.0.0

[Back to index](../README.md)

## 3 Secure Boot Settings

<a id="rec-3-1"></a>

### 3.1 Set User/Group Owner on bootloader config (Scored)

*PDF pages 28-28*

> **Derived for automation** (not CIS text): /boot/grub2/grub.cfg owner=root group=root

#### Profile Applicability

  Level 1

#### Description

Set the owner and group of your boot loaders config file to the root user.  Suse default to GRUB stored at `/boot/grub2/grub.cfg`.  Packages are available for LILO but it is not recommended.

#### Rationale

Setting the owner and group to root prevents non-root users from changing the file.

#### Audit

Perform the following to determine if the `/boot/grub2/grub.cfg` file has the correct ownership:

```
# stat -c "%u %g" /boot/grub2/grub.cfg | egrep "^0 0"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

Run the following to change ownership of `/boot/grub2/grub.cfg`:

```
# chown root:root /boot/grub2/grub.cfg
```

<a id="rec-3-2"></a>

### 3.2 Set Permissions on bootloader config (Scored)

*PDF pages 28-29*

> **Derived for automation** (not CIS text): /boot/grub2/grub.cfg mode=og-rwx

#### Profile Applicability

  Level 1

#### Description

Set permission on the your boot loaders config file to read and write for root only.

#### Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.

#### Audit

Perform the following to determine if the `/boot/grub2/grub.cfg` file permissions are correct:

```
# stat -L -c "%a" /boot/grub2/grub.cfg | egrep ".00"
```

If the above command emits no output then the system is not configured as recommended.

#### Remediation

Run the following to set the permissions fro `/boot/grub2/grub.cfg`:

```
# chmod og-rwx /boot/grub2/grub.cfg
```

<a id="rec-3-3"></a>

### 3.3 Set Boot Loader Password (Scored)

*PDF pages 29-30*

#### Profile Applicability

  Level 1

#### Description

Setting the boot loader password will require that anyone rebooting the system must enter a password before being able to set command line boot parameters

#### Rationale

Requiring a boot password upon execution of the boot loader will prevent an unauthorized user from entering boot parameters or changing the boot partition. This prevents users from weakening security (e.g. turning off SELinux at boot time).

#### Audit

Perform the following to determine if a password is required to set command line boot parameters:

```
# grep "^set superusers" /boot/grub2/grub.cfg
set superusers="<user-list>"
# grep "^password" /boot/grub2/grub.cfg
password_pbkdf2 <user> <encrypted password>
```

At least one user must be specified as a super user and have a password assigned.

#### Remediation

Create an encrypted password with `grub2-mkpasswd-pbkdf2`:

```
# grub2-mkpasswd-pbkdf2
Enter password: <password>
Reenter password: <password>
Your PBKDF2 is <encrypted-password>
```

Add the following into `/etc/grub.d/00_header` or a custom `/etc/grub.d` configuration file:

cat <<EOF set superusers="<user-list>" password_pbkdf2 <user> <encrypted-password> EOF

Run the following to update the grub configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```
