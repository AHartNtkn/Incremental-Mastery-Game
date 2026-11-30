#!/usr/bin/env python3
"""Note 92 §3, measurement M11 (input of decision C7, what a change to a tool
or rule must carry): what each kernel change carried, what it cost, what the
gates refused, and which kernel changes later reviews found defective.

A kernel change is a file change, in a commit, to a path listed in
procedure/kernel.json's "files" at the commit's parent or at the commit (the
commit that first blesses a file counts). Everything is computed from git;
the only hand-written input is the m6-fixes.csv of M6 (which commits fixed
which tool defects).

(a) Carried. A merge counts only where its file differs from the merged branch
    too, or the branch had no kernel. For each kernel change: the kernel.json entry for the file at
    the commit (re-blessed in this commit when its sha256 is the file's), its
    `because`, and the class (procedure / subject). The carry is
    - "new entry, licenses it": decisions.md gains in this commit a heading
      whose text matches `because`, and an added **Licenses:** line names
      the file;
    - "new entry, no licence line": a heading is added and matched, but no
      added Licenses line names the file;
    - "cites existing entry": `because` matches a decisions.md heading that
      was already there at the parent;
    - "cites another text": blessed, with a `because` that is no decisions.md
      heading (a note, a review, a file);
    - "not blessed here": the commit leaves the file's blessing stale (a
      later commit blesses it, or nothing does).
(b) Time. A kernel commit's gap is the time since its thread's previous
    commit (Claude-Session trailer; m4's thread map). Gaps are compared for
    kernel commits that added an entry, kernel commits that cited one, and
    the same threads' other commits; the excess median is the time the entry
    and blessing are taken to cost. A blessing made in a separate later
    commit is timed from the kernel commit to that commit.
(c) Refusals. Refusals that stopped a commit leave no trace in git. What is
    measured: (1) the gate replayed on every kernel commit (the parent's
    verify.py with --commit on the commit's tree against its parent, as
    procedure/hooks/git_gate.py runs it), so a commit that landed although
    the gate rejects it shows where the gate was not in force; (2) commit
    messages that report a refusal, --no-verify, or a blessing made after a
    refusal.
(d) Kernel defects. Each tool defect of M6 whose fix changed a kernel file
    is blamed to the commits that wrote the changed lines (m6.hunks and
    m6.blame); the carry of that commit for that file is joined from (a).
    For every defect class, M1's introducing commit is also joined when it
    changed a kernel file.

--csv OUT writes one row per kernel change. Replaying the gate takes about
two seconds a commit; --no-replay skips it.

Usage: python3 docs/process-measurements/92/m11.py [--repo PATH] [--csv OUT] [--no-replay]
"""
import argparse
import csv
import fnmatch
import hashlib
import json
import os
import re
import statistics
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402
import m4  # noqa: E402
import m6  # noqa: E402

KERNEL = "procedure/kernel.json"
DECISIONS = "docs/decisions.md"
FIRST = "3492f95a"   # the commit that created the kernel (note 66)
HOOKS_COMMIT = "0441fc3d"   # the git hooks become the commit gate (tool reviews 1); before it nothing refused
LICENCE_RULE = "9a688d66"   # from here a new entry must name the file on its Licenses line (tool reviews 2, R2)


def git(repo, *a, check=True):
    r = subprocess.run(["git", *a], cwd=repo, capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(r.stderr)
    return r.stdout


def norm(s):
    s = re.sub(r"^\s*#+\s*", "", s or "")
    s = re.sub(r"^\d{4}-\d{2}-\d{2}[.:]?\s*", "", s.strip())
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def headings(text):
    return {norm(l) for l in text.splitlines() if l.startswith("## ")}


def kernel_at(repo, rev, cache):
    if rev not in cache:
        try:
            cache[rev] = json.loads(git(repo, "show", f"{rev}:{KERNEL}"))["files"]
        except Exception:
            cache[rev] = {}
    return cache[rev]


def blob_sha256(repo, rev, path):
    r = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=repo, capture_output=True)
    return hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 else None


def replay(repo, c):
    """The commit gate of the parent run on the commit: (exit code, errors)."""
    p = c + "^"
    src = subprocess.run(["git", "show", f"{p}:procedure/verify.py"], cwd=repo, capture_output=True, text=True)
    if src.returncode:
        return None, "no verifier at the parent"
    with tempfile.TemporaryDirectory() as d:
        a = subprocess.Popen(["git", "archive", c], cwd=repo, stdout=subprocess.PIPE)
        subprocess.run(["tar", "-x", "-C", d], stdin=a.stdout, check=True)
        a.wait()
        env = dict(os.environ, GIT_DIR=os.path.join(repo, ".git"), GIT_WORK_TREE=d, VERIFY_BASE=p,
                   GIT_INDEX_FILE=os.path.join(d, ".replay-index"))
        subprocess.run(["git", "read-tree", c], cwd=d, env=env, check=True)
        r = subprocess.run([sys.executable, "-", "--commit"], input=src.stdout, cwd=d, env=env,
                           capture_output=True, text=True)
        errs = [l for l in (r.stdout + r.stderr).splitlines() if l.lower().startswith("error")]
        return r.returncode, errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--csv")
    ap.add_argument("--no-replay", action="store_true")
    a = ap.parse_args()
    repo = str(Path(a.repo))
    if git(repo, "rev-parse", "--is-shallow-repository").strip() == "true":
        sys.exit("the clone is shallow; run `git fetch --unshallow` first")
    threads = json.loads((HERE / "m4-waits.json").read_text())["threads"]

    log = git(repo, "log", "--no-merges", "--reverse", "--name-only",
              "--format=@@%H|%aI|%an|%(trailers:key=Claude-Session,valueonly,separator=;)|%s",
              f"{FIRST}^..HEAD")
    commits, cur = [], None
    for line in log.splitlines():
        if line.startswith("@@"):
            sha, at, an, tr, subj = line[2:].split("|", 4)
            cur = dict(sha=sha, at=m4.ts(at), who=m1.actor(threads, (an, tr.strip())), subj=subj, paths=[])
            commits.append(cur)
        elif line.strip() and cur:
            cur["paths"].append(line.strip())

    mlog = git(repo, "log", "--merges", "--reverse",
               "--format=@@%H|%P|%aI|%an|%(trailers:key=Claude-Session,valueonly,separator=;)|%s", f"{FIRST}^..HEAD")
    for line in mlog.splitlines():
        if not line.startswith("@@"):
            continue
        sha, parents, at, an, tr, subj = line[2:].split("|", 5)
        p1, p2 = parents.split()[:2]
        paths = git(repo, "diff", "--name-only", p1, sha).split()
        commits.append(dict(sha=sha, at=m4.ts(at), who=m1.actor(threads, (an, tr.strip())), subj=subj,
                            paths=paths, merge=(p1, p2)))
    commits.sort(key=lambda c: c["at"])
    kcache, rows = {}, []
    by_thread = defaultdict(list)
    for c in commits:
        by_thread[c["who"]].append(c)
    prev_of = {}
    for t, cs in by_thread.items():
        for x, y in zip(cs, cs[1:]):
            prev_of[y["sha"]] = x
    for c in commits:
        kp = kernel_at(repo, c["merge"][0] if c.get("merge") else c["sha"] + "^", kcache)
        kc = kernel_at(repo, c["sha"], kcache)
        touched = [p for p in c["paths"] if p in kp or p in kc]
        if c.get("merge"):
            # A merge carries a kernel change of its own only where its file differs from the merged
            # branch too (a resolution), or where the branch had no kernel (made before the gate existed).
            p1, p2 = c["merge"]
            nok = not kernel_at(repo, p2, kcache)
            touched = [p for p in touched if nok or blob_sha256(repo, c["sha"], p) != blob_sha256(repo, p2, p)]
        c["kernel"] = touched
        if not touched:
            continue
        par = c["merge"][0] if c.get("merge") else c["sha"] + "^"
        dec_diff = git(repo, "diff", par, c["sha"], "--", DECISIONS, check=False) \
            if DECISIONS in c["paths"] else ""
        added = [l[1:] for l in dec_diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
        new_heads = {norm(l) for l in added if l.startswith("## ")}
        lic = " ".join(l for l in added if "Licenses:" in l)
        try:
            old_heads = headings(git(repo, "show", f"{par}:{DECISIONS}"))
        except RuntimeError:
            old_heads = set()
        prev = prev_of.get(c["sha"])
        for p in touched:
            e = kc.get(p) or {}
            now = blob_sha256(repo, c["sha"], p)
            blessed = bool(e) and e.get("sha256") == now and (kp.get(p) or {}).get("sha256") != now
            lic_rule = subprocess.run(["git", "merge-base", "--is-ancestor", LICENCE_RULE, c["sha"]], cwd=repo).returncode == 0
            because = e.get("because", "")
            b = norm(because)
            if not blessed:
                carry = "not blessed here"
            elif b and b in new_heads and b not in old_heads:
                carry = ("new entry, licenses it" if (p in lic or Path(p).name in lic) else
                         "new entry, no licence line" if lic_rule else "new entry (licence line not yet required)")
            elif b and b in old_heads:
                carry = "cites existing entry"
            else:
                carry = "cites another text"
            rows.append(dict(commit=c["sha"][:8], time=c["at"].isoformat(timespec="minutes"), thread=c["who"],
                             file=p, klass=e.get("class") or (kp.get(p) or {}).get("class", ""),
                             carry=carry, because=because, merge="yes" if c.get("merge") else "",
                             gap_minutes=round((c["at"] - prev["at"]).total_seconds() / 60, 1) if prev else "",
                             subject=c["subj"]))

    # Blessings in a later commit: the first later commit that blesses the file at the hash this commit left.
    later = []
    for r in rows:
        if r["carry"] != "not blessed here":
            continue
        c = next(x for x in commits if x["sha"].startswith(r["commit"]))
        h = blob_sha256(repo, c["sha"], r["file"])
        for y in commits[commits.index(c) + 1:]:
            if KERNEL in y["paths"]:
                e = kernel_at(repo, y["sha"], kcache).get(r["file"]) or {}
                if e.get("sha256") == h:
                    later.append((r, y, (y["at"] - c["at"]).total_seconds() / 60))
                    r["blessed_later"] = f"{y['sha'][:8]} after {round((y['at'] - c['at']).total_seconds() / 60, 1)} min"
                    break
            if r["file"] in y["paths"]:
                r["blessed_later"] = "never at this hash (changed again first)"
                break
        else:
            r.setdefault("blessed_later", "never")

    kc_commits = [c for c in commits if c["kernel"]]
    head = git(repo, "rev-parse", "--short", "HEAD").strip()
    print(f"M11 at {head}: {len(kc_commits)} commits changed a kernel file "
          f"({sum(1 for c in kc_commits if c.get('merge'))} of them merges carrying a change of their own) "
          f"({len(rows)} file changes), from {FIRST} (the kernel's first commit) to HEAD\n")

    print("(a) What each kernel file change carried:")
    for k in ("procedure", "subject"):
        cnt = Counter(r["carry"] for r in rows if r["klass"] == k)
        print(f"  {k:9} " + ", ".join(f"{x} {n}" for x, n in cnt.most_common()))
    per_commit = Counter()
    for c in kc_commits:
        cs = {r["carry"] for r in rows if r["commit"] == c["sha"][:8]}
        per_commit["new entry" if any(x.startswith("new entry") for x in cs) else
                   "cites existing" if "cites existing entry" in cs else
                   "cites another text" if "cites another text" in cs else "not blessed"] += 1
    print("  by commit (strongest carry among its files): " + ", ".join(f"{x} {n}" for x, n in per_commit.most_common()))
    lb = Counter(r.get("blessed_later", "") .split(" after")[0] if r.get("blessed_later", "").startswith(("never",)) else
                 ("blessed in a later commit" if r.get("blessed_later") else "") for r in rows if r["carry"] == "not blessed here")
    print("  of the changes not blessed in their own commit: " + ", ".join(f"{x} {n}" for x, n in lb.most_common()))

    print("\n(b) Time: gap since the same thread's previous commit (minutes, median [IQR], n)")
    def desc(xs):
        xs = sorted(xs)
        if not xs:
            return "n 0"
        q = statistics.quantiles(xs, n=4, method="inclusive") if len(xs) > 1 else [xs[0]] * 3
        return f"{statistics.median(xs):6.1f} [{q[0]:.1f}, {q[2]:.1f}] n {len(xs)}"
    kthreads = {c["who"] for c in kc_commits}
    groups = {"kernel, new entry": [], "kernel, cites existing": [], "kernel, other": [], "same threads, no kernel file": []}
    for c in commits:
        if c["who"] not in kthreads or c["sha"] not in prev_of or c.get("merge"):
            continue
        g = (c["at"] - prev_of[c["sha"]]["at"]).total_seconds() / 60
        if not c["kernel"]:
            groups["same threads, no kernel file"].append(g)
            continue
        cs = {r["carry"] for r in rows if r["commit"] == c["sha"][:8]}
        key = ("kernel, new entry" if any(x.startswith("new entry") for x in cs) else
               "kernel, cites existing" if "cites existing entry" in cs else "kernel, other")
        groups[key].append(g)
    for k, xs in groups.items():
        print(f"  {k:30} {desc(xs)}")
    base = statistics.median(groups["same threads, no kernel file"])
    for k in ("kernel, new entry", "kernel, cites existing"):
        if groups[k]:
            print(f"  excess median, {k}: {statistics.median(groups[k]) - base:+.1f} min")
    if later:
        print(f"  blessings made in a later commit: {len(later)}, delay {desc([d for _, _, d in later])}")

    print("\n(c) Refusals")
    msg = [c for c in commits if re.search(r"no-verify|refused by the (gate|hook|verifier)|verif\w* (refus|reject)|"
                                           r"hook (refus|reject)|unblessed|bless(ed|ing)? (after|at)", c["subj"], re.I)]
    print(f"  commit subjects that report a gate refusal, --no-verify or a late blessing: {len(msg)}")
    for c in msg:
        print(f"    {c['sha'][:8]} {c['subj'][:150]}")
    refused = []
    if not a.no_replay:
        for c in kc_commits:
            if c.get("merge"):
                c["gate"] = "merge (not replayed)"
                continue
            rc, errs = replay(repo, c["sha"])
            in_force = subprocess.run(["git", "merge-base", "--is-ancestor", HOOKS_COMMIT, c["sha"] + "^"],
                                      cwd=repo).returncode == 0
            c["gate"] = ("no verifier" if rc is None else "passes" if rc == 0 else
                         "refuses (gate in force: landed past it)" if in_force else "refuses (before the gate existed)")
            if rc:
                refused.append((c, errs))
        cnt = Counter(c["gate"] for c in kc_commits)
        print("  the parent's gate replayed on each kernel commit: " + ", ".join(f"{k} {n}" for k, n in cnt.items()))
        for c, errs in refused:
            kinds = Counter(re.sub(r"procedure/\S+|content/\S+|'[^']*'|\([^)]*\)", "…", e)[:110] for e in errs)
            print(f"    {c['sha'][:8]} {c['at']:%m-%d %H:%M} {c['gate']}: {len(errs)} errors, "
                  + "; ".join(f"{n}× {k}" for k, n in kinds.most_common(2)))
        for r in rows:
            r["gate_replay"] = next(c["gate"] for c in kc_commits if c["sha"].startswith(r["commit"]))

    print("\n(d) Kernel-file defects found by later reviews")
    fixes = list(csv.DictReader(open(HERE / "m6-fixes.csv", newline="")))
    carry_of = {(r["commit"], r["file"]): r["carry"] for r in rows}
    full = {c["sha"][:8]: c for c in commits}
    blamed = []
    for f in fixes:
        if not f["fix_commits"]:
            continue
        for fx in f["fix_commits"].split(";"):
            fx = git(repo, "rev-parse", fx).strip()
            kp = kernel_at(repo, fx + "^", kcache)
            changed = [p for p in git(repo, "diff-tree", "--no-commit-id", "-r", "--name-only", fx).split() if p in kp]
            code = [p for p in changed if "test" not in Path(p).name] or changed
            for p in code:
                for st, n in m6.hunks(Path(repo), fx, p):
                    for b in m6.blame(Path(repo), fx, p, st, n):
                        blamed.append((f["review_file"], f["label"], b[:8], p))
    per_def = defaultdict(Counter)
    for rf, lab, b, p in blamed:
        k = carry_of.get((b, p))
        if k is None:
            k = "before the kernel" if b not in full else "not a kernel change then"
        per_def[(rf, lab)][k] += 1
    maj = Counter(c.most_common(1)[0][0] for c in per_def.values())
    print(f"  tool defects whose fix changed a kernel file: {len(per_def)} (of {len(fixes)} in m6-fixes.csv)")
    print("  by the carry of the change their fix's lines were written in (majority of blamed lines): "
          + ", ".join(f"{k} {n}" for k, n in maj.most_common()))
    allc = Counter(r["carry"] for r in rows)
    for k in ("new entry, licenses it", "new entry, no licence line", "new entry (licence line not yet required)",
              "cites existing entry", "cites another text", "not blessed here"):
        d = sum(1 for c in per_def.values() if c.most_common(1)[0][0] == k)
        if allc[k]:
            print(f"    {k:28} {d:3} defects / {allc[k]:4} kernel file changes = {d / allc[k]:.3f}")

    R = m1.record(Path(repo))
    intro = Counter()
    for r in R["rows"]:
        if r["defect"] == "yes" and r["class"] != "carried" and r.get("_intro"):
            sha = r["_intro"][1][:8]
            ks = [x for x in rows if x["commit"] == sha]
            if ks:
                intro[(r["kind"], ks[0]["carry"])] += 1
    print("  every defect class, by M1's introducing commit when that commit changed a kernel file:")
    for (k, cr), n in sorted(intro.items()):
        print(f"    {k:8} {cr:28} {n}")

    if refused:
        print("\n(c) Each replayed refusal, classified (W1: did the refused commit write lines a later review found defective?)")
        m1_intro = defaultdict(list)
        for r in R["rows"]:
            if r["defect"] == "yes" and r["class"] != "carried" and r.get("_intro"):
                m1_intro[r["_intro"][1][:8]].append(f"{r['review_file'].split('/')[-1]} {r['label']}")
        for c, errs in refused:
            s8 = c["sha"][:8]
            hit = sorted({f"{rf.split('/')[-1]} {lab}" for (rf, lab), cnt in per_def.items() if s8 in
                          {b for x, y, b, _ in blamed if (x, y) == (rf, lab)}} | set(m1_intro.get(s8, [])))
            what = Counter("missing entry or blessing" if re.search(r"bless|decisions\.md|licen|sha256|kernel", e, re.I)
                           else "other" for e in errs)
            verdict = ("stopped a change later shown defective" if hit else
                       "only a missing entry or blessing" if set(what) == {"missing entry or blessing"} else
                       "refused for other reasons; no later defect")
            print(f"    {s8} {verdict}: errors {dict(what)}" + (f"; defects {', '.join(hit)}" if hit else ""))
            c["refusal_class"] = verdict
        for r in rows:
            r["refusal_class"] = next((c.get("refusal_class", "") for c in kc_commits if c["sha"].startswith(r["commit"])), "")

    if a.csv:
        cols = ["commit", "time", "thread", "merge", "file", "klass", "carry", "because", "blessed_later", "gap_minutes",
                "gate_replay", "refusal_class", "subject"]
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
