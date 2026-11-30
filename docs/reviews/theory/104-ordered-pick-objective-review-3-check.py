"""Theory review 3 of note 104 (round 2, reader A): the reviewer's own measurements.

Run in a scratch tree of 4a26cae1 with note 104's two patches applied, as readings_eval.py is run
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-3-check.py

1. Legal-binding counts |B| (bindings.count, declared port symmetries) at every commit context of the
   5,329 bank steps whose type's selected template binds `ports`, under the eight readings of note
   104 §1 that the counter implements (readings_eval.py's LAWS for H3, H-x, H-b): for each adjacent
   pair, the types and contexts where the two differ, and for each reading the contexts where its
   |B| is below (H)'s. Note 104 §4 step 5: "Every narrower reading is strictly below it at some bank
   context".
2. Port signatures of grade 4's productions in which one sort has both a single-input port and a
   multi-input port (bounded or `*`). Only there can a multi-input port take a carrier bound at a
   single-input port while respecting sorts, which is what (H-x) adds to (H-) and (H) to (H-b).
"""
import sys, json, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as T, bindings as BI, productions as P, construct as K

BI.LAWS.update({"H3": (3, True, (False, False), "sort"), "H-x": (None, False, (False, False), "sort"),
                "H-b": (None, True, (False, True), "sort")})
tr = json.load(open('translation.json'))
types, laws = tr['types'], tr['conventions']['laws']
ports = {r for r, ty in types.items() if ty and ty.get('template') and laws[ty['template']]['pick']['binds'] == 'ports'}
syms = K.port_symmetries(P)
L = ["H2", "H3", "H-", "H-x", "H-b", "H", "H*", "H_D"]
PAIRS = [("H2", "H3"), ("H3", "H-"), ("H2", "H-"), ("H-", "H-x"), ("H-", "H-b"), ("H-x", "H"), ("H-b", "H"),
         ("H-", "H"), ("H", "H*"), ("H*", "H_D")]
diff = {p: [set(), 0] for p in PAIRS}
below = {l: [set(), 0] for l in L}
n, nt = 0, set()
for r, occ in sorted(T.contexts().items()):
    if r not in ports:
        continue
    for s, ctx in occ:
        if not s.get('inputs'):
            continue
        c = {l: BI.count(r, ctx["bind"]["sorts"], syms.get(r), l) for l in L}
        n += 1; nt.add(r)
        for a, b in PAIRS:
            if c[a] != c[b]:
                diff[a, b][0].add(r); diff[a, b][1] += 1
        for l in L:
            if c[l] < c["H"]:
                below[l][0].add(r); below[l][1] += 1
mixed = []
for r, pr in sorted(P.PRODUCTIONS.items()):
    for sig in pr.get('ports') or []:
        by = collections.defaultdict(list)
        for t in (K.parse_token(x) for x in sig):
            by[t[0]].append(t[2:])
        if any(len(v) > 1 and (1, 1) in v and any(x != (1, 1) for x in v) for v in by.values()):
            mixed.append([r, sig])
json.dump({"contexts": n, "types": len(nt),
           "differ": {f"{a} / {b}": {"types": len(v[0]), "contexts": v[1]} for (a, b), v in diff.items()},
           "below_H": {l: {"types": len(v[0]), "contexts": v[1], "which": sorted(v[0])} for l, v in below.items()},
           "signatures_mixing_single_and_multi_input_ports_of_one_sort": mixed}, sys.stdout, indent=1)
