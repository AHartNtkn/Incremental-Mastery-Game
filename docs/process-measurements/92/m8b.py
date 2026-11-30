#!/usr/bin/env python3
"""Note 94 §2, measurement M8b: each partly decidable kind of M8 split into
the defects a function could have refused and those that need judgment.

Hand-written input: m8b-split.csv gives, for every defect of the kinds
m8-kinds.csv judges "partly" decidable, its part (function / judgment), a
basis code and the reason, read from the review's finding against the
kind's reason in m8-kinds.csv. A defect is in the function part when a
function of the stored data (traces, productions, menus, sources, the
declared supersessions) decides it without a reading: a degenerate binding,
an input that is not a given or an earlier result, a branch the solver
takes with no recorded decision, a menu's computed rivals, an unused or
repeated result, a stated rule not applied where its condition (a property
of the stored item) holds, a value typed instead of read from its source,
a declared supersession with no banner, unreached code. It is in the
judgment part when deciding it needs a reading: of a source, of the item,
of what a learner shows as one step (§7.16 rule 2), of which methods are
taught (chosen inputs, note 56 §3(b)), or of prose against a later result.

Computed here from m1.py's record, m5-kinds.csv and git, as in m8.py:

- each part's count, and its occurrences per artefact by artefact kind
  (count / series of that kind), the per-artefact rate of F̂_k;
- each part's c_k: median (and mean) minutes from the finding review's
  commit to the next review of the same artefact, over that review's
  defects;
- for the function part, the comparable past construction m8-kinds.csv
  names for the kind and its C_k (m8.construction_cost).

The script refuses when m8b-split.csv does not cover exactly the defects of
the partly decidable kinds.

Residual: the part is a judgment per finding (W9). A finding that names
several faults is given the part of its main one. "Could have refused"
means a function exists over the stored data, not that one is built.

Usage: python3 docs/process-measurements/92/m8b.py [--repo PATH]
"""
import argparse
import csv
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402
import m8  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    a = ap.parse_args()
    repo = Path(a.repo)
    R = m1.record(repo)
    rows, reviews, by_series = R["rows"], R["reviews"], R["by_series"]
    kinds = {(k["review_file"], k["label"]): k["kind"] for k in csv.DictReader(open(HERE / "m5-kinds.csv", newline=""))}
    judged = {k["kind"]: k for k in csv.DictReader(open(HERE / "m8-kinds.csv", newline=""))}
    partly = [k for k, j in judged.items() if j["decidable"] == "partly"]
    split = {(s["review_file"], s["label"]): s for s in csv.DictReader(open(HERE / "m8b-split.csv", newline=""))}
    defects = [r for r in rows if r["defect"] == "yes" and r["class"] != "carried"]
    for r in defects:
        r["dk"] = kinds[(r["review_file"], r["label"])]
    want = {(r["review_file"], r["label"]) for r in defects if r["dk"] in partly}
    if want != set(split):
        sys.exit(f"m8b-split.csv: missing {sorted(want - set(split))[:5]}, extra {sorted(set(split) - want)[:5]}")
    bad = [k for k, s in split.items() if s["part"] not in ("function", "judgment") or s["kind"] != kinds[k]]
    if bad:
        sys.exit(f"m8b-split.csv: bad part or kind for {bad[:5]}")
    W = m8.windows(repo, R)
    cost = m8.review_costs(W, defects)
    head_t = m1.m4.ts(m1.git(repo, "show", "-s", "--format=%aI", "HEAD").strip())
    nser = Counter(reviews[revs[0]]["kind"] for revs in by_series.values())

    parts = defaultdict(list)
    for r in defects:
        if r["dk"] in partly:
            parts[(r["dk"], split[(r["review_file"], r["label"])]["part"])].append(r)
    order = sorted(partly, key=lambda k: -sum(len(parts[(k, p)]) for p in ("function", "judgment")))

    print(f"M8b at {m1.git(repo, 'rev-parse', '--short', 'HEAD').strip()}: "
          f"{len(want)} defects in the {len(partly)} partly decidable kinds")
    print(f"series: theory {nser['theory']}, tool {nser['tool']}, content {nser['content']}\n")
    print("Per kind and part: count; occurrences per artefact (theory / tool / content);")
    print("c_k, median and mean minutes of fix and re-review per occurrence, over occurrences with a later review:")
    for k in order:
        for p in ("function", "judgment"):
            rs = parts[(k, p)]
            c = Counter(r["kind"] for r in rs)
            cs = [cost[r["review_file"]] for r in rs if r["review_file"] in cost]
            ck = (f"{statistics.median(cs):5.1f} / {statistics.mean(cs):6.1f} min over {len(cs):3}"
                  if cs else "no later review")
            print(f"  {k:19} {p:8} {len(rs):3}  per artefact {c['theory'] / nser['theory']:5.2f} / "
                  f"{c['tool'] / nser['tool']:5.2f} / {c['content'] / nser['content']:5.2f}  c_k {ck}")

    print("\nBasis of each part (codes in m8b-split.csv):")
    for k in order:
        for p in ("function", "judgment"):
            b = Counter(split[(r["review_file"], r["label"])]["basis"] for r in parts[(k, p)])
            print(f"  {k:19} {p:8} " + ", ".join(f"{x} {n}" for x, n in b.most_common()))

    print("\nC_k of the comparable past construction for the function part (m8-kinds.csv):")
    for k in order:
        print(f"  {k:19} {m8.construction_cost(repo, R, judged[k], head_t)}")


if __name__ == "__main__":
    main()
