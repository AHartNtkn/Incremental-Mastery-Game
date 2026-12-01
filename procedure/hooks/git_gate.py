#!/usr/bin/env python3
"""The commit, merge and push gates, and the snapshot of a sent ask: git hooks, not Claude Code hooks,
so they bind whoever commits in a clone where any procedure tool has run (verify.install_hooks sets
core.hooksPath to procedure/githooks). Pipeline review 1, F1-F2; ask-builder review 1, F4.

    git_gate.py commit   pre-commit and pre-merge-commit: export the index (what will be committed,
                         not the working tree) and run the verifier of HEAD on it with --commit.
    git_gate.py push     pre-push: for each pushed ref, export the pushed commit and run the
                         verifier of the remote's commit on it, with --commit against the remote's
                         commit. This covers what the commit gate cannot see: cherry-pick, revert,
                         am, rebase, and commits made where the hooks were not installed. When the
                         verifier passes and the push changes more than *.md and *.png files, it then
                         runs the test suites (SUITES) on the same export, in parallel; any failure
                         refuses the push. This is the project's only test gate: there is no CI
                         (decision 2026-11-30 "The push gate runs the test suites; there is no CI").
    git_gate.py msg F    commit-msg: refuse a subject line longer than SUBJECT characters; the detail
                         goes in the body after a blank line (decision 2026-11-30 "Packages are installed,
                         not tracked, and CI is split by cost": subjects averaged 316 characters). Then
                         refuse a kernel change that no added decision and no 'Licensed-by:' line in the
                         message licenses (note 115 R7); the push gate checks the same over the pushed
                         commits' messages.
    git_gate.py sent     post-commit: on main, copy each research ask the commit added to
                         /mnt/project-files/theory/ (committing sends it, A8).

Residual (W9): `git commit --no-verify` and `git push --no-verify` skip the gates; a clone where no
procedure tool ever ran has no hooks, and nothing checks its pushes. A push of prose and screenshots only
runs the verifier, not the suites. Only the tip of a pushed range is verified, not each commit.
When the verifier of HEAD is itself wrong, its fix is committed with --no-verify and the commit message
names the decisions.md entry that licenses it.
"""
import os, pathlib, shutil, subprocess, sys, tempfile

ZERO = "0" * 40
PROSE = (".md", ".png")
# (name, folder in the export, command, node_modules folders it needs linked from the clone)
SUITES = [
    ("python tests", ".", [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "procedure/tests", "game/tools",
                       "content/euclid-book1/procedure/tools"], []),
    ("interfaces typecheck and tests", "interfaces", ["sh", "-c", "npm run -s typecheck && npm test --silent"], ["interfaces"]),
    ("game typecheck and tests", "game", ["sh", "-c", "npm run -s typecheck && npm test --silent"], ["game", "interfaces"]),
]
SUBJECT = 72


def git(*a, **kw):
    return subprocess.run(["git", *a], capture_output=True, text=True, **kw)


def run_verifier(tree, verifier_rev, base, index=None, treeish=None, args=("--commit",), message=None):
    """Run verify.py as it was at verifier_rev on the files in tree, comparing against base. The checkout
    (VERIFY_WORKTREE) and what tree exports from it (VERIFY_TREEISH: the pushed commit; unset, the index)
    let it judge a file a stage read before it was committed by its stat there (note 115 R4)."""
    src = git("show", f"{verifier_rev}:procedure/verify.py")
    if src.returncode != 0:
        src = git("show", ":procedure/verify.py")          # the first commit that adds it
    env = dict(os.environ, GIT_DIR=os.path.abspath(git("rev-parse", "--git-dir").stdout.strip()),
               GIT_WORK_TREE=str(tree), VERIFY_BASE=base,
               VERIFY_WORKTREE=git("rev-parse", "--show-toplevel").stdout.strip())
    if treeish:
        env["VERIFY_TREEISH"] = treeish
    if index:
        env["GIT_INDEX_FILE"] = os.path.abspath(index)    # git may name it relative to the top (a cherry-pick does)
    if message:
        env["VERIFY_MESSAGE"] = os.path.abspath(message)   # the messages that license kernel changes (note 115 R7)
    r = subprocess.run([sys.executable, "-", *args], input=src.stdout, cwd=tree, env=env,
                       capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)


def report(code, out, what):
    errs = [l for l in out.splitlines() if l.startswith("ERROR") or "Traceback" in l or l.startswith("verify:")]
    if code != 0:
        sys.stderr.write(f"{what} refused by procedure/verify.py (the verifier before this change):\n" + "\n".join(errs[-30:]) +
                         "\nFix the inputs, rerun the stages, or license the kernel change with its decision (CLAUDE.md rule 13).\n")
    return code


def commit_gate():
    with tempfile.TemporaryDirectory() as t:
        r = git("checkout-index", "-a", "-f", f"--prefix={t}/")      # honours GIT_INDEX_FILE: what is staged
        if r.returncode != 0:
            sys.stderr.write(r.stderr); return 1
        has_head = git("rev-parse", "--verify", "-q", "HEAD").returncode == 0
        code, out = run_verifier(pathlib.Path(t), "HEAD" if has_head else ":", "HEAD", os.environ.get("GIT_INDEX_FILE"))
        return report(code, out, "Commit")


READS = r'''
import json, pathlib, sys
sys.path.insert(0, "procedure")
import verify as V
r = pathlib.Path(".").resolve()
out = {"docs/decisions.md"}                     # verify's headings and game/tools/constants.py's sources
for sub in V.subjects(r):
    b, spec = V.pipeline(sub, r)
    for st in spec["stages"]:
        out.update(V.expand(b, st.get("inputs", []), r))
def walk(x):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "source" and isinstance(v, str):
                out.add(v.split("#")[0])
            else:
                walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)
c = r / "game" / "constants.inputs.json"
if c.is_file():
    walk(json.loads(c.read_text()))
print("\n".join(sorted(out)))
'''


def read_by_tests(tree):
    """The prose files the suites read: every declared stage input, docs/decisions.md, every file
    game/constants.inputs.json cites as a source (pipeline review 24, gap 1), and every prose file the
    Python tests opened in this clone's last passing run (TRACE; review 25). None when it cannot be
    computed or no run was traced yet, which runs the suites."""
    if not (tree / "procedure" / "verify.py").is_file():
        return set()
    r = subprocess.run([sys.executable, "-c", READS], cwd=tree, capture_output=True, text=True,
                       env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
    if r.returncode != 0:
        return None
    traced = cache_file("reads")
    if (tree / "procedure" / "tests").is_dir() and not traced.is_file():
        return None                 # no traced run yet in this clone: every prose change runs the suites
    return set(r.stdout.split()) | (set(traced.read_text().split()) if traced.is_file() else set())


def needs_suites(tree, base, local):
    """Run the suites unless every change is an edit of a *.md or *.png file the suites do not read.
    A deleted or renamed file always counts: a source may name it."""
    rows = [l.split("\t") for l in git("diff", "--name-status", base, local).stdout.splitlines() if l]
    if any(r[0][0] in "DR" or not r[-1].endswith(PROSE) for r in rows):
        return True
    reads = read_by_tests(tree)
    return reads is None or any(r[-1] in reads for r in rows)


def code_key(tree, local):
    """The pushed tree with the prose the suites do not read left out, as git names that tree: a rebase over
    another thread's prose push keeps the key, so a retried push does not rerun suites that already passed
    on it. Git's own name for the tree, never a digest of ours (note 115 R2)."""
    reads = read_by_tests(tree) or set()
    names = git("ls-tree", "-r", "--name-only", "-z", local).stdout.split("\0")
    drop = [n for n in names if n and n.endswith(PROSE) and n not in reads]
    with tempfile.TemporaryDirectory() as t:
        env = dict(os.environ, GIT_INDEX_FILE=os.path.join(t, "index"))
        git("read-tree", local, env=env)
        git("update-index", "--force-remove", "-z", "--stdin", input="\0".join(drop) + "\0", env=env)
        return git("write-tree", env=env).stdout.strip()


def cache_file(kind="passed"):
    return pathlib.Path(git("rev-parse", "--git-common-dir").stdout.strip()).resolve() / f"push-gate-{kind}"


def passed(kind="passed"):
    f = cache_file(kind)
    return set(f.read_text().split()) if f.is_file() else set()


def remember(key, kind="passed"):
    keys = (list(passed(kind)) + [key])[-200:]
    cache_file(kind).write_text("\n".join(keys) + "\n")


# Installed into the Python suite's processes: records every prose file under the export they open, so
# the read set is what the tests actually read (pipeline review 25, item 1), not a hand list.
TRACE = '''
import atexit, os, sys
_root, _out, _seen, _busy = os.environ["GATE_TREE"], os.environ["GATE_READS"], set(), [False]
def _hook(event, args):
    if event == "open" and not _busy[0] and args and isinstance(args[0], (str, bytes)):
        p = os.path.abspath(os.fsdecode(args[0]))
        if p.startswith(_root + os.sep) and p.endswith((".md", ".png")):
            _seen.add(os.path.relpath(p, _root))
def _flush():
    _busy[0] = True
    if _seen:
        with open(_out, "a") as f:
            f.write("\\n".join(sorted(_seen)) + "\\n")
sys.addaudithook(_hook)
atexit.register(_flush)
'''


# A suite that exits with these or prints these failed for its environment, not its code (pipeline review 26 F1)
ENV_CODES = (126, 127)
ENV_SIGNS = ("No space left on device", "ENOSPC", "command not found", "No module named pytest",
             "No module named 'pytest'", "Cannot find module", "node_modules is missing")


def suites(tree, top, only=None):
    """Run SUITES (or those named in only) on the export tree, in parallel. Returns (code, message,
    blamed): blamed is True only when a suite ran and failed for its code, never for a missing package,
    a full disk or a missing command, so only such a failure is recorded against the code. A suite whose
    folder or paths are absent from the tree is skipped (a scratch repository in the tests has none)."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    trace = tree.parent / "trace"
    trace.mkdir(exist_ok=True)
    (trace / "sitecustomize.py").write_text(TRACE)
    reads = tree.parent / "reads.txt"
    reads.write_text("")
    pyenv = dict(env, PYTHONPATH=os.pathsep.join(filter(None, [str(trace), env.get("PYTHONPATH")])),
                 GATE_TREE=str(tree.resolve()), GATE_READS=str(reads))
    runs = []
    for name, folder, cmd, mods in SUITES:
        if only is not None and name not in only:
            continue
        here = tree / folder
        if folder == "." and not (tree / "procedure" / "tests").is_dir():
            continue
        if folder != "." and not (here / "package.json").is_file():
            continue
        cmd = [c for c in cmd if not c.endswith("/tools") or (tree / c).is_dir()]   # a suite folder the export lacks
        for m in mods:
            src = top / m / "node_modules"
            if not src.is_dir():
                return 1, f"{m}/node_modules is missing: run bash procedure/env-setup.sh, then push again", False
            if (tree / m / "package.json").is_file() and not (tree / m / "node_modules").exists():
                (tree / m / "node_modules").symlink_to(src)
        runs.append((name, subprocess.Popen(cmd, cwd=here, env=pyenv if folder == "." else env,
                                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
    failed, blamed = [], False
    for name, p in runs:
        out, _ = p.communicate()
        if p.returncode != 0:
            failed.append(f"--- {name} failed:\n" + "\n".join(out.splitlines()[-40:]))
            blamed |= p.returncode not in ENV_CODES and not any(sign in out for sign in ENV_SIGNS)
    if not failed and any(n == "python tests" for n, _ in runs):
        cache_file("reads").write_text(reads.read_text())     # the read set of the last passing run
    return (1, "\n".join(failed), blamed) if failed else (0, "", False)


def trace_head():
    """Record the Python suite's read set on HEAD's tree, so a fresh clone's first prose push needs no
    suite run (pipeline review 26). env-setup.sh starts it in the background; it writes only on a pass."""
    top = pathlib.Path(git("rev-parse", "--show-toplevel").stdout.strip())
    with tempfile.TemporaryDirectory() as t:
        tree = pathlib.Path(t) / "tree"
        tree.mkdir()
        r = subprocess.run(f"git archive HEAD | tar -x -C '{tree}'", shell=True, cwd=top)
        if r.returncode != 0:
            return 1
        code, out, _ = suites(tree, top, only={"python tests"})
        return code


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
            msgs = pathlib.Path(t) / "messages"
            msgs.write_text(git("log", "--format=%B", local if base == f"{local}^" else f"{base}..{local}",
                                *(["-1"] if base == f"{local}^" else [])).stdout)
            code, out = run_verifier(tree, base, base, str(idx), local, message=str(msgs))
            worst = max(worst, report(code, out, f"Push of {parts[2]} ({local[:8]})"))
            if code == 0 and needs_suites(tree, base, local):
                key = code_key(tree, local)
                if key in passed():
                    print(f"push gate: the suites already passed on this code ({key[:12]}); not rerun")
                    continue
                if key in passed("failed"):
                    # a pass on code that has failed once is luck (a test at its timeout): never rerun it
                    sys.stderr.write(f"Push of {parts[2]} ({local[:8]}) refused: a test suite failed on this exact code "
                                     f"({key[:12]}) and is not rerun. Change the code (the test, or its time limit) and push again.\n")
                    worst = max(worst, 1)
                    continue
                top = pathlib.Path(git("rev-parse", "--show-toplevel").stdout.strip())
                code, out, blamed = suites(tree, top)
                if code:
                    hint = ("\nA test timed out: its time is too close to its limit under the gate's parallel suites; "
                            "give it a limit that holds, or make it faster.") if "timed out" in out else ""
                    sys.stderr.write(f"Push of {parts[2]} ({local[:8]}) refused: a test suite fails on the pushed tree.\n{out}{hint}\n")
                    if blamed:
                        remember(key, "failed")
                else:
                    remember(key)
                worst = max(worst, code)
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
    if len(subject) > SUBJECT and not subject.startswith(("Merge ", "Revert ")):
        sys.stderr.write(f"Commit refused: the subject line is {len(subject)} characters; keep it to {SUBJECT}. Put the "
                         f"detail in the body after a blank line:\n  git commit -m '<short subject>' -m '<detail>'\n")
        return 1
    return licence(path)


def licence(path):
    """commit-msg: a kernel file the commit changes is licensed by an entry it adds or by a 'Licensed-by:'
    line in its message (note 115 R7), judged by HEAD's verifier on what is staged."""
    if git("rev-parse", "--verify", "-q", "HEAD").returncode != 0:
        return 0
    with tempfile.TemporaryDirectory() as t:
        r = git("checkout-index", "-a", "-f", f"--prefix={t}/")
        if r.returncode != 0:
            sys.stderr.write(r.stderr); return 1
        code, out = run_verifier(pathlib.Path(t), "HEAD", "HEAD", os.environ.get("GIT_INDEX_FILE"),
                                 args=("--license", os.path.abspath(path)))
        return report(code, out, "Commit")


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
    if mode == "trace":
        sys.exit(trace_head())
    if mode == "sent":
        sys.exit(sent())
    sys.exit(f"usage: {sys.argv[0]} commit|push|msg F|trace|sent")
