# ansible_gen

Turns the extracted CIS benchmarks (`extracted/`) and the cloud review (`cloud/`) into the data the Ansible roles run on:

```bash
python3 tools/ansible_gen/generate.py
```

| File | Purpose |
|---|---|
| `linux_catalog.py` | Maps each Linux recommendation to a **kind** (kmod, partition, mount_opt, sysctl, pkg_absent, svc_off, perm, sshd, sudo, pam_conf, pam_stack, login_defs, audit_rules, auditd_conf, grub_args, firewall, ...) and its arguments. It matches the title first (titles are stable across CIS versions), then falls back on the facts `derive.py` extracted (sysctl keys, packages, audit rules, file modes). STIG benchmarks match on the first sentence of the description. |
| `windows_catalog.py` | Maps Windows recommendations to registry / secpol / user_right / auditpol. The registry data comes, in order, from the benchmark, another benchmark stating the same key and value, a table of the well-known enumerations, or the Enabled/Disabled polarity of the setting name. Settings that would cut remote access carry a `guard`. |
| `audit_steps.py` | Turns each Audit section into runnable steps with the expected result (`** PASS **` markers, "nothing should be returned", expected lines). Commands that change the system or need a site value are marked and not run. |
| `generate.py` | Writes `ansible/roles/*/vars/benchmarks/*.json`, `ansible/roles/cis_linux/files/audits/*.json` and `docs/coverage/`. |

Every recommendation gets a kind. When no safe remediation exists it is `audit_only` (checked, reported) or `manual`. `docs/coverage/README.md` shows the counts per benchmark.
