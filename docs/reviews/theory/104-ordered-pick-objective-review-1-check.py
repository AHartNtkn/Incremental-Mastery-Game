"""Theory review 1 of note 104 (round 1, reader A): checks of §4's evidence claims and §1/§6's status quo.

Run from a scratch tree of main at df70db8d with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:   python3 <this file> . [L ...]      (default L: 100 1000)

Prints, per reading (note 104's eight, and (O_L) for each L: ordered, a `*` list repeats freely, length <= L):
  - the types whose feasible set (rule 8, declared law, e > 0) differs from (H-)'s;
  - the types whose candidates at or above the declared bottleneck differ from (H-)'s;
  - violations of "e only rises along the nesting" (per template, per type);
and, from the stored record (translation.json): the build's least ranking e (rule 11 as amended by note 78 (ii)) and
where it is attained, and the lost mass the record reports as refused (rule 7(d)).
"""
import sys, json, pathlib
G = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, str(G)); sys.path.insert(0, str(G / "tools"))
import os; os.chdir(G)
import bindings as BI
src = pathlib.Path(BI.__file__).read_text()
old = 'top = nr if reach == "sort" else sum(sorts.values())'
assert old in src, "bindings.py changed; this check reads its `*` length line"
src = src.replace(old, 'top = nr if reach == "sort" else (sum(sorts.values()) if reach == "all" else reach)')
exec(compile(src, BI.__file__, "exec"), BI.__dict__)
import translate as T, productions as P
sys.path.insert(0, str(G.parents[2] / "procedure")); import construct as K

Ls = [int(x) for x in sys.argv[2:]] or [100, 1000]
BI.LAWS.update({"H3": (3, True, (False, False), "sort"), "H-x": (None, False, (False, False), "sort"),
                "H-b": (None, True, (False, True), "sort")})
for L in Ls:
    BI.LAWS[f"O{L}"] = (None, False, (True, True), L)
syms = K.port_symmetries(P)
orig = BI.count
occ = T.contexts()
modes = {r: {c[1]: c[0] for c in T._candidates(r, occ[r])} for r in occ}
laws = ["H2", "H3", "H-", "H-x", "H-b", "H", "H*", "H_D"] + [f"O{L}" for L in Ls]
E = {}
for law in laws:
    BI.count = lambda rule, sorts, _l=law: orig(rule, sorts, syms.get(rule), _l)
    E[law] = {r: {c[1]: T.evidence(c[2]) for c in T.candidates(r, occ[r]) if not (len(c) == 4 or c[2] is None)}
              for r in sorted(occ)}


def tied(t):
    ok = {r: {k: x for k, x in v.items() if x > 0} for r, v in t.items()}
    for r in ok:
        dr = {k: x for k, x in ok[r].items() if modes[r].get(k) == "drag"}
        if dr:
            ok[r] = dr
    es = min(max(v.values()) for v in ok.values() if v)
    return es, {r: frozenset(k for k, x in v.items() if x >= es) for r, v in ok.items()}, ok


_, bt, bok = tied(E["H-"])
for law in laws:
    es, t, ok = tied(E[law])
    print(f"{law:5s} feasible-set differs at {sum(set(ok[r]) != set(bok[r]) for r in ok)} types; "
          f"declared bottleneck {es}; tied set differs at {sum(t[r] != bt[r] for r in t)} types")
chain = [("H2", "H3"), ("H3", "H-"), ("H-", "H-x"), ("H-", "H-b"), ("H-x", "H"), ("H-b", "H"), ("H", "H*"), ("H*", "H_D")] \
    + [("H_D", f"O{L}") for L in Ls]
for a, b in chain:
    bad = sum(1 for r in E[a] for k, x in E[a][r].items() if x > E[b][r][k] + 1e-12)
    print(f"nesting {a} <= {b}: {bad} template values fall")

rec = json.load(open("translation.json"))
lo = min(v["ranking_evidence"] for v in rec["types"].values() if v.get("ranking_evidence") is not None)
at = sorted(r for r, v in rec["types"].items() if v.get("ranking_evidence") == lo)
print("record: least ranking e", lo, "at", at, "templates", sorted({rec["types"][r]["template"] for r in at}),
      "pick binds", sorted({rec["conventions"]["laws"][rec["types"][r]["template"]]["pick"]["binds"] for r in at}))
print("record: refused families", len(rec["refused"]["families"]), "lost mass", rec["refused"]["lost_mass"])
