"""Note 104 §1: bindings.count against enumeration from the readings' words.

Run in a scratch tree of main with port-symmetries.patch applied, from content/grade4/procedure:
    python3 ../../../docs/theory/104-measurements/counter_check.py
An independent oracle (CLAUDE.md rule 12). Each measured reading of note 104 §1 is written here as a
predicate from its words (WORDS below); the enumerator lists every sort-respecting port function of a
signature, keeps those the predicate accepts, and counts them as classes under the declared port
symmetries, closed here by its own code. It reads neither bindings.LAWS nor the counter's symmetry
closure, so a disagreement shows a `LAWS` entry that is not its words or a counting error.
Cases: every signature of a production in a `ports` type, at every display with 0 to 2 carriers of
each of its sorts and one carrier of another sort (so that (H_D)'s reach is tried), and every `*` port
at three carriers of its sort; frac.cmp_like with four number carriers; with and without symmetries.
Also three made-up mixed signatures (two ports of one sort, one of them taking a list), where no
reading is stated: the counter must refuse them under every reading. And the mixed signatures among
all of grade 4's productions (none expected).
"""
import sys, json, itertools, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import bindings as B, productions as P, construct as K

SYMS = K.port_symmetries(P)
distinct = lambda run: len(set(run)) == len(run)
# reading: (accepts the uses at single-input ports, accepts a run (run, is a `*` port, n_s, every carrier))
WORDS = {
    # at most one carrier at two single-input ports; every other carrier at one at most; runs distinct, length <= n_s
    "H2-1": (lambda u: max(u.values(), default=0) <= 2 and sum(v > 1 for v in u.values()) <= 1,
             lambda run, star, ns, d: distinct(run) and (not star or len(run) <= ns)),
    # each carrier at most twice at single-input ports
    "H2": (lambda u: max(u.values(), default=0) <= 2, lambda run, star, ns, d: distinct(run) and (not star or len(run) <= ns)),
    # each carrier at most three times
    "H3": (lambda u: max(u.values(), default=0) <= 3, lambda run, star, ns, d: distinct(run) and (not star or len(run) <= ns)),
    # each carrier any number of times; within a bounded port each carrier once
    "H-": (lambda u: True, lambda run, star, ns, d: distinct(run) and (not star or len(run) <= ns)),
    # every sort-respecting port function at single-input and bounded ports; `*` lists distinct, length <= n_s
    "H": (lambda u: True, lambda run, star, ns, d: not star or (distinct(run) and len(run) <= ns)),
    # as (H); `*` lists may repeat carriers, length <= n_s
    "H*": (lambda u: True, lambda run, star, ns, d: not star or len(run) <= ns),
    # as (H); `*` lists may repeat carriers, length <= the display's carriers of every sort
    "H_D": (lambda u: True, lambda run, star, ns, d: not star or len(run) <= d),
}


def closure(gens, size):
    out, todo = {tuple(range(size))}, [tuple(range(size))]
    while todo:
        g = todo.pop()
        for h in gens:
            for x in (tuple(g[h[i]] for i in range(size)), tuple(h[g[i]] for i in range(size))):
                if x not in out:
                    out.add(x); todo.append(x)
    return out


def groups(toks, gens, sorts, law):
    fixed_ok, run_ok = WORDS[law]
    var = [i for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1]
    fixed = [i for i in range(len(toks)) if i not in var]
    G = closure([tuple(g) for g in gens if g != "run"], len(toks))
    run_sym = "run" in gens
    car = lambda s: [(s, j) for j in range(sorts.get(s, 0))]
    total = sum(sorts.values())
    out = set()
    for fa in itertools.product(*[car(toks[i][0]) for i in fixed]):
        if not fixed_ok(collections.Counter(fa)):
            continue
        runs = [()]
        if var:
            srt, _, lo, hi = toks[var[0]]
            star = hi is None
            runs = [run for k in range(lo, (total if star else hi) + 1)
                    for run in itertools.product(car(srt), repeat=k) if run_ok(run, star, len(car(srt)), total)]
        f = dict(zip(fixed, fa))
        for run in runs:
            form = min(tuple(f[g[i]] if i in f else None for i in range(len(toks))) for g in G)
            out.add((form, tuple(sorted(run)) if run_sym else run))
    return out


def enum(rule, sorts, syms, law):
    by_word = {}
    sigs = P.PRODUCTIONS[rule]['ports']
    for si, sig in enumerate(sigs):
        toks = [K.parse_token(x) for x in sig]
        for fa, run in groups(toks, (syms or [[]] * len(sigs))[si], sorts, law):
            word = tuple(c[0] if c else None for c in fa) + tuple(c[0] for c in run)
            by_word.setdefault(word, set()).add((fa, run))
    return sum(len(v) for v in by_word.values())


t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
rules = sorted(r for r in types if types[r].get('template') and laws[types[r]['template']]['pick']['binds'] == 'ports'
               and P.PRODUCTIONS.get(r, {}).get('ports'))
cases = []
for r in rules:
    toks = [K.parse_token(x) for sig in P.PRODUCTIONS[r]['ports'] for x in sig]
    ss = sorted({tk[0] for tk in toks})
    for ns in itertools.product(range(3), repeat=len(ss)):
        if len(ss) <= 3 or sum(ns) <= 4:
            cases.append((r, dict(zip(ss, ns), zz_other=1)))
    for srt in sorted({tk[0] for tk in toks if tk[3] is None}):
        cases.append((r, {s: (3 if s == srt else 1) for s in ss}))
cases.append(("frac.cmp_like", {"number": 4}))
bad, n = [], 0
for r, so in cases:
    for law in WORDS:
        for sy in (None, SYMS.get(r)):
            try:
                got = B.count(r, so, sy, law)
            except SystemExit as e:
                bad.append([r, so, law, bool(sy), "counter refused: " + str(e)]); continue
            want = enum(r, so, sy, law)
            n += 1
            if got != want:
                bad.append([r, so, law, bool(sy), got, want])
def mixed(sig):
    toks = [K.parse_token(x) for x in sig]
    return any(toks[i][0] == toks[j][0] for i in range(len(toks)) for j in range(len(toks))
               if i != j and (toks[i][3] is None or toks[i][3] > 1))
sigs_all = [(r, sig) for r, p in sorted(P.PRODUCTIONS.items()) for sig in p.get('ports') or []]
grade4_mixed = [[r, sig] for r, sig in sigs_all if mixed(sig)]
P.PRODUCTIONS["zz.mix_star"] = {"ports": [["number", "number*"]]}
P.PRODUCTIONS["zz.mix_bounded"] = {"ports": [["word", "word{1,2}"]]}
P.PRODUCTIONS["zz.mix_two_lists"] = {"ports": [["number*", "number{1,2}"]]}
mix = {}
for r, srt in [("zz.mix_star", "number"), ("zz.mix_bounded", "word"), ("zz.mix_two_lists", "number")]:
    for law in WORDS:
        try:
            bad.append([r, law, "counted", B.count(r, {srt: 3}, None, law)])
        except SystemExit as e:
            mix.setdefault(r, set()).add(str(e))
print(json.dumps({"rules": len(rules), "readings": sorted(WORDS) == sorted(B.LAWS), "comparisons": n,
                  "grade4_signatures": len(sigs_all), "grade4_mixed_signatures": grade4_mixed,
                  "disagreements": bad, "mixed_signatures_refused": {r: sorted(v) for r, v in mix.items()}}, indent=1))
