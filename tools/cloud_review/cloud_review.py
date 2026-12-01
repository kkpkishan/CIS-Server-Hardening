#!/usr/bin/env python3
"""
Cloud review of the extracted CIS Benchmarks.

Reads extracted/<OS>/<benchmark>/benchmark.json, matches every recommendation
against the cloud rules (cloud_rules.py) and writes, for AWS, Azure and Google
Cloud:

  cloud/README.md                      the guide: statuses, workflow, platform
                                       reference, every rule, all benchmarks
  cloud/<OS>/<benchmark>.md            the recommendations of one benchmark that
                                       need different handling on cloud, and how
  cloud/<OS>/<benchmark>.json          the same, machine-readable for the Ansible roles

Usage:
    python tools/cloud_review/cloud_review.py [-i extracted] [-o cloud]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cloud_rules import (CLOUD_NAMES, CLOUDS, CONDITIONS, LINUX_RULES, STATUS_ORDER,  # noqa: E402
                         STATUS_TEXT, WINDOWS_RULES)

STATUS_LABEL = {
    "APPLY": "Apply",
    "ADJUST": "Adjust",
    "CONDITIONAL": "Conditional",
    "SKIP": "Skip",
    "IMAGE": "Image/launch",
    "NOT_RELEVANT": "N/A",
}
CLOUD_NOTE_RE = re.compile(
    r"\b(Azure|AWS|Amazon EC2|EC2|Google Cloud|GCP|GCE|cloud-init|cloud platform|cloud provider|"
    r"hosted in the Cloud|cloud or agent|IaaS)\b", re.I)
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z*(\-])")


def clean_title(t: str) -> str:
    return re.sub(r"^\((?:L\d|NG|BL|SA)\)\s*", "", t)


def rec_text(r: dict) -> str:
    parts = [r.get("full_title", "")]
    for v in r.values():
        if isinstance(v, dict) and "blocks" in v:
            parts += [b["text"] for b in v["blocks"]]
    return "\n".join(parts)


STIG_TITLE_RE = re.compile(r"^(?:[A-Z][A-Z0-9]{1,7}-){1,2}[A-Z0-9]{0,4}-?\d{6}$")


def match_title(r: dict) -> str:
    """The text rules match against: the title, or for STIG editions whose
    titles are only a STIG id (UBTU-22-215010), the requirement sentence that
    opens the description ("Ubuntu 22.04 LTS must ...")."""
    t = clean_title(r["title"])
    if STIG_TITLE_RE.match(t.strip()):
        first = next((b["text"] for b in (r.get("description") or {}).get("blocks", []) if b["type"] == "text"), "")
        return re.sub(r"[`*]", "", first)
    return t


def match_rules(r: dict, rules: list[dict]) -> list[dict]:
    t = match_title(r)
    sec = " > ".join(x["title"] for x in r.get("section") or [])
    out = []
    for rule in rules:
        hit = False
        if rule.get("section") and not re.search(rule["section"], sec, re.I):
            continue
        if rule.get("title") and re.search(rule["title"], t, re.I):
            hit = True
            if rule.get("exclude") and re.search(rule["exclude"], t, re.I):
                hit = False
            if hit and rule.get("require") and not re.search(rule["require"], t, re.I):
                hit = False
        if not hit and rule.get("text") and re.search(rule["text"], rec_text(r), re.I):
            hit = True
        if hit:
            out.append(rule)
    return out


def worst(statuses) -> str:
    return min(statuses, key=STATUS_ORDER.index) if statuses else "APPLY"


def cis_cloud_notes(r: dict) -> list[str]:
    notes = []
    for k in ("description", "rationale", "impact", "audit", "remediation", "default_value",
              "additional_information"):
        for b in (r.get(k) or {}).get("blocks", []):
            if b["type"] != "text":
                continue
            text = re.sub(r"\s+", " ", b["text"]).replace("``", "")
            for sent in SENTENCE_SPLIT_RE.split(text):
                sent = sent.strip()
                if CLOUD_NOTE_RE.search(sent) and len(sent) > 25 and sent not in notes:
                    notes.append(sent[:600])
    return notes


def review(bj: Path) -> dict:
    data = json.loads(bj.read_text(encoding="utf-8"))
    meta = data["benchmark"]
    windows = "Windows" in bj.parent.parent.name
    rules = WINDOWS_RULES if windows else LINUX_RULES
    controls, as_written, notes = [], [], {}
    for r in data["recommendations"]:
        hits = match_rules(r, rules)
        n = cis_cloud_notes(r)
        if n:
            notes[r["id"]] = n
        if not hits:
            t = r["title"] if match_title(r) == clean_title(r["title"]) else f"{r['title']}: {match_title(r)}"
            as_written.append({"id": r["id"], "title": t[:200]})
            continue
        title = r["title"] if match_title(r) == clean_title(r["title"]) else f"{r['title']}: {match_title(r)}"
        row = {"id": r["id"], "title": title, "rules": [h["id"] for h in hits],
               "when": sorted({w for h in hits for w in h.get("when", [])})}
        for c in CLOUDS:
            row[c] = worst([h["status"][c] for h in hits])
        controls.append(row)
    return {"meta": meta, "windows": windows, "rules": rules, "controls": controls,
            "as_written": as_written, "notes": notes,
            "rel": bj.parent.relative_to(bj.parent.parent.parent).as_posix(),
            "os": bj.parent.parent.name, "name": bj.parent.name,
            "total": len(data["recommendations"])}


def md_escape(s: str) -> str:
    return s.replace("|", "\\|")


def counts(rv: dict) -> dict:
    out = {c: Counter(row[c] for row in rv["controls"]) for c in CLOUDS}
    for c in CLOUDS:
        out[c]["APPLY"] += len(rv["as_written"])
    return out


def rule_md(rule: dict, heading: str = "###") -> list[str]:
    s = rule["status"]
    status = " · ".join(f"{CLOUD_NAMES[c]}: **{STATUS_LABEL[s[c]]}**" for c in CLOUDS)
    out = [f'{heading} {rule["name"]}', "", f'<a id="{rule["id"]}"></a>{status}', ""]
    if rule.get("when"):
        out += ["**When it conflicts:** " + "; or ".join(
            f"{CONDITIONS[w][0]} (`{CONDITIONS[w][1]}`)" for w in rule["when"]), ""]
    out += [f"**Why:** {rule['why']}", "", "**How:**", ""]
    out += [f"- {h}" for h in rule["how"]]
    out.append("")
    if rule.get("sources"):
        out += ["**Sources:** " + " · ".join(f"[{t}]({u})" for t, u in rule["sources"]), ""]
    return out


def write_benchmark(rv: dict, out_root: Path) -> dict:
    meta = rv["meta"]
    d = out_root / rv["os"]
    d.mkdir(parents=True, exist_ok=True)
    cnt = counts(rv)
    by_rule = defaultdict(list)
    for row in rv["controls"]:
        for rid in row["rules"]:
            by_rule[rid].append(row)
    rules_used = [r for r in rv["rules"] if r["id"] in by_rule]

    L = [f"# Cloud deployment notes: {meta['title']}", "",
         f"How to apply this benchmark on **AWS, Azure and Google Cloud** VMs: which recommendations "
         f"apply as written, which need cloud-specific settings, and which conflict with a cloud "
         f"feature. Read [the cloud guide](../README.md) first for the statuses, the hardening workflow "
         f"and the platform reference.", "",
         f"Source: [`extracted/{rv['rel']}`](../../extracted/{rv['rel']}/README.md) · "
         f"{rv['total']} recommendations · machine-readable: [`{rv['name']}.json`]({rv['name']}.json)", ""]
    if "Bottlerocket" in rv["name"]:
        L += ["> **Bottlerocket** has no shell or package manager: these settings are applied through its "
              "settings API (user-data TOML, e.g. `settings.kernel.sysctl`, `settings.kernel.modules`), "
              "not with Ansible tasks on the host.", ""]
    L += ["| Status | " + " | ".join(CLOUD_NAMES[c] for c in CLOUDS) + " |",
          "|---|" + "---|" * len(CLOUDS)]
    for s in STATUS_ORDER:
        if any(cnt[c][s] for c in CLOUDS):
            L.append(f"| **{STATUS_LABEL[s]}**: {STATUS_TEXT[s]} | " + " | ".join(str(cnt[c][s]) for c in CLOUDS) + " |")
    L.append("")

    conds = sorted({w for row in rv["controls"] for w in row["when"]})
    if conds:
        L += ["## Workload conditions", "",
              "`Conditional` recommendations depend on what the server does. Set these variables per "
              "host group in the Ansible inventory:", "",
              "| Condition | Ansible variable |", "|---|---|"]
        L += [f"| {CONDITIONS[w][0]} | `{CONDITIONS[w][1]}` |" for w in conds]
        L.append("")

    L += ["## Recommendations that need attention on cloud", "",
          "| ID | Title | AWS | Azure | GCP | Rule |", "|---|---|---|---|---|---|"]
    names = {r["id"]: r["name"] for r in rv["rules"]}
    for row in rv["controls"]:
        rl = ", ".join(f"[{names[x]}](#{x})" for x in row["rules"])
        L.append(f"| {row['id']} | {md_escape(row['title'])} | " +
                 " | ".join(STATUS_LABEL[row[c]] for c in CLOUDS) + f" | {rl} |")
    L.append("")

    L += ["## What to do, by rule", ""]
    for rule in rules_used:
        L += rule_md(rule)
        ids = [row["id"] for row in by_rule[rule["id"]]]
        L += [f"Recommendations: {', '.join(ids)}", ""]
        rn = [(i, n) for i in ids for n in rv["notes"].get(i, [])]
        if rn:
            L += ["CIS's own cloud notes in these recommendations:", ""]
            L += [f"> **{i}:** {md_escape(n)}" for i, n in rn[:8]]
            L.append("")

    covered = {row["id"] for row in rv["controls"]}
    other = [(i, ns) for i, ns in rv["notes"].items() if i not in covered]
    if other:
        L += ["## Other cloud notes in this benchmark", "",
              "These recommendations apply as written; their CIS text mentions a cloud platform:", ""]
        for i, ns in other:
            for n in ns[:3]:
                L.append(f"> **{i}:** {md_escape(n)}")
            L.append("")

    L += [f"## Recommendations that apply as written ({len(rv['as_written'])})", "",
          "No cloud-specific handling is needed for these on AWS, Azure or Google Cloud.", "",
          "<details><summary>Show the list</summary>", "", "| ID | Title |", "|---|---|"]
    L += [f"| {x['id']} | {md_escape(x['title'])} |" for x in rv["as_written"]]
    L += ["", "</details>", ""]
    (d / f"{rv['name']}.md").write_text("\n".join(L), encoding="utf-8")

    j = {
        "benchmark": meta["title"], "source": f"extracted/{rv['rel']}",
        "generated_by": "tools/cloud_review/cloud_review.py",
        "statuses": STATUS_TEXT,
        "conditions": {k: {"description": v[0], "ansible": v[1]} for k, v in CONDITIONS.items() if k in conds},
        "rules": {r["id"]: {k: ([{"title": t, "url": u} for t, u in r[k]] if k == "sources" else r[k])
                            for k in ("name", "status", "when", "why", "how", "sources") if k in r}
                  for r in rules_used},
        "controls": rv["controls"],
        "apply_as_written": [x["id"] for x in rv["as_written"]],
        "cis_cloud_notes": rv["notes"],
    }
    body = json.dumps(j, ensure_ascii=False, indent=1)
    (d / f"{rv['name']}.json").write_text(body + "\n", encoding="utf-8")
    return {"rv": rv, "cnt": cnt, "rules_used": [r["id"] for r in rules_used]}


GUIDE_INTRO = """# CIS hardening on AWS, Azure and Google Cloud

The CIS Benchmarks are written for any server. On a cloud VM some recommendations
need a different method (there is one root disk, cloud-init writes sshd and sudo
settings, the provider supplies time, DNS and metadata endpoints), and a few break
a platform feature if applied as written (udf on Azure, vfat on UEFI instances,
removing passwordless sudo from key-only users, denying network logon to local
accounts on workgroup Windows VMs).

This folder lists, for **every extracted benchmark**, which recommendations those
are, the status on each cloud, and how to implement them. It is generated from
`extracted/` by `tools/cloud_review/cloud_review.py` using the rules in
`tools/cloud_review/cloud_rules.py`; the JSON files are meant to drive the
Ansible roles (skip lists and cloud variables per host group).

The text is engineering guidance, not CIS text. CIS's own cloud remarks are
quoted separately in each benchmark file. Check provider specifics against the
provider's current documentation, and record every deviation from the benchmark
as an exception with its compensating control.

## Statuses

| Status | Meaning |
|---|---|
| Apply | apply as written |
| Adjust | apply, using the cloud-specific settings or method given |
| Conditional | apply, unless the workload condition is true (container host, IPv6, NFS client, workgroup VM, ...); then follow the rule |
| Skip | do not apply on this cloud: it breaks a platform feature; use the alternative given |
| Image/launch | do it when the image is built or the instance is created (disk layout, FIPS, vTPM) |
| N/A | the hardware/component does not exist on cloud VMs; applying it changes nothing |

## Workflow for cloud images

1. **Build the image** (Packer, EC2 Image Builder, Azure Image Builder, a GCP image
   pipeline) from the provider's base image and run the CIS role there, with
   `cis_cloud: aws|azure|gcp`. Do the *Image/launch* items here: LVM disk layout,
   kernel command line, bootloader and root passwords (from the secret store), FIPS.
2. **First boot**: cloud-init / the guest agent creates the login user and its sudoers
   file, regenerates SSH host keys and may write sshd settings. Run the role again
   after that (user-data `ansible-pull`, AWS SSM State Manager, Azure Machine
   Configuration, GCP OS Config) for the per-instance items: SSH host key
   permissions, sudoers, password aging of the cloud user, AIDE initialisation.
3. **Keep a break-glass path**: serial console (EC2 Serial Console, Azure Serial
   Console, GCP serial port) with the root password in the secret store, plus the
   agent-based shell (SSM Session Manager, Azure Run Command, IAP).
4. **Scan continuously** and compare with this list: CIS-CAT, Amazon Inspector CIS
   scans, Microsoft Defender for Cloud, Security Command Center.

## Choosing the benchmark edition on Windows

The Member Server (MS) and Domain Controller (DC) profiles assume an Active
Directory domain: they deny network and RDP logon to local accounts and rely on
LAPS. A workgroup cloud VM (not domain-joined) should use the CIS **Stand-alone**
benchmark for its Windows version (2019, 2022 and 2025 are extracted here), or
join a managed directory (AWS Managed Microsoft AD, Microsoft Entra Domain
Services, Managed Service for Microsoft AD on GCP) and use the MS profile.

## Platform reference

| | AWS | Azure | Google Cloud |
|---|---|---|---|
| Instance metadata | 169.254.169.254 (IMDSv2), fd00:ec2::254 | 169.254.169.254 | 169.254.169.254 (metadata.google.internal) |
| Platform endpoint | - | 168.63.129.16 (WireServer: VM agent, DNS, health probes) | - |
| DNS resolver | VPC base +2, 169.254.169.253 | 168.63.129.16 | 169.254.169.254 |
| Time source | 169.254.169.123 / fd00:ec2::123; PTP clock /dev/ptp0 on supported instances | host clock: /dev/ptp_hyperv (Linux), VMICTimeProvider (Windows) | metadata.google.internal |
| Linux provisioning | cloud-init (+ amazon-ec2-net-utils on Amazon Linux) | cloud-init or WALinuxAgent | google-guest-agent (cloud-init on some images) |
| Linux login user | ec2-user (Amazon Linux, RHEL, SUSE), ubuntu, admin (Debian), rocky | admin user named at creation | users from metadata SSH keys or OS Login |
| Passwordless sudo from | /etc/sudoers.d/90-cloud-init-users, /etc/sudoers.d/ssm-agent-users | /etc/sudoers.d/waagent or 90-cloud-init-users | google-sudoers group, OS Login admin role |
| Access without open SSH/RDP | SSM Session Manager, EC2 Instance Connect, EC2 Serial Console | Azure Bastion, Run Command, Serial Console | IAP TCP forwarding, serial console |
| Windows provisioning | EC2Launch v2 | Azure VM Agent | GCE Windows agent |
| Patching | Systems Manager Patch Manager | Azure Update Manager | VM Manager OS patch management |
| Log shipping | CloudWatch agent | Azure Monitor Agent | Ops Agent |
| Secrets | Secrets Manager | Key Vault | Secret Manager |
| UEFI / Secure Boot / vTPM | UEFI AMIs, NitroTPM | Gen2 VMs, Trusted Launch | Shielded VM |

## Workload conditions (Ansible variables)

| Condition | Ansible variable |
|---|---|
"""


def write_guide(results: list[dict], out_root: Path) -> None:
    L = [GUIDE_INTRO.rstrip("\n")]
    L += [f"| {v[0]} | `{v[1]}` |" for v in CONDITIONS.values()]
    L.append("")
    usage = defaultdict(lambda: [0, 0])  # rule -> [benchmarks, recommendations]
    for res in results:
        per = Counter(rid for row in res["rv"]["controls"] for rid in row["rules"])
        for rid, n in per.items():
            usage[rid][0] += 1
            usage[rid][1] += n
    for title, rules in (("Linux rules", LINUX_RULES), ("Windows Server rules", WINDOWS_RULES)):
        L += [f"## {title}", ""]
        for rule in rules:
            L += rule_md(rule)
            b, n = usage[rule["id"]]
            L += [f"Matches {n} recommendations in {b} benchmarks.", ""]
    L += ["## Benchmarks", "",
          "Recommendations needing attention = everything except *Apply*.", "",
          "| OS | Benchmark | Recommendations | Need attention (AWS / Azure / GCP) | Skip on |", "|---|---|---|---|---|"]
    for res in results:
        rv, cnt = res["rv"], res["cnt"]
        att = " / ".join(str(rv["total"] - cnt[c]["APPLY"]) for c in CLOUDS)
        skip = ", ".join(CLOUD_NAMES[c] for c in CLOUDS if cnt[c]["SKIP"]) or "-"
        L.append(f"| {rv['os'].replace('-', ' ')} | [{rv['meta']['title']}]({rv['os']}/{rv['name']}.md) | "
                 f"{rv['total']} | {att} | {skip} |")
    L.append("")
    (out_root / "README.md").write_text("\n".join(L), encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("-i", "--input", type=Path, default=Path("extracted"))
    ap.add_argument("-o", "--output", type=Path, default=Path("cloud"))
    args = ap.parse_args(argv)
    files = sorted(args.input.glob("*/*/benchmark.json"))
    if not files:
        ap.error(f"no benchmark.json under {args.input}")
    args.output.mkdir(parents=True, exist_ok=True)
    for old in args.output.glob("*/*.md"):
        old.unlink()
    for old in args.output.glob("*/*.json"):
        old.unlink()
    results = [write_benchmark(review(f), args.output) for f in files]
    write_guide(results, args.output)
    for res in results:
        rv = res["rv"]
        print(f"{rv['name']}: {len(rv['controls'])} of {rv['total']} need attention")
    return 0


if __name__ == "__main__":
    sys.exit(main())
