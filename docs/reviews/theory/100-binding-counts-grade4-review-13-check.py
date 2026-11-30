"""Theory review 13 of note 100 (round 8, reader A). Run from content/grade4/procedure after
pick_orders.py, with its JSON output as the argument:
    python3 ../../../docs/theory/100-measurements/pick_orders.py > /tmp/orders.json
    python3 ../../../docs/reviews/theory/100-binding-counts-grade4-review-13-check.py /tmp/orders.json

1. At which `ports` types each adjacent pair of §2 item 4's ordered readings gives a different |B|,
   read from the productions' signatures:
     (H2) vs (H-): a signature with three or more single-input ports of one sort;
     (H-) vs (H):  a run (variadic or bounded port) whose sort also has a single-input port, or a
                   bounded port that may repeat a carrier under (H);
     (H) vs (H*):  a `*` port (H* lets its list repeat a carrier);
   and, as a cross-check of (H-) vs (H), the types where bindings.count differs between the two laws
   with 1 to 5 carriers of every sort on the display.
2. The refusals fallback_s.py measures for (S), and the same count for (O') (the 4 repeat types), each
   split into families the record already refuses under every law (translation.json `refused`) and
   the rest.
"""
import json, csv, glob, collections, sys
sys.path[:0] = ['tools', '.', '../../../procedure']
import translate as TR, productions as P, construct as K, bindings as B

t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
law = lambda tpl: (laws.get(tpl) or {}).get('pick', {}).get('binds')
ports = [r for r, ty in types.items() if ty.get('template') and law(ty['template']) == 'ports']

D = collections.defaultdict(set)
for r in ports:
    for sig in P.PRODUCTIONS[r].get('ports') or []:
        toks = [K.parse_token(x) for x in sig]
        single = collections.Counter(tk[0] for tk in toks if tk[3] == 1)
        run = [tk for tk in toks if tk[3] is None or tk[3] > 1]
        if any(v >= 3 for v in single.values()):
            D['H2 vs H-'].add(r)
        if any(single[v[0]] for v in run) or any(v[3] is not None and v[3] > 1 for v in run):
            D['H- vs H'].add(r)
        if any(v[3] is None for v in run):
            D['H vs H*'].add(r)
counted = {r for r in ports for n in range(1, 6)
           if B.count(r, {s: n for s in P.SORTS}, law='H-') != B.count(r, {s: n for s in P.SORTS}, law='H')}
print(json.dumps({"ports_types": len(ports), **{k: len(v) for k, v in D.items()},
                  "H- vs H by bindings.count": sorted(counted),
                  "H- vs H by signature": sorted(D['H- vs H']),
                  "any named pair": len(set().union(*D.values()))}))

d = json.load(open(sys.argv[1]))
w = collections.defaultdict(float)
for row in csv.DictReader(open('domain/items.csv')):
    if row['in_scope'] == 'yes' and row['family']:
        w[row['family']] += float(row['weight'] or 0)
rules = collections.defaultdict(set)
for f in glob.glob('bank/*.json'):
    q = json.load(open(f))
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); rules[q.get('family')].update(s['rule'] for s, _ in ss)
base = set(t['refused']['families'])
for name, keys in (("S", ['inv_fixed', 'inv_variadic']), ("O'", ['repeat_fixed'])):
    bad = set().union(*[set(d['types'][k]) for k in keys])
    refused = {r for r in bad if (cs := t['candidates']['types'].get(r, [])) and all(law(c['template']) == 'ports' for c in cs)}
    fams = {f for f, rs in rules.items() if rs & refused}
    print(json.dumps({"law": name, "types_refused": len(refused), "families": len(fams),
                      "weight": round(sum(w[f] for f in fams), 3),
                      "already_refused_families": sorted(fams & base),
                      "weight_beyond_already_refused": round(sum(w[f] for f in fams - base), 3),
                      "already_refused_weight": round(sum(w[f] for f in base), 3)}))
