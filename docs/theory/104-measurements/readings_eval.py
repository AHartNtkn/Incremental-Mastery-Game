"""Note 104 §4: rule 8's e (declared law) and the types stage's selection under each ordered reading, at the bank.

Run in a scratch tree of main with both patches here applied (git apply port-symmetries.patch
translate-bindings.patch), from content/grade4/procedure:  python3 <this file> . > readings_eval.json
Every reading is an entry of bindings.LAWS, counted by bindings.count and nothing else, with the
declared port symmetries and without them. Writes, per reading: the build's least selected e, the
types attaining it, the types that select another template than under (H-), the types whose selected e
differs from (H-)'s, and whether every type's feasible templates (e > 0) are (H-)'s.
"""
import sys, json, pathlib, collections
G = pathlib.Path(sys.argv[1]).resolve()          # content/grade4/procedure of a tree with the binding wiring
sys.path.insert(0, str(G)); sys.path.insert(0, str(G / "tools"))
import os; os.chdir(G)
import translate as T, bindings as BI, productions as P
sys.path.insert(0, str(G.parents[2] / "procedure")); import construct as K
orig = BI.count
occ = T.contexts()


def run(syms):
    out = {}
    for law in BI.LAWS:                       # every reading, as bindings.count implements it
        BI.count = lambda rule, sorts, _l=law: orig(rule, sorts, syms.get(rule) if syms else None, _l)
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
                        "feasible": sorted(x[1] for x in ok)}
        out[law] = types
    base = out["H-"]
    summ = {}
    for law, types in out.items():
        least = min(v["e"] for v in types.values() if v["e"] is not None)
        summ[law] = {"build_least_e": least,
                     "types_attaining_least_e": sum(1 for v in types.values() if v["e"] == least),
                     "types_selecting_other_template_than_H-": sum(1 for r, v in types.items() if v["pick"] != base[r]["pick"]),
                     "types_with_other_selected_e_than_H-": sum(1 for r, v in types.items() if v["e"] != base[r]["e"]),
                     "feasible_templates_as_H-": all(v["feasible"] == base[r]["feasible"] for r, v in types.items())}
    return summ


json.dump({"with_declared_symmetries": run(K.port_symmetries(P)), "without_symmetries": run(None)}, sys.stdout, indent=1)
