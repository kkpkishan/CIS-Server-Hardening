# Running the CIS hardening

This guide covers:

1. installing Ansible
2. where SSH keys and passwords go
3. scanning (no changes)
4. hardening
5. reading the report

Before a new OS goes into production, test it on one server first (see [TESTING.md](TESTING.md)).

## 1. Install (control machine)

You need ansible-core 2.15 or newer: the role is tested with 2.22. Install the collections:

```bash
python3 -m pip install --user ansible-core pywinrm
```

```bash
cd ansible && ansible-galaxy collection install -r requirements.yml
```

`pywinrm` is only needed for Windows servers.

## 2. Inventory: servers, SSH keys and passwords

**Step-by-step guide with an example for every case** (AWS/Azure/GCP keys,
on-prem SSH and sudo passwords, bastion, other SSH port, Windows local and
domain accounts, vault create/encrypt/edit, vault password file, checks and
error messages): [INVENTORY.md](INVENTORY.md). Short version:

Copy the example and edit it:

```bash
cp -r inventories/example inventories/prod
```

| What | Where | Example |
|---|---|---|
| Server address | `hosts.yml` → `ansible_host` | `203.0.113.10` |
| SSH user | `hosts.yml` → `ansible_user` | `ubuntu`, `ec2-user`, `azureuser`, `admin` |
| SSH private key | `hosts.yml` → `ansible_ssh_private_key_file` | `~/.ssh/aws-prod.pem` (keep the key on your machine, never in the repo) |
| SSH password (on-prem only) | `group_vars/all/vault.yml` → `ansible_password: "{{ vault_... }}"` | encrypted with ansible-vault |
| sudo password | `group_vars/all/vault.yml` → `ansible_become_password` | not needed on cloud images (passwordless sudo) |
| Windows user | `hosts.yml` → `ansible_user` | `Administrator`, or `svc-ansible@CORP.EXAMPLE.COM` |
| Windows password | `group_vars/all/vault.yml` → `vault_win1_admin_password` | used by `ansible_password` in hosts.yml |
| WinRM settings | `group_vars/windows/main.yml` | port 5986, HTTPS, NTLM |
| Password of one server only | `host_vars/<host>/vault.yml` | encrypted the same way |
| GRUB password hash | `group_vars/all/vault.yml` → `cis_grub_password_hash` | output of `grub-mkpasswd-pbkdf2` |
| Cloud or on-prem | `hosts.yml` group vars → `cis_platform` | `aws`, `azure`, `gcp`, `onprem` (asked when missing) |
| Disks for missing partitions | `host_vars/<host>.yml` | see [PARTITIONS.md](PARTITIONS.md) |

Passwords go only in `vault.yml`, encrypted:

```bash
cp inventories/prod/group_vars/all/vault.yml.example inventories/prod/group_vars/all/vault.yml
```

```bash
ansible-vault encrypt inventories/prod/group_vars/all/vault.yml
```

Then add `--ask-vault-pass` to every playbook command. `vault.yml` is in `.gitignore`. Keep the vault password in your password manager, or in a file outside the repository (`vault_password_file` in ansible.cfg).

Check that Ansible can log in:

```bash
ansible -i inventories/prod/hosts.yml linux -m ping
```

```bash
ansible -i inventories/prod/hosts.yml windows -m ansible.windows.win_ping
```

Windows needs WinRM over HTTPS (port 5986, NTLM), see [WINDOWS.md](WINDOWS.md).

## 3. Scan first (changes nothing)

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/scan.yml -l web1
```

The scan picks the CIS benchmark that matches the OS and checks every control. For Linux it also runs the benchmark's own audit commands as evidence. The report is written to `reports/web1/latest-audit.html` (also `.csv`, `.json`, `.md`).

## 4. Harden

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/harden.yml -l web1
```

Unless the inventory already answers them, the role asks:

1. **Where does the server run?** It shows what it detected (AWS, Azure, GCP or on-prem). Press Enter to accept it, or type e.g. `web1=aws db1=onprem`. Cloud servers get the cloud-safe settings from [cloud/README.md](../cloud/README.md).
2. **Missing partitions.** It lists the paths that are not separate filesystems and the empty disks it found. Answer `web1:/var/log=/dev/nvme1n1`, `web1:lvm=/dev/nvme1n1` (one disk for all of them), or press Enter to skip. See [PARTITIONS.md](PARTITIONS.md).
3. **Running services that CIS says should not be in use**, e.g. nginx on a web server. Type the ones to stop. Press Enter to keep them all running (they are reported as FAIL).
4. **Final confirmation.** It shows the benchmark, platform, partitions, the SSH users that keep access, firewall ports, and services to stop. Type `yes` to apply.

For runs without questions (CI, AWX, cron), set the answers in the inventory and add `-e cis_interactive=false`.

Useful options:

| Option | Meaning |
|---|---|
| `-e cis_level=2` | Level 2 (includes level 1) |
| `-e cis_profile=workstation` | Workstation profile instead of server |
| `-e '{"cis_only_controls":["5.1"]}'` | Only these controls (prefixes allowed) |
| `-e '{"cis_skip_controls":["1.1.1.6"]}'` | Skip these controls |
| `-e cis_reboot=true` | Allow a reboot when a change needs one (e.g. moving /var) |
| `-e cis_benchmark=<slug>` | Force a benchmark (list: `roles/cis_linux/vars/benchmarks/index.json`) |
| `--check` is not needed | Use `playbooks/scan.yml` for a dry run |

Run the scan again afterwards to confirm the result.

## 5. Report

`reports/<host>/latest-<mode>.html` can be opened in a browser, and you can filter by status.

| Status | Meaning |
|---|---|
| PASS | Compliant before the run |
| FIXED | Changed by this run |
| ADJUSTED | Deliberately set to a cloud-safe or access-safe value; the detail says why |
| REBOOT | Fixed; takes effect after a reboot (kernel arguments, audit rules when immutable) |
| FAIL | Not compliant; the detail says why it was not changed and what to do |
| ERROR | The step failed; the rest of the run continued |
| MANUAL | Needs a person (CIS "Manual" controls, site decisions) |
| NA | The component does not exist here (no GDM, IPv6 off, ...) |
| SKIPPED | Not selected (level, profile, cloud rule, workload condition) |

## What protects the server during the run

See [SAFETY.md](SAFETY.md) for:

- the rollback job for SSH, PAM, sudo and the firewall
- SSH lock-out guards
- the default of not stopping running services
- the default of not removing packages that others depend on
- how the firewall keeps listening ports open
- copy-before-switch for partitions
- the Windows WinRM/RDP guards
