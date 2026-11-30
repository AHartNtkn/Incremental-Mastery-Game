#!/usr/bin/env python3
"""Theory review 2 of note 103 (round 1, reader A): measurements on M13's stored judgments.

Reads docs/theory/92-measurements/m13-computed.csv (written by m13.py --csv at 47be15c5;
one row per finding with its class and computed origin) and rounds.py's run().

Prints:
 1. For notes 98 and 101: X0 (distinct findings present at round 1), g (fix-made / items
    fixed) and X0/(1-g) beside the distinct total, and whether items fixed equals the
    distinct total (when it does, X0/(1-g) equals the total by algebra).
 2. The children of each fix by the class of what the fix answered: rounds whose findings
    were only defects, only side/citation, or mixed; and a least-squares split of children
    (defect, side/citation) per item answered of each class, pooled over the series with
    a revision (97, 98, 100 round 1, 101) and over 98 and 101; the growth rate (largest
    eigenvalue) under A0, with side/citation items sterile (R1, R2), and with R3 also
    removing every side/citation child of a defect fix.
 3. rounds.py run(d=0.6, lam=0, D0=3) at the surviving defect-to-defect rates.
 4. The same model's spread of rounds at notes 98 and 101's own g, against their observed rounds.

Usage (repo root): python3 docs/reviews/theory/103-rounds-per-note-review-2-measure.py
"""
import contextlib
import csv
import importlib.util
import io
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

M = Path("docs/theory/92-measurements")
rows = list(csv.DictReader(open(M / "m13-computed.csv", newline="")))


def distinct(note):
    F = [r for r in rows if r["note"] == note]
    key = {(r["review"], r["label"]): r for r in F}
    par = {k: k for k in key}

    def find(k):
        while par[k] != k:
            k = par[k]
        return k
    for r in F:
        for ref in filter(None, [r["pair"], r["repeat_of"]]):
            a, b = ref.split(":")
            par[find((r["review"], r["label"]))] = find((a, b))
    g = defaultdict(list)
    for k, r in key.items():
        g[find(k)].append(r)
    return [sorted(v, key=lambda r: (int(r["round"]), int(r["review"])))[0] for v in g.values()]


def by_round(note):
    D = distinct(note)
    par, kids = defaultdict(Counter), defaultdict(Counter)
    for d in D:
        par[int(d["round"])][d["cls"]] += 1
        if d["origin"].startswith(("fix:", "added:")):
            kids[int(d["origin"].split(":")[1])][d["cls"]] += 1
    rs = sorted(par)
    fixed = rs[:-1] if note == "100" else rs  # note 100 was parked after round 2; every other round listed was answered
    return D, par, kids, fixed


print("1. The branching estimate on the record")
for note in ("98", "101"):
    D, par, kids, fixed = by_round(note)
    items = sum(sum(par[k].values()) for k in fixed)
    fm = sum(1 for d in D if d["origin"].startswith(("fix:", "added:")))
    x0 = len(D) - fm
    g = fm / items
    print(f"   note {note}: distinct {len(D)}, items fixed {items}, fix-made {fm}, X0 {x0}, g {g:.3f}, "
          f"X0/(1-g) {x0 / (1 - g):.2f}; items fixed == distinct: {items == len(D)}")

print("\n2. Children by the class of the item the fix answered")
SC = ("side", "citation")
for notes in (("98", "101"), ("97", "98", "100", "101")):
    X, Yd, Ys = [], [], []
    pure = Counter()
    for note in notes:
        D, par, kids, fixed = by_round(note)
        for k in fixed:
            p, c = par[k], kids[k]
            nd, ns = p["defect"], sum(p[x] for x in SC)
            cd, cs = c["defect"], sum(c[x] for x in SC)
            X.append([nd, ns]); Yd.append(cd); Ys.append(cs)
            t = "defect-only" if ns == 0 else ("side/citation-only" if nd == 0 else "mixed")
            pure[(t, "items")] += nd + ns; pure[(t, "children")] += cd + cs; pure[(t, "side/cit children")] += cs
    X = np.array(X, float)
    A = np.zeros((2, 2))
    for j, y in enumerate((Yd, Ys)):
        A[:, j] = np.linalg.lstsq(X, np.array(y, float), rcond=None)[0]
    print(f"   notes {', '.join(notes)}: items (defect, side/cit) {X.sum(0).astype(int).tolist()}, "
          f"children (defect, side/cit) {sum(Yd)}, {sum(Ys)}")
    for t in ("defect-only", "side/citation-only", "mixed"):
        print(f"     rounds answering {t}: {pure[(t, 'items')]} items -> {pure[(t, 'children')]} children "
              f"({pure[(t, 'side/cit children')]} side/citation)")
    print(f"     per defect item: defect {A[0, 0]:.2f}, side/cit {A[0, 1]:.2f}; per side/cit item: "
          f"defect {A[1, 0]:.2f}, side/cit {A[1, 1]:.2f}")
    ev = lambda m: max(abs(np.linalg.eigvals(m)))
    A1 = A.copy(); A1[1, :] = 0
    A13 = A1.copy(); A13[0, 1] = 0
    print(f"     growth rate: A0 {ev(A):.2f}; R1+R2 (side/cit items sterile) {ev(A1):.2f}; "
          f"R1-R3 (also no side/cit child of a defect fix) {ev(A13):.2f}")

print("\n3. rounds.py run(d=0.6, lam=0, D0=3) at those rates (rounds, P correct, time)")
spec = importlib.util.spec_from_file_location("rounds", M / "rounds.py")
mod = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)
for g in (0.38, 0.53, 0.78, 0.79, 0.87, 0.91):
    r, c, t = mod.run(d=0.6, lam=0, iota=g, D0=3)
    print(f"   iota {g:.2f}: rounds {r:.2f}, P correct {c:.2f}, time {t:.1f}")

print("\n4. The same model's spread of rounds at each note's own g (d=0.6, lam=0, D0=3; seed 1, 40000 runs)")
for note, g, obs in (("98", 0.91, 18), ("101", 0.87, 12)):
    rng = np.random.default_rng(1)
    dr = 1 - (1 - 0.6) ** 2
    R = []
    for _ in range(40000):
        D = rng.poisson(3)
        for k in range(1, 400):
            f = rng.binomial(D, dr)
            if f == 0:
                break
            D += rng.binomial(f, g) - f
        R.append(k)
    R = np.array(R)
    print(f"   note {note}: mean rounds {R.mean():.1f}, P(rounds >= {obs} observed) {(R >= obs).mean():.2f}")
