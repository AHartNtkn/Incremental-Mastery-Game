#!/usr/bin/env python3
"""Theory review 7 of note 103 (round 4, reader B): M15's cuts against the whole domain (t_p 3 to 30, c 1 to 42 t_r).

Run from the repo root: python3 docs/reviews/theory/103-rounds-per-note-review-7-check.py  (about 1 minute)
c* = (P1 (t_p + T0) - P0 (t_p + T1)) / (P0 - P1) = K - t_p, so c* at t_p 3 is c* at t_p 30 plus 27.
Prints c* at t_p 3, 10, 30 for s = 0, 0.01 and 0.019 (just under M15's A0 cut), with §1's other rates
held, run() from n103-two-kind.py; and the exact Poisson upper bound on s after n side fixes with 0 defects.
"""
from math import log
src = open('docs/theory/92-measurements/n103-two-kind.py').read().split('for lab,')[0]
exec(src)
for lab, (a, b, e) in [("pooled 97-101", (0.53, 0.42, 0.22)), ("notes 98+101", (0.78, 0.64, 0.16))]:
    for s in (0.0, 0.01, 0.019):
        cells = []
        for D0, N0 in [(2, 1), (4, 1), (2, 3)]:
            A0 = run(D0, N0, a, b, s, e, N=20000); A1 = run(D0, N0, a, b, 0, 0, N=20000)
            cells.append("/".join(f"{(A1[1] * (tp + A0[2]) - A0[1] * (tp + A1[2])) / (A0[1] - A1[1]):.0f}" for tp in (3, 10, 30)))
        print(f"{lab}, s {s}: c* at t_p 3/10/30 for (D0,N0) (2,1) (4,1) (2,3): " + "  ".join(cells))
for n in (150, 200):
    print(f"0 defects in {n} side fixes: one-sided 95% upper bound on s {-log(0.05) / n:.4f}")
