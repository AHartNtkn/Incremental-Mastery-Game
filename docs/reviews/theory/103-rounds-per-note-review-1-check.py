#!/usr/bin/env python3
"""Theory review of note 103 (round 1, reader B): the checks behind findings B1 to B3.

Run from the repo root: python3 docs/reviews/theory/103-rounds-per-note-review-1-check.py
Reads docs/theory/92-measurements/m13-computed.csv (m13.py --csv at 836610dd).
(1) X0/(1-g) against the distinct-finding totals (B1);
(2) children of each round's fixes by the class of the items fixed (B2);
(3) the I3 model with two kinds of item, A0 against A1 (B3).
"""
import csv
from collections import defaultdict, Counter
import numpy as np

rows = list(csv.DictReader(open('docs/theory/92-measurements/m13-computed.csv')))
key = {(r['note'], r['review'], r['label']): r for r in rows}
par = {k: k for k in key}
def f(k):
    while par[k] != k:
        k = par[k]
    return k
for k, r in key.items():
    for ref in filter(None, [r['pair'], r['repeat_of']]):
        a, b = ref.split(':'); par[f(k)] = f((r['note'], a, b))
g = defaultdict(list)
for k, r in key.items():
    g[f(k)].append(r)
D = []
for v in g.values():
    v.sort(key=lambda r: (int(r['round']), int(r['review']))); D.append(v[0])

# The last reviewed round of each series, which reported nothing (m13.py's per-round table at 836610dd).
LAST = {'98': 19, '101': 13}
print("(1) X0/(1-g) with g = fix-made/items fixed")
for note in ('98', '101'):
    dn = [d for d in D if d['note'] == note]
    last = LAST[note]
    T = len(dn); X0 = sum(d['origin'] == 'first' for d in dn)
    items = sum(1 for d in dn if int(d['round']) < last)  # m13: rounds followed by a revision
    fm = sum(d['origin'].startswith(('fix:', 'added:')) for d in dn)
    gg = fm / items
    print(f"  note {note}: distinct T {T}, X0 {X0}, items fixed {items}, fix-made {fm} = T - X0 {T - X0}; "
          f"g {gg:.3f}; X0/(1-g) {X0 / (1 - gg):.2f}; sd of a Galton-Watson total at that mean "
          f"{(X0 * gg / (1 - gg) ** 3) ** 0.5:.0f}")

print("(2) children of a round's fixes by the class of the items fixed (D defect, N side or citation)")
cl = lambda c: 'D' if c == 'defect' else 'N'
for notes in (['98'], ['101'], ['97', '98', '99', '100', '101']):
    parents = defaultdict(Counter); kids = defaultdict(Counter)
    for d in D:
        if d['note'] not in notes:
            continue
        parents[(d['note'], int(d['round']))][cl(d['cls'])] += 1
        if d['origin'].startswith(('fix:', 'added:')):
            kids[(d['note'], int(d['origin'].split(':')[1]))][cl(d['cls'])] += 1
    agg = {t: [Counter(), Counter()] for t in ('only D fixed', 'only N fixed', 'both')}
    for k, p in parents.items():
        t = 'only D fixed' if p['N'] == 0 else ('only N fixed' if p['D'] == 0 else 'both')
        agg[t][0].update(p); agg[t][1].update(kids.get(k, Counter()))
    print(f"  notes {','.join(notes)}: " + "; ".join(f"{t}: fixed {dict(p)} -> children {dict(c)}" for t, (p, c) in agg.items()))

print("(3) I3 with two kinds: rounds, P(no defect on the question accepted), time (t_r)")
def run(D0, N0, a, b, c, e, d=0.6, r=2, tf=0.3, N=40000, seed=1):
    """rounds.py's run() with defects (D) and side/citation items (M) kept apart:
    a defect fix makes a defect w.p. a and a side item w.p. b; a side fix makes c and e."""
    rng = np.random.default_rng(seed); dr = 1 - (1 - d) ** r; R = T = C = 0
    for _ in range(N):
        Dd = rng.poisson(D0); M = rng.poisson(N0); t = 0
        for k in range(1, 400):
            t += r; fd = rng.binomial(Dd, dr); fn = rng.binomial(M, dr)
            if fd + fn == 0:
                break
            Dd -= fd; M -= fn; t += tf * (fd + fn)
            Dd += rng.binomial(fd, a) + rng.binomial(fn, c); M += rng.binomial(fd, b) + rng.binomial(fn, e)
        R += k; T += t; C += (Dd == 0)
    return round(R / N, 1), round(C / N, 3), round(T / N, 1)
# pooled: 'only N' rounds give c = 1/11, e = 6/11; D-parent rates from 'only D' and 'both' rounds after
# removing the N parents' share; note 98: its 'only D' (7/8, 8/8) and 'only N' (0, 4/8) rounds.
for lab, (a, b, c, e) in [("pooled split", (0.5, 0.21, 0.09, 0.55)), ("note 98 one-class rounds", (0.875, 1.0, 0.0, 0.5))]:
    for D0, N0 in [(2, 1), (4, 1)]:
        print(f"  {lab}, D0 {D0}, N0 {N0}: A0 {run(D0, N0, a, b, c, e)}  A1 {run(D0, N0, a, b, 0, 0)}")
