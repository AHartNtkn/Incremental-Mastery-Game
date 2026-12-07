"""Menus at inference sites (note 54 C1-C3, note 57; note 15 §7.12 item 3,
§7.15 item 13).

    python3 content/euclid-book1/procedure/tools/menus.py [problem ids]

For each step of a trace that applies a taught production (an inference, a
recognition of the figure, or a construction cited as a tool; not a base
gesture, a figure-case decision or a supposition), find the menu: the
productions of the family's declared palette that have a binding on what
is accessible at that point and conclude a statement of the same kind as
the step, whatever their role (note 57 R1). Where the menu holds a rival,
the step gets `pick: {goal, menu}`, its goal "any" where the step concludes one
statement (note 149 R1).

Kinds. A fact's kind is its relation with the types of its terms
(`P.fact_kind`). The step's goal is the set of kinds of the facts of its
result that later steps of the same scope use (all of them for the last
step). A card concludes a statement of the same kind when one of its
results has every goal kind.

Bindings. A production is tried on every input signature it declares
(`ports` in productions.py, note 57 R3): points, drawn objects and facts
accessible at the step. A point may fill several positions; the production
decides. A triangle's vertices and a parallel's extra points are supplied
as the step builder supplies them. A monotone `fact*` port gets every
accessible fact. A production's results are its run, its listed results
(`options`) or its construction's facts. A palette production with no
declared ports, or none of these, makes the menu incomplete (R2). What is
accessible only grows within a scope, so a production found at one site is
on the menu at every later site of the scope with the same goal. A
production is excluded from a menu only by trying every tuple. Tuples are
tried lazily (see `search`): a run that fails before reading an input
settles every tuple that agrees on what it read, which is exact. When a
production's search, over all its signatures, passes LIMIT runs without a
binding, the menu is marked incomplete (note 54 C3).
"""
import itertools
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trace import P  # noqa: E402

LIMIT = 1_000_000
CTX = {}

fact_kind, kinds_of = P.fact_kind, P.kinds_of


def value_type(v):
    if P.is_point(v):
        return "pt"
    if isinstance(v, dict) and not v.get("facts"):
        return "obj"
    if P.is_fact(v) or (isinstance(v, list) and v and P.is_fact(v[0])):
        return "fact"
    return None


PATH = {}   # id(step) -> its scope path: the ids of the suppositions it lies in and its own, "s5/s3" (book1-translate review 4, R4-1)


def walk(steps, givens, res=None, args=None, fig=None, scope=0, path=""):
    """Yield (step, input values, scope id) through a trace, scopes included. Records each step's scope
    path in PATH: step ids repeat inside suppositions, so the path is the step's key."""
    res = {} if res is None else res
    for st in steps:
        PATH[id(st)] = path + st["id"]
        vals = []
        for ref in st["inputs"]:
            ref, _, comp = str(ref).partition("#")
            kind, _, name = ref.partition(":")
            v = {"given": lambda: givens[name], "step": lambda: res[name],
                 "arg": lambda: args[int(name)], "fig": lambda: fig[name]}[kind]()
            if comp:
                v = P.component(v, comp)
            vals.append(v)
        if st.get("kind") == "suppose":
            CTX[id(st)] = (st["figure"], [st["supposed"]] + vals)
            yield from walk(st["expansion"], givens, {}, [st["supposed"]] + vals, st["figure"], scope=id(st),
                            path=path + st["id"] + "/")
        # the supposition itself is a step of its own scope: it reads its
        # carried inputs there and states its result there (trace review 4 M3)
        yield st, vals, scope
        res[st["id"]] = st["result"]


def try_rule(rule, vals, points):
    """The results of `rule` on vals (a list; empty when it gives none)."""
    prod = P.PRODUCTIONS[rule]
    if "triangles" in prod and len(vals) == prod["triangles"][0]:
        tris = prod["triangles"][1](vals)
        vals = list(vals) + [points[c] for tr in tris for c in tr]
    if "extras" in prod:
        vals = WithExtras(vals[:prod["extras"]], points)
    if "run" in prod:
        return [prod["run"](vals)]
    if "options" in prod:
        return list(prod["options"](vals))
    if rule in P.WANT:
        _, facts = P.WANT[rule](vals, P.new_names(rule))
        return [{"facts": facts}]
    raise Unsearchable(rule)


class WithExtras(list):
    """A production's inputs whose extra points (P.extra_names) are supplied
    only when the production first reads past its own inputs, so that its
    checks of those inputs run first (and settle holes early)."""
    def __init__(self, prefix, points):
        super().__init__(prefix)
        self.points, self.k, self.done = points, len(prefix), False

    def _fill(self):
        if not self.done:
            self.done = True
            for n in P.extra_names(list.__getitem__(self, slice(0, self.k)), self.k):
                list.append(self, self.points[n])

    def __len__(self):
        self._fill()
        return list.__len__(self)

    def __getitem__(self, i):
        if isinstance(i, slice):
            if not (i.stop is not None and 0 <= i.stop <= self.k and (i.start or 0) >= 0):
                self._fill()
        elif i < 0 or i >= self.k:
            self._fill()
        return list.__getitem__(self, i)

    def __iter__(self):
        for i in range(self.k):
            yield list.__getitem__(self, i)
        self._fill()
        for i in range(self.k, list.__len__(self)):
            yield list.__getitem__(self, i)


class Faulted(BaseException):
    """A production failed other than by refusing (an AssertionError)."""


class Unsearchable(BaseException):
    """A production the search cannot evaluate (note 57 R2)."""


def signatures(rule, npts):
    """The declared input signatures, with counted points expanded."""
    sigs = []
    prod = P.PRODUCTIONS[rule]
    for sig in prod["ports"]:
        if "triangles" in prod:
            # the triangles' vertices are read off the facts (try_rule)
            sig = sig[:prod["triangles"][0]]
        alts = [[]]
        for tok in sig:
            if tok.startswith("pt{"):
                lo, hi = tok[3:-1].split(",")
                hi = npts if hi == "None" else min(int(hi), npts)
                alts = [x + ["pt"] * n for x in alts for n in range(int(lo), hi + 1)]
            else:
                alts = [x + [tok] for x in alts]
        sigs += alts
    return sigs


class NeedPoint(BaseException):
    """Raised when a production reads an input position not yet bound."""


def _need(self, *_a, **_k):
    raise NeedPoint(self.i)


class Hole(dict):
    """An unbound point position. Reading anything of it, or comparing it, raises
    NeedPoint, so a production run on a partial tuple either reads only bound
    positions (and then behaves as it would on every completion) or names the
    position it needs next."""
    def __init__(self, i):
        super().__init__()
        self.i = i
    __getitem__ = __contains__ = __iter__ = __len__ = get = keys = items = values = _need
    __eq__ = __ne__ = __hash__ = __bool__ = _need


class FactHole(list):
    """An unbound fact position, as Hole."""
    def __init__(self, i):
        super().__init__()
        self.i = i
    __getitem__ = __contains__ = __iter__ = __len__ = __reversed__ = index = count = _need
    __eq__ = __ne__ = __lt__ = __le__ = __gt__ = __ge__ = __hash__ = __bool__ = _need


class _RefusingLog(list):
    """The search's reading log: a reading within the margin refuses the run
    when it is read, before the run reads another hole. The run would be
    refused after it anyway (the check below), whatever fills the holes it has
    not read yet, so the subtree is settled by that one run, as for any
    refusal. Without this, a figure read within the margin early (a corner
    nearly on a line) was refused only after every later input was branched
    on (c.I45 on a 24-point figure: 200 000 runs, 40 s, menu incomplete)."""
    def append(self, x):
        list.append(self, x)
        if P.within_margin(x[1]):
            raise AssertionError("a reading within the margin")


def search(rule, sig, a, goal, budget, split=None):
    """Is there a tuple on which `rule` has a result with every kind in goal?
    Returns (True, used) when found, (False, used) when every tuple was
    tried, and (None, used) when the budget ran out first.

    Points and facts are bound lazily: the production is run with holes in
    those positions, and a position is branched on only when the run reads it.
    A run that fails or returns before reading a hole has the same outcome for
    every way of filling the holes, so the subtree is settled by that one run.
    This is exact: a hole raises a BaseException, which no production catches,
    on every read and every comparison. A `fact*` port is filled with every
    accessible fact (the production is monotone in it).

    split = (j, n): only the tuples whose first fact from a["fact"][n:] (the
    facts added since an exhaustive search of a["fact"][:n] found nothing) is
    at fact position j: the positions before j take the old facts, j the new
    ones, the rest any. Over every fact position these are exactly the tuples
    that search did not try."""
    pts = sorted(a["pt"].values(), key=lambda p: p["pt"])
    used = [0]
    share = P.SHARE.get(rule, ())
    if callable(share):
        share = share(len(sig))

    def run(tup):
        used[0] += 1
        if used[0] > budget:
            raise TimeoutError
        try:
            # a rival is held to what the trace's own step is held to: no
            # reading within the margin, no exact incidence without a datum
            # (note 62 G2, note 64 J6, note 61 F2)
            if P.READING.get("known") is not None:
                P.READING["log"] = _RefusingLog()
            rs = try_rule(rule, tup, a["pt"])
            if P.READING.get("log") and any(P.within_margin(d) for _, d, _ in P.READING["log"]):
                return False
            # goal: the kinds a result must have, or a test of the result itself (note 149's negative commit)
            return any(goal(r) if callable(goal) else goal <= kinds_of(r) for r in rs)
        except NeedPoint as e:
            i = e.args[0]
            if sig[i] == "pt":
                # a point already bound in a role that may not share with
                # this one is refused after the run (P.distinct): skip it
                taken = {tup[k]["pt"] for k in range(len(sig)) if k != i and sig[k] == "pt"
                         and not isinstance(tup[k], Hole) and not any(i in g and k in g for g in share)}
                cands = [c for c in pts if c["pt"] not in taken]
                # the names the check that read the hole accepts (productions._name_of): exact
                allowed = getattr(e, "allowed", None)
                if allowed is not None:
                    cands = [c for c in cands if c["pt"] in allowed]
            else:
                fs = a["fact"]
                if split is not None:
                    j, n = split
                    fs = fs[n:] if i == j else fs[:n] if i < j else fs
                cands = [f for f in fs if P.port_ok(sig[i], f)]
            for c in cands:
                t2 = list(tup)
                t2[i] = c
                if run(t2):
                    return True
            return False
        except AssertionError:
            return False         # the production refuses this binding
        except Exception as e:
            # not a refusal: a fault in the production, which the search
            # cannot read as "no binding" (note 57 R2; trace review 4 M2)
            raise Faulted(f"{rule}: {type(e).__name__}: {e}") from e

    # a drawn object's port may be refined by its kind (productions.REFINE)
    obj_pos = [i for i, t in enumerate(sig) if t.split(":")[0] == "obj"]
    kinds = [None if ":" not in sig[i] else sig[i].split(":")[1].split("|") for i in obj_pos]
    pools = [[o for o in a["obj"] if k is None or P.REFINE["obj"](o) in k] for k in kinds]
    try:
        for os_ in itertools.product(*pools):
            tup = []
            for i, t in enumerate(sig):
                if i in obj_pos:
                    tup.append(os_[obj_pos.index(i)])
                elif t == "fact*":
                    tup.extend(a["fact"])
                elif t.startswith("fact"):
                    tup.append(FactHole(i))
                else:
                    tup.append(Hole(i))
            if "fact*" in sig and not a["fact"]:
                continue
            if run(tup):
                return True, used[0]
    except TimeoutError:
        return None, used[0]
    return False, used[0]


FAULTS = {}


def menus_for_trace(steps, givens, palette, read_last):
    """Compute the pick of every taught step. read_last: the positions of the
    facts of the last step's result that the family's check reads (note 58)."""
    flat = list(walk(steps, givens))
    old = dict(P.READING)
    try:
        return _menus_for_trace(flat, steps, givens, palette, read_last)
    finally:
        P.READING.update(old)


def _menus_for_trace(flat, steps, givens, palette, read_last):
    P.READING.update(scale=P.figure_scale(givens), log=None, known=None)
    m = {k: tuple(v["at"]) for k, v in givens.items() if P.is_point(v)}
    lines = P.given_lines(givens)
    used = {}                    # (scope, step id) -> the components later steps of the scope read
    for st, _, scope in flat:
        for ref in st["inputs"]:
            ref, _, comp = str(ref).partition("#")
            if ref.startswith("step:"):
                # "#k" reads the k-th fact; "#X" reads a made point, which is no fact; the whole
                # result read (no component) reads every fact
                used.setdefault((scope, ref[5:]), set()).add(int(comp) if comp.isdigit() else "pt" if comp else None)
    last = {}
    for st, _, scope in flat:
        last[scope] = st
    acc = {}
    known = {}                   # (rule, scope, goal) -> True once a binding is found
    refused = {}                 # (rule, scope, goal, signature) -> (figure, facts) of a search that found none
    n_inc = 0
    for st, vals, scope in flat:
        a = acc.get(scope)
        if a is None:
            a = acc[scope] = {"pt": {}, "obj": [], "fact": []}
            src = givens.items() if scope == 0 else list(CTX[scope][0].items()) + [(None, v) for v in CTX[scope][1]]
            for _, v in src:
                t = value_type(v)
                if t == "pt":
                    a["pt"][v["pt"]] = {k: v[k] for k in ("pt", "at")}
                elif t == "obj":
                    a["obj"].append(v)
                a["fact"].extend(f for f in P.facts_of(v) if f not in a["fact"])
        rule = st["rule"]
        st.pop("pick", None)
        # the figure as the trace stands before the step (the outer figure only:
        # a supposition's figure is not read, note 51)
        P.READING.update(log=None, known=(dict(m), lines) if scope == 0 else None)
        taught = (rule not in P.BASE and st.get("kind") not in ("decision", "suppose")
                  and P.PRODUCTIONS[rule]["role"] in ("infer", "recognize", "execute"))
        if taught:
            r = st["result"]
            fs = P.facts_of(r)
            u = set(read_last) if st is last[scope] and scope == 0 else used.get((scope, st["id"]), {None})
            read = {k for k in u if isinstance(k, int) and k < len(fs)}
            # only made points read: no fact of the result is used later, and the step is
            # chosen for the whole of what it makes
            goal = kinds_of(r) if None in u or not read else frozenset(fact_kind(fs[k]) for k in read)
            menu, incomplete = {rule}, False
            for other in sorted(palette - {rule}):
                prod = P.PRODUCTIONS[other]
                if "ports" not in prod:
                    incomplete = True
                    continue
                if prod["concludes"] is not None and not goal <= prod["concludes"]:
                    continue
                rel = P.RELATION.get(other)
                if rel is not None and not all(k.split(":", 1)[0] in rel for k in goal):
                    continue
                if known.get((other, scope, goal)):
                    menu.add(other)
                    continue
                verdict = False
                try:
                    # one search per production: its signatures share the LIMIT runs (a production
                    # with a counted port has a signature per count, up to the figure's points)
                    left = LIMIT
                    state = (scope, len(a["pt"]), len(a["obj"]), repr(P.READING["known"]))
                    for k, sig in enumerate(signatures(other, len(a["pt"]))):
                        # an exhaustive search that found nothing on the same figure (points,
                        # objects, known lines) and fewer facts: only tuples with a new fact are
                        # untried (search's split; a `fact*` port reads every fact, so it is redone)
                        prev = refused.get((other, scope, goal, k))
                        n = len(a["fact"])
                        if prev is not None and prev[0] == state and "fact*" not in sig:
                            ok, ran = (False, 0) if prev[1] == n else (None, 0)
                            if prev[1] != n:
                                ok = False
                                for j in [i for i, t in enumerate(sig) if t.startswith("fact")]:
                                    got, r_ = search(other, sig, a, goal, left - ran, (j, prev[1]))
                                    ran += r_
                                    if got is not False:
                                        ok = got
                                        break
                        else:
                            ok, ran = search(other, sig, a, goal, left)
                        left -= ran
                        if ok is False:
                            refused[(other, scope, goal, k)] = (state, n)
                        if ok:
                            verdict = True
                            break
                        if ok is None or left <= 0:
                            verdict = None
                            break
                except (Unsearchable, Faulted) as e:
                    if isinstance(e, Faulted):
                        FAULTS[str(e).split(":")[0]] = str(e)
                    verdict = None
                if verdict:
                    known[(other, scope, goal)] = True
                    menu.add(other)
                elif verdict is None:
                    incomplete = True
            if len(menu) >= 2 or incomplete:
                # the key's goal is which of the card's conclusions the step uses, where one application
                # concludes several kinds (I.4's side, angles, triangle; P 7.15 item 14), one key per kind used;
                # a card concluding one kind, or a construction (its facts are one specification of the figure it
                # makes, whichever a later step reads), concludes
                # it whatever the magnitudes, so one condition covers every kind (note 149 R1)
                # a later step reading the whole result uses every kind it concludes (one key per kind,
                # note 149 R1); only a construction, or a step read for the points it makes, is chosen whole
                whole = (not read and None not in u) or P.PRODUCTIONS[rule]["role"] == "execute"
                st["pick"] = {"goal": "any" if whole or len(kinds_of(r)) == 1 else "+".join(sorted(goal)),
                              "menu": sorted(menu)}
                if incomplete:
                    st["pick"]["complete"] = False
                    n_inc += 1
        P.READING.update(log=None, known=None)
        r = st["result"]
        if scope == 0 and st.get("kind") != "suppose":
            for p in P.result_points(r):
                m[p["pt"]] = tuple(p["at"])
            for L in P.step_lines(rule, [x for x in (vals or []) if x is not None], r):
                P.add_line(lines, L)
        if P.result_points(r):
            for p in P.result_points(r):
                a["pt"][p["pt"]] = {k: p[k] for k in ("pt", "at")}
        elif value_type(r) == "obj":
            a["obj"].append(r)
        a["fact"].extend(f for f in P.facts_of(r) if f not in a["fact"])
    return n_inc


def bindings_at(steps, givens, target, cards, goal):
    """On a stored solution, which of `cards` have a binding at step `target` (the step dict itself) whose
    result meets `goal`: a set of conclusion kinds, or a test of the result. The state is what is
    accessible there, read as `menus_for_trace` reads it; a search that runs out of its budget or meets a
    production it cannot run counts as no binding found, and is listed apart. Returns (found, unsettled)."""
    flat = list(walk(steps, givens))
    old = dict(P.READING)
    try:
        P.READING.update(scale=P.figure_scale(givens), log=None, known=None)
        m = {k: tuple(v["at"]) for k, v in givens.items() if P.is_point(v)}
        lines = P.given_lines(givens)
        acc = {}
        for st, vals, scope in flat:
            a = acc.get(scope)
            if a is None:
                a = acc[scope] = {"pt": {}, "obj": [], "fact": []}
                src = givens.items() if scope == 0 else list(CTX[scope][0].items()) + [(None, v) for v in CTX[scope][1]]
                for _, v in src:
                    t = value_type(v)
                    if t == "pt":
                        a["pt"][v["pt"]] = {k: v[k] for k in ("pt", "at")}
                    elif t == "obj":
                        a["obj"].append(v)
                    a["fact"].extend(f for f in P.facts_of(v) if f not in a["fact"])
            if st is target:
                P.READING.update(log=None, known=(dict(m), lines) if scope == 0 else None)
                found, unsettled = [], []
                for card in cards:
                    if P.PRODUCTIONS[card].get("gesture") in GESTURE_BINDINGS:
                        rs = GESTURE_BINDINGS[P.PRODUCTIONS[card]["gesture"]](a, target.get("result"))
                        (found if any(goal(r) if callable(goal) else goal <= kinds_of(r) for r in rs) else []).append(card)
                        continue
                    if "ports" not in P.PRODUCTIONS[card]:
                        unsettled.append(card)
                        continue
                    left, verdict = LIMIT, False
                    try:
                        for sig in signatures(card, len(a["pt"])):
                            ok, ran = search(card, sig, a, goal, left)
                            left -= ran
                            if ok:
                                verdict = True
                                break
                            if ok is None or left <= 0:
                                verdict = None
                                break
                    except (Unsearchable, Faulted):
                        verdict = None
                    if verdict:
                        found.append(card)
                    elif verdict is None:
                        unsettled.append(card)
                return found, unsettled
            r = st["result"]
            if scope == 0 and st.get("kind") != "suppose":
                for p_ in P.result_points(r):
                    m[p_["pt"]] = tuple(p_["at"])
                for L in P.step_lines(st["rule"], [x for x in (vals or []) if x is not None], r):
                    P.add_line(lines, L)
            for p_ in P.result_points(r):
                a["pt"][p_["pt"]] = {k: p_[k] for k in ("pt", "at")}
            if not P.result_points(r) and value_type(r) == "obj":
                a["obj"].append(r)
            a["fact"].extend(f for f in P.facts_of(r) if f not in a["fact"])
        raise ValueError("the step is not on the solution")
    finally:
        P.READING.update(old)


def _geom(o, m):
    """A drawn object as geometry, or None when one of its points is not accessible."""
    try:
        return P._obj_pts(o, m)
    except (KeyError, ValueError):
        return None


def _meetings(g1, g2):
    """The places where two drawn objects meet (each a ("seg"|"ray", a, b) or ("circle", c, r))."""
    out = []
    if g1[0] == "circle" and g2[0] != "circle":
        g1, g2 = g2, g1
    if g1[0] != "circle" and g2[0] != "circle":
        a, b, c, d = g1[1], g1[2], g2[1], g2[2]
        u, w = P.sub(b, a), P.sub(d, c)
        den = P.cross(u, w)
        if abs(den) > P.EPS:
            k = P.cross(P.sub(c, a), w) / den
            out.append((a[0] + k * u[0], a[1] + k * u[1]))
    elif g2[0] == "circle" and g1[0] != "circle":
        a, b, (cx, cy), r = g1[1], g1[2], g2[1], g2[2]
        u = P.sub(b, a)
        f = P.sub(a, (cx, cy))
        A, B, C = P.dot(u, u), 2 * P.dot(f, u), P.dot(f, f) - r * r
        disc = B * B - 4 * A * C
        if disc > P.EPS:
            for sg in (1, -1):
                k = (-B + sg * disc ** 0.5) / (2 * A)
                out.append((a[0] + k * u[0], a[1] + k * u[1]))
    else:
        (x1, y1), r1, (x2, y2), r2 = g1[1], g1[2], g2[1], g2[2]
        d = P.dist((x1, y1), (x2, y2))
        if P.EPS < d < r1 + r2 - P.EPS and d > abs(r1 - r2) + P.EPS:
            l = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
            h = max(r1 * r1 - l * l, 0) ** 0.5
            mx, my = x1 + l * (x2 - x1) / d, y1 + l * (y2 - y1) / d
            out += [(mx + h * (y2 - y1) / d, my - h * (x2 - x1) / d), (mx - h * (y2 - y1) / d, my + h * (x2 - x1) / d)]
    return [p for p in out if P._on(g1, p) and P._on(g2, p)]


def _mark_bindings(a, taken=None):
    """Every point g.mark can make where it is made: each place where two accessible drawn objects meet that
    no named point holds (a mark never makes a point where one already is). The binding is the pair of
    objects and the meeting (note 147 §4: which meeting it marks)."""
    m = {k: tuple(v["at"]) for k, v in a["pt"].items()}
    gs = [(o, _geom(o, m)) for o in a["obj"]]
    gs = [(o, g) for o, g in gs if g is not None]
    out = []
    for (o1, g1), (o2, g2) in itertools.combinations(gs, 2):
        for at in _meetings(g1, g2):
            if P.place_of(at, m) is None:
                out.append({"pt": "?", "at": list(at), "on": [o1, o2]})
    return out


def _point_bindings(a, taken=None):
    """Every point g.point can take where it is taken, up to what it brings about: a point on each accessible
    drawn object other than the one taken on, and a point on none. Where on its object the point falls is
    not a binding: a method that takes any point of the object chooses the object, not the place, and a
    place it restricts is a part of the figure the trace draws or names (a straight line produced, an arc).
    So a point taken on the one object a method can use, with no free point to take instead, chooses
    nothing; otherwise taking it elsewhere brings about a point the method cannot use."""
    m = {k: tuple(v["at"]) for k, v in a["pt"].items()}
    own = [json.dumps(o, sort_keys=True) for o in ((taken or {}).get("on") or [])]
    out = []
    if own:
        # a point on none of the drawn objects: apart from every named point and every object
        far = max((abs(c) for p_ in m.values() for c in p_), default=1.0) * 3 + 1
        out.append({"pt": "?", "at": [far * 0.731, far * 0.419]})
    for o in a["obj"]:
        if json.dumps(o, sort_keys=True) in own:
            continue
        g = _geom(o, m)
        if g is None:
            continue
        for k in (0.37, 0.61, 1.43):
            if g[0] == "circle":
                at = (g[1][0] + g[2] * math.cos(k * 4.1), g[1][1] + g[2] * math.sin(k * 4.1))
            else:
                at = (g[1][0] + k * (g[2][0] - g[1][0]), g[1][1] + k * (g[2][1] - g[1][1]))
            if P._on(g, at) and P.place_of(at, m) is None:
                out.append({"pt": "?", "at": list(at), "on": [o]})
                break
    return out


# the gestures whose result is checked, not run: their bindings are enumerated on the figure (round-6 review F4)
GESTURE_BINDINGS = {"mark": _mark_bindings, "point": _point_bindings}


def palette_of(fam):
    mask = set(fam["palette"]["mask"])
    return {r for r, p in P.PRODUCTIONS.items() if r not in P.BASE and r not in mask
            and p["role"] in ("infer", "recognize", "execute") and not r.startswith("rec.")}


def main(ids=None):
    proc = HERE.parent
    fams = {f["id"]: f for f in json.loads((proc / "families.json").read_text())}
    for f in sorted((proc / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if (ids and q["id"] not in ids) or q["id"].startswith("anchor."):
            continue
        palette = palette_of(fams[q["family"]])
        fam = fams[q["family"]]
        inc = sum(menus_for_trace(t["steps"], q["givens"], palette,
                                  P.read_by_check(fam, q["params"], t["steps"][-1]["result"], q["givens"], t["steps"]))
                  for t in q["traces"])
        f.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        n = sum(1 for t in q["traces"] for st, _, _ in walk(t["steps"], q["givens"]) if "pick" in st)
        print(f"{q['id']}: {n} picks{', %d with an incomplete menu' % inc if inc else ''}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
