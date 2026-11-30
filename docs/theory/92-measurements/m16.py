"""M16 (note 107 §1): where the project's commits and review rounds went, from git and the stored reviews.
Prints (1) commits per area since a date, classed by the files each commit touches; (2) theory review files per
note; (3) the last commit to each critical-path tool file and its last tool review.
Run from the repository root: `python3 m16.py [rev]` reads every figure at rev (default HEAD)."""
import collections, os, re, subprocess, sys


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def shares(since, rev="HEAD"):
    c = collections.Counter()
    for blk in git("log", rev, f"--since={since}", "--no-merges", "--name-only", "--format=format:@@%h").split("@@")[1:]:
        fs = [f for f in blk.split("\n")[1:] if f.strip()]
        if not fs:
            continue
        if all(f.startswith(("docs/theory", "docs/reviews/theory")) for f in fs):
            c["theory notes and their reviews only"] += 1
        elif any(f.startswith(("interfaces/", "procedure/dag", "procedure/durations")) for f in fs):
            c["interfaces, dag or durations"] += 1
        elif any(f.startswith("content/") for f in fs):
            c["content"] += 1
        elif any(f.startswith("game/") for f in fs):
            c["game"] += 1
        else:
            c["other"] += 1
    return sum(c.values()), dict(c)


def reviews_per_note(rev="HEAD"):
    names = [f.rsplit("/", 1)[-1] for f in git("ls-tree", "--name-only", rev, "docs/reviews/theory/").split()]
    c = collections.Counter(m.group(1) for f in names
                            if (m := re.match(r"(\d+)-.*-review-\d+\.md$", f)))
    return c.most_common()


def last(path, rev="HEAD"):
    return git("log", rev, "-1", "--format=%h %cs", "--", path).strip() or "never"


if __name__ == "__main__":
    rev = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    for since in ["2026-11-23", "2026-11-29"]:
        print("commits reachable from", rev, "since", since, *shares(since, rev))
    print("theory review files per note:", reviews_per_note(rev))
    for p in ["interfaces/src/engine/compile.ts", "interfaces/scripts/run_gates.ts", "procedure/dag.py",
              "procedure/durations.py", "docs/reviews/tools/item-compiler-and-gates-review-3.md",
              "docs/reviews/tools/dag-builder-review-3.md", "docs/reviews/tools/dag-builder-and-durations-review-1.md"]:
        print("last commit", p, last(p, rev))
