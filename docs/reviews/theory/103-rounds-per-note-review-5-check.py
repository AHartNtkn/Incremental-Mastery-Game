#!/usr/bin/env python3
"""Theory review 5 of note 103 (round 3, reader A): how A1's c* depends on the rate at which fixing a side
or citation item makes a defect (s->d, the model's parameter c in n103-two-kind.py).

Run from the repo root: python3 docs/reviews/theory/103-rounds-per-note-review-5-check.py
 1. The least-squares split behind §1's rates, with standard errors: defect children per defect item and per
    side/citation item, over notes 98 and 101 and over 97, 98, 100 (round 1) and 101 (m13-computed.csv).
 2. The one-class rounds: defects made by rounds that fixed only side or citation items.
 3. c* (the later cost of an accepted defect above which A0's I1 exceeds A1's, note 103 §3) at t_p = 3, 10, 30
    for s->d from 0 to 0.05, with §1's other rates (pooled: a 0.53, b 0.42, e 0.22; notes 98+101: 0.78,
    0.64, 0.16), using n103-two-kind.py's run().
"""
import contextlib
import csv
import importlib.util
import io
from collections import Counter, defaultdict

import numpy as np

rows = list(csv.DictReader(open("docs/theory/92-measurements/m13-computed.csv", newline="")))


def rounds_of(note):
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
    p, kd = defaultdict(Counter), defaultdict(Counter)
    for d in D:
        p[int(d["round"])][d["cls"]] += 1
        if d["origin"].startswith(("fix:", "added:")):
            kd[int(d["origin"].split(":")[1])][d["cls"]] += 1
    rs = sorted(p)
    rs = rs[:-1] if note == "100" else rs  # note 100 was parked after round 2
    for k in rs:
        yield p[k]["defect"], p[k]["side"] + p[k]["citation"], kd[k]["defect"]


print("1. Defect children per item fixed, least squares by round, with standard errors")
for notes in (("98", "101"), ("97", "98", "100", "101")):
    R = [x for n in notes for x in rounds_of(n)]
    X = np.array([[a, b] for a, b, _ in R], float)
    Y = np.array([c for _, _, c in R], float)
    beta = np.linalg.lstsq(X, Y, rcond=None)[0]
    s2 = ((Y - X @ beta) ** 2).sum() / (len(Y) - 2)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    print(f"   notes {', '.join(notes)}: per defect item {beta[0]:.2f} ± {se[0]:.2f}; per side/citation item "
          f"{beta[1]:.2f} ± {se[1]:.2f} ({len(Y)} rounds)")

print("\n2. Rounds that fixed only side or citation items")
for notes in (("98",), ("98", "101"), ("97", "98", "100", "101")):
    R = [x for n in notes for x in rounds_of(n) if x[0] == 0 and x[1] > 0]
    print(f"   notes {', '.join(notes)}: {sum(r[1] for r in R)} items fixed, {sum(r[2] for r in R)} defects made")

print("\n3. c* (t_r) at t_p 3 / 10 / 30 against s->d; rows (D0, N0) = (2,1), (4,1), (2,3); negative: A0 wins at c = 0")
spec = importlib.util.spec_from_file_location("n", "docs/theory/92-measurements/n103-two-kind.py")
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
for lab, (a, b, e) in (("pooled", (0.53, 0.42, 0.22)), ("notes 98+101", (0.78, 0.64, 0.16))):
    for s in (0.0, 0.01, 0.02, 0.03, 0.05):
        cells = []
        for D0, N0 in ((2, 1), (4, 1), (2, 3)):
            A0 = m.run(D0, N0, a, b, s, e)
            A1 = m.run(D0, N0, a, b, 0, 0)
            cs = [(A1[1] * (tp + A0[2]) - A0[1] * (tp + A1[2])) / (A0[1] - A1[1]) for tp in (3, 10, 30)]
            cells.append(" / ".join(f"{x:.0f}" for x in cs))
        print(f"   {lab}, s->d {s:.2f}: " + "; ".join(cells))
