"""Note 104 §§4-5: each option's legal-binding count against its neighbour and against the maximum,
at every bank commit context of a `ports` type.

Run in a scratch tree of main with port-symmetries.patch applied, from content/grade4/procedure:
    python3 <this file> [--no-symmetries]
Readings: every entry of bindings.LAWS (note 104 §1), counted by bindings.count and nothing else.
For each listed pair (narrow, wide): the types and contexts where |B| is lower under the narrow one,
and where it is higher (never, by the nesting). Also the contexts whose display holds a carrier of a
`*` port's sort (the populated `*` contexts).
"""
import sys, json, glob, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, bindings as B, productions as P, construct as K

syms = None if "--no-symmetries" in sys.argv else K.port_symmetries(P)
t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
starsorts = lambda r: {K.parse_token(x)[0] for sig in P.PRODUCTIONS[r].get('ports') or [] for x in sig if K.parse_token(x)[3] is None}


def cnt(rule, sorts, law):
    return B.count(rule, sorts, syms.get(rule) if syms else None, law)


PAIRS = [("H2-1", "H2"), ("H2", "H3"), ("H3", "H-"), ("H-", "H"), ("H2-1", "H"), ("H2", "H"), ("H3", "H"),
         ("H", "H*"), ("H*", "H_D")]
LAWS = list(B.LAWS)
below = {p: collections.defaultdict(int) for p in PAIRS}
above = {p: 0 for p in PAIRS}
star_ctx = 0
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
            star_ctx += any(so.get(x, 0) >= 1 for x in starsorts(r))
            c = {lw: cnt(r, so, lw) for lw in LAWS}
            for a, b in PAIRS:
                if c[a] < c[b]:
                    below[(a, b)][r] += 1
                elif c[a] > c[b]:
                    above[(a, b)] += 1
out = {f"{a} below {b}": {"types": len(v), "contexts": sum(v.values())} for (a, b), v in below.items()}
out.update({f"{a} above {b}": n for (a, b), n in above.items()})
out["populated star contexts"] = star_ctx
print(json.dumps(out, indent=1))
