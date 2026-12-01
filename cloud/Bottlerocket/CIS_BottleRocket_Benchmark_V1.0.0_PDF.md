# Cloud deployment notes: CIS Bottlerocket Benchmark v1.0.0

How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations apply as written, which need cloud-specific settings, and which conflict with a cloud feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow and the platform reference.

Source: [`extracted/Bottlerocket/CIS_BottleRocket_Benchmark_V1.0.0_PDF`](../../extracted/Bottlerocket/CIS_BottleRocket_Benchmark_V1.0.0_PDF/README.md) · 28 recommendations · machine-readable: [`CIS_BottleRocket_Benchmark_V1.0.0_PDF.json`](CIS_BottleRocket_Benchmark_V1.0.0_PDF.json)

| Status | AWS | Azure | Google Cloud |
|---|---|---|---|
| **Skip**: do not apply on this cloud | 0 | 1 | 0 |
| **Adjust**: apply with cloud-specific settings | 7 | 7 | 7 |
| **Apply**: apply as written | 21 | 20 | 21 |

## Recommendations that need attention on cloud

| ID | Title | AWS | Azure | GCP | Rule |
|---|---|---|---|---|---|
| 1.1.1.1 | Ensure mounting of udf filesystems is disabled | Apply | Skip | Apply | [udf kernel module (Azure provisioning)](#kmod-udf) |
| 2.1.1.1 | Ensure chrony is configured | Adjust | Adjust | Adjust | [Time synchronization server](#time-sync) |
| 3.4.1.1 | Ensure IPv4 default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.1.2 | Ensure IPv4 loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.1.3 | Ensure IPv4 outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.1 | Ensure IPv6 default deny firewall policy | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.2 | Ensure IPv6 loopback traffic is configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |
| 3.4.2.3 | Ensure IPv6 outbound and established connections are configured | Adjust | Adjust | Adjust | [Host firewall policy (firewalld / nftables / iptables / ufw)](#host-firewall) |

## What to do, by rule

### udf kernel module (Azure provisioning)

<a id="kmod-udf"></a>AWS: **Apply** · Azure: **Skip** · Google Cloud: **Apply**

**Why:** Azure delivers its provisioning data on a UDF-formatted virtual DVD; the CIS impact note itself says udf should not be disabled on Microsoft Azure.

**How:**

- Azure: do not install `install udf /bin/false` / `blacklist udf`; record the exception. Applying it to a VM that is later captured as an image breaks provisioning of every VM created from that image.
- AWS and Google Cloud: apply as written.

Recommendations: 1.1.1.1

### Host firewall policy (firewalld / nftables / iptables / ufw)

<a id="host-firewall"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** A default-deny host firewall that does not allow the cloud platform endpoints and the management path cuts off SSH, the instance agents, DNS and time sync. Container runtimes and kube-proxy write their own iptables/nftables rules, which 'flush' controls remove.

**How:**

- Allow the management path before switching to default deny: SSH from the admin/bastion ranges (EC2 Instance Connect, Azure Bastion subnet, GCP IAP 35.235.240.0/20), or rely on SSM Session Manager / Azure Run Command / serial console.
- Allow outbound to the platform endpoints (see the endpoint table in cloud/README.md): instance metadata 169.254.169.254, DHCP (UDP 67/68), DNS and NTP.
- AWS: also 169.254.169.123 (time), 169.254.169.253 (DNS) and HTTPS to SSM/CloudWatch endpoints. Azure: 168.63.129.16 (WireServer: agent, DNS, health probes; TCP 80/32526, UDP/TCP 53). GCP: health-check ranges 35.191.0.0/16 and 130.211.0.0/22 inbound for load balancers.
- Container hosts: do not flush rules managed by Docker/kube-proxy/the CNI; use the security group / NSG / VPC firewall plus Kubernetes network policies, and record the exception.
- Security groups, NSGs and VPC firewall rules are the first network layer; the host firewall is defence in depth, not a replacement.

Recommendations: 3.4.1.1, 3.4.1.2, 3.4.1.3, 3.4.2.1, 3.4.2.2, 3.4.2.3

### Time synchronization server

<a id="time-sync"></a>AWS: **Adjust** · Azure: **Adjust** · Google Cloud: **Adjust**

**Why:** Each cloud provides a local, highly available time source; CIS asks for an 'authorized' server.

**How:**

- AWS: Amazon Time Sync Service `server 169.254.169.123 prefer iburst` (IPv6 fd00:ec2::123); on instances with the PTP hardware clock add `refclock PHC /dev/ptp0 poll 0 delay 0.000010 prefer` (CIS AL2023 mentions this). Amazon Linux ships this by default.
- Azure: use the host clock through PTP: `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0` (Azure images ship it); NTP servers as a second source.
- Google Cloud: `server metadata.google.internal iburst` (169.254.169.254).
- Put the provider source in the authorized-timeserver list the CIS audit checks.

Recommendations: 2.1.1.1

## Recommendations that apply as written (20)

No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.

<details><summary>Show the list</summary>

| ID | Title |
|---|---|
| 1.2.1 | Ensure software update repositories are configured |
| 1.3.1 | Ensure dm-verity is configured |
| 1.4.1 | Ensure setuid programs do not create core dumps |
| 1.4.2 | Ensure address space layout randomization (ASLR) is enabled |
| 1.4.3 | Ensure unprivileged eBPF is disabled |
| 1.4.4 | Ensure user namespaces are disabled |
| 1.5.1 | Ensure SELinux is configured |
| 1.5.2 | Ensure Lockdown is configured |
| 1.6 | Ensure updates, patches, and additional security software are installed |
| 3.1.1 | Ensure packet redirect sending is disabled |
| 3.2.1 | Ensure source routed packets are not accepted |
| 3.2.2 | Ensure ICMP redirects are not accepted |
| 3.2.3 | Ensure secure ICMP redirects are not accepted |
| 3.2.4 | Ensure suspicious packets are logged |
| 3.2.5 | Ensure broadcast ICMP requests are ignored |
| 3.2.6 | Ensure bogus ICMP responses are ignored |
| 3.2.7 | Ensure TCP SYN Cookies is enabled |
| 3.3.1 | Ensure SCTP is disabled |
| 4.1.1.1 | Ensure journald is configured to write logs to persistent disk |
| 4.1.2 | Ensure permissions on journal files are configured |

</details>
