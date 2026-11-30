"""Note 104 §§4-5: each option's legal-binding count against its neighbour and against the maximum,
at every bank commit context of a `ports` type.

Run in a scratch tree of main with port-symmetries.patch applied, from content/grade4/procedure:
    python3 <this file> [--no-symmetries]
Readings: (H2-1) one carrier at most at two single-input ports, every other once; (H2); (H3); (H-);
(H) every sort-respecting port function at single-input and bounded ports, `*` lists distinct, length
at most n_s; (H*2) (H) and a carrier at most twice in a `*` list; (H*); (H_D).
For each listed pair (narrow, wide): the types and contexts where |B| is lower under the narrow one,
and where it is higher (never, by the nesting).
"""
import sys, json, glob, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, bindings as B, productions as P, construct as K

B.LAWS.update({"H3": (3, True, (False, False), "sort"), "H": (None, True, (False, True), "sort")})
syms = None if "--no-symmetries" in sys.argv else K.port_symmetries(P)
t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
_part = B._partitions


def one_repeat(items):
    for p in _part(items):
        if sum(1 for b in p if sum(b) > 1) <= 1:
            yield p


def cnt(rule, sorts, law):
    narrow = law == "H2-1"
    B._partitions = one_repeat if narrow else _part
    B._COUNT.clear() if narrow or cnt.last != narrow else None
    cnt.last = narrow
    lw = {"H2-1": "H2"}.get(law, law)
    sy = syms.get(rule) if syms else None
    if law == "H*2":                      # (H), and a carrier at most twice in a `*` list
        return None
    return B.count(rule, sorts, sy, lw)
cnt.last = False

PAIRS = [("H2-1", "H2"), ("H2", "H3"), ("H3", "H-"), ("H-", "H"), ("H2-1", "H"), ("H2", "H"), ("H3", "H"),
         ("H", "H*"), ("H*", "H_D")]
LAWS = ["H2-1", "H2", "H3", "H-", "H", "H*", "H_D"]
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
            c = {lw: cnt(r, so, lw) for lw in LAWS}
            for a, b in PAIRS:
                if c[a] < c[b]:
                    below[(a, b)][r] += 1
                elif c[a] > c[b]:
                    above[(a, b)] += 1
out = {f"{a} below {b}": {"types": len(v), "contexts": sum(v.values())} for (a, b), v in below.items()}
out.update({f"{a} above {b}": n for (a, b), n in above.items()})
print(json.dumps(out, indent=1))
