"""Theory review 10 of note 104 (round 5, reader B): the reviewer's own measurements.

Run in a scratch tree of 176cb10e with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-10-check.py free
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-10-check.py where
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-10-check.py oracle

free   - the `free-commits` row under every reading now in bindings.LAWS (review 8's `free` ran on round
         4's entries): contexts where every legal act is correct (a = m), and the selection and least e
         with e over required commits (a < m) against readings_eval.py's.
where  - which types carry each pair of §1's table (the (H-)/(H) pair's type, named in pick-fixed-ports).
star_r - (H*_r)'s words in §1 and pick-star-ports' A1 ("(H), and one carrier at most r times within a '*' list")
         against "each carrier at most r times", at an asymmetric `*` port with n_s carriers, lists of length 1 to
         n_s, for r = n_s: the lists under each wording and under (H*) (any repeats, length at most n_s).
oracle - what counter_check.py's enumeration takes from the module it checks: it reads each reading's
         parameters from bindings.LAWS and the symmetry closure from bindings._closure. Prints the
         readings' parameter tuples beside §1's words, for the reader to compare.
"""
import sys, json, collections, glob


def setup():
    sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')


def free():
    setup()
    import translate as T, bindings as BI, productions as P, construct as K
    syms = K.port_symmetries(P)
    orig = BI.count
    occ = T.contexts()
    out = {}
    for law in BI.LAWS:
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


def where():
    setup()
    import translate as TR, bindings as B, productions as P, construct as K
    syms = K.port_symmetries(P)
    t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
    is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
    pairs = [("H2-1", "H2"), ("H2", "H3"), ("H3", "H-"), ("H-", "H")]
    below = {p: collections.Counter() for p in pairs}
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
                c = {lw: B.count(r, so, syms.get(r), lw) for lw in B.LAWS}
                for a, b in pairs:
                    if c[a] < c[b]:
                        below[(a, b)][r] += 1
    print(json.dumps({f"{a} below {b}": dict(v) for (a, b), v in below.items()}, indent=1))


def oracle():
    setup()
    import bindings as B
    src = open('../../../docs/theory/104-measurements/counter_check.py').read()
    print("counter_check reads B.LAWS:", "B.LAWS[law]" in src, "; uses B._closure:", "B._closure" in src)
    print(json.dumps(B.LAWS))


def star_r():
    import itertools
    for ns in (2, 3, 4):
        r = ns
        lists = [l for k in range(1, ns + 1) for l in itertools.product(range(ns), repeat=k)]
        h_star = len(lists)
        each = sum(1 for l in lists if max(l.count(c) for c in set(l)) <= r)
        one = sum(1 for l in lists if sum(1 for c in set(l) if l.count(c) > 1) <= 1 and max(l.count(c) for c in set(l)) <= r)
        print(f"n_s={ns}, r={r}: (H*) {h_star}; each carrier at most r times {each}; one carrier at most r times, others once {one}")


if __name__ == '__main__':
    {'free': free, 'where': where, 'oracle': oracle, 'star_r': star_r}[sys.argv[1]]()
