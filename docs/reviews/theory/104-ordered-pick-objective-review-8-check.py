"""Theory review 8 of note 104 (round 4, reader B): the reviewer's own measurements.

Run in a scratch tree of f53ead4e with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-8-check.py clause
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-8-check.py free

clause - the counter's (H), (H*), (H_D) as committed in bindings.LAWS (the run may take a carrier a
         single-input port uses: the cross-reuse clause) against the same readings without it, at every
         bank ports-law context; and the count of ports types, types with a `*` port, and contexts whose
         display holds a carrier of a `*` port's sort.
free   - readings_eval.py's e counts a commit where every legal act is correct (a = m) as e = 0; decision
         2026-11-30 "Note 91 adopted" takes e over required commits only. Per reading: such contexts, and
         the selection and least e with e over the a < m contexts against readings_eval.py's.
"""
import sys


def clause():
    import sys, json, glob
    sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
    import translate as TR, bindings as B, productions as P, construct as K
    print("bindings.LAWS as committed:", json.dumps({k: v for k, v in B.LAWS.items()}))
    B.LAWS.update({"Hn": (None, True, (False, True), "sort"), "H*n": (None, True, (True, True), "sort"),
                   "H_Dn": (None, True, (True, True), "all")})
    syms = K.port_symmetries(P)
    t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
    is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
    n = 0; diff = {"H": 0, "H*": 0, "H_D": 0}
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
                n += 1; so = ann[(ti, s['id'])]['sorts']; sy = syms.get(r)
                for law in diff:
                    if B.count(r, so, sy, law) != B.count(r, so, sy, law + "n"):
                        diff[law] += 1
    print(json.dumps({"contexts": n, "contexts_where_clause_changes_count": diff}))


    def star(rule):
        return any(K.parse_token(x)[3] is None for sig in P.PRODUCTIONS[rule].get('ports') or [] for x in sig)


    def star_sorts(rule):
        return {K.parse_token(x)[0] for sig in P.PRODUCTIONS[rule].get('ports') or [] for x in sig if K.parse_token(x)[3] is None}


    ts, st, pop = set(), set(), 0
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
                ts.add(r)
                if star(r):
                    st.add(r)
                    so = ann[(ti, s['id'])]['sorts']
                    pop += any(so.get(x, 0) > 0 for x in star_sorts(r))
    print(json.dumps({"ports_types": len(ts), "types_with_star_port": len(st), "contexts_with_populated_star_sort": pop}))


def free():
    import sys, json, pathlib, collections
    G = pathlib.Path('.').resolve()
    sys.path.insert(0, str(G)); sys.path.insert(0, str(G / "tools"))
    import translate as T, bindings as BI, productions as P
    sys.path.insert(0, str(G.parents[2] / "procedure")); import construct as K
    BI.LAWS.update({"H3": (3, True, (False, False), "sort"), "H-b": (None, True, (False, True), "sort")})
    syms = K.port_symmetries(P)
    orig = BI.count
    occ = T.contexts()
    out = {}
    for law in ["H2", "H3", "H-", "H-b", "H*", "H_D"]:
        BI.count = lambda rule, sorts, _l=law: orig(rule, sorts, syms.get(rule), _l)
        free_ctx = 0; free_by = collections.Counter(); sel = {}; old = {}
        for r in sorted(occ):
            rows, rows_old = [], []
            for c in T.candidates(r, occ[r]):
                if len(c) == 4 or c[2] is None:
                    continue
                req = [(m, a) for m, a in c[2] if m and a < m]
                f = sum(1 for m, a in c[2] if m and a == m)
                free_ctx += f
                if f: free_by[(r, c[1])] = f
                rows.append((c[0], c[1], T.evidence(req) if req else None))
                rows_old.append((c[0], c[1], T.evidence(c[2])))
            for rr, dst in ((rows, sel), (rows_old, old)):
                ok = [x for x in rr if x[2] is not None and x[2] > 0]
                drag = [x for x in ok if x[0] == "drag"]
                p = max(drag or ok, key=lambda x: x[2]) if ok else None
                dst[r] = (p[1], round(p[2], 9)) if p else None
        out[law] = {"contexts_all_acts_correct": free_ctx, "templates_with_such": len(free_by),
                    "least_e_required_only": min(v[1] for v in sel.values() if v),
                    "least_e_readings_eval": min(v[1] for v in old.values() if v),
                    "types_other_selection_than_readings_eval": sum(1 for r in sel if sel[r] != old[r]),
                    "sel": sel}
    base = out["H-b"]["sel"]
    for law in out:
        out[law]["types_selection_differs_from_H"] = sorted(r for r in base if out[law]["sel"][r] != base[r])
        del out[law]["sel"]
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    {'clause': clause, 'free': free}[sys.argv[1]]()
