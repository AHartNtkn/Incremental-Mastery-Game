#!/usr/bin/env python3
"""Note 92 §2.4, measurement M6: who wrote the code each tool defect's fix
changed (decision C4's quality term, by blame rather than by M1's
last-commit approximation; theory review 1 of §4.3, F2).

Hand-written input: m6-fixes.csv names, for each tool defect of
m1-findings.csv (kind tool, class defect), the commit or commits that fixed
it, read from the commit messages and the review that followed.

Computed here, nothing typed:

1. For each fix commit, the hunks it changed in the reviewed tool's files
   (owners.json at the fix's parent; tests and pipeline records left out).
   Each hunk's old lines are blamed at the fix's parent; a hunk that only
   adds lines is blamed on the line it was added after (its anchor).
2. Each blamed commit's thread (Claude-Session trailer, m4's thread map) is
   classed as the tool's builder or another thread by owners.json at that
   commit's parent (or, for the commit that first lists the tool, as that
   commit leaves it). Code from before owners.json, or in a file it did not
   yet list, has no builder and is reported apart.
3. Each defect is split over the classes in proportion to its blamed lines
   (a defect whose fix touched 3 builder lines and 1 other line counts 0.75
   and 0.25), and is also given to its majority class.
4. Defects per tool-file change for each class, with m4's change counts
   (file changes to a tool's files while owners.json existed), and a one-sided
   95% upper bound on each rate (exact Poisson).

Residuals: a commit that fixed several findings of one tool gives each the
same blame; a fix that adds a missing check blames the code beside it, which
may not be where the defect was made.

Usage: python3 docs/process-measurements/92/m6.py [--repo PATH] [--csv OUT]
"""
import argparse
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402
import m4  # noqa: E402


# The translate stage's code lives under book1-tools; its tool reviews judge it.
BLAME_ALIASES = {"book1-translate": ["book1-translate", "book1-tools"]}


def git(repo, *a):
    return m4.git(repo, *a)


def poisson_upper(k, conf=0.95):
    """Least λ with P(X <= k; λ) <= 1 - conf (one-sided exact upper bound)."""
    def cdf(lam):
        term = total = math.exp(-lam)
        for i in range(1, int(k) + 1):
            term *= lam / i
            total += term
        return total
    lo, hi = 0.0, max(10.0, 10 * (k + 1))
    for _ in range(200):
        mid = (lo + hi) / 2
        if cdf(mid) > 1 - conf:
            lo = mid
        else:
            hi = mid
    return hi


def hunks(repo, fix, path):
    """Old-side (start, count) of each hunk of `fix` in `path`."""
    out = git(repo, "diff", "-U0", f"{fix}^", fix, "--", path)
    return [(int(m.group(1)), int(m.group(2) or 1))
            for m in re.finditer(r"^@@ -(\d+)(?:,(\d+))? \+", out, re.M)]


def blame(repo, fix, path, start, count):
    if count == 0:
        start, count = max(start, 1), 1
    try:
        out = git(repo, "blame", "--porcelain", "-L", f"{start},+{count}", f"{fix}^", "--", path)
    except Exception:
        return []
    return re.findall(r"^([0-9a-f]{40}) \d+ \d+", out, re.M)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--csv")
    a = ap.parse_args()
    repo = Path(a.repo)
    if git(repo, "rev-parse", "--is-shallow-repository").strip() == "true":
        sys.exit("the clone is shallow; run `git fetch --unshallow` first")
    threads = json.loads((HERE / "m4-waits.json").read_text())["threads"]
    title_of = {lab.split(" (", 1)[1].rstrip(")"): lab for lab in threads.values() if " (" in lab}
    fixes = list(csv.DictReader(open(HERE / "m6-fixes.csv", newline="")))
    cache = {}

    def who(sha):
        line = git(repo, "show", "-s", "--format=%an|%(trailers:key=Claude-Session,valueonly,separator=;)", sha).strip()
        author, tr = line.split("|", 1)
        return m1.actor(threads, (author, tr.strip()))

    def klass(sha, path):
        """builder / other thread by owners.json at the commit's parent; code from
        before owners.json, or in a file it did not yet list, has no builder."""
        ow = m4.owners_at(repo, sha, cache)
        act = who(sha)
        if ow is None:
            return "before owners.json", act
        tid, builder = m4.tool_of(path, m4.tool_globs(ow))
        if not tid:
            # A tool's first commit often lists the tool in owners.json itself:
            # read the file as that commit left it.
            try:
                own = json.loads(git(repo, "show", f"{sha}:procedure/owners.json"))
                tid, builder = m4.tool_of(path, m4.tool_globs(own))
            except Exception:
                tid = None
        if not tid:
            return "file not yet listed", act
        title = (builder or "").split(" (cmsg_")[0]
        return ("builder" if act == title_of.get(title, title) else "other thread"), act

    out_rows, share, major, unblamed = [], Counter(), Counter(), []
    for f in fixes:
        if not f["fix_commits"]:
            unblamed.append((f["review_file"], f["label"], "no fix commit"))
            continue
        series_tool = m1.series_of(f["review_file"])[4]
        lines = Counter()
        detail = Counter()
        for fx in f["fix_commits"].split(";"):
            fx = git(repo, "rev-parse", fx).strip()
            ow = m4.owners_at(repo, fx, cache) or json.loads(git(repo, "show", "HEAD:procedure/owners.json"))
            ids = BLAME_ALIASES.get(series_tool) or m1.TOOL_ALIASES.get(series_tool, [series_tool])
            own = {p for t in ow["tools"] if t["id"] in ids for p in t["files"]}
            changed = [p for p in git(repo, "diff-tree", "--no-commit-id", "-r", "--name-only", fx).split()
                       if p not in m1.RECORDS and not p.endswith("ledger.json")
                       and any(m4.fnmatch.fnmatch(p, g) for g in own)]
            # Tests are left out unless the fix changed only tests (the defect was in a test).
            code = [p for p in changed if "test" not in Path(p).name] or changed
            for p in code:
                for st, cnt in hunks(repo, fx, p):
                    for b in blame(repo, fx, p, st, cnt):
                        lines[(b, p)] += 1
        if not lines:
            unblamed.append((f["review_file"], f["label"], "fix adds a new file or touches no tool file"))
            continue
        total = sum(lines.values())
        for (b, p), n in lines.items():
            k, act = klass(b, p)
            detail[(k, b[:8], act)] += n
        by_class = Counter()
        for (k, _, _), n in detail.items():
            by_class[k] += n
        for k, n in by_class.items():
            share[k] += n / total
        top = by_class.most_common(1)[0][0]
        major[top] += 1
        out_rows.append({"review_file": f["review_file"], "label": f["label"], "fix_commits": f["fix_commits"],
                         "blamed_lines": total, "majority": top,
                         "builder_share": round(by_class["builder"] / total, 3),
                         "other_share": round(by_class["other thread"] / total, 3),
                         "before_owners_share": round(by_class["before owners.json"] / total, 3),
                         "unlisted_share": round(by_class["file not yet listed"] / total, 3),
                         "blamed": "; ".join(f"{c} {k} {a_.split(' (')[0]} {n}" for (k, c, a_), n in detail.most_common())})

    changes = m4.load_changes(repo, "HEAD", threads)
    comp = m4.builder_compliance(repo, changes, threads)
    nb = sum(1 for r in comp if r[6])
    no = len(comp) - nb
    print(f"M6 blame-based attribution of tool defects at {git(repo, 'rev-parse', '--short', 'HEAD').strip()}: "
          f"{len(fixes)} tool defects, {len(out_rows)} blamed, {len(unblamed)} not blamed\n")
    print("Defects by the class of the code their fix changed (line-weighted share; majority class),")
    print("defects per tool-file change of that class (m4's unit), one-sided 95% upper bound (exact Poisson):")
    for k, n in (("builder", nb), ("other thread", no)):
        for lab, d in (("share", share[k]), ("majority", major[k])):
            ub = poisson_upper(math.ceil(d - 1e-9)) / n
            print(f"  {k:13} {lab:8} {d:6.2f} defects / {n:4} changes = {d / n:.3f} per change (upper {ub:.3f})")
    for k in ("before owners.json", "file not yet listed"):
        print(f"  {k:20} share {share[k]:6.2f}  majority {major[k]:3}  (no builder then, so no rate)")
    if unblamed:
        print("\nNot blamed:")
        for r in unblamed:
            print(f"  {r[0].split('/')[-1]} {r[1]}: {r[2]}")
    if a.csv:
        cols = list(out_rows[0].keys())
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
            w.writeheader()
            w.writerows(out_rows)


if __name__ == "__main__":
    main()
