"""Note 104 §4: how one carrier is reused by a step's inputs over draws of every family's Θ (rule 7(a) under each reading).

Run from content/grade4/procedure:  python3 theta_repeats.py [draws per family]
For each ports-law step of each solved draw, with the inputs matched to the production's signature:
  fixed_max      - the most single-input ports one carrier fills
  repeat_star    - one carrier twice within a '*' port
  repeat_bounded - one carrier twice within a bounded multi-input port
  repeat_cross   - one carrier at a single-input port and within a multi-input port
"""
import sys, json, random, collections, inspect
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, productions as P, construct as K, catalog as C, certify as CE
import bindings as B

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
t = json.load(open('translation.json'))
types, laws = t['types'], t['conventions']['laws']


def match(rule, sorts):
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


tot = collections.Counter(); by = collections.defaultdict(collections.Counter); fixed_max = collections.Counter()
fams = sorted(C.FAMILIES)
for fid in fams:
    cls = C.FAMILIES[fid]
    grid = CE.grid(cls)
    rng = random.Random(fid)
    for d in range(N):
        kw = rng.choice(grid)
        try:
            g = cls.draw(random.Random(rng.random()), **kw)
            traces = [{"method": m, "steps": tr.steps} for m, tr in cls.solve_all(g)]
        except Exception:
            tot['unsolved'] += 1
            continue
        tot['instances'] += 1
        q = {"id": "x", "givens": g, "traces": traces}
        walked = []
        for tr in traces:
            ss = []; TR.walk(tr['steps'], ss, q); walked.append([s for s, _ in ss])
        read = {x for ss in walked for s in ss for x in s['inputs'] if '#' in x}
        for ss in walked:
            vals = {}

            def lay(name, v):
                vals[name] = v
                if isinstance(v, (list, tuple)):
                    for k, x in enumerate(v):
                        if f"{name}#{k}" in read:
                            vals[f"{name}#{k}"] = x
            for k, v in g.items():
                lay(f"given:{k}", v)
            for s in ss:
                r = s['rule']; ty = types.get(r)
                if ty and ty.get('template') and laws[ty['template']]['pick']['binds'] == 'ports' and s['inputs']:
                    ins = s['inputs']
                    try:
                        sorts = [B.sort_of(vals[x]) for x in ins]
                    except KeyError:
                        tot['unresolved'] += 1
                        lay(f"step:{s['id']}", s['result']); continue
                    at, toks = match(r, sorts)
                    tot['steps'] += 1
                    if at is None:
                        tot['unmatched'] += 1
                    else:
                        single = [i for i in range(len(ins)) if toks[at[i]][3] == 1]
                        multi = collections.defaultdict(list)
                        for i in range(len(ins)):
                            if i not in single:
                                multi[at[i]].append(i)
                        fc = collections.Counter(ins[i] for i in single)
                        m = max(fc.values()) if fc else 0
                        fixed_max[m] += 1
                        if m > 1:
                            by[f'fixed_{m}'][r] += 1
                        for j, idx in multi.items():
                            vc = [ins[i] for i in idx]
                            if len(set(vc)) < len(vc):
                                k = 'repeat_star' if toks[j][3] is None else 'repeat_bounded'
                                tot[k] += 1; by[k][r] += 1
                            if set(vc) & set(fc):
                                tot['repeat_cross'] += 1; by['repeat_cross'][r] += 1
                lay(f"step:{s['id']}", s['result'])
print(json.dumps({"draws_per_family": N, "families": len(fams), "totals": tot, "fixed_max": fixed_max,
                  "types": {k: dict(v) for k, v in by.items()}}, indent=1))
