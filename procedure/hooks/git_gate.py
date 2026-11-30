#!/usr/bin/env python3
"""The commit, merge and push gates, and the snapshot of a sent ask: git hooks, not Claude Code hooks,
so they bind whoever commits in a clone where any procedure tool has run (verify.install_hooks sets
core.hooksPath to procedure/githooks). Pipeline review 1, F1-F2; ask-builder review 1, F4.

    git_gate.py commit   pre-commit and pre-merge-commit: export the index (what will be committed,
                         not the working tree) and run the verifier of HEAD on it with --commit.
    git_gate.py push     pre-push: for each pushed ref, export the pushed commit and run the
                         verifier of the remote's commit on it, with --commit against the remote's
                         commit. This covers what the commit gate cannot see: cherry-pick, revert,
                         am, rebase, and commits made where the hooks were not installed.
    git_gate.py msg F    commit-msg: refuse a subject line longer than SUBJECT characters; the detail
                         goes in the body after a blank line (decision 2026-11-30 "Packages are installed,
                         not tracked, and CI is split by cost": subjects averaged 316 characters).
    git_gate.py sent     post-commit: on main, copy each research ask the commit added to
                         /mnt/project-files/theory/ (committing sends it, A8).

Residual (W9): `git commit --no-verify` and `git push --no-verify` skip the gates; a clone where no
procedure tool ever ran has no hooks. Only the tip of a pushed range is verified, not each commit.
When the verifier of HEAD is itself wrong, its fix is committed with --no-verify and the commit message
names the decisions.md entry that licenses it.
"""
import os, pathlib, shutil, subprocess, sys, tempfile

ZERO = "0" * 40
SUBJECT = 72


def git(*a, **kw):
    return subprocess.run(["git", *a], capture_output=True, text=True, **kw)


def run_verifier(tree, verifier_rev, base, index=None):
    """Run verify.py as it was at verifier_rev on the files in tree, comparing against base."""
    src = git("show", f"{verifier_rev}:procedure/verify.py")
    if src.returncode != 0:
        src = git("show", ":procedure/verify.py")          # the first commit that adds it
    env = dict(os.environ, GIT_DIR=os.path.abspath(git("rev-parse", "--git-dir").stdout.strip()),
               GIT_WORK_TREE=str(tree), VERIFY_BASE=base)
    if index:
        env["GIT_INDEX_FILE"] = index
    r = subprocess.run([sys.executable, "-", "--commit"], input=src.stdout, cwd=tree, env=env,
                       capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)


def report(code, out, what):
    errs = [l for l in out.splitlines() if l.startswith("ERROR") or "Traceback" in l or l.startswith("verify:")]
    if code != 0:
        sys.stderr.write(f"{what} refused by procedure/verify.py (the verifier before this change):\n" + "\n".join(errs[-30:]) +
                         "\nFix the inputs, rerun the stages, or bless the kernel change with its decision (CLAUDE.md rule 13).\n")
    return code


def commit_gate():
    with tempfile.TemporaryDirectory() as t:
        r = git("checkout-index", "-a", "-f", f"--prefix={t}/")      # honours GIT_INDEX_FILE: what is staged
        if r.returncode != 0:
            sys.stderr.write(r.stderr); return 1
        has_head = git("rev-parse", "--verify", "-q", "HEAD").returncode == 0
        code, out = run_verifier(pathlib.Path(t), "HEAD" if has_head else ":", "HEAD", os.environ.get("GIT_INDEX_FILE"))
        return report(code, out, "Commit")


def push_gate(lines):
    worst = 0
    for line in lines:
        parts = line.split()
        if len(parts) != 4 or parts[1] == ZERO:
            continue
        local, remote = parts[1], parts[3]
        base = remote if remote != ZERO and git("cat-file", "-e", remote).returncode == 0 else f"{local}^"
        with tempfile.TemporaryDirectory() as t:
            tree, idx = pathlib.Path(t) / "tree", pathlib.Path(t) / "index"
            tree.mkdir()
            env = dict(os.environ, GIT_INDEX_FILE=str(idx))
            git("read-tree", local, env=env)
            git("checkout-index", "-a", "-f", f"--prefix={tree}/", env=env)
            code, out = run_verifier(tree, base, base, str(idx))
            worst = max(worst, report(code, out, f"Push of {parts[2]} ({local[:8]})"))
    return worst


def msg(path):
    lines = [l for l in pathlib.Path(path).read_text().splitlines() if not l.startswith("#")]
    while lines and not lines[0].strip():
        lines.pop(0)
    para = []                       # git's subject (%s) is the first paragraph, its lines joined by spaces
    for l in lines:
        if not l.strip():
            break
        para.append(l.strip())
    subject = " ".join(para)
    if len(subject) <= SUBJECT or subject.startswith(("Merge ", "Revert ")):
        return 0
    sys.stderr.write(f"Commit refused: the subject line is {len(subject)} characters; keep it to {SUBJECT}. Put the "
                     f"detail in the body after a blank line:\n  git commit -m '<short subject>' -m '<detail>'\n")
    return 1


def sent():
    if git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip() != "main":
        return 0
    dest = pathlib.Path(os.environ.get("ASK_SNAPSHOT_DIR", "/mnt/project-files/theory"))  # tests set it
    if not dest.parent.is_dir():
        return 0
    added = git("diff-tree", "--no-commit-id", "--name-only", "--diff-filter=A", "-r", "--root", "HEAD").stdout.split()
    top = pathlib.Path(git("rev-parse", "--show-toplevel").stdout.strip())
    for f in added:
        if f.startswith("docs/theory/") and "-open-problem-" in f and f.endswith(".md"):
            dest.mkdir(exist_ok=True)
            shutil.copy(top / f, dest / pathlib.Path(f).name)
            print(f"sent: snapshot for the researchers at {dest / pathlib.Path(f).name}")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "commit":
        sys.exit(commit_gate())
    if mode == "push":
        sys.exit(push_gate(sys.stdin.read().splitlines()))
    if mode == "msg":
        sys.exit(msg(sys.argv[2]))
    if mode == "sent":
        sys.exit(sent())
    sys.exit(f"usage: {sys.argv[0]} commit|push|msg F|sent")
