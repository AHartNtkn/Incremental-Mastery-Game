"""Note 100 rounds 8-9, §2 item 4: what the set pick (S), decoding without the traces, and (O′) refuse.

Run from content/grade4/procedure after pick_orders.py, with its JSON output as the argument:
    python3 ../../../docs/theory/100-measurements/pick_orders.py > /tmp/orders.json
    python3 ../../../docs/theory/100-measurements/fallback_s.py /tmp/orders.json

A type whose trace steps a set decoded in display order cannot realize (inv_fixed, inv_variadic) loses
every candidate template whose law picks `ports`; a type all of whose candidates are `ports` templates
is refused under rule 7(d), and so is every family whose bank traces use it. (O′) cannot decode the
repeat_fixed steps. Weight is items.csv's in-scope weight per family; the net figures leave out the
families the record already refuses under every law (translation.json "refused").
"""
import json, csv, glob, collections, sys
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR

t = json.load(open('translation.json')); laws = t['conventions']['laws']
d = json.load(open(sys.argv[1]))
law = lambda tpl: (laws.get(tpl) or {}).get('pick', {}).get('binds')
w = collections.defaultdict(float)
for row in csv.DictReader(open('domain/items.csv')):
    if row['in_scope'] == 'yes' and row['family']:
        w[row['family']] += float(row['weight'] or 0)
rules = collections.defaultdict(set)
for f in glob.glob('bank/*.json'):
    q = json.load(open(f))
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); rules[q.get('family')].update(s['rule'] for s, _ in ss)
already = set(t['refused']['families'])
out = {"weight_in_scope": round(sum(w.values()), 3), "already_refused_weight": round(sum(w[f] for f in already), 3)}
for name, bad in (("S", set(d['types']['inv_fixed']) | set(d['types']['inv_variadic']) | set(d['types']['repeat_fixed'])),
                  ("O'", set(d['types']['repeat_fixed']))):
    refused = {r for r in bad if (cs := t['candidates']['types'].get(r, [])) and all(law(c['template']) == 'ports' for c in cs)}
    fams = {f for f, rs in rules.items() if rs & refused}
    out[name] = {"types_undecodable": len(bad), "types_refused": len(refused), "families_refused": len(fams),
                 "weight_refused": round(sum(w[f] for f in fams), 3),
                 "net_families": len(fams - already), "net_weight": round(sum(w[f] for f in fams - already), 3)}
print(json.dumps(out))
