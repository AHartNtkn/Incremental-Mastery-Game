"""M16 (note 107 §1): where the project's commits and review rounds went, from git and the stored reviews.
Prints (1) commits per area since a date, classed by the files each commit touches; (2) theory review files per
note; (3) theory review commits that failed with no finding on the question (subjects that say 'minor' only or
'fail on' one minor item); (4) the last commit to each critical-path tool file and its last tool review.
Run from the repository root."""
import collections, os, re, subprocess, sys


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def shares(since):
    c = collections.Counter()
    for blk in git("log", f"--since={since}", "--no-merges", "--name-only", "--format=format:@@%h").split("@@")[1:]:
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


def reviews_per_note():
    c = collections.Counter(m.group(1) for f in os.listdir("docs/reviews/theory")
                            if (m := re.match(r"(\d+)-.*-review-\d+\.md$", f)))
    return c.most_common()


def minor_only_fails():
    subs = [s for s in git("log", "--format=%s", "--", "docs/reviews/theory").splitlines()
            if re.match(r"Theory review .*: fail", s)]
    minor = [s for s in subs if re.search(r": fail[^;]*\(minor|: fail on \w+ only, minor", s)]
    return len(subs), len(minor)


def last(path):
    return git("log", "-1", "--format=%h %cs", "--", path).strip() or "never"


if __name__ == "__main__":
    for since in sys.argv[1:] or ["2026-11-23", "2026-11-29"]:
        print("commits since", since, *shares(since))
    print("theory review files per note:", reviews_per_note())
    print("theory review commits that fail / of them on minor items only:", *minor_only_fails())
    for p in ["interfaces/src/engine/compile.ts", "interfaces/scripts/run_gates.ts", "procedure/dag.py",
              "procedure/durations.py", "docs/reviews/tools/item-compiler-and-gates-review-3.md",
              "docs/reviews/tools/dag-builder-review-3.md", "docs/reviews/tools/dag-builder-and-durations-review-1.md"]:
        print("last commit", p, last(p))
