"""The binding alternatives at a context (note 69 §4 rules 1, 2 and 4; note 100).

Not on the pipeline's path: what a binding is under grade 4's `ports` law waits on note 102 (note 100
§2 items 3 and 4). The counter below implements reading (O), an ordered group of 1 to PICK_LIMIT
display carriers, each filling the next input occurrence, a carrier allowed more than once; the wiring
into translate.candidates is kept beside the project's patches (grade4/translate-bindings.patch). It is
legal when construct.fits accepts its values under productions.PORTS. The display at a context is the
givens, the route's earlier products, and each component of either that some step of the problem reads
(compile.ts lays a read component on its own carrier). The accepted bindings are those of the enabled
steps of the type on every method whose steps so far agree with the route (rule 2).

Grade 4's sorts are disjoint, so the legal groups are counted by sort: each signature is an automaton on
sorts, and the groups of each length are counted by dynamic programming over the union of the
signatures, weighted by how many display carriers have each sort.
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[3] / "procedure"))
import productions as P      # noqa: E402
import construct as K        # noqa: E402

# reading (O) needs a limit; reviews 3 and 4 of note 100 found none with a source outside the traces
PICK_LIMIT = 12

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


_NFA = {}


def _nfa(rule):
    """The signatures of a production as positions (signature, token, count) with their tokens."""
    if rule not in _NFA:
        _NFA[rule] = [[K.parse_token(x) for x in sig] for sig in P.PRODUCTIONS[rule].get("ports") or []]
    return _NFA[rule]


def _close(states, sigs):
    out, todo = set(states), list(states)
    while todo:
        si, ti, c = todo.pop()
        if ti < len(sigs[si]) and c >= sigs[si][ti][2]:
            n = (si, ti + 1, 0)
            if n not in out:
                out.add(n)
                todo.append(n)
    return frozenset(out)


def _step(states, sort, sigs):
    out = set()
    for si, ti, c in states:
        if ti < len(sigs[si]):
            srt, _, lo, hi = sigs[si][ti]
            if srt == sort and (hi is None or c < hi):
                out.add((si, ti, min(c + 1, lo) if hi is None else c + 1))
    return _close(out, sigs)


_COUNT = {}


def count(rule, sorts, limit=PICK_LIMIT):
    """How many ordered groups of 1 to `limit` display carriers fit one of the production's signatures,
    with sorts[s] carriers of each sort s on the display."""
    key = (rule, tuple(sorted(sorts.items())), limit)
    if key in _COUNT:
        return _COUNT[key]
    sigs = _nfa(rule)
    start = _close({(si, 0, 0) for si in range(len(sigs))}, sigs)
    layer, total = {start: 1}, 0
    for _ in range(limit):
        nxt = {}
        for st, w in layer.items():
            for srt, n in sorts.items():
                to = _step(st, srt, sigs)
                if to:
                    nxt[to] = nxt.get(to, 0) + w * n
        total += sum(w for st, w in nxt.items() if any(ti == len(sigs[si]) for si, ti, _ in st))
        layer = nxt
        if not layer:
            break
    _COUNT[key] = total
    return total
