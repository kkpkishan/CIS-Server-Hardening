# Ansible: CIS hardening and scanning

Two roles, generated from every extracted CIS benchmark in this repository:

| Role | OS |
|---|---|
| `cis_linux` | Ubuntu 12.04 to 26.04, Debian 9 to 13, RHEL 8/9/10, Rocky 8/9/10, Amazon Linux 2014 to 2023, SUSE 11 to 16 (benchmark picked from the OS) |
| `cis_windows` | Windows Server 2003 to 2025: stand-alone, member server, domain controller |
| `cis_report` | Shared: writes the HTML/CSV/JSON/Markdown report |

```bash
ansible-galaxy collection install -r requirements.yml
```

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/scan.yml -l web1
```

```bash
ansible-playbook -i inventories/prod/hosts.yml playbooks/harden.yml -l web1
```

- How to run it: [../docs/RUNNING.md](../docs/RUNNING.md)
- Servers, SSH keys, Windows users, passwords and ansible-vault, step by step: [../docs/INVENTORY.md](../docs/INVENTORY.md)
- Cloud vs on-prem: asked at the start, or `cis_platform` in the inventory; see [../cloud/README.md](../cloud/README.md)
- Missing partitions and disks: [../docs/PARTITIONS.md](../docs/PARTITIONS.md)
- What keeps the server reachable: [../docs/SAFETY.md](../docs/SAFETY.md)
- Every variable: [../docs/VARIABLES.md](../docs/VARIABLES.md)
- Windows specifics: [../docs/WINDOWS.md](../docs/WINDOWS.md)
- What each control does, per benchmark: [../docs/coverage/README.md](../docs/coverage/README.md)
- Tests: [../docs/TESTING.md](../docs/TESTING.md)

Layout:

```
playbooks/harden.yml, scan.yml      entry points (Linux and Windows plays)
inventories/example/                hosts, group_vars (vault.yml.example), host_vars
roles/cis_linux/
  vars/benchmarks/<slug>.json       generated: every control -> kind + values + cloud status
  files/audits/<slug>.json          generated: the benchmark's audit commands
  files/cis_audit.py                runs those commands on the host (Python 2.7/3)
  tasks/kinds/*.yml                 one file per kind (sysctl, sshd, pam, partitions, ...)
  tasks/safety/                     rollback job for SSH/PAM/sudo/firewall changes
  filter_plugins/cis_linux.py
roles/cis_windows/
  library/cis_win_*.ps1             registry, secedit, auditpol modules
  tasks/kinds/*.yml
roles/cis_report/                   report templates
tests/                              container smoke tests
```

The `vars/benchmarks` and `files/audits` data is generated. Regenerate it after changing the catalog:

```bash
python3 tools/ansible_gen/generate.py
```
