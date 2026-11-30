"""Theory review 16 of note 101 (round 10, reader A). Run from the repo root:
    python3 docs/reviews/theory/101-chart-cells-across-methods-review-16-check.py
For each family Rule K gives instance keys: the family's summed (column, row) counts under today's
trace keys with C″, under instance keys with C″, and under instance keys with O2′ (a cell per distinct
commit), all with rows recomputed from the bank as note 101's measure.py does; and how many (column,
row) counts differ between today's and instance keys with C″ (the displays of building items that
change under Rule K whatever the cell rule). Per-(column, row) differences are listed."""
import collections, contextlib, io, runpy
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('docs/theory/101-measurements/measure.py')
byfam, keyed, instance, o4min, chart = g['byfam'], g['keyed'], g['instance'], g['o4min'], g['chart']
K = ['angle_missing', 'equiv_test', 'larger_perimeter', 'sum_times', 'closest_left', 'estimate_total', 'rect_perimeter_units']


def counts(qs, pi, distinct=False):
    oc, rd = collections.Counter(), collections.Counter()
    ks = {q['id']: keyed(q, pi) for q in qs}
    for q in qs:
        for seq in ks[q['id']]:
            for s, k, r, _ in seq: oc[k] += 1; rd[k] += r
    row = {k: ('answer' if rd[k] == oc[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in oc}
    n = collections.Counter()
    for q in qs:
        _, held, deps = instance(q)
        per = [[(s, (k[0], row[k]), 0) for s, k, _, _ in seq] for seq in ks[q['id']]]
        if distinct:
            d = collections.defaultdict(set)
            for seq in per:
                for s, cr, _ in seq: d[cr].add(s)
            m = {cr: len(v) for cr, v in d.items()}
        else:
            m = collections.Counter()
            for s, (cr, i) in o4min(per, held, deps).items(): m[cr] = max(m[cr], i + 1)
        for cr, v in m.items(): n[cr] = max(n[cr], v)
    return n


for f in K:
    qs = byfam[f]
    t, c, o = counts(qs, False), counts(qs, True), counts(qs, True, True)
    diff = {k: (t[k], c[k]) for k in sorted(set(t) | set(c)) if t[k] != c[k]}
    print(f, '| trace keys, C″', sum(t.values()), '| instance keys, C″', sum(c.values()), '| instance keys, O2′', sum(o.values()),
          '| (column, row) counts that differ, today against instance keys with C″:', diff)
