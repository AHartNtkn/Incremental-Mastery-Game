"""Book I's published reading of an ordered `ports` pick (note 69 §4 rules 1 and 4; note 104 §1), for
the item compiler (interfaces/scripts/package_items.ts reads LAWS[translate.PORTS_LAW]), for gate B
(interfaces/scripts/check_bindings.ts reads annotate, count, decodes and mixed) and for the evidence's m
(tools/translate.py legal_bindings counts by count()).

Book I's convention (TRANSLATE.md §1, "Selecting an operand group"): a click appends a carrier to the
group, in order, a carrier may be appended more than once, and "every ordered tuple of visible carriers
of the ports' sorts is a legal binding". In note 104 §1's terms that is the reading with no cap on a
carrier's uses at single-input ports, no bound on how many carriers repeat, repeats allowed in a `*` run
and in a bounded run, and a `*` run reaching the display's carriers of its sort: (None, None, (True,
True), "sort"), the tuple grade 4's tools/bindings.py names "H*". Because a carrier may be appended any
number of times, the convention also says what a mixed signature (two ports of one sort, one taking a
list) takes: one carrier may fill both. Decision 2026-12-01 "Book I's ports pick is ordered, read as
TRANSLATE.md §1's every ordered tuple".

A legal group is a word over the display's carriers that some signature parses; it is counted once
however many signatures or parses take it. Book I's sorts overlap (a point made with facts is a point
and a fact), so the count is made over the list of every display carrier's sorts (count's docstring),
the form interfaces/src/engine/bindings.ts countFree reproduces. The display at a commit is the
compiler's: the givens, each component of a given or product that some step of the problem reads (on
its own carrier), and the products of the route's earlier steps in the commit's scope; a supposition's
scope starts from its figure and its arguments (tools/menus.py walk).
"""
import collections
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[3] / "procedure"))
sys.path.insert(0, str(HERE))
from trace import P          # noqa: E402  (the one productions instance tools/menus.py runs)
import construct as K        # noqa: E402
import menus as M            # noqa: E402

LAWS = {"H*": (None, None, (True, True), "sort")}

_SIGS, _EXTRAS = {}, {}


def _sigs(rule):
    """The production's declared signatures as token lists (sort, refinements, lo, hi): the port table
    the compiler reads (construct.port_table); a production with none has none."""
    if not _SIGS:
        for k, v in K.port_table(P, require_all=False)["productions"].items():
            _SIGS[k] = [[K.parse_token(x) for x in sig] for sig in v["ports"]]
            _EXTRAS[k] = v.get("extras")
    return _SIGS.get(rule, [])


def mixed(rule):
    """The production's signatures that are mixed: two ports of one sort, one of them taking a list
    (note 104 §1). Book I's convention reads them (the module docstring); gate B, whose session code
    states no reading on one, leaves them out."""
    return [toks for toks in _sigs(rule)
            if any(toks[i][0] == toks[j][0] for i, tk in enumerate(toks) if tk[3] is None or tk[3] > 1
                   for j in range(len(toks)) if j != i)]


def sorted_(v):
    """A value's sorts with its refinement at each: [[sort, refinement or None], ...] (the compiler's
    Sorted)."""
    return [[s, P.REFINE[s](v) if s in P.REFINE else None] for s, f in P.SORTS.items() if f(v)]


def _fits(tok, x):
    """Does a carrier with the sorts x fit the port tok: in the port's sort, with a listed refinement."""
    srt, ref, _, _ = tok
    return any(s == srt and (ref is None or (r is not None and r in ref)) for s, r in x)


def _parses(rule, vals):
    """Every way the inputs vals fill a signature's ports: (tokens, the run of input positions each
    port takes). Inputs past the production's `extras` are the step builder's, no port's (a triangle's
    vertices, a parallel's extra points: construct.port_table)."""
    xs = [sorted_(v) for v in vals]
    _sigs(rule)
    ex = _EXTRAS.get(rule)

    def go(i, toks):
        if not toks:
            if i == len(vals) or (ex is not None and i == ex):
                yield []
            return
        tok, rest = toks[0], toks[1:]
        lo, hi = tok[2], tok[3]
        top = len(vals) - i if hi is None else min(hi, len(vals) - i)
        for n in range(lo, top + 1):
            if not all(_fits(tok, xs[i + k]) for k in range(n)):
                break
            for tail in go(i + n, rest):
                yield [list(range(i, i + n))] + tail

    for toks in _sigs(rule):
        for runs in go(0, toks):
            yield toks, runs


def decodes(rule, own, vals, law=None, display=None):
    """Rule 7(a) under the reading `law` (LAWS): is the binding own (one carrier per input, in port order;
    vals their values) a legal ordered group? True when some signature parses vals within the reading's
    caps and repeats, a repeating `*` run no longer than the reading's reach on the display (display:
    sorted_ of each display carrier; count's bound; without it the reach is not read)."""
    if law is None:
        raise SystemExit("bindings: decodes needs the reading (translate.PORTS_LAW)")
    cap, repeaters, (rep_star, rep_bounded), _ = LAWS[law]
    for toks, runs in _parses(rule, vals):
        single = [own[r[0]] for tk, r in zip(toks, runs) if tk[3] == 1 and r]
        uses = {c: single.count(c) for c in single}
        if cap is not None and any(n > cap for n in uses.values()):
            continue
        if repeaters is not None and sum(1 for n in uses.values() if n > 1) > repeaters:
            continue
        def reach(tk):
            if display is None:
                return len(own)
            return sum(1 for x in display if any(s == tk[0] for s, _ in x)) if LAWS[law][3] == "sort" else len(display)

        if all(tk[3] == 1 or len(set(own[i] for i in r)) == len(r)
               or ((rep_star and len(r) <= reach(tk)) if tk[3] is None else rep_bounded)
               for tk, r in zip(toks, runs)):
            return True
    return False


_COUNT = {}


def count(rule, sorts, syms=None, law=None):
    """How many legal groups of display carriers the production has under the reading `law`, with
    `sorts` the list of every display carrier's sorts (sorted_ of its value, one entry per carrier).

    Under a reading with no caps and repeats everywhere ("H*"), whether a word of carriers is a legal
    group depends only on each position's carrier's sorts, so the legal groups are the words of the
    signatures' automaton, each port a run of lo to hi positions (a `*` run up to the display's
    carriers of its sort, the reading's reach) of carriers that fit it. The words are counted exactly,
    each once however many signatures or parses take it, by the subset construction run over classes of
    carriers that fit the same ports, length by length up to the longest a signature takes; the empty
    group is no pick. This is interfaces/src/engine/bindings.ts countFree, which gate B runs on the same
    list. Declared port symmetries are none in Book I (syms is not read). A reading with caps needs the
    carriers' identities, and no count is written for it: refused."""
    if law is None:
        raise SystemExit("bindings: count needs the reading (translate.PORTS_LAW)")
    cap, repeaters, (rep_star, rep_bounded), reach = LAWS[law]
    if cap is not None or repeaters is not None or not (rep_star and rep_bounded):
        raise SystemExit(f"bindings: {law} has caps or unrepeated runs; Book I's carriers overlap in sort, "
                         "and no count by sort is written for such a reading")
    key = (rule, law, json.dumps(sorted(collections.Counter(json.dumps(x) for x in sorts).items())))
    if key in _COUNT:
        return _COUNT[key]
    toks = _sigs(rule)

    def top(tk):
        if tk[3] is not None:
            return tk[3]
        return sum(1 for x in sorts if any(s == tk[0] for s, _ in x)) if reach == "sort" else len(sorts)

    def close(states):
        out, q = set(states), list(states)
        while q:
            a, b, c = q.pop()
            tk = toks[a][b] if b < len(toks[a]) else None
            if tk is not None and c >= tk[2] and (a, b + 1, 0) not in out:
                out.add((a, b + 1, 0))
                q.append((a, b + 1, 0))
        return frozenset(out)

    # each token's reach, read once (it depends on the display only)
    tops = [[top(tk) for tk in sig] for sig in toks]

    classes = collections.Counter()
    rep = {}
    for x in sorts:
        f = tuple(tuple(_fits(tk, x) for tk in sig) for sig in toks)
        classes[f] += 1
        rep[f] = x

    def step(st, f):
        nxt = set()
        for a, b, c in st:
            if b < len(toks[a]) and c + 1 <= tops[a][b] and f[a][b]:
                nxt.add((a, b, c + 1))
        return close(nxt)

    longest = max([sum(t) for t in tops] or [0])
    layer = {close({(a, 0, 0) for a in range(len(toks))}): 1}
    out = 0
    for _ in range(longest):
        if not layer:
            break
        nxt = collections.Counter()
        for st, n in layer.items():
            for f, m in classes.items():
                to = step(st, f)
                if to:
                    nxt[to] += n * m
        out += sum(n for st, n in nxt.items() if any(b == len(toks[a]) for a, b, _ in st))
        layer = nxt
    _COUNT[key] = out
    return out


def displays(q):
    """For each trace of problem q, the walked commits in tools/menus.py walk's order, each with the
    display before it: [[(step, scope, [(carrier key, value), ...]), ...] per trace]. A carrier key is
    ("g", name, k) for a given (k its component, None the whole), ("p", signature, k) for a product (its
    signature the scope, rule, input carriers and result, as the compiler names one), ("a", scope, i, k)
    and ("f", scope, name, k) for a supposition's argument and figure item. A component is laid when
    some step of the problem reads it (§7.18 rules 7a, 10), with tools/menus.py walk's value for it."""
    def walk(steps, path, out, read):
        sigs = {}

        def car(ref):
            ref, _, comp = str(ref).partition("#")
            kind, _, name = ref.partition(":")
            k = (int(comp) if comp.isdigit() else comp) if comp else None
            return {"given": lambda: ("g", name, k), "step": lambda: ("p", sigs[name], k),
                    "arg": lambda: ("a", path, int(name), k), "fig": lambda: ("f", path, name, k)}[kind]()

        for st in steps:
            ins = tuple(car(r) for r in st["inputs"])
            for c in ins:
                if c[-1] is not None:
                    read.add(c)
            if st.get("kind") == "suppose":
                walk(st["expansion"], path + st["id"] + "/", out, read)
            sigs[st["id"]] = (path, st["rule"] if st.get("kind") != "suppose" else "suppose", ins,
                              json.dumps(st["result"], sort_keys=True))
            out.append((st, path, sigs[st["id"]], ins))

    read, walked = set(), []
    for t in q["traces"]:
        out = []
        walk(t["steps"], "", out, read)
        walked.append(out)

    def lay(disp, key, v):
        disp[key + (None,)] = v
        for i, f in enumerate(P.facts_of(v) if not isinstance(v, (int, float, str)) else []):
            if key + (i,) in read:
                disp[key + (i,)] = f
        # the points of a construction that makes several, each its own component
        for p in (P.result_points(v) if isinstance(v, dict) and "points" in v else []):
            if key + (p["pt"],) in read:
                disp[key + (p["pt"],)] = p

    res = []
    for t, out in zip(q["traces"], walked):
        scopes, rows = {}, []
        for st, path, sig, _ in out:
            if path not in scopes:
                d = scopes[path] = {}
                if path == "":
                    for k, v in q["givens"].items():
                        lay(d, ("g", k), v)
                else:
                    sup = _find(t["steps"], path)
                    for k, v in sup["figure"].items():
                        lay(d, ("f", path, k), v)
                    for i, v in enumerate([sup["supposed"]] + _args(t["steps"], q["givens"], sup)):
                        lay(d, ("a", path, i), v)
            rows.append((st, path, list(scopes[path].items())))
            lay(scopes[path], ("p", sig), st["result"])
        res.append(rows)
    return res


def _find(steps, path):
    """The supposition step whose scope is path ("s3/" or "s3/s2/")."""
    ids = path.rstrip("/").split("/")
    st = None
    for i in ids:
        st = next(s for s in steps if s["id"] == i)
        steps = st.get("expansion", [])
    return st


def _args(steps, givens, sup):
    """The values a supposition carries in (its inputs), as tools/menus.py walk reads them."""
    for st, vals, _ in M.walk(steps, givens):
        if st is sup:
            return list(vals)
    raise SystemExit("bindings: supposition not on its trace's walk")


def annotate(q, traces_steps):
    """For one problem, gate B's form: {(trace, step id): {"sorts": [sorted_ of each display carrier],
    "accept": [(step, its inputs' values)], "own": [carrier key per input]}} over each trace's top-level
    steps (the commits the compiler compiles; traces_steps is [[step, ...] per trace], read only for
    them). "accept" holds the step's own binding, the one gate B decodes."""
    out = {}
    for t, rows in enumerate(displays(q)):
        top = {s["id"] for s in traces_steps[t]}
        flat = {M.PATH[id(st)]: vals for st, vals, _ in M.walk(q["traces"][t]["steps"], q["givens"])}
        for st, path, disp in rows:
            if path or st["id"] not in top or st.get("kind") == "suppose":
                continue
            own = []
            for r in st["inputs"]:
                ref, _, comp = str(r).partition("#")
                own.append(ref + ("#" + comp if comp else ""))
            out[(t, st["id"])] = {"sorts": [sorted_(v) for _, v in disp],
                                  "accept": [(st, flat[st["id"]])], "own": own}
    return out
