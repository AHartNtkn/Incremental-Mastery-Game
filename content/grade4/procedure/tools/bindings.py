"""The binding alternatives at a context (note 69 §4 rules 1, 2 and 4; note 100).

On the pipeline's path through tools/translate.py (candidates and contexts_of), which passes the
published reading "H" (decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed
signatures"). A binding is a port function, counted as a class under the productions' declared port
symmetries (note 100 §2 item 3); productions.py declares none, so the classes are the port functions.
Which ordered reading is published is note 104's, adopted (decision 2026-11-30; §§3-5: (H), every
sort-respecting port function at single-input and bounded ports of an unmixed signature (no two ports
of one sort of which one takes a list), no law stated on a mixed one, and at `*` lists an undecided interim,
distinct lists, while their size bound is researched), so count() and decodes() name no default: their
caller passes the reading. The display at a context is the givens, the route's earlier
products, and each component of either that some step of the problem reads (compile.ts lays a read
component on its own carrier). The accepted bindings are those of the enabled steps of the type on
every method whose steps so far agree with the route (rule 2).

Grade 4's sorts are disjoint, so the legal groups are counted by sort, for each word of sorts a
signature parses (count's docstring); a word two signatures parse differently is refused rather than
guessed. Checked against an enumeration that writes each reading of note 104 §1 as a predicate and
does not read LAWS, with and without symmetries (docs/theory/104-measurements/counter_check.py).
"""
import json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[3] / "procedure"))
import productions as P      # noqa: E402
import construct as K        # noqa: E402

_REF = re.compile(r"(given|step):([^#]+)(?:#(\d+))?")


def sort_of(v):
    """The one sort of P.SORTS a value is in, or None (grade 4's sorts are disjoint)."""
    got = [s for s, f in P.SORTS.items() if f(v)]
    if len(got) > 1:
        raise SystemExit(f"bindings: value {v!r} is in sorts {got}; counting by sort needs disjoint sorts")
    return got[0] if got else None


def carrier(ref, sigs):
    """A step input's carrier, named as the compiler names it: a given (and component), or a product by
    its signature (rule, input carriers, result) and component."""
    m = _REF.fullmatch(ref)
    k = int(m.group(3)) if m.group(3) is not None else None
    return ("g", m.group(2), k) if m.group(1) == "given" else ("p", sigs[m.group(2)], k)


def annotate(q, traces_steps):
    """For one problem: {(trace, step id): {"sorts": {sort: n}, "accept": [(step, inputs), ...], "own":
    [carrier, ...]}} over the steps of each trace (traces_steps: [[step, ...] per trace], the walked
    steps); "own" is the step's own binding, one carrier per input."""
    g = q.get("givens", {})
    sigs_t = []
    for ss in traces_steps:
        sigs = {}
        for s in ss:
            sigs[s["id"]] = (s["rule"], tuple(carrier(x, sigs) for x in s["inputs"]), json.dumps(s["result"], sort_keys=True))
        sigs_t.append(sigs)
    read = {carrier(x, sigs_t[t]) for t, ss in enumerate(traces_steps) for s in ss for x in s["inputs"] if "#" in x}
    have_t = [set(sigs.values()) for sigs in sigs_t]
    by_rule = []
    for t, ss in enumerate(traces_steps):
        d = {}
        for o in ss:
            d.setdefault(o["rule"], []).append((o, sigs_t[t][o["id"]]))
        by_rule.append(d)
    out = {}
    for t, ss in enumerate(traces_steps):
        sigs = sigs_t[t]
        disp, sorts = {}, {}

        def put(k, v):
            if k not in disp:
                so = sort_of(v)
                if so is not None:
                    sorts[so] = sorts.get(so, 0) + 1
            disp[k] = v

        def lay(key, v):
            put(key + (None,), v)
            if isinstance(v, (list, tuple)):
                for i, x in enumerate(v):
                    if key + (i,) in read:
                        put(key + (i,), x)

        for k, v in g.items():
            lay(("g", k), v)
        done = set()
        for s in ss:
            alive = [u for u in range(len(traces_steps)) if done <= have_t[u]]
            own = sigs[s["id"]][1]                 # the step's own binding is accepted, even where its commit repeats one
            acc, seen = [(s, [disp[c] for c in own])], {own}
            for u in alive:
                for o, sg in by_rule[u].get(s["rule"], ()):
                    if sg not in done and sg[1] not in seen and all(c in disp for c in sg[1]):
                        seen.add(sg[1])
                        acc.append((o, [disp[c] for c in sg[1]]))
            out[(t, s["id"])] = {"sorts": dict(sorts), "accept": acc, "own": list(own)}
            done.add(sigs[s["id"]])
            lay(("p", sigs[s["id"]]), s["result"])
    return out


_SIGS = {}


def _sigs(rule):
    """The production's signatures as token lists (sort, refinements, lo, hi)."""
    if rule not in _SIGS:
        _SIGS[rule] = [[K.parse_token(x) for x in sig] for sig in P.PRODUCTIONS[rule].get("ports") or []]
    return _SIGS[rule]


def _falling(n, k):
    out = 1
    for i in range(k):
        out *= n - i
    return out


_COUNT = {}


def _closure(gens, size):
    """Every permutation of range(size) the generators make (the identity included)."""
    ident = tuple(range(size))
    out, todo = {ident}, [ident]
    while todo:
        g = todo.pop()
        for h in gens:
            gh = tuple(g[h[i]] for i in range(size))
            if gh not in out:
                out.add(gh)
                todo.append(gh)
    return out


def _cycles(g):
    seen, out = set(), []
    for i in range(len(g)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j)
                c.append(j)
                j = g[j]
            out.append(c)
    return out


def _partitions(items):
    """Every set partition of a list, as lists of blocks."""
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for part in _partitions(rest):
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]
        yield [[first]] + part


# The ordered readings note 104 §1 names, as (cap on each carrier's uses at single-input ports, the
# most carriers that may take two or more single-input ports, the run may repeat a carrier (a `*`
# port; a bounded port), the most entries a `*` run may take: "sort" the display's carriers of its
# sort, "all" of every sort). No reading is stated on a mixed signature (two ports of one sort, one of
# them taking a list), where the cross-reuse clause (note 104 §1) could arise: count() refuses one,
# until a derivation decides the clause.
LAWS = {
    "H2-1": (2, 1, (False, False), "sort"),
    "H2": (2, None, (False, False), "sort"),
    "H3": (3, None, (False, False), "sort"),
    "H-": (None, None, (False, False), "sort"),
    "H": (None, None, (False, True), "sort"),
    "H*": (None, None, (True, True), "sort"),
    "H_D": (None, None, (True, True), "all"),
}


def mixed(rule):
    """The production's signatures that are mixed: two ports of one sort, one of them taking a list
    (note 104 §1). No reading is stated on one."""
    return [toks for toks in _sigs(rule)
            if any(toks[i][0] == toks[j][0] for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1
                   for j in range(len(toks)) if j != i)]


def _parses(rule, vals):
    """Every way the inputs vals fill a signature's ports (construct.fits' grammar): (tokens, the run of
    input positions each port takes). Inputs past the production's `extras` are no port's."""
    p = P.PRODUCTIONS[rule]
    ex = p.get("extras")

    def one(tok, x):
        srt, ref, _, _ = tok
        return P.SORTS[srt](x) and (ref is None or getattr(P, "REFINE", {})[srt](x) in ref)

    def go(i, toks):
        if not toks:
            if i == len(vals) or (ex is not None and i == ex):
                yield []
            return
        tok, rest = toks[0], toks[1:]
        lo, hi = tok[2], tok[3]
        top = len(vals) - i if hi is None else min(hi, len(vals) - i)
        for n in range(lo, top + 1):
            if not all(one(tok, vals[i + k]) for k in range(n)):
                break
            for tail in go(i + n, rest):
                yield [list(range(i, i + n))] + tail

    for toks in _sigs(rule):
        for runs in go(0, toks):
            yield toks, runs


def decodes(rule, own, vals, law=None):
    """Rule 7(a) under an ordered reading of note 104 §1 (LAWS): is the binding own (one carrier per input,
    in port order; vals their values) a legal ordered group, so that the pick decodes to the step's input
    occurrences? True when some signature parses vals and the binding keeps the reading's caps and
    repeats there: at single-input ports at most cap uses of a carrier and at most `repeaters` carriers
    used twice or more; at a list port no carrier twice unless the reading repeats there; a `*` run no
    longer than the display's carriers of its sort (distinct carriers on the display cannot exceed it).
    None on a mixed signature, where no reading is stated."""
    if law is None:
        raise SystemExit("bindings: decodes needs the reading (note 104 publishes it; no default)")
    cap, repeaters, (rep_star, rep_bounded), _ = LAWS[law]
    for toks, runs in _parses(rule, vals):
        if toks in mixed(rule):
            return None
        single = [own[r[0]] for tk, r in zip(toks, runs) if tk[3] == 1 and r]
        uses = {c: single.count(c) for c in single}
        if cap is not None and any(n > cap for n in uses.values()):
            continue
        if repeaters is not None and sum(1 for n in uses.values() if n > 1) > repeaters:
            continue
        ok = True
        for tk, r in zip(toks, runs):
            if tk[3] == 1:
                continue
            run = [own[i] for i in r]
            if len(set(run)) < len(run) and not (rep_star if tk[3] is None else rep_bounded):
                ok = False
        if ok:
            return True
    return False


def count(rule, sorts, syms=None, law=None):
    """How many legal groups of display carriers the production has under an ordered reading of note
    104 §1 (LAWS; the published one is passed by the caller), with sorts[s] carriers of each sort s on the
    display, counted as classes under the declared port symmetries (syms: one list of generators per
    signature, construct.port_symmetries; None counts ordered groups).

    A single-input-port permutation group is counted by Burnside's lemma: a group fixed by g has one
    carrier per cycle of g. A cycle's carrier fills all its ports, so the cycles of each sort are
    assigned carriers by the set partitions of the cycles (a block per carrier; under a cap a block
    fills at most cap ports, and under "H2-1" at most one block fills two or more). No reading is stated
    on a mixed signature (two ports of one sort, one of them taking a list; note 104 §1), so count
    refuses one, and the run's carriers are independent of every other port's on a signature it counts.
    A symmetric run counts its k-subsets, or k-multisets where it repeats."""
    if law is None:
        raise SystemExit("bindings: count needs the reading (note 104 publishes it; no default)")
    if law not in LAWS:
        raise SystemExit(f"bindings: law {law!r} is not one of {sorted(LAWS)}")
    cap, repeaters, (rep_star, rep_bounded), reach = LAWS[law]
    key = (rule, tuple(sorted(sorts.items())), json.dumps(syms), law)
    if key in _COUNT:
        return _COUNT[key]
    words = {}                                 # word of sorts -> (variadic positions, classes, generators)
    sigs = _sigs(rule)
    for si, toks in enumerate(sigs):
        gens = (syms or [[]] * len(sigs))[si]
        run_sym = "run" in gens
        G = _closure([tuple(g) for g in gens if g != "run"], len(toks))
        var = [i for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1]
        if toks in mixed(rule):
            raise SystemExit(f"bindings: {rule} has a mixed signature (two ports of one sort, one of them taking a list); "
                             "whether one carrier may be at both (the cross-reuse clause) is undecided, and no reading "
                             "is stated there (note 104 §1)")
        if len(var) > 1:
            raise SystemExit(f"bindings: {rule} has a signature with two variadic ports; the count by sort is not written for it")
        fixed_at = [i for i in range(len(toks)) if i not in var]
        if any(toks[i][2] != 1 or toks[i][3] != 1 for i in fixed_at):
            raise SystemExit(f"bindings: {rule} has an optional port; the count by sort is not written for it")
        rs = toks[var[0]][0] if var else None
        nr = sorts.get(rs, 0) if var else 0
        # per g: the ways to fill the single-input ports fixed by g
        per_g = []
        for g in G:
            by_sort = {}
            for c in _cycles(g):
                if c[0] in fixed_at:
                    by_sort.setdefault(toks[c[0]][0], []).append(len(c))
            ways = 1
            for srt, lens_ in by_sort.items():
                n = sorts.get(srt, 0)
                w_s = 0
                for part in _partitions(lens_):
                    if cap is not None and any(sum(b) > cap for b in part):
                        continue
                    if repeaters is not None and sum(1 for b in part if sum(b) > 1) > repeaters:
                        continue
                    w_s += _falling(n, len(part))
                ways *= w_s
            per_g.append(ways)
        lens = [0]
        repeat = False
        if var:
            lo, hi = toks[var[0]][2], toks[var[0]][3]
            repeat = rep_star if hi is None else rep_bounded
            if hi is not None:
                top = hi
            elif repeat:
                top = nr if reach == "sort" else sum(sorts.values())
            else:
                top = nr
            lens = range(lo, top + 1)
        for k in lens:
            word, at = [], None
            for i, tk in enumerate(toks):
                if i in var:
                    at = (len(word), len(word) + k)
                    word += [tk[0]] * k
                else:
                    word.append(tk[0])
            w = tuple(word)

            def run(avail):
                if not var:
                    return 1
                if repeat:
                    return math.comb(avail + k - 1, k) if run_sym else avail ** k
                return math.comb(avail, k) if run_sym else _falling(avail, k)
            s = sum(ways * run(nr) for ways in per_g)
            if s % len(G):
                raise SystemExit(f"bindings: {rule}'s Burnside sum {s} is not a multiple of |G| = {len(G)}")
            g_count = s // len(G)
            if w in words and words[w][2] != gens:
                raise SystemExit(f"bindings: {rule} parses {w} under two signatures with different symmetries; the classes need a union")
            if w in words and words[w][0] != at:
                raise SystemExit(f"bindings: {rule} parses {w} with two different variadic runs; the count needs inclusion-exclusion there")
            # same word, same run, same symmetries: one run's groups contain the other's
            words[w] = (at, max(g_count, words[w][1]) if w in words else g_count, gens)
    total = sum(x[1] for x in words.values())
    _COUNT[key] = total
    return total
