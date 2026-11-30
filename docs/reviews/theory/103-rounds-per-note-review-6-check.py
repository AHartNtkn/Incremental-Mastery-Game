#!/usr/bin/env python3
"""Theory review 6 of note 103 (round 3, reader B): the sampling interval of §1's rates, and c* at its top.

Run from the repo root: python3 docs/reviews/theory/103-rounds-per-note-review-6-check.py
(1) Bootstraps the 26 answered rounds of notes 98 and 101 (review 2's least-squares split by the class of the
    item fixed, from m13-computed.csv; rates held to [0, 1], since run() draws them as probabilities) and prints
    the 2.5/5/50/95/97.5 percentiles of (a, b, c, e).
(3) c* at §1's 98+101 rates with c at the low end of its interval (0), run() at its default N.
(2) Whether note 98's one-class-round rates (0.875, 1.0, 0, 0.5), §3's "bound", lie inside the 90% interval.
"""
import csv
from collections import Counter, defaultdict
import numpy as np

src = open('docs/theory/92-measurements/n103-two-kind.py').read().split('for lab,')[0]
exec(src)
rows = list(csv.DictReader(open('docs/theory/92-measurements/m13-computed.csv', newline='')))
SC = ("side", "citation")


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
            a, b = ref.split(":"); par[find((r["review"], r["label"]))] = find((a, b))
    g = defaultdict(list)
    for k, r in key.items():
        g[find(k)].append(r)
    return [sorted(v, key=lambda r: (int(r["round"]), int(r["review"])))[0] for v in g.values()]


ROUNDS = []  # (defect items, side items, defect children, side children) per answered round
for note in ("98", "101"):
    par, kids = defaultdict(Counter), defaultdict(Counter)
    for d in distinct(note):
        par[int(d["round"])][d["cls"]] += 1
        if d["origin"].startswith(("fix:", "added:")):
            kids[int(d["origin"].split(":")[1])][d["cls"]] += 1
    for k in sorted(par):
        p, c = par[k], kids[k]
        ROUNDS.append((p["defect"], sum(p[x] for x in SC), c["defect"], sum(c[x] for x in SC)))
ROUNDS = np.array(ROUNDS, float)


def fit(R):
    X = R[:, :2]
    A = np.zeros((2, 2))
    for j in (0, 1):
        A[:, j] = np.linalg.lstsq(X, R[:, 2 + j], rcond=None)[0]
    return np.clip(A, 0, 1)  # (a, b; c, e); run() draws each as a binomial probability, so rates are held to [0, 1]


A = fit(ROUNDS)
print(f"(1) point fit on {len(ROUNDS)} answered rounds: a {A[0,0]:.2f} b {A[0,1]:.2f} c {A[1,0]:.2f} e {A[1,1]:.2f}")
rng = np.random.default_rng(7); F = []
for i in range(4000):
    R = ROUNDS[rng.integers(0, len(ROUNDS), len(ROUNDS))]
    if np.linalg.matrix_rank(R[:, :2]) < 2:
        continue
    F.append(fit(R).ravel())
F = np.array(F)
for q, row in zip((2.5, 5, 50, 95, 97.5), np.percentile(F, [2.5, 5, 50, 95, 97.5], axis=0)):
    print(f"    {q:>4}%: a {row[0]:.2f} b {row[1]:.2f} c {row[2]:.2f} e {row[3]:.2f}")
lo, hi = np.percentile(F, [5, 95], axis=0)
one = np.array([0.875, 1.0, 0.0, 0.5])
print("(2) one-class rates inside the 5-95% interval, per rate (a, b, c, e):", [bool(l <= x <= h + 1e-3) for l, x, h in zip(lo, one, hi)], "; 95th pct of b", round(float(hi[1]), 4), "; share of resamples with b = 1 (held)", round(float(np.mean(F[:, 1] >= 1)), 3))
print("(3) c* (t_r) at t_p 3 / 10 / 30, D0 2, N0 1, at §1's 98+101 rates with c at its interval's low end (0)")
src = open('docs/theory/92-measurements/n103-two-kind.py').read().split('for lab,')[0]
exec(src)
for lab, cc in (("c 0.03 (point)", 0.03), ("c 0", 0.0)):
    A0 = run(2, 1, 0.78, 0.64, cc, 0.16); A1 = run(2, 1, 0.78, 0.64, 0, 0)
    print(f"    {lab}: A0 {A0} A1 {A1}; c* " + " / ".join(
        f"{(A1[1] * (tp + A0[2]) - A0[1] * (tp + A1[2])) / (A0[1] - A1[1]):.1f}" for tp in (3, 10, 30)))
