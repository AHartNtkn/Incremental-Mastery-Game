#!/usr/bin/env python3
"""Push main through the push gate, retrying when another thread pushed first.

    python3 procedure/push.py

Pulls with rebase, pushes, and when the push is rejected because origin/main moved while the gate ran
("cannot lock ref", "fetch first", "non-fast-forward"), pulls again and retries, up to TRIES times.
A retry whose code is unchanged (the other push was prose) does not rerun the suites: the gate
remembers the code it passed (procedure/hooks/git_gate.py, code_key). Any other refusal is the gate's:
it is printed and the loop stops at once, and the gate never reruns suites on code they failed on.
Fix it, never --no-verify (decision 2026-11-30 "The push gate retries itself
over a busy main and reads what the tests read").
"""
import pathlib, re, subprocess, sys

TRIES = 6
# git's own rejection of the ref after the gate passed; nothing else is retried
RACE = re.compile(r"^ ! \[(remote )?rejected\] .*\((cannot lock ref|fetch first|non-fast-forward)", re.M)
GATE = ("refused by procedure/verify.py", "refused: a test suite", "pre-push hook")


def race(stderr):
    """Whether a failed push was only another thread's push landing first: git's rejection line, and no
    word from the gate. A suite or verifier refusal stops the loop: rerunning a failed suite until it
    passes would let a flaky test through (67edc3e8)."""
    return bool(RACE.search(stderr)) and not any(g in stderr for g in GATE)


def run(*cmd):
    r = subprocess.run(list(cmd), capture_output=True, text=True)
    sys.stdout.write(r.stdout); sys.stderr.write(r.stderr)
    return r


STATUS = "docs/status.md"
DECISIONS = "docs/decisions.md"


def stage(n, path):
    """The text of a conflicted file at merge stage n (1 base, 2 the upstream side, 3 the commit replayed)."""
    r = subprocess.run(["git", "show", f":{n}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def appended(base, upstream, mine):
    """docs/decisions.md when both sides only appended entries to base: upstream's, then this commit's
    additions after a blank line. None when either side changed anything above base's end, which stops
    the push for the thread (decision 2026-11-30 "push.py keeps both sides' appended decisions")."""
    if None in (base, upstream, mine) or not (upstream.startswith(base) and mine.startswith(base)):
        return None
    tail = mine[len(base):].lstrip("\n")
    return upstream.rstrip("\n") + "\n\n" + tail if tail else upstream


def pull():
    """Pull with rebase. A conflict in docs/status.md, which every thread regenerates, is resolved by
    regenerating it (pipeline review 25, item 2); one in docs/decisions.md where both sides only appended
    keeps both. Any other conflict is left for the thread."""
    r = run("git", "pull", "--rebase", "-q", "origin", "main")
    while r.returncode != 0:
        conflicted = subprocess.run(["git", "diff", "--name-only", "--diff-filter=U"],
                                    capture_output=True, text=True).stdout.split()
        if not conflicted or not set(conflicted) <= {STATUS, DECISIONS}:
            return False
        if DECISIONS in conflicted:
            merged = appended(*(stage(n, DECISIONS) for n in (1, 2, 3)))
            if merged is None:
                return False
            pathlib.Path(DECISIONS).write_text(merged)
            run("git", "add", DECISIONS)
        if STATUS in conflicted:
            if run(sys.executable, str(pathlib.Path(__file__).resolve().parent / "pipeline.py"), "status", "--write").returncode != 0:
                return False
            run("git", "add", STATUS)
        r = run("git", "-c", "core.editor=true", "rebase", "--continue")
    return True


def main():
    for i in range(1, TRIES + 1):
        if not pull():
            return "push: the pull did not rebase cleanly; resolve it and run again"
        r = run("git", "push", "origin", "HEAD:main")
        if r.returncode == 0:
            return 0
        if not race(r.stderr):
            return 1
        print(f"push: origin/main moved during the gate (try {i} of {TRIES}); pulling again", file=sys.stderr)
    return f"push: main kept moving for {TRIES} tries; run again"


if __name__ == "__main__":
    sys.exit(main())
