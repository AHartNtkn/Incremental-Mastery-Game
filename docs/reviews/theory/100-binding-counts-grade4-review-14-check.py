"""Theory review 14 of note 100 (round 8, reader B): the reviewer's own measurements.

Run from content/grade4/procedure, after pick_orders.py:
    python3 ../../../docs/theory/100-measurements/pick_orders.py > /tmp/orders.json
    python3 ../../../docs/reviews/theory/100-binding-counts-grade4-review-14-check.py /tmp/orders.json

1. Refusals under (S) in display order (fallback_s.py's figure) and under (O') (the note's 50 families,
   72.166, which no committed script computes).
2. One set decoder the note did not try: of the orderings of the picked carriers among same-sort ports,
   take the one the production is defined on when exactly one is; otherwise display order.
3. Where (H-) and (H) give different |B| at the bank's contexts (tools/bindings.py), and where (H*)
   and (H2) would differ from them.
4. bindings.count against brute-force enumeration on random displays, no symmetries, both laws.
"""
import sys, json, glob, csv, collections, itertools, math, random
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, productions as P, bindings as B

t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
d = json.load(open(sys.argv[1])); T = {k: set(v) for k, v in d['types'].items()}
law = lambda tpl: (laws.get(tpl) or {}).get('pick', {}).get('binds')
is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
w = collections.defaultdict(float)
for row in csv.DictReader(open('domain/items.csv')):
    if row['in_scope'] == 'yes' and row['family']:
        w[row['family']] += float(row['weight'] or 0)
problems, rules = [], collections.defaultdict(set)
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); tss = []
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); tss.append([s for s, _ in ss])
        rules[q.get('family')].update(s['rule'] for s in tss[-1])
    problems.append((q, tss))


def refusal(bad):
    ref = {r for r in bad if (cs := t['candidates']['types'].get(r, [])) and all(law(c['template']) == 'ports' for c in cs)}
    fams = {f for f, rs in rules.items() if rs & ref}
    return {"types_undecodable": len(bad), "types_refused": len(ref), "families": len(fams),
            "weight": round(sum(w[f] for f in fams), 3)}


out = {"weight_in_scope": round(sum(w.values()), 3),
       "already_refused_weight": round(sum(w[f] for f in t['refused'].get('families', {})), 3),
       "S_display_order": refusal(T['inv_fixed'] | T['inv_variadic']),
       "O_prime": refusal(T['repeat_fixed'])}

# 2. the guard decoder
bad = T['inv_fixed'] | T['inv_variadic']; fail = set()
for q, tss in problems:
    g = q.get('givens', {}); read = {x for ss in tss for s in ss for x in s['inputs'] if '#' in x}
    for ss in tss:
        vals, order = {}, {}

        def lay(name, v):
            vals[name] = v; order[name] = len(order)
            if isinstance(v, (list, tuple)):
                for k, x in enumerate(v):
                    if f"{name}#{k}" in read:
                        vals[f"{name}#{k}"] = x; order[f"{name}#{k}"] = len(order)
        for k, v in g.items():
            lay(f"given:{k}", v)
        for s in ss:
            r = s['rule']
            if r in bad and is_ports(r) and s['inputs'] and r not in fail:
                ins = s['inputs']; sorts = [B.sort_of(vals[x]) for x in ins]; prod = P.PRODUCTIONS[r]
                if math.factorial(len(ins)) > 40320:
                    fail.add(r)
                else:
                    def defined(xs):
                        try:
                            if 'in_bounds' in prod and not prod['in_bounds'](xs):
                                return False
                            if 'run' in prod:
                                prod['run'](xs)
                            return True
                        except Exception:
                            return False
                    D = {p for p in set(itertools.permutations(ins))
                         if [B.sort_of(vals[x]) for x in p] == sorts and defined([vals[x] for x in p])}
                    if len(D) == 1:
                        good = D == {tuple(ins)}
                    else:
                        pos = collections.defaultdict(list)
                        for i, so in enumerate(sorts):
                            pos[so].append(i)
                        good = all([order[ins[i]] for i in ix] == sorted(order[ins[i]] for i in ix) for ix in pos.values())
                    if not good:
                        fail.add(r)
            lay(f"step:{s['id']}", s['result'])
out["S_guard_then_display_order"] = refusal(fail)

# 3. where the ordered readings differ at the bank's contexts
diff, star, h2 = collections.Counter(), set(), set()
for q, tss in problems:
    ann = B.annotate(q, tss)
    for ti, ss in enumerate(tss):
        for s in ss:
            r = s['rule']
            if not is_ports(r):
                continue
            so = ann[(ti, s['id'])]['sorts']
            if B.count(r, so, law='H-') != B.count(r, so, law='H'):
                diff[r] += 1
            for toks in B._sigs(r):
                if any(tk[3] is None and so.get(tk[0], 0) >= max(2, tk[2]) for tk in toks):
                    star.add(r)
                single = collections.Counter(tk[0] for tk in toks if tk[3] == 1)
                if any(v >= 3 and so.get(x, 0) >= 1 for x, v in single.items()):
                    h2.add(r)
out["H-_vs_H"] = {"types": len(diff), "contexts": sum(diff.values()), "which": dict(diff)}
out["H_vs_Hstar_types"] = len(star)
out["H2_vs_H-_types"] = len(h2)

# 4. bindings.count against enumeration
def brute(rule, sorts, lw):
    seen = set()
    for toks in B._sigs(rule):
        var = [i for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1]
        if len(var) > 1 or any(toks[i][2] != 1 or toks[i][3] != 1 for i in range(len(toks)) if i not in var):
            return None
        lens = [0]
        if var:
            lo, hi = toks[var[0]][2], toks[var[0]][3]
            lens = range(lo, (sorts.get(toks[var[0]][0], 0) if hi is None else hi) + 1)
        for k in lens:
            slots = []
            for i, tk in enumerate(toks):
                slots += [('v', tk[0])] * k if i in var else [('f', tk[0])]
            pools = [[(x, j) for j in range(sorts.get(x, 0))] for _, x in slots]
            if math.prod(max(len(p), 1) for p in pools) > 200000:
                return None
            bounded = bool(var) and toks[var[0]][3] is not None
            for a in itertools.product(*pools):
                fx = [a[i] for i, (c, _) in enumerate(slots) if c == 'f']; vr = [a[i] for i, (c, _) in enumerate(slots) if c == 'v']
                if lw == 'H-' and (len(set(vr)) < len(vr) or set(vr) & set(fx)):
                    continue
                if lw == 'H' and not bounded and len(set(vr)) < len(vr):
                    continue
                seen.add((tuple(x for _, x in slots), a))
    return len(seen)


random.seed(7); agree = n = 0
prods = [r for r in P.PRODUCTIONS if P.PRODUCTIONS[r].get('ports')]
for _ in range(3000):
    r = random.choice(prods); sorts = {}
    for toks in B._sigs(r):
        for tk in toks:
            sorts.setdefault(tk[0], random.randint(0, 4))
    for lw in ('H-', 'H'):
        b = brute(r, sorts, lw)
        if b is None:
            continue
        try:
            c = B.count(r, sorts, law=lw)
        except SystemExit:
            continue
        n += 1; agree += b == c
out["count_vs_enumeration"] = {"cases": n, "agree": agree}
print(json.dumps(out, indent=1))
