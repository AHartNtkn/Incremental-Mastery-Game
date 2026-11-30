#!/usr/bin/env python3
"""Theory review 3 of note 103 (round 2, reader B): the checks behind C1 and C2.

Run from the repo root: python3 docs/reviews/theory/103-rounds-per-note-review-3-check.py
(1) §3's comparison with n103-two-kind.py's run(), at the rates §3 uses and at the rates §1 states
    (review 2's least-squares split), with an accepted defect's later cost L (I4, M3) added to the time:
    I1 = P / (t_p + time + (1 - P) L), L in t_r; L = 0 is §3's table.
(2) distinct defects on the question per failed round, from m13-computed.csv (for M14's size).
"""
import csv
from collections import defaultdict
src = open('docs/theory/92-measurements/n103-two-kind.py').read().split('for lab,')[0]
exec(src)
rates = [("§3 pooled", (0.5, 0.21, 0.09, 0.55)), ("§3 note 98", (0.875, 1.0, 0.0, 0.5)),
         ("§1 pooled (review 2)", (0.53, 0.42, 0.05, 0.22)), ("§1 98+101 (review 2)", (0.78, 0.64, 0.03, 0.16))]
print("(1) rates (a,b,c,e); D0,N0; A0 and A1 (rounds, P, time); I1 x1e-4 at t_p 3/10/30, A0>A1, for L = 0, 12, 64")
for lab, (a, b, c, e) in rates:
    for D0, N0 in [(2, 1), (4, 1), (2, 3)]:
        A0 = run(D0, N0, a, b, c, e); A1 = run(D0, N0, a, b, 0, 0)
        cells = []
        for L in (0, 12, 64):
            cells.append(f"L{L}: " + " ".join(
                f"{1e4 * A0[1] / (tp + A0[2] + (1 - A0[1]) * L):.0f}>{1e4 * A1[1] / (tp + A1[2] + (1 - A1[1]) * L):.0f}"
                for tp in (3, 10, 30)))
        print(f"  {lab}, {D0},{N0}: A0 {A0} A1 {A1}\n      " + " | ".join(cells))

print("(2) distinct defects per failed round")
rows = list(csv.DictReader(open('docs/theory/92-measurements/m13-computed.csv')))
key = {(r['note'], r['review'], r['label']): r for r in rows}
par = {k: k for k in key}
def f(k):
    while par[k] != k:
        k = par[k]
    return k
for k, r in key.items():
    for ref in filter(None, [r['pair'], r['repeat_of']]):
        x, y = ref.split(':'); par[f(k)] = f((r['note'], x, y))
g = defaultdict(list)
for k, r in key.items():
    g[f(k)].append(r)
D = [sorted(v, key=lambda r: (int(r['round']), int(r['review'])))[0] for v in g.values()]
# Failed (revised) rounds per series, from m13.py's per-round tables at 836610dd.
FAILED = {'98': 17, '101': 10}
for n, k in FAILED.items():
    dd = sum(1 for d in D if d['note'] == n and d['cls'] == 'defect')
    print(f"  note {n}: {dd} distinct defects over {k} failed rounds = {dd / k:.2f} per round")
