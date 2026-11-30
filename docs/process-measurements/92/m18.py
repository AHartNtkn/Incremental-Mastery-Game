"""M18 (note 113 §1): what the blocking findings of theory-note reviews changed.

Each blocking finding in docs/reviews/theory/ (notes 85 to 111) is classed by its live effect, in
m18-findings.csv (one judge, by hand, except rows whose reviewer wrote "no live instance", "changes no
stored ..." or "no stored draft/A4/ask/case", which take class C from that statement):

  A  live: the note as written gives a different act or output on stored or in-flight work (a record
     value, a selection, code, a stored draft's exit, a decision in force), and the fix changes it;
  D  the note's decision at its operating point is not supported (a missing option or input row, an
     argument that does not give the decision); the fix may or may not change what is decided;
  B  text about the record or a source is wrong (a count, a citation, a stale or duplicate version,
     a description), and the fix changes no act;
  C  hypothetical: the note's rule acts wrongly only at positions no stored or in-flight work reaches.

Editorial, minor and side items are not in the set (note 107 R1 keeps them blocking; they are not
counted here). A finding both readers of a round report is counted once per review.

Run from the repository root: `python3 docs/process-measurements/92/m18.py`. It prints (1) the classes
in total, per note and by round, (2) per note the first round whose blocking findings are all C and
what later rounds found, (3) the C findings per round of notes 105 and 111 and their ratio, round over
round, and (4) for notes 97 to 111 the commits that touch the note and any file outside docs/theory,
docs/reviews, docs/status.md, docs/decisions.md, a ledger or owners.json.
"""
import collections, csv, glob, re, subprocess

ROWS = list(csv.DictReader(open("docs/process-measurements/92/m18-findings.csv")))


def rnd(r):
    if r["round"]:
        return int(r["round"])
    return int(re.search(r"-review-(\d+)\.md$", r["review_file"]).group(1))


def bucket(k):
    return "1" if k == 1 else "2" if k == 2 else "3-4" if k <= 4 else "5-7" if k <= 7 else "8+"


def main():
    tot = collections.Counter(r["class"] for r in ROWS)
    print(f"(1) {len(ROWS)} blocking findings:", " ".join(f"{k} {tot[k]} ({tot[k] / len(ROWS):.0%})" for k in "ABCD"))
    per = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for r in ROWS:
        per[int(r["note"])][rnd(r)][r["class"]] += 1
    print("    note: A B C D | rounds with findings | last round with an A")
    for n in sorted(per):
        c = sum(per[n].values(), collections.Counter())
        la = max((k for k in per[n] if per[n][k]["A"]), default="-")
        print(f"    {n}: {c['A']} {c['B']} {c['C']} {c['D']} | {len(per[n])} | {la}")
    by = collections.defaultdict(collections.Counter)
    for r in ROWS:
        if r["round"]:
            by[bucket(int(r["round"]))][r["class"]] += 1
    print("    by round (reviews that state a round):")
    for b in ["1", "2", "3-4", "5-7", "8+"]:
        s = sum(by[b].values())
        print(f"      round {b}: n={s} " + " ".join(f"{k} {by[b][k]} ({by[b][k] / s:.0%})" for k in "ABCD"))

    print("(2) first round whose blocking findings are all C, and what later rounds found:")
    for n in sorted(per):
        ks = sorted(per[n])
        stop = next((k for k in ks if set(per[n][k]) <= {"C"}), None)
        if stop is None:
            continue
        after = sum((per[n][k] for k in ks if k > stop), collections.Counter())
        print(f"    note {n}: round {stop}; later rounds {[k for k in ks if k > stop]}: {dict(after)}")

    print("(3) C findings per round, and C(k+1)/C(k):")
    for n in (105, 111):
        ks = sorted(per[n])
        cs = [per[n][k]["C"] for k in ks]
        num, den = sum(cs[1:]), sum(c for c in cs[:-1])
        print(f"    note {n}: rounds {ks}: C {cs}; sum C(k+1) / sum C(k) = {num}/{den} = {num / den:.2f}")

    print("(4) commits on notes 97-111 that touch files outside the theory docs:")
    keep = re.compile(r"^docs/(theory|reviews)/|^docs/(status|decisions)\.md$|ledger|owners\.json")
    for n in [97, 98, 99, 100, 101, 103, 104, 105, 106, 107, 108, 110, 111]:
        f = glob.glob(f"docs/theory/{n}-*resolution.md")[0]
        hs = subprocess.run(["git", "log", "--no-merges", "--format=%h", "--", f], capture_output=True, text=True).stdout.split()
        out = collections.Counter()
        live = 0
        for h in hs:
            fs = [x for x in subprocess.run(["git", "show", "--name-only", "--format=", h], capture_output=True,
                                            text=True).stdout.split() if not keep.search(x)]
            if fs:
                live += 1
                out.update(fs)
        print(f"    note {n}: {len(hs)} commits, {live} touch other files: {sorted(out)}")


if __name__ == "__main__":
    main()
