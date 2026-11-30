"""Note 104 §4: rule 8's e (declared law) and the types stage's selection under each ordered reading, at the bank.

Run in a scratch tree of main with both patches here applied (git apply port-symmetries.patch
translate-bindings.patch), from content/grade4/procedure:  python3 <this file> . [--no-symmetries] > out.json
Prints the build's least e per reading on stderr; writes per type the selected template and its e.
"""
import sys, json, pathlib, collections
G = pathlib.Path(sys.argv[1]).resolve()          # content/grade4/procedure of a tree with the binding wiring
sys.path.insert(0, str(G)); sys.path.insert(0, str(G / "tools"))
import os; os.chdir(G)
import translate as T, bindings as BI, productions as P
sys.path.insert(0, str(G.parents[2] / "procedure")); import construct as K
BI.LAWS.update({"H3": (3, True, (False, False), "sort"), "H-x": (None, False, (False, False), "sort"),
                "H-b": (None, True, (False, True), "sort")})
syms = (K.port_symmetries(P) if hasattr(K, "port_symmetries") else None) if "--no-symmetries" not in sys.argv else None
orig = BI.count
occ = T.contexts()
out = {}
for law in ["H2", "H3", "H-", "H-x", "H-b", "H", "H*", "H_D"]:
    BI.count = lambda rule, sorts, _l=law: orig(rule, sorts, (syms or {}).get(rule) if syms else None, _l)
    types = {}
    for r in sorted(occ):
        rows = []
        for c in T.candidates(r, occ[r]):
            if len(c) == 4 or c[2] is None:
                continue
            rows.append((c[0], c[1], T.evidence(c[2])))
        ok = [x for x in rows if x[2] > 0]
        drag = [x for x in ok if x[0] == "drag"]
        pick = max(drag or ok, key=lambda x: x[2]) if ok else None
        types[r] = {"pick": pick[1] if pick else None, "e": round(pick[2], 9) if pick else None,
                    "all": {x[1]: round(x[2], 9) for x in rows}}
    out[law] = types
    print(law, "selected e min", min(v["e"] for v in types.values() if v["e"] is not None), file=sys.stderr)
json.dump(out, sys.stdout)
