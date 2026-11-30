"""Review 8 of note 101 (round 4, reader A). Run from the repo root at 11b596e0 or later:
    python3 docs/reviews/theory/101-chart-cells-across-methods-review-8-check.py
Loads note 101's measure.py and review 6's script (its bank_rows, o2_rows). Per family: occurrences
pv.compose reads directly that sit in the working row (a missing `copy`, note 79 §2.2) under today's
keys and under per-instance keys (rows by the Tally rule over the bank, as review 6 and §7 count them),
and per occurrence which of the two needs the copy."""
import collections, contextlib, io, runpy
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('docs/reviews/theory/101-chart-cells-across-methods-review-6-measure.py')
chart, byfam, o2keys, bank_rows, o2_rows = g['chart'], g['byfam'], g['o2keys'], g['bank_rows'], g['o2_rows']
tot = collections.Counter(); per = {}
for fam, qs in sorted(byfam.items()):
    r1, r2 = bank_rows(qs), o2_rows(qs); c = collections.Counter()
    for q in qs:
        for t, seq in zip(q['traces'], o2keys(q)):
            pl = chart.place_of(t['steps'])
            ids = [st['id'] for st in t['steps'] if st['id'] in pl]
            for sid, (s, k, r, _) in zip(ids, seq):
                if not r: continue
                a, b = r1[pl[sid]] == 'working', r2[k] == 'working'
                c['today'] += a; c['per-instance'] += b; c['only today'] += a and not b; c['only per-instance'] += b and not a
    if c['today'] or c['per-instance']: per[fam] = dict(c)
    tot.update(c)
print('totals', dict(tot))
for f, c in per.items(): print(' ', f, c)
both = [f for f, c in per.items() if c['only today'] and c['only per-instance']]
print('families where each key choice needs a copy the other does not:', both)
