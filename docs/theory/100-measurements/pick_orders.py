"""Note 100 round 4, §2 item 3: which bank trace steps each pick law can decode (rule 7(a)).

Run from content/grade4/procedure:  python3 ../../../docs/theory/100-measurements/pick_orders.py

For every trace step of a type whose selected template's law binds `ports`, the step's inputs are
matched to its production's signature (token per input). The carriers are the display's, in the
order the compiler lays them out (givens, then products, each followed by its read components).
Counted:
  repeat_fixed     - a carrier at two fixed ports (O', and every law without repetition, cannot decode)
  repeat_variadic  - a carrier twice within one variadic port (H cannot decode)
  mixed            - the step binds both a fixed port and a variadic port
  repeat_cross     - a carrier at a fixed port and also within the variadic port ((H) can decode, (H-)
                     cannot)
  inv_fixed        - two fixed ports of one sort take distinct carriers against display order
                     (a set or multiset pick decoded in display order gives the other assignment)
  inv_fixed_changes - of inv_fixed, the steps where the swapped assignment gives another result (or is
                     outside the production): no verified port symmetry identifies the two (note 102
                     res. §7), so a set pick fails there under either clause of 102 res. §10
  rev_fixed, rev_variadic - as inv_fixed and inv_variadic, for a set decoded in reverse display order
  inv_variadic     - a variadic port's carriers are not in display order (a set within the variadic
                     port, decoded in display order, gives another list)
  value_up/value_down - two fixed ports of one sort take distinct values in increasing (decreasing)
                     value order; a type with both cannot be decoded by one value-order rule
  inv_any_decoder  - the same set of carriers, at one display, is bound in two different orders by
                     steps of one type (no deterministic set decoder decodes both)
"""
import sys, json, glob, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, productions as P, construct as K
import bindings as B

t = json.load(open('translation.json'))
types, laws = t['types'], t['conventions']['laws']


def match(rule, sorts):
    """Token index per input for the first signature the sorts fit, or None."""
    for sig in P.PRODUCTIONS[rule].get('ports') or []:
        toks = [K.parse_token(x) for x in sig]

        def go(i, j, c, out):
            if i == len(sorts):
                return out if all(toks[k][2] <= (c if k == j else 0) for k in range(j, len(toks))) or \
                    (j < len(toks) and c >= toks[j][2] and all(toks[k][2] == 0 for k in range(j + 1, len(toks)))) else None
            if j == len(toks):
                return None
            srt, _, lo, hi = toks[j]
            if sorts[i] == srt and (hi is None or c < hi):
                r = go(i + 1, j, c + 1, out + [j])
                if r is not None:
                    return r
            if c >= lo:
                return go(i, j + 1, 0, out)
            return None
        r = go(0, 0, 0, [])
        if r is not None:
            return r, toks
    return None, None


vo = collections.defaultdict(set); tot = collections.Counter(); by = collections.defaultdict(collections.Counter)
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); g = q.get('givens', {})
    walked = []
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); walked.append([s for s, _ in ss])
    read = {x for ss in walked for s in ss for x in s['inputs'] if '#' in x}
    seen = collections.defaultdict(set)      # (rule, display, carrier set) -> assignments
    for ss in walked:
        order, vals = {}, {}

        def lay(name, v):
            order[name] = len(order); vals[name] = v
            if isinstance(v, (list, tuple)):
                for k, x in enumerate(v):
                    if f"{name}#{k}" in read:
                        order[f"{name}#{k}"] = len(order); vals[f"{name}#{k}"] = x
        for k, v in g.items():
            lay(f"given:{k}", v)
        for s in ss:
            r = s['rule']; ty = types.get(r)
            if ty and ty.get('template') and laws[ty['template']]['pick']['binds'] == 'ports' and s['inputs']:
                ins = s['inputs']
                sorts = [B.sort_of(vals[x]) for x in ins]
                at, toks = match(r, sorts)
                tot['steps'] += 1
                if at is None:
                    tot['unmatched'] += 1
                else:
                    fixed = [i for i in range(len(ins)) if toks[at[i]][3] is not None and toks[at[i]][3] <= 1]
                    var = [i for i in range(len(ins)) if i not in fixed]
                    c = collections.Counter()
                    fc = [ins[i] for i in fixed]
                    c['repeat_fixed'] = len(set(fc)) < len(fc)
                    vc = [ins[i] for i in var]
                    c['repeat_variadic'] = len(set(vc)) < len(vc)
                    c['mixed'] = bool(fc) and bool(vc)
                    c['repeat_cross'] = bool(set(fc) & set(vc))
                    c['inv_fixed'] = any(sorts[i] == sorts[j] and ins[i] != ins[j] and order[ins[i]] > order[ins[j]]
                                         for a, i in enumerate(fixed) for j in fixed[a + 1:])
                    c['rev_fixed'] = any(sorts[i] == sorts[j] and ins[i] != ins[j] and order[ins[i]] < order[ins[j]]
                                         for a, i in enumerate(fixed) for j in fixed[a + 1:])
                    c['rev_variadic'] = any(order[vc[k]] < order[vc[k + 1]] for k in range(len(vc) - 1))
                    c['inv_variadic'] = any(order[vc[k]] > order[vc[k + 1]] for k in range(len(vc) - 1))
                    bad = [(i, j) for a, i in enumerate(fixed) for j in fixed[a + 1:]
                           if sorts[i] == sorts[j] and ins[i] != ins[j] and order[ins[i]] > order[ins[j]]]
                    if bad:
                        prod = P.PRODUCTIONS[r]

                        def same(xs):          # the swapped inputs give the step's result (run or check)
                            try:
                                return prod['run'](xs) == s['result'] if 'run' in prod else bool(prod['check'](xs, s['result']))
                            except Exception:
                                return False
                        x0 = [vals[x] for x in ins]
                        for i, j in bad:
                            x1 = list(x0); x1[i], x1[j] = x1[j], x1[i]
                            if not same(x1):
                                c['inv_fixed_changes'] = True
                    for a, i in enumerate(fixed):
                        for j in fixed[a + 1:]:
                            if sorts[i] == sorts[j] and vals[ins[i]] != vals[ins[j]]:
                                try:
                                    up = vals[ins[i]] < vals[ins[j]]
                                except TypeError:
                                    continue
                                vo[r].add('up' if up else 'down')
                    disp = tuple(sorted(order))
                    seen[(r, disp, frozenset(ins))].add(tuple(ins))
                    for k, v in c.items():
                        if v:
                            tot[k] += 1; by[k][r] += 1
            lay(f"step:{s['id']}", s['result'])
    for key, asg in seen.items():
        if len(asg) > 1:
            tot['inv_any_decoder'] += 1; by['inv_any_decoder'][key[0]] += 1

both = sorted(r for r, v in vo.items() if len(v) == 2)
tot['types_both_value_orders'] = len(both)
print(json.dumps({"both_value_orders": both, "totals": tot, "types": {k: dict(v.most_common()) for k, v in by.items()}}, indent=1))
