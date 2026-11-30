"""Theory review 4 of note 104 (round 2, reader B): the reviewer's own measurement.

Run in a scratch tree of 4a26cae1 with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 <this file> [--no-symmetries]

1. At every bank commit context of a `ports` type (as review 16 of note 100 walks them), |B| under the
   readings of note 104 §4's option set at single-input and bounded ports: (H2), (H3), (H-), (H-x),
   (H-b), (H). For each narrower reading, the types and contexts where its |B| is below (H)'s (§4 step 5
   says every narrower reading is strictly below (H) at some bank context), and where it is above.
2. Every grade 4 production signature that has a single-input port and a multi-input port of one sort
   (the only place (H-x)'s cross reuse can add a binding).
3. Contexts with a populated `*` port (a carrier of the port's sort on the display), and those where
   (H*) gives more bindings than (H) (§5: "at every context with a populated `*` port").
"""
import sys, json, glob, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, bindings as B, productions as P, construct as K

B.LAWS.update({"H3": (3, True, (False, False), "sort"), "H-x": (None, False, (False, False), "sort"),
               "H-b": (None, True, (False, True), "sort")})
syms = None if "--no-symmetries" in sys.argv else K.port_symmetries(P)
t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
L = ["H2", "H3", "H-", "H-x", "H-b", "H"]
below = {lw: collections.Counter() for lw in L[:-1]}
above = {lw: collections.Counter() for lw in L[:-1]}
ctx = 0
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); tss = []
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); tss.append([s for s, _ in ss])
    ann = B.annotate(q, tss)
    for ti, ss in enumerate(tss):
        for s in ss:
            r = s['rule']
            if not is_ports(r):
                continue
            ctx += 1; so = ann[(ti, s['id'])]['sorts']
            c = {lw: B.count(r, so, (syms or {}).get(r) if syms else None, lw) for lw in L}
            for lw in L[:-1]:
                if c[lw] < c["H"]:
                    below[lw][r] += 1
                if c[lw] > c["H"]:
                    above[lw][r] += 1
share = []
for r, p in P.PRODUCTIONS.items():
    for sig in p.get('ports') or []:
        toks = [K.parse_token(x) for x in sig]
        if {tk[0] for tk in toks if tk[3] == 1} & {tk[0] for tk in toks if tk[3] != 1}:
            share.append([r, sig])
starsorts = lambda r: {K.parse_token(x)[0] for sig in P.PRODUCTIONS[r].get('ports') or [] for x in sig if K.parse_token(x)[3] is None}
pop = strict = 0
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); tss = []
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); tss.append([s for s, _ in ss])
    ann = B.annotate(q, tss)
    for ti, ss in enumerate(tss):
        for s in ss:
            r = s['rule']
            if not is_ports(r):
                continue
            so = ann[(ti, s['id'])]['sorts']
            if not any(so.get(x, 0) >= 1 for x in starsorts(r)):
                continue
            pop += 1
            g = (syms or {}).get(r) if syms else None
            strict += B.count(r, so, g, "H*") > B.count(r, so, g, "H")
print(json.dumps({"contexts": ctx, "symmetries": syms is not None,
                  "signatures_sharing_a_sort_between_single_and_multi_input_ports": share,
                  "star_populated_contexts": pop, "star_contexts_H*_above_H": strict,
                  "below_H": {lw: {"types": len(v), "contexts": sum(v.values()), "which": dict(v)} for lw, v in below.items()},
                  "above_H": {lw: sum(v.values()) for lw, v in above.items()}}, indent=1))
