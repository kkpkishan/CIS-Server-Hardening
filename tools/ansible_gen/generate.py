#!/usr/bin/env python3
"""Generate the Ansible control data from the extracted CIS benchmarks.

    python3 tools/ansible_gen/generate.py            # from the repo root

Reads   extracted/<OS>/<benchmark>/benchmark.json   (tools/cis_extractor)
        cloud/<OS>/<benchmark>.json                 (tools/cloud_review)
Writes  ansible/roles/cis_linux/vars/benchmarks/<slug>.json    controls
        ansible/roles/cis_linux/files/audits/<slug>.json       CIS audit steps
        ansible/roles/cis_windows/vars/benchmarks/<slug>.json
        ansible/roles/cis_linux/vars/benchmarks/index.json     OS -> benchmark
        ansible/roles/cis_windows/vars/benchmarks/index.json
        docs/coverage/README.md + one file per benchmark       what each
                                                               control does
"""

import argparse
import collections
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import linux_catalog  # noqa: E402
import audit_steps  # noqa: E402
import windows_catalog  # noqa: E402

GENERATOR = "tools/ansible_gen/generate.py"


def slug_of(folder):
    s = folder
    s = re.sub(r"^CIS_", "", s)
    s = s.replace("(non-R2)", "non-R2")
    s = re.sub(r"[^A-Za-z0-9.]+", "_", s).strip("_").lower()
    s = s.replace("_benchmark", "").replace("_lts", "")
    return s


def bench_version(folder):
    m = re.search(r"[vV](\d+)\.(\d+)\.?(\d+)?", folder)
    return [int(m.group(1)), int(m.group(2)), int(m.group(3) or 0)] if m else [0, 0, 0]


PROFILE_MAP = [
    (r"level\s*1\s*-\s*server", "L1S"),
    (r"level\s*2\s*-\s*server", "L2S"),
    (r"level\s*1\s*-\s*workstation", "L1W"),
    (r"level\s*2\s*-\s*workstation", "L2W"),
    (r"level\s*1\s*-\s*domain controller", "L1DC"),
    (r"level\s*2\s*-\s*domain controller", "L2DC"),
    (r"level\s*1\s*-\s*member server", "L1MS"),
    (r"level\s*2\s*-\s*member server", "L2MS"),
    (r"level\s*1\s*\(l1\)\s*-\s*corporate", "L1MS"),
    (r"next generation", "NG"),
    (r"bitlocker", "BL"),
    (r"stig", "STIG"),
    (r"^level\s*1$|^l1$", "L1"),
    (r"^level\s*2$|^l2$", "L2"),
]


def profiles(rec):
    out = []
    for it in (rec.get("profile_applicability") or {}).get("items") or []:
        s = re.sub(r"[^\w\s()-]", " ", it).strip().lower()
        s = re.sub(r"\s+", " ", s)
        for pat, tag in PROFILE_MAP:
            if re.search(pat, s):
                if tag not in out:
                    out.append(tag)
                break
    if not out:
        for lv in rec.get("levels") or []:
            out.append("L%d" % lv)
    return out


def cloud_index(cloud_file):
    if not os.path.exists(cloud_file):
        return {}, {}
    c = json.load(open(cloud_file))
    by = {}
    for ctl in c.get("controls") or []:
        by[ctl["id"]] = {
            "aws": ctl.get("aws"), "azure": ctl.get("azure"), "gcp": ctl.get("gcp"),
            "rules": ctl.get("rules") or [], "when": ctl.get("when") or []}
    return by, c.get("cis_cloud_notes") or {}


# ------------------------------------------------------------ OS matching
LINUX_MATCH = [
    (r"Amazon_Linux_2023", {"dist": ["Amazon"], "major": "2023"}),
    (r"Amazon_Linux_2_", {"dist": ["Amazon"], "major": "2"}),
    (r"Amazon_Linux_Benchmark|Amazon_Linux_2014", {"dist": ["Amazon"], "major": "2018|2017|2016|2015|2014"}),
    (r"Debian_Linux_(\d+)", {"dist": ["Debian"], "major": "{0}"}),
    (r"Ubuntu_(?:Linux_)?(\d+\.\d+)", {"dist": ["Ubuntu"], "version": "{0}"}),
    (r"Red_Hat_Enterprise_Linux_(\d+)", {"dist": ["RedHat"], "major": "{0}", "family_fallback": True}),
    (r"Rocky_Linux_(\d+)", {"dist": ["Rocky"], "major": "{0}"}),
    (r"SUSE_Linux_Enterprise(?:_Server)?_(\d+)", {"dist": ["SLES", "SLES_SAP", "SUSE"], "major": "{0}"}),
    (r"BottleRocket", {"dist": ["Bottlerocket"], "major": ".*"}),
]

WINDOWS_MATCH = [
    (r"Windows_Server_2025", "2025"), (r"Windows_Server_2022", "2022"),
    (r"Windows_Server_2019", "2019"), (r"Windows_Server_2016", "2016"),
    (r"Windows_Server_2012_R2", "2012R2"), (r"Windows_Server_2012", "2012"),
    (r"Windows_Server_2008_R2", "2008R2"), (r"Windows_Server_2008", "2008"),
    (r"Windows_Server_2003", "2003"),
]


def linux_match(folder):
    for pat, m in LINUX_MATCH:
        mm = re.search(pat, folder)
        if mm:
            out = {}
            for k, v in m.items():
                if isinstance(v, str):
                    out[k] = v.format(*mm.groups()) if mm.groups() else v
                else:
                    out[k] = v
            return out
    return None


def windows_match(folder):
    for pat, ver in WINDOWS_MATCH:
        if re.search(pat, folder):
            edition = "standalone" if "Stand-alone" in folder else "domain"
            if "STIG" in folder:
                edition = "stig"
            if "Azure_Compute" in folder:
                edition = "azure"
            return {"version": ver, "edition": edition}
    return None


def family_of(folder):
    if re.search(r"Debian|Ubuntu", folder):
        return "Debian"
    if re.search(r"SUSE", folder):
        return "Suse"
    if re.search(r"BottleRocket", folder):
        return "Bottlerocket"
    return "RedHat"


# ------------------------------------------------------------ writers
def dump(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=1, sort_keys=False, ensure_ascii=False)
        f.write("\n")


def first_sentence(rec, field):
    for b in (rec.get(field) or {}).get("blocks") or []:
        if b.get("type") == "text" and b.get("text"):
            t = re.sub(r"\s+", " ", b["text"]).strip()
            return t[:400]
    return ""


def generate_linux(repo, out_root, summary):
    index = []
    for bj in sorted(glob.glob(os.path.join(repo, "extracted/*/*/benchmark.json"))):
        if "Windows" in bj:
            continue
        folder = os.path.basename(os.path.dirname(bj))
        osdir = os.path.basename(os.path.dirname(os.path.dirname(bj)))
        data = json.load(open(bj))
        slug = slug_of(folder)
        cloud_by, cloud_notes = cloud_index(os.path.join(repo, "cloud", osdir, folder + ".json"))
        fam = family_of(folder)
        controls, audits = [], {}
        kinds = collections.Counter()
        for rec in data["recommendations"]:
            if fam == "Bottlerocket":
                kind, args = "bottlerocket", {}
            else:
                kind, args = linux_catalog.classify(rec)
            kinds[kind] += 1
            ctl = {
                "id": rec["id"],
                "title": rec["title"] if not linux_catalog.STIG_HINT.match(rec["title"].strip())
                else rec["title"].strip() + " - " + first_sentence(rec, "description")[:200],
                "auto": (rec.get("assessment_status") or "").lower() == "automated",
                "profiles": profiles(rec),
                "section": (rec.get("section") or [{}])[0].get("title", ""),
                "kind": kind,
                "args": args,
            }
            cl = cloud_by.get(rec["id"])
            if cl:
                ctl["cloud"] = {k: cl[k] for k in ("aws", "azure", "gcp")}
                if cl["rules"]:
                    ctl["cloud_rules"] = cl["rules"]
                if cl["when"]:
                    ctl["skip_when"] = cl["when"]
            if rec["id"] in cloud_notes:
                ctl["cis_cloud_note"] = " ".join(cloud_notes[rec["id"]])[:500]
            stig = (rec.get("derived") or {}).get("stig") or {}
            if stig.get("ids"):
                ctl["stig"] = stig["ids"][:3]
            controls.append(ctl)
            steps = audit_steps.build_steps(rec)
            if steps:
                audits[rec["id"]] = steps
        meta = {
            "slug": slug, "folder": folder, "os": osdir,
            "title": data["benchmark"]["title"], "family": fam,
            "match": linux_match(folder) or {},
            "archive": "ARCHIVE" in folder.upper(),
            "stig": "STIG" in folder,
            "version": bench_version(folder),
            "controls": len(controls),
        }
        dump(os.path.join(out_root, "roles/cis_linux/vars/benchmarks", slug + ".json"),
             {"cis_benchmark": meta, "cis_controls": controls,
              "generated_by": GENERATOR})
        dump(os.path.join(out_root, "roles/cis_linux/files/audits", slug + ".json"), audits)
        index.append(meta)
        summary.append((meta, kinds, controls))
    dump(os.path.join(out_root, "roles/cis_linux/vars/benchmarks/index.json"),
         {"cis_benchmark_index": index})


def generate_windows(repo, out_root, summary):
    index = []
    kb = windows_catalog.build_knowledge(glob.glob(os.path.join(repo, "extracted/Microsoft-Windows-Server/*/benchmark.json")))
    for bj in sorted(glob.glob(os.path.join(repo, "extracted/Microsoft-Windows-Server/*/benchmark.json"))):
        folder = os.path.basename(os.path.dirname(bj))
        osdir = "Microsoft-Windows-Server"
        data = json.load(open(bj))
        slug = slug_of(folder)
        cloud_by, cloud_notes = cloud_index(os.path.join(repo, "cloud", osdir, folder + ".json"))
        controls = []
        kinds = collections.Counter()
        for rec in data["recommendations"]:
            kind, args = windows_catalog.classify(rec, kb)
            kinds[kind] += 1
            dv = rec.get("derived") or {}
            ctl = {
                "id": rec["id"], "title": rec["title"],
                "auto": (rec.get("assessment_status") or "").lower() == "automated",
                "profiles": profiles(rec) or ([dv["profile_tag"]] if dv.get("profile_tag") else []),
                "section": (rec.get("section") or [{}])[0].get("title", ""),
                "kind": kind, "args": args,
            }
            only = dv.get("applies_only") or []
            if only:
                ctl["only"] = only
            cl = cloud_by.get(rec["id"])
            if cl:
                ctl["cloud"] = {k: cl[k] for k in ("aws", "azure", "gcp")}
                if cl["rules"]:
                    ctl["cloud_rules"] = cl["rules"]
                if cl["when"]:
                    ctl["skip_when"] = cl["when"]
            controls.append(ctl)
        meta = {
            "slug": slug, "folder": folder, "os": osdir,
            "title": data["benchmark"]["title"], "family": "Windows",
            "match": windows_match(folder) or {},
            "archive": "ARCHIVE" in folder.upper(),
            "stig": "STIG" in folder,
            "version": bench_version(folder),
            "controls": len(controls),
        }
        dump(os.path.join(out_root, "roles/cis_windows/vars/benchmarks", slug + ".json"),
             {"cis_benchmark": meta, "cis_controls": controls, "generated_by": GENERATOR})
        index.append(meta)
        summary.append((meta, kinds, controls))
    dump(os.path.join(out_root, "roles/cis_windows/vars/benchmarks/index.json"),
         {"cis_benchmark_index": index})


# ------------------------------------------------------------ coverage docs
ENFORCED_NOTE = {
    "audit_only": "checked with the CIS audit commands, not changed",
    "manual": "manual review (CIS marks it Manual or it needs a site decision)",
    "bottlerocket": "Bottlerocket settings / built-in CIS report",
}


def md_escape(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def write_coverage(docs_root, summary):
    os.makedirs(docs_root, exist_ok=True)
    rows = []
    for meta, kinds, controls in summary:
        total = len(controls)
        checked_only = kinds.get("audit_only", 0) + kinds.get("manual", 0) + kinds.get("bottlerocket", 0)
        enforced = total - checked_only
        rows.append((meta, total, enforced, kinds.get("audit_only", 0), kinds.get("manual", 0)))
        lines = ["# %s" % meta["title"], "",
                 "Generated by `%s`. Every recommendation of the benchmark is listed with "
                 "what the Ansible role does with it." % GENERATOR, "",
                 "- Benchmark data: `ansible/roles/%s/vars/benchmarks/%s.json`" % (
                     "cis_windows" if meta["family"] == "Windows" else "cis_linux", meta["slug"]),
                 "- Recommendations: %d; remediated by Ansible: %d; checked only: %d; manual: %d" % (
                     total, enforced, kinds.get("audit_only", 0), kinds.get("manual", 0)), "",
                 "| Kind | Count |", "|---|---|"]
        for k, n in kinds.most_common():
            lines.append("| %s | %d |" % (k, n))
        lines += ["", "| Id | Title | Profiles | Kind | Cloud (AWS/Azure/GCP) | Notes |", "|---|---|---|---|---|---|"]
        for c in controls:
            cl = c.get("cloud") or {}
            cloud = "/".join((cl.get(x) or "APPLY") for x in ("aws", "azure", "gcp"))
            note = c["args"].get("reason") if isinstance(c.get("args"), dict) else ""
            note = note or ENFORCED_NOTE.get(c["kind"], "")
            if c.get("skip_when"):
                note = (note + "; " if note else "") + "skipped when: " + ", ".join(c["skip_when"])
            if c.get("only"):
                note = (note + "; " if note else "") + ", ".join(c["only"])
            lines.append("| %s | %s | %s | %s | %s | %s |" % (
                c["id"], md_escape(c["title"])[:160], ",".join(c["profiles"]), c["kind"], cloud, md_escape(note)))
        with open(os.path.join(docs_root, meta["slug"] + ".md"), "w") as f:
            f.write("\n".join(lines) + "\n")
    lines = ["# Control coverage", "",
             "Every recommendation of every extracted CIS benchmark is in the Ansible data. "
             "*Remediated* means the role has a task that fixes it (and checks it in scan mode); "
             "*checked only* means the role runs the CIS audit commands and reports the result "
             "without changing the server; *manual* means CIS marks it Manual or it needs a site "
             "decision, so it is reported for review.", "",
             "| Benchmark | Recommendations | Remediated | Checked only | Manual | Details |",
             "|---|---|---|---|---|---|"]
    for meta, total, enforced, ao, man in sorted(rows, key=lambda r: (r[0]["os"], r[0]["slug"])):
        lines.append("| %s | %d | %d | %d | %d | [%s](%s.md) |" % (
            md_escape(meta["title"]), total, enforced, ao, man, meta["slug"], meta["slug"]))
    tot = sum(r[1] for r in rows)
    enf = sum(r[2] for r in rows)
    lines += ["", "Total: %d recommendations, %d remediated by Ansible (%.1f%%)." % (tot, enf, 100.0 * enf / max(tot, 1))]
    with open(os.path.join(docs_root, "README.md"), "w") as f:
        f.write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=os.path.abspath(os.path.join(HERE, "..", "..")))
    ap.add_argument("--out", default=None, help="ansible directory (default <repo>/ansible)")
    ap.add_argument("--docs", default=None, help="coverage docs (default <repo>/docs/coverage)")
    a = ap.parse_args()
    out = a.out or os.path.join(a.repo, "ansible")
    docs = a.docs or os.path.join(a.repo, "docs", "coverage")
    summary = []
    generate_linux(a.repo, out, summary)
    generate_windows(a.repo, out, summary)
    write_coverage(docs, summary)
    tot = collections.Counter()
    for meta, kinds, controls in summary:
        tot.update(kinds)
    print("benchmarks: %d, controls: %d" % (len(summary), sum(tot.values())))
    for k, n in tot.most_common():
        print("  %-16s %6d" % (k, n))


if __name__ == "__main__":
    main()
