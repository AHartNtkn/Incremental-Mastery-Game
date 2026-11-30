"""Review 6 of note 101 (round 3, reader B). Run from the repo root at a612204a or later:
    python3 docs/reviews/theory/101-chart-cells-across-methods-review-6-measure.py
It loads note 101's own measure.py, for its signatures, co-offer test, least colouring and round 1's
per-instance keys (o2keys). It adds two measurements.
  1. Missing copies: occurrences that pv.compose reads directly while their key's row is "working".
     Note 79 §2.2 and decision 2026-11-26 "Column digits are committed at their chart cell" call
     such an occurrence a missing `copy` step. They are counted under today's keys (with the
     record's rows, and with rows by the Tally rule over the bank) and under round 1's
     per-instance keys (rows by the Tally rule over the bank).
  2. O5 against C″: O5 is round 1's per-instance keys and rows with Rule C″'s least colouring. Both
     are measured like for like, with rows by the Tally rule over the bank as Θ. It counts family
     cells, and at each commit whose gesture targets its cell, the cells in its (column, row)."""
import collections, contextlib, io, runpy

with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('docs/theory/101-measurements/measure.py')
chart, fams, byfam, o2keys = g['chart'], g['fams'], g['byfam'], g['o2keys']
instance, o4min, sigs, TARGETED = g['instance'], g['o4min'], g['sigs'], g['TARGETED']


def bank_rows(qs):
    T = chart.Tally()
    for q in qs:
        for t in q['traces']: T.add(t['steps'])
    return T.rows()


def o2_rows(qs):
    oc, rd = collections.Counter(), collections.Counter()
    for q in qs:
        for seq in o2keys(q):
            for s, k, r, _ in set(seq): oc[k] += 1; rd[k] += r
    return {k: ('answer' if rd[k] == oc[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in oc}


# 1. missing copies
miss = collections.Counter()
for fam, qs in byfam.items():
    rec, r1, r2 = fams[fam]['rows'], bank_rows(qs), o2_rows(qs)
    for q in qs:
        for t, seq in zip(q['traces'], o2keys(q)):
            pl = chart.place_of(t['steps'])
            read = {x.partition(':')[2].partition('#')[0] for st in t['steps'] if st['rule'] == chart.READS for x in st.get('inputs') or []}
            ids = [st['id'] for st in t['steps'] if st['id'] in pl]
            for sid, (s, k, r, _) in zip(ids, seq):
                if not r: continue
                miss['occurrences pv.compose reads'] += 1
                miss["missing copy, today's keys, record rows"] += rec[chart.key_str(pl[sid])] == 'working'
                miss["missing copy, today's keys, bank rows"] += r1[pl[sid]] == 'working'
                miss['missing copy, per-instance keys, bank rows'] += r2[k] == 'working'
print('1.', dict(miss))

# 2. O5 against C″, both with bank rows
for fam, qs in byfam.items():
    fams[fam]['rows'] = {chart.key_str(k): v for k, v in bank_rows(qs).items()}
t5 = t4 = 0; famc = collections.Counter(); com = collections.Counter()
for fam, qs in sorted(byfam.items()):
    r2 = o2_rows(qs); n5, n4 = collections.Counter(), collections.Counter(); keep = {}
    for q in qs:
        per, held, deps = instance(q)
        for s, (cr, i) in o4min(per, held, deps).items(): n4[cr] = max(n4[cr], i + 1)
        per5 = [[(s, (k[0], r2[k]), 0) for s, k, _, _ in seq] for seq in o2keys(q)]
        for s, (cr, i) in o4min(per5, held, deps).items(): n5[cr] = max(n5[cr], i + 1)
        keep[q['id']] = (per5, per)
    a, b = sum(n5.values()), sum(n4.values()); t5 += a; t4 += b
    famc['O5 fewer' if a < b else 'equal' if a == b else 'O5 more'] += 1
    for q in qs:
        per5, per = keep[q['id']]
        for s5, s4, t in zip(per5, per, q['traces']):
            rule = {sigs(t['steps'])[st['id']]: st['rule'] for st in t['steps']}
            for (s, c5, _), (_, c4, _) in zip(s5, s4):
                if TARGETED(rule[s]):
                    com['O5 fewer' if n5[c5] < n4[c4] else 'equal' if n5[c5] == n4[c4] else 'O5 more'] += 1
print('2. family cells: O5', t5, '| C″', t4, '| families:', dict(famc), '| targeted commits:', dict(com))
