# CIS-Server-Hardening

Ansible automation to harden servers to the CIS Benchmarks, built from the
official CIS Benchmark PDFs, one operating system at a time.

## Approach

1. **Extract**: read the official CIS Benchmark PDF and extract every
   recommendation with all its sections (Profile Applicability, Description,
   Rationale, Impact, Audit with its commands and expected output, Remediation,
   Default Value, References, CIS Controls). The extraction is checked against
   the PDF's own appendices and word-for-word coverage, so nothing is missed.
   See [tools/cis_extractor](tools/cis_extractor/README.md).
2. **Build**: write the Ansible role for that benchmark from the extracted data,
   one task per recommendation, tagged by recommendation id and profile level.
3. **Test**: run the role against a real instance of the OS, then audit.

## Status

| Operating system | Benchmark | Extraction | Ansible role |
|---|---|---|---|
| Amazon Linux 2023 | CIS v2.0.0 | done: 342 / 342 recommendations, validation PASS | not started |
| Amazon Linux 2 | CIS v4.0.0 | done: 287 / 287 recommendations, validation PASS | not started |
| Other OSes (RHEL, Rocky, Ubuntu, Debian, SUSE, Windows Server, ...) | | next | |

## Repository layout

```
tools/cis_extractor/   CIS Benchmark PDF -> JSON / Markdown / CSV extractor
extracted/             extractor output (local only, not committed: see below)
```

## CIS Benchmark content

The CIS Benchmark PDFs are free for non-commercial use from
[cisecurity.org](https://www.cisecurity.org/cis-benchmarks), and their terms of
use do not allow hosting a Benchmark, in any format, on a non-CIS site. For that
reason the PDFs and the full extracted text (`extracted/`) are not committed.
Download the PDFs from CIS and run the extractor locally to recreate them.
