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
  crossref.json                              each recommendation title -> every benchmark/id that has it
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
| `repairs` | headings CIS misprinted that were fixed (see below) |
| `derived` | facts for automation read from the recommendation (see below) |

A field is a list of **blocks** in PDF order. Text blocks are Markdown. Code
blocks keep the exact text and indentation and carry:

- `role`: `script` (`#!/usr/bin/env bash ...`), `command` (`# sshd -T | grep ...`),
  `expected_output` (after *Verify the output includes:*, *Example output:*, ...),
  `file_content` (lines to put in a config file), or `other`;
- `label`: the sentence right before the block, e.g. `Verify the output is:`.

A code block that does not run as printed in the PDF keeps `text` exactly as
printed and also gets `corrected_text` plus `corrections` (the reason). A
correction is only kept when the corrected copy passes `bash -n`. The kinds of
CIS errors corrected:

| Correction | Example |
|---|---|
| typographic quotes/dashes from the word processor | `grep -P – ‘^\h*install’` → `grep -P -- '^\h*install'` (Debian 11 STIG) |
| `fi` missing before `done` | AL2 v4.0.0 5.2.2, SUSE 15/16 5.1.2 |
| closing quote missing | `'^\h*\[Journal\] /etc/...` (journald scripts, 8 benchmarks) |
| backtick used as a closing quote | `grep -Psi '^\h*ForwardToSyslog...\b` + backtick (Debian 10, Ubuntu 18.04, 20.04 STIG 5.1.1.5) |
| `grep` with no file and `$', then` | RHEL 8 STIG 1.8.14 |
| prose instead of an argument | `userdel -r user's username` → `<username>` |
| line breaks lost (`fi done` on one line) | Ubuntu 12.04 v1.1.0 |

`derived` lists what a recommendation configures, read from its title, scripts,
commands and expected output by pattern matching. It is an index for writing
Ansible tasks; the blocks stay the authority.

| Platform | Keys |
|---|---|
| Linux | `packages` (query/install/remove), `services` (systemctl action -> units), `sysctl` (key -> value), `kernel_modules`, `mount` (mount point + option, or separate partition), `file_permissions` (path, mode/owner/group), `stat_expected`, `audit_rules`, `sshd` (sshd -T keys -> values), `file_content_blocks` (which block is a file to write, and the file), `script_variables` (the `l_*`/`a_*` parameters at the top of CIS scripts), `placeholders` (`<username>` ...), `paths` |
| Windows | `setting`, `value`, `recommended_state`, `gpo_path`, `gpo_value`, `registry` (hive, key, value_name), `registry_type`, `registry_data`, `auditpol_subcategory` (GUID), `admx_template`, `applies_only` (MS only / DC only / STIG only), `profile_tag` (L1/L2/NG/BL) |
| All | `stig` (stig_id, vuln_id, rule_id, severity, cci, srg), `nist_800_53`, `mitre` |

`extracted/crossref.json` maps every recommendation title to each benchmark and
id that contains it, so one task can serve several OS versions, and a
recommendation missing from one PDF can be read from another (the gaps in each
`validation.json` carry `same_title_in`).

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
   through `bash -n`; blocks that fail as printed get a corrected copy (above).
   Only CIS commands with `<placeholders>` and one Ubuntu 12.04 script whose line
   breaks are lost even inside strings remain unparseable.
7. **Numbering**: when the body and the Summary Table number a recommendation
   differently, the two are paired by title (`summary_table_renumbered`); a
   Summary Table entry with no page in the body is listed with its title in
   `summary_table_only`, with the same recommendation in other benchmarks.

Misprinted headings are repaired and listed in the recommendation's `repairs`:
an *Audit:* heading CIS left out (the audit procedure printed at the end of
*Impact*, RHEL 8 v4.0.0 2.1.18 and 3.3.1.4), and *Remediation:* followed
directly by *Default Value:* with the remediation text under it (RHEL 9 STIG
v1.0.0, 6 recommendations).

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
  `` `code` ``; a `# command` block is a command even when its label says
  "Run the following command and verify the output:", and a `#!` line always
  starts a new script;
- page footers, `N | P a g e` footers and labels repeated in the page margins
  (*Internal Only - General*) are removed; bullet glyphs drawn as tiny images
  and the *ARCHIVE* watermark are ignored, any other picture is reported;
- paragraphs, code blocks and titles that continue on the next page are joined;
- long code lines that Word wrapped inside the grey box are joined back (a line
  broken mid-word has no trailing space and ends at the box edge or after a
  hyphen; a line broken at a space is joined when the next word could not have
  fitted on it, except a plain `# comment` above a config line);
- CIS Controls tables are rebuilt from cell positions (version label, control
  row, IG column of each ● mark), and the older plain-text form
  (`Version 7` / `5.1 Establish Secure Configurations`) is read too;
- the Summary Table is read from the drawn table grid, including ids wrapped
  inside their cell;
- formatting slips in older PDFs are repaired and counted under
  *Formatting repaired*: a heading or a title glued to the end of another line,
  a title or heading printed in the code font or as plain text, a heading
  without bold.
