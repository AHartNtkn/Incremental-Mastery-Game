"""Note 104 §6: bindings.count against enumeration, under every reading in bindings.LAWS.

Run in a scratch tree of main with port-symmetries.patch applied, from content/grade4/procedure:
    python3 ../../../docs/theory/104-measurements/counter_check.py
An independent oracle (CLAUDE.md rule 12): the legal groups are listed one by one from the readings'
words (note 104 §1) and counted as classes under the declared port symmetries, then compared with the
counter. Cases: every signature of a production in a `ports` type, at every display with 0 to 2
carriers of each of its sorts and one carrier of another sort (so that (H_D)'s reach is tried), with
and without symmetries; frac.cmp_like with four number carriers. Also two made-up signatures that mix
a single-input port and a multi-input port of one sort, where the cross-reuse clause could arise: the
counter must refuse them under every reading (no reading has the clause, and none decides it).
Prints the cases checked, every disagreement (none expected) and the refusals.
"""
import sys, json, itertools, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import bindings as B, productions as P, construct as K

SYMS = K.port_symmetries(P)


def groups(toks, gens, sorts, law):
    """The canonical forms of the legal groups one signature parses, by the readings' words."""
    cap, repeaters, (rep_star, rep_bounded), reach = B.LAWS[law]
    var = [i for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1]
    fixed = [i for i in range(len(toks)) if i not in var]
    G = B._closure([tuple(g) for g in gens if g != "run"], len(toks))
    run_sym = "run" in gens
    car = lambda s: [(s, j) for j in range(sorts.get(s, 0))]
    out = set()
    for fa in itertools.product(*[car(toks[i][0]) for i in fixed]):
        uses = collections.Counter(fa)
        if cap is not None and any(v > cap for v in uses.values()):
            continue                                   # each carrier at most cap times
        if repeaters is not None and sum(1 for v in uses.values() if v > 1) > repeaters:
            continue                                   # at most `repeaters` carriers repeat
        runs = [()]
        if var:
            srt, _, lo, hi = toks[var[0]]
            repeat = rep_star if hi is None else rep_bounded
            pool = [c for c in car(srt) if c not in uses]   # no carrier shared with a single-input port
            top = hi if hi is not None else (len(car(srt)) if (not repeat or reach == "sort") else sum(sorts.values()))
            runs = []
            for k in range(lo, top + 1):
                if repeat:
                    it = itertools.combinations_with_replacement(pool, k) if run_sym else itertools.product(pool, repeat=k)
                else:
                    it = itertools.combinations(pool, k) if run_sym else itertools.permutations(pool, k)
                runs += list(it)
        f = dict(zip(fixed, fa))
        for run in runs:
            forms = []
            for g in G:
                forms.append(tuple(f[g[i]] if i in f else None for i in range(len(toks))))
            out.add((min(forms), tuple(sorted(run)) if run_sym else run))
    return out


def enum(rule, sorts, syms, law):
    by_word = {}
    for si, sig in enumerate(P.PRODUCTIONS[rule].get('ports') or []):
        toks = [K.parse_token(x) for x in sig]
        gens = (syms or [[]] * len(P.PRODUCTIONS[rule]['ports']))[si]
        for fa, run in groups(toks, gens, sorts, law):
            word = tuple(c[0] if c else None for c in fa) + tuple(c[0] for c in run)
            by_word.setdefault(word, set()).add((fa, run))
    return sum(len(v) for v in by_word.values())


t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
rules = sorted(r for r in types if types[r].get('template') and laws[types[r]['template']]['pick']['binds'] == 'ports'
               and P.PRODUCTIONS.get(r, {}).get('ports'))
P.PRODUCTIONS["zz.mix_star"] = {"ports": [["number", "number*"]]}
P.PRODUCTIONS["zz.mix_bounded"] = {"ports": [["word", "word{1,2}"]]}
cases = []
for r in rules:
    ss = sorted({K.parse_token(x)[0] for sig in P.PRODUCTIONS[r]['ports'] for x in sig})
    for ns in itertools.product(range(3), repeat=len(ss)):
        if len(ss) <= 3 or sum(ns) <= 4:
            cases.append((r, dict(zip(ss, ns), zz_other=1)))
cases.append(("frac.cmp_like", {"number": 4}))
bad, n = [], 0
for r, so in cases:
    for law in B.LAWS:
        for sy in (None, SYMS.get(r)):
            try:
                got = B.count(r, so, sy, law)
            except SystemExit as e:
                bad.append([r, so, law, bool(sy), "counter refused: " + str(e)]); continue
            want = enum(r, so, sy, law)
            n += 1
            if got != want:
                bad.append([r, so, law, bool(sy), got, want])
mix = {}
for r, srt in [("zz.mix_star", "number"), ("zz.mix_bounded", "word")]:
    for law in B.LAWS:
        try:
            got = B.count(r, {srt: 3}, None, law)
            bad.append([r, law, "counted", got])
        except SystemExit as e:
            mix.setdefault(r, set()).add(str(e))
print(json.dumps({"rules": len(rules), "comparisons": n, "disagreements": bad,
                  "mixed_signatures_refused": {r: sorted(v) for r, v in mix.items()}}, indent=1))
