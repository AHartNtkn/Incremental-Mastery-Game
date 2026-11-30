"""Theory review 2 of note 104 (round 1, reader B): the reviewer's own measurements.

Run in a scratch tree of df70db8d with note 104's two patches applied, as readings_eval.py is run
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-2-check.py [--no-symmetries]

1. Bank steps that bind two different carriers each at two or more single-input ports, and the
   lengths of the `*` lists the bank's steps use against n_s (the display's carriers of the port's
   sort): is (H2) the fewest-acts ordered reading that decodes every bank step?
2. (H2^1), a reading inside (H2): one carrier at most at two single-input ports, every other carrier
   once. Rule 8's e of every candidate template under (H2) and (H2^1); the build's least e (largest
   per type, least over types); templates whose e crosses 0 or 0.5 between the two.
3. Under note 104's eight readings: whether the set of feasible templates (e > 0) and the set of
   templates with e >= 0.5 is the same at every type, and whether any template's e is higher under a
   narrower reading. Rule 11 reads e only through feasibility and its least-e criterion, so the same
   two sets give the same joint selection whatever readings_eval.py's per-type pick does.
"""
import sys, json, glob, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as T, bindings as BI, productions as P, construct as K

types, laws = (lambda t: (t['types'], t['conventions']['laws']))(json.load(open('translation.json')))


def match(rule, sorts):                       # as docs/theory/104-measurements/theta_repeats.py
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


# 1 ------------------------------------------------------------------------------------------------
two_rep, star = collections.Counter(), collections.Counter()
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); g = q.get('givens', {})
    walked = []
    for tr in q.get('traces') or []:
        ss = []; T.walk(tr['steps'], ss, q); walked.append([s for s, _ in ss])
    ann = BI.annotate(q, walked)
    read = {x for w in walked for s in w for x in s['inputs'] if '#' in x}
    for ti, ss in enumerate(walked):
        vals = {}

        def lay(n, v):
            vals[n] = v
            if isinstance(v, (list, tuple)):
                for k, x in enumerate(v):
                    if f"{n}#{k}" in read:
                        vals[f"{n}#{k}"] = x
        for k, v in g.items():
            lay(f"given:{k}", v)
        for s in ss:
            r = s['rule']; ty = types.get(r)
            if ty and ty.get('template') and laws[ty['template']]['pick']['binds'] == 'ports' and s['inputs']:
                ins = s['inputs']
                at, toks = match(r, [BI.sort_of(vals[x]) for x in ins])
                if at is not None:
                    fc = collections.Counter(ins[i] for i in range(len(ins)) if toks[at[i]][3] == 1)
                    if sum(1 for v in fc.values() if v > 1) > 1:
                        two_rep[r] += 1
                    for j in set(at):
                        if toks[j][3] is None:
                            star[(sum(1 for i in range(len(ins)) if at[i] == j),
                                  ann[(ti, s['id'])]['sorts'].get(toks[j][0], 0))] += 1
            lay(f"step:{s['id']}", s['result'])
part1 = {"steps_repeating_two_carriers": dict(two_rep), "star_port_uses": sum(star.values()),
         "star_uses_shorter_than_n_s": sum(v for (n, ns), v in star.items() if n < ns),
         "longest_star_list": max(n for n, _ in star), "largest_n_s_at_a_star_use": max(ns for _, ns in star)}

# 2 and 3 ------------------------------------------------------------------------------------------
BI.LAWS.update({"H3": (3, True, (False, False), "sort"), "H-x": (None, False, (False, False), "sort"),
                "H-b": (None, True, (False, True), "sort")})
syms = K.port_symmetries(P) if "--no-symmetries" not in sys.argv else None
orig, _part = BI.count, BI._partitions
occ = T.contexts()


def one_repeat(items):
    for p in _part(items):
        if sum(1 for b in p if sum(b) > 1) <= 1:
            yield p


def run(law, narrow=False):
    BI._partitions = one_repeat if narrow else _part
    BI._COUNT.clear()
    BI.count = lambda rule, sorts, _l=law: orig(rule, sorts, (syms or {}).get(rule) if syms else None, _l)
    return {r: {c[1]: round(T.evidence(c[2]), 9) for c in T.candidates(r, occ[r]) if not (len(c) == 4 or c[2] is None)}
            for r in sorted(occ)}


def least(d):
    return min(max([v for v in d[r].values() if v > 0] or [0]) for r in d)


h2, h21 = run("H2"), run("H2", narrow=True)
diff = {r: {k: [h2[r][k], h21[r][k]] for k in h2[r] if h2[r][k] != h21[r][k]} for r in h2}
diff = {r: v for r, v in diff.items() if v}
part2 = {"types_with_other_e": sorted(diff), "build_least_e": {"H2": least(h2), "H2^1": least(h21)},
         "templates_crossing_0_or_0.5": [[r, k, a, b] for r, v in diff.items() for k, (a, b) in v.items()
                                         if (a > 0) != (b > 0) or (a >= 0.5) != (b >= 0.5)],
         "narrower_higher": [[r, k] for r, v in diff.items() for k, (a, b) in v.items() if b > a]}

order = ["H2", "H3", "H-", "H-x", "H-b", "H", "H*", "H_D"]
nest = [("H2", "H3"), ("H3", "H-"), ("H-", "H-x"), ("H-", "H-b"), ("H-x", "H"), ("H-b", "H"), ("H", "H*"), ("H*", "H_D")]
ev = {L: run(L) for L in order}
sets = lambda d, f: {r: frozenset(k for k, v in d[r].items() if f(v)) for r in d}
part3 = {"types": len(ev["H-"]), "build_least_e": {L: least(ev[L]) for L in order},
         "feasible_sets_differ_from_H-": {L: sum(1 for r in ev[L] if sets(ev[L], lambda v: v > 0)[r] != sets(ev["H-"], lambda v: v > 0)[r]) for L in order},
         "at_least_half_sets_differ_from_H-": {L: sum(1 for r in ev[L] if sets(ev[L], lambda v: v >= 0.5)[r] != sets(ev["H-"], lambda v: v >= 0.5)[r]) for L in order},
         "narrower_higher": sum(1 for a, b in nest for r in ev[a] for k in ev[a][r] if ev[a][r][k] > ev[b][r][k] + 1e-12)}
print(json.dumps({"1_bank_reuse": part1, "2_inside_H2": part2, "3_eight_readings": part3}, indent=1))
