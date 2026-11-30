"""M17 (note 108 §1): inputs to a cap on workflow notes and to splitting docs/decisions.md.
Prints (1) theory-only commits since a date, split into workflow notes (META) and the rest, and per note;
(2) docs/decisions.md's entries, **Licenses:** entries and bytes; (3) M5's findings of kind misread-rule or
two-versions (m5-kinds.csv) and which of them name a decisions.md entry in their text.
Run from the repository root: `python3 docs/process-measurements/92/m17.py [rev]` reads git at rev (default HEAD)."""
import collections, csv, glob, os, re, subprocess, sys

META = {"87", "92", "93", "94", "96", "97", "103", "105", "107", "108"}  # notes on the workflow itself


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def theory_split(rev, since):
    c, per = collections.Counter(), collections.Counter()
    for blk in git("log", rev, f"--since={since}", "--no-merges", "--name-only", "--format=format:@@").split("@@")[1:]:
        fs = [f for f in blk.split("\n") if f.strip()]
        if not fs or not all(f.startswith(("docs/theory", "docs/reviews/theory")) for f in fs):
            continue
        ns = {m.group(1) for f in fs if (m := re.match(r"docs/(?:reviews/)?theory/(\d+)", f))}
        c["workflow notes" if ns and ns <= META else "other notes" if ns and not ns & META else "index or mixed"] += 1
        per.update(ns)
    return dict(c), sorted(per.items(), key=lambda x: -x[1])


def decisions(rev):
    t = git("show", f"{rev}:docs/decisions.md")
    return {"entries": len(re.findall(r"^## ", t, re.M)), "licenses": len(re.findall(r"^\*\*Licenses:\*\*", t, re.M)),
            "bytes": len(t.encode())}


def misreads():
    out = []
    for r in csv.DictReader(open("docs/process-measurements/92/m5-kinds.csv")):
        if r["kind"] not in ("misread-rule", "two-versions"):
            continue
        f = r["review_file"] if os.path.exists(r["review_file"]) else next(iter(glob.glob("**/" + os.path.basename(r["review_file"]), recursive=True)), None)
        t = open(f).read() if f else ""
        m = re.search(re.escape(r["label"]) + r".{0,500}", t, re.S)
        out.append((r["kind"], os.path.basename(r["review_file"]), r["label"],
                    bool(m and re.search(r"decisions\.md|decision 20\d\d", m.group(0)))))
    return out


if __name__ == "__main__":
    rev = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    print("theory-only commits since 2026-11-29:", *theory_split(rev, "2026-11-29"))
    print("decisions.md:", decisions(rev))
    rows = misreads()
    print(f"M5 misread-rule or two-versions findings: {len(rows)}; naming a decisions.md entry near the label: "
          f"{sum(r[3] for r in rows)}")
    for r in rows:
        if r[3]:
            print("  ", *r[:3])
