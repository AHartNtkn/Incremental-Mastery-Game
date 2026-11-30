#!/usr/bin/env python3
"""Theory review 4 of note 103 (round 2, reader A): checks of §3's I1 comparison.

Run from the repo root: python3 docs/reviews/theory/103-rounds-per-note-review-4-check.py
Uses run() of docs/theory/92-measurements/n103-two-kind.py and m13-computed.csv.
 1. §3's table with I1 counting the later cost of an accepted defect (note 92 §2.1: "the time
    later spent finding and redoing it ... counts as time spent"): I1 = P / (t_p + T + (1 - P) c),
    c in units of t_r. For each row, the c above which A0 beats A1 at t_p = 3, 10, 30.
 2. The same comparison at the rates §1 states (pooled least-squares split by parent class:
    0.53, 0.42 per defect fixed; 0.05, 0.22 per side/citation item fixed), with the t_p where A0
    overtakes A1 at c = 0.
 3. Children per round in notes 98 and 101 (the counts M14's power figure treats as Poisson):
    mean and variance per round.
"""
import contextlib
import csv
import importlib.util
import io
import statistics
from collections import Counter, defaultdict

spec = importlib.util.spec_from_file_location("n", "docs/theory/92-measurements/n103-two-kind.py")
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)

I1 = lambda P, T, tp, c: P / (tp + T + (1 - P) * c)


def cut(A0, A1, tp):
    """c at which A0's I1 equals A1's at t_p (None if A1 never falls below, negative if A0 already wins)."""
    (P0, _, T0), (P1, _, T1) = (A0[1], 0, A0[2]), (A1[1], 0, A1[2])
    den = P1 * (1 - P0) - P0 * (1 - P1)
    if den == 0:
        return None
    return (P0 * (tp + T1) - P1 * (tp + T0)) / den


print("1. §3's rates, I1 with the later cost c of an accepted defect")
for lab, (a, b, c_, e) in [("pooled", (0.5, 0.21, 0.09, 0.55)), ("note98", (0.875, 1.0, 0.0, 0.5))]:
    for D0, N0 in [(2, 1), (4, 1), (2, 3)]:
        A0 = m.run(D0, N0, a, b, c_, e); A1 = m.run(D0, N0, a, b, 0, 0)
        cuts = ", ".join(f"t_p {tp}: {cut(A0, A1, tp):.2f}" for tp in (3, 10, 30))
        print(f"   {lab} D0 {D0} N0 {N0}: A0 {A0} A1 {A1}; A0 wins for c above ({cuts}) t_r")

print("\n2. §1's stated pooled rates (0.53, 0.42; 0.05, 0.22), c = 0")
for D0, N0 in [(2, 1), (4, 1), (2, 3)]:
    A0 = m.run(D0, N0, 0.53, 0.42, 0.05, 0.22); A1 = m.run(D0, N0, 0.53, 0.42, 0, 0)
    tx = (A1[1] * A0[2] - A0[1] * A1[2]) / (A0[1] - A1[1])
    print(f"   D0 {D0} N0 {N0}: A0 {A0} A1 {A1}; I1 x1e-4 " +
          " ".join(f"t_p {tp}: {1e4 * I1(A0[1], A0[2], tp, 0):.0f}->{1e4 * I1(A1[1], A1[2], tp, 0):.0f}" for tp in (3, 10, 30))
          + f"; A0 overtakes above t_p {tx:.0f} t_r")

print("\n3. Children per answered round (distinct findings, by the round whose fix made them)")
rows = list(csv.DictReader(open("docs/theory/92-measurements/m13-computed.csv", newline="")))
for note in ("98", "101"):
    F = [r for r in rows if r["note"] == note]
    key = {(r["review"], r["label"]): r for r in F}
    par = {k: k for k in key}

    def find(k):
        while par[k] != k:
            k = par[k]
        return k
    for r in F:
        for ref in filter(None, [r["pair"], r["repeat_of"]]):
            x, y = ref.split(":")
            par[find((r["review"], r["label"]))] = find((x, y))
    g = defaultdict(list)
    for k, r in key.items():
        g[find(k)].append(r)
    D = [sorted(v, key=lambda r: (int(r["round"]), int(r["review"])))[0] for v in g.values()]
    rounds = sorted({int(d["round"]) for d in D})
    kids = Counter(int(d["origin"].split(":")[1]) for d in D if d["origin"].startswith(("fix:", "added:")))
    ks = [kids[k] for k in rounds]
    print(f"   note {note}: children per round {ks}; mean {statistics.mean(ks):.2f}, variance "
          f"{statistics.variance(ks):.2f}, ratio {statistics.variance(ks) / statistics.mean(ks):.2f}")
