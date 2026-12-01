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
2. **Build**: write the Ansible role for a benchmark from its extracted data,
   one task per recommendation, tagged by recommendation id and profile level.
3. **Test**: run the role against a real instance of the OS, then audit.

## Status

Extraction is done for every benchmark PDF: 80 PDFs, 25,037 recommendations,
all passing validation with 100% word coverage. Per-benchmark details are in
[extracted/README.md](extracted/README.md).

| Operating system | PDFs | Recommendations | Ansible role |
|---|---|---|---|
| Amazon Linux (2023, 2, 2 STIG, older) | 8 | 2,224 | next: Amazon Linux 2023 and 2 |
| Bottlerocket | 1 | 28 | not started |
| Debian Linux (9 to 13, 11 STIG) | 8 | 2,387 | not started |
| Microsoft Windows Server (2003 to 2025, STIG, Stand-alone) | 34 | 12,008 | not started |
| Red Hat Enterprise Linux (8, 9, 10, STIG) | 5 | 2,010 | not started |
| Rocky Linux (8, 9, 10) | 3 | 1,002 | not started |
| SUSE Linux Enterprise Server (11, 12, 15, 16) | 9 | 2,153 | not started |
| Ubuntu Linux (12.04 to 26.04, STIG) | 12 | 3,225 | not started |

## Repository layout

```
tools/cis_extractor/   CIS Benchmark PDF -> JSON / Markdown / CSV extractor
extracted/             extractor output, one folder per OS and benchmark
```

To regenerate `extracted/`, download the PDFs from
[cisecurity.org](https://www.cisecurity.org/cis-benchmarks) into one folder per
OS and run the extractor (see its README).

CIS Benchmark content is © Center for Internet Security, Inc.
