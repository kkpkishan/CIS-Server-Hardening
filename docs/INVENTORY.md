# Inventory and vault: servers, users, SSH keys and passwords

This page shows, step by step:

- where each server goes (address, user, port)
- where SSH keys go, and Windows users
- where every password goes, and how to keep the passwords encrypted with `ansible-vault`

All commands are run from the `ansible/` folder.

## The folder

Make your own copy of the example inventory, one per environment (prod, test, ...):

```bash
cp -r inventories/example inventories/prod
```

```
inventories/prod/
├── hosts.yml                      servers: address, user, key file, group
├── group_vars/
│   ├── all/
│   │   ├── main.yml               settings for every server (CIS level, banner, ...)
│   │   └── vault.yml              ENCRYPTED: passwords shared by many servers
│   ├── linux/main.yml             settings for every Linux server
│   └── windows/main.yml           WinRM settings for every Windows server
└── host_vars/
    ├── web1.yml                   settings for one server (disks, services, ...)
    └── srv1/
        ├── main.yml               settings for one server
        └── vault.yml              ENCRYPTED: passwords of that one server
```

The rule:

| Kind of data | File |
|---|---|
| Address, login user, SSH key **path**, port | `hosts.yml` |
| Passwords (SSH, sudo, Windows, GRUB) | a `vault.yml`, encrypted |
| Settings for all / Linux / Windows servers | `group_vars/<group>/main.yml` |
| Settings for one server | `host_vars/<host>.yml` or `host_vars/<host>/main.yml` |
| The SSH private key **file** itself | your machine, e.g. `~/.ssh/aws-prod.pem`, never in the repo |
| The vault password | your password manager, or a file outside the repo |

The group names `linux` and `windows` are what the playbooks run on: every Linux server must be inside `linux` and every Windows server inside `windows`. You can add your own sub-groups under them (`aws_linux`, `web`, `db`, ...).

## Step 1: add the servers (hosts.yml)

Pick the example that matches each server.

### Linux on AWS (SSH key, no password)

```yaml
all:
  children:
    linux:
      children:
        aws_linux:
          hosts:
            web1:
              ansible_host: 203.0.113.10                 # public or private IP, or DNS name
              ansible_user: ubuntu                       # see the table of default users below
              ansible_ssh_private_key_file: ~/.ssh/aws-prod.pem
          vars:
            cis_platform: aws
```

Cloud images give the default user passwordless sudo, so no password is needed at all.

| Image | Default user |
|---|---|
| Ubuntu | `ubuntu` |
| Amazon Linux, RHEL, Rocky (AWS) | `ec2-user` (Rocky: `rocky`) |
| Debian | `admin` |
| SUSE | `ec2-user` |
| Azure (any) | the admin user you chose at creation, e.g. `azureuser` |
| Google Cloud | the user of your SSH key / OS Login user |

The key file must be readable only by you:

```bash
chmod 600 ~/.ssh/aws-prod.pem
```

### Linux on Azure or Google Cloud

Same as AWS, with `cis_platform: azure` or `cis_platform: gcp`:

```yaml
        azure_linux:
          hosts:
            app1:
              ansible_host: 198.51.100.20
              ansible_user: azureuser
              ansible_ssh_private_key_file: ~/.ssh/azure.pem
          vars:
            cis_platform: azure
```

### Linux on-prem with an SSH password and a sudo password

```yaml
        onprem_linux:
          hosts:
            srv1:
              ansible_host: 10.0.0.15
              ansible_user: admin
              ansible_password: "{{ vault_srv1_ssh_password }}"        # the value is in a vault.yml
              ansible_become_password: "{{ vault_srv1_sudo_password }}"
          vars:
            cis_platform: onprem
```

Password logins need `sshpass` on your machine (`brew install hudochenkov/sshpass/sshpass` on macOS, `apt install sshpass` on Ubuntu). An SSH key is better: after hardening, many servers no longer accept passwords.

### Linux on-prem with an SSH key and a sudo password

```yaml
            srv2:
              ansible_host: 10.0.0.16
              ansible_user: admin
              ansible_ssh_private_key_file: ~/.ssh/onprem.key
              ansible_become_password: "{{ vault_onprem_sudo_password }}"
```

### SSH on another port, or through a bastion (jump host)

```yaml
            db1:
              ansible_host: 10.0.5.20                    # private IP behind the bastion
              ansible_port: 2222                         # when sshd does not listen on 22
              ansible_user: ec2-user
              ansible_ssh_private_key_file: ~/.ssh/aws-prod.pem
              ansible_ssh_common_args: >-
                -o ProxyJump=ec2-user@bastion.example.com
```

If the bastion itself is hardened with these roles, set `cis_ssh_forwarding: true` for the bastion: CIS turns SSH forwarding off, and ProxyJump needs it.

### Windows, local Administrator (workgroup, most cloud VMs)

```yaml
    windows:
      hosts:
        win1:
          ansible_host: 203.0.113.40
          ansible_user: Administrator
          ansible_password: "{{ vault_win1_admin_password }}"
      vars:
        cis_platform: aws
```

The WinRM settings are the same for every Windows server, so they go in `group_vars/windows/main.yml`:

```yaml
ansible_connection: winrm
ansible_winrm_transport: ntlm
ansible_winrm_scheme: https
ansible_port: 5986
ansible_winrm_server_cert_validation: ignore   # 'validate' once the server has a trusted certificate
```

On AWS, the first Administrator password comes from the key pair:

```bash
aws ec2 get-password-data --instance-id i-0123456789abcdef0 --priv-launch-key ~/.ssh/aws-prod.pem
```

On Azure it is the password you set at creation. On GCP use "Set Windows password" in the console, or `gcloud compute reset-windows-password`.

### Windows, domain account

```yaml
        win2:
          ansible_host: win2.corp.example.com           # Kerberos needs the DNS name, not the IP
          ansible_user: svc-ansible@CORP.EXAMPLE.COM
          ansible_password: "{{ vault_domain_ansible_password }}"
          ansible_winrm_transport: kerberos
```

Kerberos needs the `pywinrm[kerberos]` package and a working `/etc/krb5.conf` on your machine.

## Step 2: put the passwords in a vault

### 2a. Create the vault file

Copy the example and type your real passwords:

```bash
cp inventories/prod/group_vars/all/vault.yml.example inventories/prod/group_vars/all/vault.yml
```

```yaml
# inventories/prod/group_vars/all/vault.yml   (before encryption)
vault_srv1_ssh_password: "S3cret-ssh"
vault_srv1_sudo_password: "S3cret-sudo"
vault_onprem_sudo_password: "S3cret-sudo-2"
vault_win1_admin_password: "Windows-P@ss"
vault_domain_ansible_password: "Domain-P@ss"
cis_grub_password_hash: "grub.pbkdf2.sha512.600000.ABC...DEF"
```

Start every secret name with `vault_`, and use it from `hosts.yml` as `"{{ vault_... }}"`. That way you can always see where a password comes from without opening the vault.

### 2b. Choose how you give the vault password

Option A: type it every run:

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/scan.yml --ask-vault-pass
```

Option B: keep it in a file **outside the repository**, readable only by you:

```bash
mkdir -p ~/.ansible && printf '%s\n' 'your-long-vault-password' > ~/.ansible/cis-vault-pass && chmod 600 ~/.ansible/cis-vault-pass
```

Then either add `--vault-password-file ~/.ansible/cis-vault-pass` to every command, or uncomment this line in `ansible.cfg`:

```ini
vault_password_file = ~/.ansible/cis-vault-pass
```

Option C: a script that prints the password from your password manager (1Password `op`, Bitwarden `bw`, AWS Secrets Manager, ...). Make it executable and use it as `vault_password_file`. Ansible runs it and reads the password from its output:

```bash
#!/bin/sh
aws secretsmanager get-secret-value --secret-id cis/ansible-vault --query SecretString --output text
```

### 2c. Encrypt it

```bash
ansible-vault encrypt inventories/prod/group_vars/all/vault.yml
```

The file now starts with `$ANSIBLE_VAULT;1.1;AES256` and the rest is unreadable. Check it:

```bash
head -1 inventories/prod/group_vars/all/vault.yml
```

### 2d. Work with it later

| Task | Command |
|---|---|
| Read it | `ansible-vault view inventories/prod/group_vars/all/vault.yml` |
| Change a password | `ansible-vault edit inventories/prod/group_vars/all/vault.yml` (opens your `$EDITOR`, encrypts again on save) |
| Change the vault password | `ansible-vault rekey inventories/prod/group_vars/all/vault.yml` |
| Decrypt (avoid) | `ansible-vault decrypt ...`: leaves the passwords in clear text on disk |

### 2e. A password for one server only

Put it in that server's own folder (`host_vars/srv1/vault.yml`), encrypted the same way:

```bash
mkdir -p inventories/prod/host_vars/srv1 && printf 'vault_srv1_sudo_password: "S3cret-sudo"\n' > inventories/prod/host_vars/srv1/vault.yml && ansible-vault encrypt inventories/prod/host_vars/srv1/vault.yml
```

### 2f. One encrypted value inside a normal file

Instead of a whole vault file, you can encrypt one value and paste it into any YAML file:

```bash
ansible-vault encrypt_string 'Windows-P@ss' --name vault_win1_admin_password
```

Paste the output, for example into `host_vars/win1.yml`:

```yaml
vault_win1_admin_password: !vault |
  $ANSIBLE_VAULT;1.1;AES256
  6231...
```

### 2g. A different vault password per environment

To keep prod and test secrets apart, give each environment its own vault id:

```bash
ansible-vault encrypt --vault-id prod@~/.ansible/cis-vault-prod inventories/prod/group_vars/all/vault.yml
```

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/scan.yml --vault-id prod@~/.ansible/cis-vault-prod
```

## Step 3: check before you run

See the servers and their groups:

```bash
ansible-inventory -i inventories/prod/hosts.yml --graph
```

See every value Ansible will use for one server, and check that the `vault_...` names are found:

```bash
ansible-inventory -i inventories/prod/hosts.yml --host srv1 --ask-vault-pass
```

Recent Ansible (2.19 and newer) shows decrypted values as `$REDACTED$` and `ansible_become_password` as `{{ vault_srv1_sudo_password }}`, which is normal. If a `vault_...` name is missing from the list, the vault file is in the wrong folder or the name is misspelled.

Test the logins (this is the real test that the passwords are right):

```bash
ansible -i inventories/prod/hosts.yml linux -m ping --ask-vault-pass
```

```bash
ansible -i inventories/prod/hosts.yml linux -m command -a id --become --ask-vault-pass
```

```bash
ansible -i inventories/prod/hosts.yml windows -m ansible.windows.win_ping --ask-vault-pass
```

The second command proves sudo works: the output must say `uid=0(root)`.

## Step 4: run

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/scan.yml -l srv1 --ask-vault-pass
```

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/harden.yml -l srv1 --ask-vault-pass
```

`-l` limits the run to one server or group. Leave it out to run on all of them.

## Settings for one server (host_vars)

Anything from [VARIABLES.md](VARIABLES.md) can be set per server. Examples:

```yaml
# inventories/prod/host_vars/web1.yml
cis_partition_devices:                       # disks for the missing CIS partitions
  /var/log: /dev/disk/by-id/nvme-Amazon_Elastic_Block_Store_vol0123456789abcdef0
cis_allowed_services: [nginx]                # keep nginx although CIS says "web server not in use"
cis_firewall_allow_ports: ["443/tcp"]        # also open 443 in the host firewall
cis_sshd_allow_users: [ubuntu, deploy]       # who may log in over SSH after hardening
```

```yaml
# inventories/prod/host_vars/win1.yml
cis_windows_admin_name: "srv-admin"          # rename the built-in Administrator (after first boot)
cis_rdp_needed: true
```

If you rename the account Ansible logs in with, change `ansible_user` in `hosts.yml` afterwards.

## Keep the secrets safe

- `vault.yml` files are in `.gitignore`, so they are not committed even when encrypted. To keep an **encrypted** one in a private repository on purpose, add it with `git add -f`, and only after `head -1` shows `$ANSIBLE_VAULT`.
- Never put a password in `hosts.yml`, in `-e` on the command line (it stays in your shell history), or in a commit message.
- Keep SSH key files in `~/.ssh/` with mode 600, never in this folder.
- After hardening, root login over SSH is off and `PermitEmptyPasswords` is no. Keep logging in with the normal admin user and sudo.

## When something does not work

| Message | Cause | Fix |
|---|---|---|
| `Attempting to decrypt but no vault secrets found` | the vault password was not given | add `--ask-vault-pass` or `--vault-password-file` |
| `Decryption failed (no vault secrets were found that could decrypt)` | wrong vault password | use the right one, or `--vault-id` of that environment |
| `'vault_xxx' is undefined` | the name in hosts.yml differs from the name in vault.yml, or the vault is in a folder Ansible does not read | compare the names; the file must be in `group_vars/<group>/` or `host_vars/<host>/` of the inventory you pass with `-i` |
| `Permission denied (publickey)` | wrong user or key | check `ansible_user` (table above) and `ansible_ssh_private_key_file`; `ssh -i key user@host` must work by hand |
| `to use the 'ssh' connection type with passwords, you must install the sshpass program` | password login without sshpass | install sshpass, or use a key |
| `Missing sudo password` | the user needs a sudo password | set `ansible_become_password` (from the vault) |
| `UNREACHABLE` / timeout | network, security group, firewall | open port 22 (or 5986 for Windows) from your machine |
| WinRM `401 unauthorized` | wrong Windows user/password, or Basic auth on a local account | check the password; use `ansible_winrm_transport: ntlm` |
| WinRM `certificate verify failed` | self-signed WinRM certificate | `ansible_winrm_server_cert_validation: ignore`, or install a trusted certificate |
