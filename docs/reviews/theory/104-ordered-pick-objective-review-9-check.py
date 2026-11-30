"""Theory review 9 of note 104 (round 5, reader A): the reviewer's own measurements.

Run in a scratch tree of 176cb10e with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-9-check.py words
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-9-check.py free

words - an oracle that does not read bindings.LAWS: each reading of note 104 §1 is written here from
        the table's words alone (a predicate on a port function), every port function of each
        signature is listed and filtered by it, and the classes under the declared symmetries are
        counted and compared with bindings.count under the LAWS entry of the same name. Same cases as
        counter_check.py (0-2 carriers per sort plus one of another sort; frac.cmp_like with four),
        plus every `*`-port signature at 3 carriers of its sort. Also counts how often count()'s
        `dd = k if srt == rs` is non-zero (it cannot be, once mixed signatures are refused).
free  - review 8's `free` check rerun on the LAWS as committed in round 5 (all seven entries): bank
        candidate contexts where every legal act is correct (a = m), and the selection and least e
        with e over the a < m contexts against readings_eval.py's.
"""
import sys, json, itertools, collections


def words():
    sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
    import bindings as B, productions as P, construct as K
    SYMS = K.port_symmetries(P)

    # note 104 §1, column by column. single: Counter of carrier uses at single-input ports.
    def single_ok(name, uses):
        reps = [v for v in uses.values() if v > 1]
        if name == "H2-1":       # at most one carrier at two single-input ports; every other at one at most
            return all(v <= 2 for v in uses.values()) and len(reps) <= 1
        if name == "H2":         # each carrier at most twice
            return all(v <= 2 for v in uses.values())
        if name == "H3":         # each carrier at most three times
            return all(v <= 3 for v in uses.values())
        return True              # H-, H, H*, H_D: any number of times / every port function

    def run_ok(name, run, bounded, n_sort, n_all):
        distinct = len(set(run)) == len(run)
        if bounded:              # H2-1..H-: within a bounded port each carrier once; H and wider: may repeat
            return distinct if name in ("H2-1", "H2", "H3", "H-") else True
        if name in ("H2-1", "H2", "H3", "H-", "H"):   # `*`: distinct, length <= n_s
            return distinct and len(run) <= n_sort
        if name == "H*":         # may repeat, length <= n_s
            return len(run) <= n_sort
        return len(run) <= n_all  # H_D

    def enum(rule, sorts, syms, name):
        sigs = P.PRODUCTIONS[rule]['ports']
        by_word = collections.defaultdict(set)
        for si, sig in enumerate(sigs):
            toks = [K.parse_token(x) for x in sig]
            gens = (syms or [[]] * len(sigs))[si]
            G = B._closure([tuple(g) for g in gens if g != "run"], len(toks))
            run_sym = "run" in gens
            var = [i for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1]
            fixed = [i for i in range(len(toks)) if i not in var]
            car = lambda s: [(s, j) for j in range(sorts.get(s, 0))]
            n_all = sum(sorts.values())
            for fa in itertools.product(*[car(toks[i][0]) for i in fixed]):
                uses = collections.Counter(fa)
                if not single_ok(name, uses):
                    continue
                runs = [()]
                if var:
                    srt, _, lo, hi = toks[var[0]]
                    pool = [c for c in car(srt) if c not in uses]   # no carrier shared (every reading)
                    top = hi if hi is not None else n_all
                    runs = [r for k in range(lo, top + 1) for r in itertools.product(pool, repeat=k)
                            if run_ok(name, r, hi is not None, len(car(srt)), n_all)]
                    if run_sym:
                        runs = sorted({tuple(sorted(r)) for r in runs})
                f = dict(zip(fixed, fa))
                for r in runs:
                    form = min(tuple(f[g[i]] if i in f else None for i in range(len(toks))) for g in G)
                    word = tuple(c[0] for c in form if c) + tuple(c[0] for c in r)
                    by_word[word].add((form, r))
        return sum(len(v) for v in by_word.values())

    t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
    rules = sorted(r for r in types if types[r].get('template') and laws[types[r]['template']]['pick']['binds'] == 'ports'
                   and P.PRODUCTIONS.get(r, {}).get('ports'))
    cases = []
    for r in rules:
        ss = sorted({K.parse_token(x)[0] for sig in P.PRODUCTIONS[r]['ports'] for x in sig})
        for ns in itertools.product(range(3), repeat=len(ss)):
            if len(ss) <= 3 or sum(ns) <= 4:
                cases.append((r, dict(zip(ss, ns), zz_other=1)))
        stars = {K.parse_token(x)[0] for sig in P.PRODUCTIONS[r]['ports'] for x in sig if K.parse_token(x)[3] is None}
        for s in stars:
            cases.append((r, {s: 3, "zz_other": 1}))
    cases.append(("frac.cmp_like", {"number": 4}))
    # count how often dd would be non-zero
    dd_nonzero = 0
    for r in rules:
        for sig in P.PRODUCTIONS[r]['ports']:
            toks = [K.parse_token(x) for x in sig]
            var = [i for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1]
            if var and any(toks[i][0] == toks[var[0]][0] for i in range(len(toks)) if i not in var):
                dd_nonzero += 1
    n, bad = 0, []
    for r, so in cases:
        for name in B.LAWS:
            for sy in (None, SYMS.get(r)):
                got = B.count(r, so, sy, name)
                want = enum(r, so, sy, name)
                n += 1
                if got != want:
                    bad.append([r, so, name, bool(sy), got, want])
    print(json.dumps({"rules": len(rules), "comparisons": n, "disagreements": bad,
                      "signatures_where_dd_could_be_nonzero": dd_nonzero}, indent=1))


def free():
    import pathlib
    G = pathlib.Path('.').resolve()
    sys.path.insert(0, str(G)); sys.path.insert(0, str(G / "tools"))
    import translate as T, bindings as BI, productions as P
    sys.path.insert(0, str(G.parents[2] / "procedure")); import construct as K
    syms = K.port_symmetries(P)
    orig = BI.count
    occ = T.contexts()
    out = {}
    for law in list(BI.LAWS):
        BI.count = lambda rule, sorts, _l=law: orig(rule, sorts, syms.get(rule), _l)
        free_ctx = 0; sel = {}; old = {}
        for r in sorted(occ):
            rows, rows_old = [], []
            for c in T.candidates(r, occ[r]):
                if len(c) == 4 or c[2] is None:
                    continue
                req = [(m, a) for m, a in c[2] if m and a < m]
                free_ctx += sum(1 for m, a in c[2] if m and a == m)
                rows.append((c[0], c[1], T.evidence(req) if req else None))
                rows_old.append((c[0], c[1], T.evidence(c[2])))
            for rr, dst in ((rows, sel), (rows_old, old)):
                ok = [x for x in rr if x[2] is not None and x[2] > 0]
                drag = [x for x in ok if x[0] == "drag"]
                p = max(drag or ok, key=lambda x: x[2]) if ok else None
                dst[r] = (p[1], round(p[2], 9)) if p else None
        out[law] = {"contexts_all_acts_correct": free_ctx,
                    "least_e_required_only": min(v[1] for v in sel.values() if v),
                    "least_e_readings_eval": min(v[1] for v in old.values() if v),
                    "types_other_selection_than_readings_eval": sum(1 for r in sel if sel[r] != old[r])}
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    {'words': words, 'free': free}[sys.argv[1]]()
