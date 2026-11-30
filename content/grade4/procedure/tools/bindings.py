"""The binding alternatives at a context (note 69 §4 rules 1, 2 and 4; note 100).

Not on the pipeline's path until note 100 round 4 passes review. A binding is a port function (note 100
§2 item 3), and the pick law is (H) (§2 item 4): an ordered group, one display carrier per input
occurrence, a carrier allowed at several ports and several times within a bounded port, but at most
once within an unbounded `<sort>*` port; so a `*` port takes at most as many carriers as the display
has of its sort, and no length limit is needed. The wiring into translate.candidates is kept beside the project's patches
(grade4/translate-bindings.patch). A group is legal when it parses under one of the production's
signatures (productions.PORTS) with distinct carriers in the variadic run. The display at a context is
the givens, the route's earlier products, and each component of either that some step of the problem
reads (compile.ts lays a read component on its own carrier). The accepted bindings are those of the
enabled steps of the type on every method whose steps so far agree with the route (rule 2).

Grade 4's sorts are disjoint, so the legal groups are counted by sort: for each word of sorts a
signature parses, the groups are the fixed ports' carriers times the ordered selections of carriers
for the variadic run (distinct in a `*` port, with repetition in a bounded one). A word that two signatures parse with different variadic runs would
need inclusion-exclusion; the counter refuses it rather than guess.
"""
import json, pathlib, re, sys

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


def count(rule, sorts):
    """How many ordered groups of display carriers are legal for the production under (H), with
    sorts[s] carriers of each sort s on the display."""
    key = (rule, tuple(sorted(sorts.items())))
    if key in _COUNT:
        return _COUNT[key]
    words = {}                                 # word of sorts -> (variadic positions, groups)
    for toks in _sigs(rule):
        var = [i for i, t in enumerate(toks) if t[3] is None or t[3] > 1]
        if len(var) > 1:
            raise SystemExit(f"bindings: {rule} has a signature with two variadic ports; (H)'s count by sort is not written for it")
        fixed = [t for i, t in enumerate(toks) if i not in var]
        if any(t[2] != 1 or t[3] != 1 for t in fixed):
            raise SystemExit(f"bindings: {rule} has an optional port; (H)'s count by sort is not written for it")
        base = 1
        for t in fixed:
            base *= sorts.get(t[0], 0)
        lens = [None]
        if var:
            srt, _, lo, hi = toks[var[0]]
            n = sorts.get(srt, 0)
            lens = range(lo, (n if hi is None else hi) + 1)
        for k in lens:
            word, at = [], None
            for i, t in enumerate(toks):
                if i in var:
                    at = (len(word), len(word) + k)
                    word += [t[0]] * k
                else:
                    word.append(t[0])
            w = tuple(word)
            if not var:
                g = base
            elif toks[var[0]][3] is None:      # an unbounded port: distinct carriers
                g = base * _falling(sorts.get(toks[var[0]][0], 0), k)
            else:                              # a bounded port: repetition allowed, finite by its bound
                g = base * sorts.get(toks[var[0]][0], 0) ** k
            if w in words and words[w][0] != at:
                raise SystemExit(f"bindings: {rule} parses {w} with two different variadic runs; (H)'s count needs inclusion-exclusion there")
            # same word, same run: one run's groups contain the other's (repetition allowed contains distinct)
            words[w] = (at, max(g, words[w][1]) if w in words else g)
    total = sum(g for _, g in words.values())
    _COUNT[key] = total
    return total

