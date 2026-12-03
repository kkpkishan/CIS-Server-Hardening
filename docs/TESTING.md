# Testing

## 1. Local smoke test (Docker, no cloud needed)

```bash
cd ansible && tests/run-container-test.sh ubuntu2404 audit
```

```bash
cd ansible && tests/run-container-test.sh ubuntu2404 apply
```

Images: `ubuntu2404`, `debian12`, `rocky9`, `al2023` (systemd in a privileged container, SSH on 127.0.0.1). The script prints where the reports are. `CIS_TEST_REUSE=1` runs again on the same container: a second `apply` should report FIXED only for things that change on their own, such as new log files.

A container is not a server. Kernel modules, GRUB, real partitions, auditd and SELinux behave differently. On RHEL-family images, Docker Desktop's root cannot read a mode-000 `/etc/shadow`, so skip 7.1.5 to 7.1.8 there:

```bash
tests/run-container-test.sh rocky9 apply -e '{"cis_skip_controls":["7.1.5","7.1.6","7.1.7","7.1.8"]}'
```

Results of the last local run (fresh container, level 1 server):

| Image | Benchmark | First apply | Second apply | Errors |
|---|---|---|---|---|
| ubuntu2404 | Ubuntu 24.04 v2.0.0 | 92 fixed | 1 fixed (later 0) | 0 |
| debian12 | Debian 12 v2.0.0 | 90 fixed | 2 fixed (new log files, AIDE timer) | 0 |
| rocky9 | Rocky 9 v3.0.0 | 89 fixed, 5 reboot | - | 0 |
| al2023 | Amazon Linux 2023 v2.0.0 | 75 fixed | 0 fixed | 0 |

## 2. Real servers, one OS at a time

For each OS, start a fresh server from the normal image (cloud or on-prem). Give it an extra empty disk if you want to test the partition moves. Then:

1. Add it to an inventory (address, user, SSH key; see [RUNNING.md](RUNNING.md)).
2. `playbooks/scan.yml`: keep `reports/<host>/latest-audit.html` as the "before" report.
3. `playbooks/harden.yml`: answer the questions.
4. Keep the SSH session open; in a **second** terminal check that you can still log in and use sudo.
5. Reboot the server and check again: SSH, your application, `findmnt`, `auditctl -s`, `cat /proc/cmdline`.
6. `playbooks/scan.yml` again: the "after" report. Look at every FAIL/ERROR/ADJUSTED row.
7. Run `harden.yml` once more: it should change (almost) nothing.

For Windows, use RDP in place of the second SSH session, and also check WinRM with `win_ping`.

Send the reports (or the FAIL/ERROR rows) back to fix anything that is wrong for that OS.
