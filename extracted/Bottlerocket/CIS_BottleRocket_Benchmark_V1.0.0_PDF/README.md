# CIS Bottlerocket Benchmark v1.0.0

Source PDF: `CIS BottleRocket Benchmark V1.0.0 PDF.pdf` · released 08-11-2022

| | |
|---|---|
| Recommendations | 28 |
| Automated / Manual | 24 / 4 |
| Level 1 / Level 2 | 13 / 15 |
| Word coverage | 8,549 / 8,549 words of the PDF |
| Validation | **PASS** (0 errors, 0 warnings; see `validation.json`) |
| CIS code that does not run as printed | 0 blocks, corrected copy added next to each |
| Misprinted headings repaired | 0 recommendations |
| In the Summary Table, missing from the PDF body | none |

Machine-readable: `benchmark.json` (all fields, code blocks with roles) · `index.csv`

## Chapters

- [1 Initial Setup](chapters/01-initial-setup.md)
- [2 Services](chapters/02-services.md)
- [3 Network Configuration](chapters/03-network-configuration.md)
- [4 Logging and Auditing](chapters/04-logging-and-auditing.md)

## Recommendations

| ID | Title | Status | Profile |
|---|---|---|---|
| [1.1.1.1](chapters/01-initial-setup.md#rec-1-1-1-1) | Ensure mounting of udf filesystems is disabled | Automated | Level 2 - Server |
| [1.2.1](chapters/01-initial-setup.md#rec-1-2-1) | Ensure software update repositories are configured | Manual | Level 1 - Server |
| [1.3.1](chapters/01-initial-setup.md#rec-1-3-1) | Ensure dm-verity is configured | Automated | Level 1 - Server |
| [1.4.1](chapters/01-initial-setup.md#rec-1-4-1) | Ensure setuid programs do not create core dumps | Automated | Level 1 - Server |
| [1.4.2](chapters/01-initial-setup.md#rec-1-4-2) | Ensure address space layout randomization (ASLR) is enabled | Automated | Level 1 - Server |
| [1.4.3](chapters/01-initial-setup.md#rec-1-4-3) | Ensure unprivileged eBPF is disabled | Automated | Level 1 - Server |
| [1.4.4](chapters/01-initial-setup.md#rec-1-4-4) | Ensure user namespaces are disabled | Automated | Level 2 - Server |
| [1.5.1](chapters/01-initial-setup.md#rec-1-5-1) | Ensure SELinux is configured | Automated | Level 1 - Server |
| [1.5.2](chapters/01-initial-setup.md#rec-1-5-2) | Ensure Lockdown is configured | Automated | Level 2 - Server |
| [1.6](chapters/01-initial-setup.md#rec-1-6) | Ensure updates, patches, and additional security software are installed | Manual | Level 1 - Server |
| [2.1.1.1](chapters/02-services.md#rec-2-1-1-1) | Ensure chrony is configured | Automated | Level 1 - Server |
| [3.1.1](chapters/03-network-configuration.md#rec-3-1-1) | Ensure packet redirect sending is disabled | Automated | Level 2 - Server |
| [3.2.1](chapters/03-network-configuration.md#rec-3-2-1) | Ensure source routed packets are not accepted | Automated | Level 2 - Server |
| [3.2.2](chapters/03-network-configuration.md#rec-3-2-2) | Ensure ICMP redirects are not accepted | Automated | Level 2 - Server |
| [3.2.3](chapters/03-network-configuration.md#rec-3-2-3) | Ensure secure ICMP redirects are not accepted | Automated | Level 2 - Server |
| [3.2.4](chapters/03-network-configuration.md#rec-3-2-4) | Ensure suspicious packets are logged | Automated | Level 2 - Server |
| [3.2.5](chapters/03-network-configuration.md#rec-3-2-5) | Ensure broadcast ICMP requests are ignored | Automated | Level 1 - Server |
| [3.2.6](chapters/03-network-configuration.md#rec-3-2-6) | Ensure bogus ICMP responses are ignored | Automated | Level 1 - Server |
| [3.2.7](chapters/03-network-configuration.md#rec-3-2-7) | Ensure TCP SYN Cookies is enabled | Automated | Level 1 - Server |
| [3.3.1](chapters/03-network-configuration.md#rec-3-3-1) | Ensure SCTP is disabled | Automated | Level 2 - Server |
| [3.4.1.1](chapters/03-network-configuration.md#rec-3-4-1-1) | Ensure IPv4 default deny firewall policy | Automated | Level 2 - Server |
| [3.4.1.2](chapters/03-network-configuration.md#rec-3-4-1-2) | Ensure IPv4 loopback traffic is configured | Automated | Level 2 - Server |
| [3.4.1.3](chapters/03-network-configuration.md#rec-3-4-1-3) | Ensure IPv4 outbound and established connections are configured | Manual | Level 2 - Server |
| [3.4.2.1](chapters/03-network-configuration.md#rec-3-4-2-1) | Ensure IPv6 default deny firewall policy | Automated | Level 2 - Server |
| [3.4.2.2](chapters/03-network-configuration.md#rec-3-4-2-2) | Ensure IPv6 loopback traffic is configured | Automated | Level 2 - Server |
| [3.4.2.3](chapters/03-network-configuration.md#rec-3-4-2-3) | Ensure IPv6 outbound and established connections are configured | Manual | Level 2 - Server |
| [4.1.1.1](chapters/04-logging-and-auditing.md#rec-4-1-1-1) | Ensure journald is configured to write logs to persistent disk | Automated | Level 1 - Server |
| [4.1.2](chapters/04-logging-and-auditing.md#rec-4-1-2) | Ensure permissions on journal files are configured | Automated | Level 1 - Server |
