"""Review 10 of note 101 (round 6, reader B). Run from the repo root at 40c0b9c1:
    python3 docs/reviews/theory/101-chart-cells-across-methods-review-10-check.py
Loads note 101's measure.py and prints, per family that Rule K does not leave the same, the
per-problem copies (sum over the instance's occurrences) under trace and instance keys, which trace
holds each occurrence whose copy differs, and the cells at targeted commits that differ."""
import collections, contextlib, io, runpy
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('docs/theory/101-measurements/measure.py')
for fam in ['angle_missing', 'equiv_test', 'larger_perimeter', 'sum_times',
            'closest_left', 'estimate_total', 'rect_perimeter_units', 'mul_then_add']:
    qs = g['byfam'][fam]; e1, e5 = g['family_eval'](qs, False), g['family_eval'](qs, True)
    for q in qs:
        a, b = e1[q['id']], e5[q['id']]
        if a == b: continue
        tr_of = [t for t, seq in enumerate(g['keyed'](q, False)) for _ in seq]
        cd = [(t, x, y) for t, x, y in zip(tr_of, a[0], b[0]) if x != y]
        cells = [(x, y) for x, y in zip(a[1], b[1]) if x != y]
        print(fam, q['id'], 'methods', len(q['traces']), '| copies trace/instance keys', sum(a[0]), sum(b[0]),
              '| copy differences (trace, trace keys, instance keys)', cd, '| targeted cells that differ', cells)
