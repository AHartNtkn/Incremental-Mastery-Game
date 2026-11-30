"""The binding alternatives at a context (note 69 §4 rules 1, 2 and 4; note 100).

Not on the pipeline's path until note 100 passes review. A binding is a port function, counted as a
class under the productions' declared port symmetries (note 100 §2 item 3; construct.port_symmetries).
Which ordered reading is published is what note 104 proposes (in review; §§3-5: (H), every
sort-respecting port function at single-input and bounded ports with no carrier shared between a
single-input and a multi-input port, and at `*` lists an undecided interim, distinct lists, while their
size bound is researched), so count() names no default: its caller passes
the reading. The wiring into translate.candidates is kept beside the project's patches
(grade4/translate-bindings.patch). The display at a context is the givens, the route's earlier
products, and each component of either that some step of the problem reads (compile.ts lays a read
component on its own carrier). The accepted bindings are those of the enabled steps of the type on
every method whose steps so far agree with the route (rule 2).

Grade 4's sorts are disjoint, so the legal groups are counted by sort, for each word of sorts a
signature parses (count's docstring); a word two signatures parse differently is refused rather than
guessed. Checked against enumeration, with and without symmetries, under every reading in LAWS
(docs/theory/104-measurements/counter_check.py).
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
    """For one problem: {(trace, step id): {"sorts": {sort: n}, "accept": [step, ...]}} over the steps of
    each trace (traces_steps: [[step, ...] per trace], the walked steps)."""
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
            out[(t, s["id"])] = {"sorts": dict(sorts), "accept": acc}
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
# sort, "all" of every sort). In every reading no carrier is shared between a single-input and a
# multi-input port: the cross-reuse clause (note 104 §1) is in none of them, and count() refuses a
# signature where it could arise (a single-input and a multi-input port of one sort).
LAWS = {
    "H2-1": (2, 1, (False, False), "sort"),
    "H2": (2, None, (False, False), "sort"),
    "H3": (3, None, (False, False), "sort"),
    "H-": (None, None, (False, False), "sort"),
    "H": (None, None, (False, True), "sort"),
    "H*": (None, None, (True, True), "sort"),
    "H_D": (None, None, (True, True), "all"),
}


def count(rule, sorts, syms=None, law=None):
    """How many legal groups of display carriers the production has under an ordered reading of note
    100 §2 item 4 (LAWS; the published one is note 104's, passed by the caller), with sorts[s] carriers of each sort s on the
    display, counted as classes under the declared port symmetries (syms: one list of generators per
    signature, construct.port_symmetries; None counts ordered groups).

    A single-input-port permutation group is counted by Burnside's lemma: a group fixed by g has one
    carrier per cycle of g. A cycle's carrier fills all its ports, so the cycles of each sort are
    assigned carriers by the set partitions of the cycles (a block per carrier; under a cap a block
    fills at most cap ports, and under "H2-1" at most one block fills two or more), and the blocks of
    the run's sort would be the carriers the run may not use (count refuses such a signature, so on
    every signature it counts there are none). A symmetric run counts its k-subsets, or k-multisets
    where it repeats."""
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
        if len(var) > 1:
            raise SystemExit(f"bindings: {rule} has a signature with two variadic ports; the count by sort is not written for it")
        fixed_at = [i for i in range(len(toks)) if i not in var]
        if var and any(toks[i][0] == toks[var[0]][0] for i in fixed_at):
            raise SystemExit(f"bindings: {rule} has a single-input and a multi-input port of one sort; whether the run may "
                             "take a single-input port's carrier (the cross-reuse clause) is undecided (note 104 §1)")
        if any(toks[i][2] != 1 or toks[i][3] != 1 for i in fixed_at):
            raise SystemExit(f"bindings: {rule} has an optional port; the count by sort is not written for it")
        rs = toks[var[0]][0] if var else None
        nr = sorts.get(rs, 0) if var else 0
        # per g: {d: ways to fill the single-input ports fixed by g using d distinct carriers of the run's sort}
        per_g = []
        for g in G:
            by_sort = {}
            for c in _cycles(g):
                if c[0] in fixed_at:
                    by_sort.setdefault(toks[c[0]][0], []).append(len(c))
            ways = {0: 1}
            for srt, lens_ in by_sort.items():
                n = sorts.get(srt, 0)
                w_s = {}
                for part in _partitions(lens_):
                    if cap is not None and any(sum(b) > cap for b in part):
                        continue
                    if repeaters is not None and sum(1 for b in part if sum(b) > 1) > repeaters:
                        continue
                    k = len(part)
                    dd = k if srt == rs else 0
                    w_s[dd] = w_s.get(dd, 0) + _falling(n, k)
                new = {}
                for x, a in ways.items():
                    for y, b in w_s.items():
                        new[x + y] = new.get(x + y, 0) + a * b
                ways = new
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
            s = sum(cnt * run(nr - d) for ways in per_g for d, cnt in ways.items())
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
