# CIS Benchmark PDF extractor

`extract_cis.py` reads an official CIS Benchmark PDF and extracts **every
recommendation with every section** into machine-readable files. Those files are
the input for writing the Ansible hardening roles in this repository.

For each recommendation it extracts:

| Field | What you get |
|---|---|
| `id`, `title`, `assessment_status` | e.g. `1.1.1.1`, `Ensure overlay kernel module is not available`, `Automated` / `Manual` |
| `section` | the full section path, e.g. `1 Initial Setup > 1.1 Filesystem > 1.1.1 Configure Filesystem Kernel Modules` |
| `profile_applicability` | e.g. `Level 1 - Server`, plus `levels: [1]` |
| `description`, `rationale`, `impact` | full text |
| `audit`, `remediation` | full text **and** every code block, in order, with its role: `script`, `command`, `expected_output` (*Verify the output includes:*, *Example output:*, ...), `file_content` or `other` |
| `default_value`, `references`, `additional_information` | full text (references also as a list) |
| `cis_controls` | every v8/v7 mapping: control id, title, description, IG1/IG2/IG3 |
| `page_start`, `page_end` | PDF pages the recommendation spans |

Section introductions (the text under headings such as *1.1.1 Configure
Filesystem Kernel Modules* or *General guidance for auditd rules*) are kept too.

## Usage

```bash
python3 -m venv .venv
.venv/bin/pip install -r tools/cis_extractor/requirements.txt

# one or more PDFs
.venv/bin/python tools/cis_extractor/extract_cis.py \
    "path/to/CIS_Amazon_Linux_2023_Benchmark_v2.0.0.pdf" -o extracted

# every PDF in a folder
.venv/bin/python tools/cis_extractor/extract_cis.py "path/to/Amazon Linux/" -o extracted
```

Output, per PDF, in `extracted/<pdf name>/`:

| File | Content |
|---|---|
| `benchmark.json` | everything: benchmark metadata, sections, recommendations |
| `benchmark.md` | the same, readable, one heading per recommendation |
| `index.csv` | one row per recommendation (id, title, status, profile, counts of commands/outputs, CIS Controls) |
| `validation.json` | the completeness report described below |

The exit code is `0` when every PDF passes, `1` when a validation check failed.

## How completeness is checked

"Nothing missed" is verified, not assumed. Each run cross-checks the extraction
against the PDF itself and writes `validation.json`:

1. **Summary Table**: the list of recommendations in the PDF's
   *Appendix: Summary Table* must equal the extracted list (same ids, same
   order, same titles).
2. **Required sections**: every recommendation has Profile Applicability,
   Description, Rationale, Audit and Remediation.
3. **CIS Controls**: the IG1/IG2/IG3 marks parsed from each table must match the
   PDF's *CIS Controls v8/v7 IG1/IG2/IG3 Mapped Recommendations* appendices
   (when the PDF has them). A control id must also have the same title and IG
   marks everywhere it appears.
4. **Word coverage**: every word printed on the recommendation pages (read with
   a second, independent extraction method) must appear in the output at least
   as many times as in the PDF. Removing a single `2>/dev/null` from one
   command is enough to fail this check.
5. **Line accounting**: every text line of the recommendation pages is assigned
   to a section, a recommendation or a heading; none are dropped.
6. **Shell syntax**: every audit/remediation script and `# command` block is run
   through `bash -n`. Blocks with CIS `<placeholders>` (`chage --maxdays <N> <user>`)
   are listed separately; any other failure is reported as a warning so it can
   be checked against the PDF.

### Results for the first two benchmarks

| Benchmark | Recommendations | Summary Table | Word coverage | IG appendices | `bash -n` |
|---|---|---|---|---|---|
| CIS Amazon Linux 2023 v2.0.0 | 342 (319 Automated, 23 Manual) | 342, all match | 160,417 / 160,417 | 8 of 8 match | 1,104 pass, 45 only fail on `<placeholders>`, 0 other |
| CIS Amazon Linux 2 v4.0.0 | 287 | 287, all match | 123,708 / 123,708 | not in this PDF; consistency check passes | 650 pass, 12 `<placeholders>`, 1 other (below) |

Known content issues in the PDFs themselves (the extraction is faithful to the
PDF; the Ansible roles must not copy these as-is):

- **Amazon Linux 2 v4.0.0, 5.2.2 remediation**: the script's
  `if "$l_keygen" -lf ...; then` is never closed with `fi`, so it does not run.
- **Amazon Linux 2 v4.0.0**: recommendation titles carry no *(Automated)* /
  *(Manual)* marker anywhere in the PDF, so `assessment_status` is `null`.

## How it works

The parser reads fonts and positions with PyMuPDF instead of plain text:

- recommendation titles are the large italic numbered lines;
- section headings are bold numbered lines larger than body text;
- field headings (`Audit:`, `Remediation:`, ...) are bold lines with a known name;
- code blocks are monospace lines smaller than body text; inline code
  (monospace at body size) becomes `` `code` `` in the Markdown;
- page footers are removed, and paragraphs and code blocks that continue on the
  next page are joined;
- long code lines that Word wrapped inside the grey box are joined back: a line
  broken mid-word has no trailing space, and a line broken at a space is joined
  when the next line's first word could not have fitted on it. Each joined block
  records `wrapped_lines_joined`;
- the CIS Controls table is rebuilt from cell positions (version label,
  control row, IG column of each ● mark).

## Other benchmarks

The parser has been built and verified on Amazon Linux 2023 v2.0.0 and Amazon
Linux 2 v4.0.0. Other CIS PDFs use other templates (older Linux layouts, STIG
editions, Windows Server). In a first smoke run over the other benchmarks most
of them are reported `FAIL` by the validation, so they are flagged rather
than silently incomplete. Each OS is verified, and the parser extended, when
its turn comes. A `PASS` without a Summary Table (older PDFs have none) only
means the word-coverage and required-section checks passed; check the
recommendation count against the PDF's table of contents by hand.
