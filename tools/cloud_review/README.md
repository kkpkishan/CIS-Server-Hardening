# Cloud review

`cloud_review.py` reads every `extracted/<OS>/<benchmark>/benchmark.json` and
writes the cloud deployment notes in [`cloud/`](../../cloud/README.md): for AWS,
Azure and Google Cloud, which CIS recommendations apply as written, which need
cloud-specific settings, which conflict with a platform feature, and how to
implement them.

```bash
python3 tools/cloud_review/cloud_review.py            # extracted/ -> cloud/
python3 tools/cloud_review/cloud_review.py -i extracted -o cloud
```

The rules are in `cloud_rules.py`. Each rule matches recommendations by title
(STIG editions titled only by a STIG id are matched on the requirement sentence
of their description, Windows WinRM settings also by section) and gives a
status per cloud: `APPLY`, `ADJUST`, `CONDITIONAL` (with the workload condition
and its Ansible variable), `SKIP`, `IMAGE` or `NOT_RELEVANT`, plus why and how.
To add a case, add a rule and re-run; every benchmark file is regenerated.

Output per benchmark: `cloud/<OS>/<benchmark>.md` (for people) and
`cloud/<OS>/<benchmark>.json` (for the Ansible roles: `controls` with the status
per cloud and the `when` conditions, `apply_as_written`, `rules`, and the
cloud remarks quoted from the CIS text in `cis_cloud_notes`).
