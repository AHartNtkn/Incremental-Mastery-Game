#!/usr/bin/env python3
"""Push main through the push gate, retrying when another thread pushed first.

    python3 procedure/push.py

Pulls with rebase, pushes, and when the push is rejected because origin/main moved while the gate ran
("cannot lock ref", "fetch first", "non-fast-forward"), pulls again and retries, up to TRIES times.
A retry whose code is unchanged (the other push was prose) does not rerun the suites: the gate
remembers the code it passed (procedure/hooks/git_gate.py, code_key). Any other refusal is the gate's
and is printed as is; fix it, never --no-verify (decision 2026-11-30 "The push gate retries itself
over a busy main and reads what the tests read").
"""
import subprocess, sys

TRIES = 6
RACE = ("cannot lock ref", "fetch first", "non-fast-forward", "rejected because the remote contains")


def run(*cmd):
    r = subprocess.run(list(cmd), capture_output=True, text=True)
    sys.stdout.write(r.stdout); sys.stderr.write(r.stderr)
    return r


def main():
    for i in range(1, TRIES + 1):
        if run("git", "pull", "--rebase", "-q", "origin", "main").returncode != 0:
            return "push: the pull did not rebase cleanly; resolve it and run again"
        r = run("git", "push", "origin", "HEAD:main")
        if r.returncode == 0:
            return 0
        if not any(s in r.stderr for s in RACE):
            return 1
        print(f"push: origin/main moved during the gate (try {i} of {TRIES}); pulling again", file=sys.stderr)
    return f"push: main kept moving for {TRIES} tries; run again"


if __name__ == "__main__":
    sys.exit(main())
