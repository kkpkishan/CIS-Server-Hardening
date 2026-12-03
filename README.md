# CIS-Server-Hardening

Ansible automation to harden servers to the CIS Benchmarks, built from the
official CIS Benchmark PDFs, one operating system at a time.

## Approach

1. **Extract**: read each official CIS Benchmark PDF and extract every
   recommendation with all its sections (Profile Applicability, Description,
   Rationale, Impact, Audit with its commands and expected output, Remediation,
   Default Value, References, CIS Controls). Each extraction is checked against
   the PDF's own Summary Table / Table of Contents and word for word, so nothing
   is missed. See [tools/cis_extractor](tools/cis_extractor/README.md).
2. **Build**: [tools/ansible_gen](tools/ansible_gen/README.md) maps every
   recommendation to an Ansible "kind" (sysctl, sshd, PAM, partition, audit
   rule, registry, user right, ...) with its CIS values and cloud status; the
   roles in [ansible/](ansible/README.md) apply them.
3. **Scan and harden**: `playbooks/scan.yml` (no changes) and
   `playbooks/harden.yml`, with a report per host. See
   [docs/RUNNING.md](docs/RUNNING.md).
4. **Test**: containers locally, then one real server per OS
   ([docs/TESTING.md](docs/TESTING.md)).

## Quick start

```bash
cd ansible && ansible-galaxy collection install -r requirements.yml
```

```bash
cd ansible && ansible-playbook -i inventories/example/hosts.yml playbooks/scan.yml -l web1
```

```bash
cd ansible && ansible-playbook -i inventories/example/hosts.yml playbooks/harden.yml -l web1
```

Where servers, SSH keys, Windows users and passwords go, and how to encrypt
them with ansible-vault: [docs/INVENTORY.md](docs/INVENTORY.md). The questions the run asks (cloud or
on-prem, disks for missing partitions, running services, confirmation) and
the report: [docs/RUNNING.md](docs/RUNNING.md). What keeps a server
reachable: [docs/SAFETY.md](docs/SAFETY.md).

## Status

Extraction is done for every benchmark PDF: 80 PDFs, 25,037 recommendations,
all passing validation with 100% word coverage. Per-benchmark details are in
[extracted/README.md](extracted/README.md).

Ready for building the roles:

- every recommendation has its Audit and Remediation as ordered blocks, with
  commands, scripts, expected output and file content told apart;
- CIS scripts that do not run as printed (typos, typographic quotes, lost line
  breaks) carry a corrected copy next to the original, checked with `bash -n`;
- headings CIS misprinted (a missing *Audit:*, Remediation text under *Default
  Value:*) are repaired and listed;
- `derived` facts per recommendation: packages, services, sysctl keys, kernel
  modules, mount options, file modes, audit rules, sshd settings, script
  parameters; for Windows the setting, value, GPO path, registry key/value/type
  and auditpol subcategory; STIG ids, NIST 800-53 and MITRE mappings;
- [extracted/crossref.json](extracted/crossref.json) links the same
  recommendation across OS versions; recommendations missing from a PDF point
  to the benchmarks that have them.

| Operating system | PDFs | Recommendations | Remediated by Ansible | Status |
|---|---|---|---|---|
| Amazon Linux (2023, 2, 2 STIG, older) | 8 | 2,224 | 1,676 (75%) | container-tested (AL2023) |
| Bottlerocket | 1 | 28 | 0 (0%) | settings + built-in report |
| Debian Linux (9 to 13, 11 STIG) | 8 | 2,387 | 2,161 (91%) | container-tested (12) |
| Microsoft Windows Server (2003 to 2025, STIG, Stand-alone) | 34 | 12,008 | 10,327 (86%) | syntax-checked; needs a Windows server |
| Red Hat Enterprise Linux (8, 9, 10, STIG) | 5 | 2,010 | 1,434 (71%) | same role as Rocky |
| Rocky Linux (8, 9, 10) | 3 | 1,002 | 948 (95%) | container-tested (9) |
| SUSE Linux Enterprise Server (11, 12, 15, 16) | 9 | 2,153 | 1,886 (88%) | not yet tested |
| Ubuntu Linux (12.04 to 26.04, STIG) | 12 | 3,225 | 2,634 (82%) | container-tested (24.04) |

The rest are checked and reported: CIS "Manual" items and site decisions. See [docs/coverage](docs/coverage/README.md) for every control.

## Running on AWS, Azure and Google Cloud

[cloud/README.md](cloud/README.md) lists, for every benchmark, the
recommendations that need different handling on cloud VMs: separate partitions
on a single-disk instance, cloud-init and sshd/sudo, the udf module on Azure,
vfat on UEFI instances, IP forwarding on container hosts, host firewalls and the
platform endpoints, time sync, Windows local-account and WinRM settings, and
more. Each has a status per cloud and how to implement it; the JSON next to each
file drives the Ansible roles.

## Repository layout

```
tools/cis_extractor/   CIS Benchmark PDF -> JSON / Markdown / CSV extractor
tools/cloud_review/    extracted benchmarks -> cloud deployment notes
tools/ansible_gen/     extracted + cloud notes -> Ansible control data, coverage docs
extracted/             extractor output, one folder per OS and benchmark
cloud/                 cloud deployment notes (AWS, Azure, GCP), one file per benchmark
ansible/               roles cis_linux, cis_windows, cis_report; playbooks; inventory example; tests
docs/                  running, partitions, safety, Windows, variables, testing, coverage
```

To regenerate `extracted/`, download the PDFs from
[cisecurity.org](https://www.cisecurity.org/cis-benchmarks) into one folder per
OS and run the extractor (see its README).

CIS Benchmark content is © Center for Internet Security, Inc.
