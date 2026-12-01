# CIS Benchmark PDF extractor

`extract_cis.py` reads official CIS Benchmark PDFs and extracts **every
recommendation with every section** into machine-readable files. Those files are
the input for writing the Ansible hardening roles in this repository.

It works on all the CIS layouts in use since 2014 (Linux, STIG editions,
Windows Server, Bottlerocket), and checks each result against the PDF itself.

## Usage

```bash
python3 -m venv .venv
.venv/bin/pip install -r tools/cis_extractor/requirements.txt

# every PDF under a folder (one sub-folder per OS), 6 in parallel
.venv/bin/python tools/cis_extractor/extract_cis.py "/path/to/CIS/OS" -o extracted -j 6

# or single PDFs
.venv/bin/python tools/cis_extractor/extract_cis.py "Amazon Linux/CIS_Amazon_Linux_2023_Benchmark_v2.0.0.pdf" -o extracted
```

The exit code is `0` when every PDF passes validation, `1` when one fails.

## Output

```
extracted/
  README.md                                  one line per benchmark: count, coverage, validation
  <OS>/<benchmark>/
    README.md                                benchmark summary + table of every recommendation
    chapters/NN-<chapter>.md                 full text, one heading per recommendation
    benchmark.json                           everything, machine-readable (format below)
    index.csv                                one row per recommendation
    validation.json                          the completeness report
```

For every recommendation `benchmark.json` has:

| Key | Content |
|---|---|
| `id`, `title`, `full_title` | e.g. `1.1.1.1`, `Ensure overlay kernel module is not available` |
| `assessment_status` | `Automated` / `Manual` (older PDFs: `Scored` / `Not Scored`; `null` when the PDF has none) |
| `section` | section path, e.g. `1 Initial Setup > 1.1 Filesystem > 1.1.1 Configure Filesystem Kernel Modules` |
| `profile_applicability` | blocks + `items` (e.g. `Level 1 - Server`), plus `levels: [1]` |
| `description`, `rationale`, `impact`, `default_value`, `additional_information`, `mitre_attack_mappings` | blocks |
| `audit`, `remediation` | blocks: text and code in PDF order |
| `references` | blocks + `items` |
| `cis_controls` | `mappings`: version, control id, title, description, IG1/IG2/IG3 |
| `page_start`, `page_end` | PDF pages |

A field is a list of **blocks** in PDF order. Text blocks are Markdown. Code
blocks keep the exact text and indentation and carry:

- `role`: `script` (`#!/usr/bin/env bash ...`), `command` (`# sshd -T | grep ...`),
  `expected_output` (after *Verify the output includes:*, *Example output:*, ...),
  `file_content` (lines to put in a config file), or `other`;
- `label`: the sentence right before the block, e.g. `Verify the output is:`.

The JSON has one recommendation per line, so `git diff` shows which
recommendations changed between two runs.

## How completeness is checked

"Nothing missed" is verified, not assumed. Every run writes `validation.json`:

1. **Summary Table**: the recommendation ids and titles listed in the PDF's
   *Summary Table* appendix must all be extracted (older PDFs: its *Table of
   Contents*).
2. **Word coverage**: every word printed on the recommendation pages (read with
   a second, independent extraction method) must appear in the output as often
   as in the PDF. Removing a single `2>/dev/null` from one command fails this check.
3. **Line accounting**: every line of the recommendation pages is assigned to a
   heading, a section introduction or a recommendation.
4. **Required sections**: every recommendation has Profile Applicability,
   Description, Rationale, Audit and Remediation.
5. **CIS Controls**: the IG marks parsed from each table must agree with the
   PDF's *CIS Controls IG1/IG2/IG3 Mapped Recommendations* appendices, and a
   control must have the same title and IG marks wherever it is used.
6. **Shell syntax**: every audit/remediation script and `# command` block is run
   through `bash -n`.

When the PDF itself is at fault, the check is reported as a **warning** naming
the CIS problem, not as an error. Examples found in these benchmarks: a
recommendation in the Summary Table with no page in the body, a section heading
missing from a recommendation, an appendix that disagrees with the
recommendation's own table, typos in CIS scripts (unclosed quotes, a missing
`fi`, `$', then`), curly quotes inside commands. These are listed per benchmark
in `validation.json` so the Ansible roles do not copy them.

## Layouts handled

CIS has changed its PDF template many times. The parser decides from content,
not from one set of fonts:

- a numbered heading is a recommendation when *Profile Applicability*, *Audit*
  or *Remediation* follows it, otherwise a section (section introductions can
  have their own *Description* or *References*);
- code is monospace text smaller than the body text; inline code becomes
  `` `code` ``;
- page footers, `N | P a g e` footers and labels repeated in the page margins
  (*Internal Only - General*) are removed;
- paragraphs, code blocks and titles that continue on the next page are joined;
- long code lines that Word wrapped inside the grey box are joined back (a line
  broken mid-word has no trailing space; a line broken at a space is joined when
  the next word could not have fitted on it);
- CIS Controls tables are rebuilt from cell positions (version label, control
  row, IG column of each ● mark), and the older plain-text form
  (`Version 7` / `5.1 Establish Secure Configurations`) is read too;
- the Summary Table is read from the drawn table grid, including ids wrapped
  inside their cell;
- formatting slips in older PDFs are repaired and counted under
  *Formatting repaired*: a heading or a title glued to the end of another line,
  a title or heading printed in the code font or as plain text, a heading
  without bold.
