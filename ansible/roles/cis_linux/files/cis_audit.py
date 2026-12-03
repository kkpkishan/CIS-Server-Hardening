#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Run the CIS Benchmark's own audit commands on this host.

Copied and started by the cis_linux Ansible role (tasks/audit_runner.yml).
Reads the audit steps generated from the CIS PDF
(tools/ansible_gen/audit_steps.py) and writes one JSON result per control:

  {"<id>": {"result": "PASS|FAIL|REVIEW|SKIPPED|ERROR",
            "steps": [{"cmd": ..., "rc": 0, "out": ..., "ok": true|false|null,
                       "why": ...}]}}

Only read-only commands are in the steps (commands that change the system or
need a site value are marked "skip" by the generator and not run here).
Works with Python 2.7 and 3.x.
"""

from __future__ import print_function

import json
import os
import re
import subprocess
import sys
import tempfile

MARK_FAIL = re.compile(r"\*\*\s*FAIL\s*\*\*", re.I)
MARK_PASS = re.compile(r"\*\*\s*PASS\s*\*\*", re.I)
MAX_OUT = 2000


def which(name):
    for d in os.environ.get("PATH", "/usr/sbin:/usr/bin:/sbin:/bin").split(":"):
        p = os.path.join(d, name)
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    return None


TIMEOUT_BIN = which("timeout")


def run(code, script, timeout):
    env = dict(os.environ)
    env["LC_ALL"] = "C"
    env["PATH"] = "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
    tmp = None
    if script:
        fd, tmp = tempfile.mkstemp(prefix="cis-audit-", suffix=".sh")
        os.write(fd, code.encode("utf-8") if not isinstance(code, bytes) else code)
        os.close(fd)
        argv = ["bash", tmp]
    else:
        argv = ["bash", "-c", code]
    if TIMEOUT_BIN:
        argv = [TIMEOUT_BIN, str(timeout)] + argv
    try:
        p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             stdin=open(os.devnull), env=env, close_fds=True)
        out, err = p.communicate()
        rc = p.returncode
    except OSError as e:
        return 127, "", str(e)
    finally:
        if tmp:
            try:
                os.unlink(tmp)
            except OSError:
                pass
    return rc, out.decode("utf-8", "replace"), err.decode("utf-8", "replace")


def norm(s):
    return re.sub(r"\s+", " ", s.strip()).lower()


def eval_step(step, rc, out, err):
    e = step.get("e") or {"k": "info"}
    k = e.get("k")
    if rc == 124:
        return None, "timed out"
    if rc == 127 and not out.strip():
        return None, "command not found"
    if k == "markers":
        if MARK_FAIL.search(out):
            return False, "script reports FAIL"
        if MARK_PASS.search(out):
            return True, "script reports PASS"
        return None, "no PASS/FAIL marker"
    if k == "empty":
        if out.strip():
            return False, "output returned where none is expected"
        return True, "nothing returned"
    if k == "lines":
        got = norm(out)
        for alt in e.get("alts") or []:
            if all(norm(x) in got for x in alt if x.strip()):
                return True, "expected output found"
        return False, "expected output not found"
    return None, "evidence for review"


def main():
    args = sys.argv[1:]
    opts = {"--steps": None, "--ids": "", "--timeout": "300", "--out": None}
    i = 0
    while i < len(args):
        if args[i] in opts and i + 1 < len(args):
            opts[args[i]] = args[i + 1]
            i += 2
        else:
            i += 1
    with open(opts["--steps"]) as f:
        steps = json.load(f)
    ids = [x for x in opts["--ids"].split(",") if x] or list(steps.keys())
    timeout = int(opts["--timeout"])
    results = {}
    for cid in ids:
        st = steps.get(cid)
        if not st:
            continue
        res = []
        verdicts = []
        for s in st:
            entry = {"cmd": s.get("c", "")[:400], "type": s.get("t")}
            if s.get("skip"):
                entry.update({"ok": None, "why": "not run: " + s["skip"]})
                res.append(entry)
                continue
            rc, out, err = run(s.get("c", ""), s.get("t") == "script", timeout)
            ok, why = eval_step(s, rc, out, err)
            entry.update({"rc": rc, "out": (out + (("\n[stderr] " + err) if err.strip() else ""))[:MAX_OUT],
                          "ok": ok, "why": why})
            res.append(entry)
            verdicts.append(ok)
        if any(v is False for v in verdicts):
            r = "FAIL"
        elif any(v is True for v in verdicts):
            r = "PASS"
        elif verdicts:
            r = "REVIEW"
        else:
            r = "SKIPPED"
        results[cid] = {"result": r, "steps": res}
    data = json.dumps(results)
    if opts["--out"]:
        with open(opts["--out"], "w") as f:
            f.write(data)
    else:
        print(data)


if __name__ == "__main__":
    main()
