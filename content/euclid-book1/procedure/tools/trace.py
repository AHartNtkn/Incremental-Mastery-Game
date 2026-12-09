"""The step builder for Book I's worked solutions (P step 2).

Copied in pattern from content/grade4/procedure/tools/teacher.py (Ref,
Trace.step): a step's result is computed by running its production on its
inputs, or checked by it, so a solver can never state a result its rule
does not give. Every completed trace is therefore already step-checked.
A second, independent guard here: every fact a step states must also be
true in the figure's coordinates (`numeric`), which catches a wrongly
written rule but proves nothing on its own.
"""
import importlib.util
import contextlib
import math
import re
import pathlib

_spec = importlib.util.spec_from_file_location(
    "productions", pathlib.Path(__file__).resolve().parents[1] / "productions.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)


class Ref:
    """A result a later step can work on. A proposition cited as a whole (PROOFS) hands back its conclusions
    as `parts`, each the step inside its proof that concluded it, so a later step works on the conclusion it
    uses; a construction's ref is the step that marked its point."""
    def __init__(self, ref, value, parts=None):
        self.ref, self.value, self.parts = ref, value, parts

    def __getitem__(self, k):
        if self.parts is not None and str(k).isdigit():
            return self.parts[int(k)]
        assert self.ref and "#" not in self.ref, self.ref
        return Ref(f"{self.ref}#{k}", self.value[k])


# A proposition's proof, by its production's name: fn(t, inputs, result) writes the proof's steps on the
# trace's figure and returns one ref per fact of `result`, in its order (tools/props.py registers them).
# A step that cites the proposition is then the proposition used as a whole: one step, its proof written
# beneath it (P step 2), as a call named by the proposition.
PROOFS = {}


def proof(*rules):
    def deco(fn):
        for r in rules:
            PROOFS[r] = fn
        return fn
    return deco

    def __repr__(self):
        return f"{self.ref}={self.value}"


def _names(v):
    """The point names a value speaks of: a point by its name, an object or a fact by the letters of its terms (a
    fact's kind, "par", "line", "=", names no point)."""
    out = set()
    if isinstance(v, dict):
        if "pt" in v:
            return {v["pt"]}
        for x in v.values():
            out |= _names(x)
    elif isinstance(v, list):
        for k, x in enumerate(v):
            if k == 0 and isinstance(x, str) and (x in ("=", ">", "<") or (len(x) > 1 and x.isalpha() and x.islower())):
                continue
            out |= _names(x)
    elif isinstance(v, str):
        out |= set(v.split(":", 1)[1] if re.match(r"^[A-Za-z]:", v) else v) - {"R"}
    return out


def _replace(cur, new):
    """Give a dict or list new contents, keeping the object."""
    if isinstance(cur, dict):
        cur.clear()
        cur.update(new)
    else:
        cur[:] = new


def book_order(rule):
    """Where a proposition stands in Book I: I.26.asa and c.I22 by their numbers; the lemmas after I.48."""
    m = re.match(r"^(?:c\.)?I\.?(\d+)", rule)
    if m:
        return int(m.group(1))
    if rule.startswith("lem."):
        return 49
    raise ValueError(f"{rule} is not a proposition")


def _ref_of(i, rule):
    """The ref a step records for an input: a cited proposition's several conclusions are never worked on
    together, so a step names the one it uses (pick)."""
    if i.ref is None:
        if i.parts is not None and len(i.parts) == 1:
            return i.parts[0].ref
        raise ValueError(f"{rule}: an input is a proposition's {len(i.parts or [])} conclusions together; pick the one it uses")
    return i.ref


# The names a new point may take: the capitals (not R, the right angle), then the small letters, then the Greek
# small letters. Every tool that names a point it constructs takes names from here through `fresh`.
NAMES = [c for c in "ABCDEFGHIJKLMNOPQSTUVWXYZ"] + [c for c in "abcdefghijklmnopqrstuvwxyz"] + \
    [c for c in "αβγδεζηθικλμνξοπρστυφχψω"]


def fresh(t, k=1, avoid=(), prefer=""):
    """k names no point of the trace, no name a cited proof reserved, and nothing in `avoid` uses, the names in
    `prefer` first, as a list."""
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(avoid) | \
        set(getattr(t, "givens", ()) or ())
    order = list(prefer) + [c for c in NAMES if c not in prefer]
    out = [c for c in order if c not in used][:k]
    assert len(out) == k, "no names left"
    return out


def _fact_inputs(rule, vals):
    """The positions of the inputs that the production `rule` takes in a fact's port, by its declared ports."""
    prod = P.PRODUCTIONS[rule]
    for sig in prod["ports"]:
        toks = P.expand(sig, vals, prod.get("extras"))
        if toks is not None and all(P.port_ok(k, x) for k, x in zip(toks, vals)):
            return {i for i, k in enumerate(toks) if k.startswith("fact")}
    raise ValueError(f"{rule}: its inputs fit none of its ports")


def pt(name, x, y):
    return {"pt": name, "at": [round(x, 9), round(y, 9)]}


class Trace:
    def __init__(self, givens, scope=False):
        self.givens = givens
        self.steps = []
        self.coords = {k: tuple(v["at"]) for k, v in givens.items() if P.is_point(v)}
        ks = sorted(self.coords)
        for i, x in enumerate(ks):
            for y in ks[:i]:
                # given points at one place: the family gives the place one
                # name (note 60 E2; trace review 6 M3), so a draw that puts
                # two there is outside the box, by reading (a) (note 65 K1)
                if P.same_place(self.coords[x], self.coords[y]):
                    raise P.OutsideBox(f"the given points {y} and {x} are at one place")
        self.calls, self.open = [], []   # every proposition cited as a whole, and those open now (innermost last)
        self.scope = scope    # inside a supposition (note 51): no numeric guard
        # the points the statement puts on one straight line, stated as given
        # facts in the order they lie (note 61 F2; trace review 9 S6)
        # what the trace is given: never its goal, which it must conclude
        given = {k: v for k, v in givens.items() if k != "goal"}
        if not scope:
            have = {"".join(sorted(v[1])) for v in given.values() if P.is_fact(v) and v[0] == "line"}
            for x in P.BOX.get("lines") or []:
                if all(c in self.coords for c in x) and len(set(x)) == len(x) and "".join(sorted(x)) not in have:
                    givens[f"l{len(have) + 1}"] = given[f"l{len(have) + 1}"] = ["line", P.order_on_line(x, self.coords)]
                    have.add("".join(sorted(x)))
        self.lines = P.given_lines(given)
        # the declared relations and the parallels held, read with the
        # readings (note 83 R2)
        self.relations = [] if scope else P.relations_at(given, P.BOX.get("family"))
        self.pars = [x for v in given.values() for x in P.pars_of(v)]
        if not scope:
            P.box_check(given)
        self.scale = P.figure_scale(givens)
        self.points = {k: self.g(k) for k in self.coords}   # name -> the ref that put it there
        self.segs = {v["seg"]: self.g(k) for k, v in givens.items() if isinstance(v, dict) and "seg" in v}
        # the straight lines drawn so far: (kind, a, b, the ref that drew it)
        self.objs = [("seg", v["seg"][0], v["seg"][1], self.g(k)) for k, v in givens.items()
                     if isinstance(v, dict) and "seg" in v]

    def drawn(self, a, b):
        """Whether the segment ab lies within the straight lines drawn so far. A drawn straight line xy covers it only
        where ab is xy or the trace knows a, b, x, y to lie on one straight line, never because the figure's numbers
        put a and b on it (a point is on a line only by a datum, a construction or a proof, note 61 F1-F2)."""
        objs = [o[:3] for o in self.objs
                if {a, b} == {o[1], o[2]} or any({a, b, o[1], o[2]} <= set(L) for L in self.lines)]
        return P._covered(self.coords, objs, a, b)

    def on_drawn(self, a, b, at):
        """A drawn straight line of the line ab that the place `at` lies on, or None."""
        m = self.coords
        for kind, x, y, ref in self.objs:
            if not (P.collinear(m[a], m[b], m[x]) and P.collinear(m[a], m[b], m[y])):
                continue
            if kind == "seg" and P.between(m[x], at, m[y]):
                return ref
            if kind == "ray" and (P.on_ray(at, m[x], m[y]) or P.same_place(at, m[x])):
                return ref
        return None

    def g(self, name):
        return Ref(f"{'fig' if self.scope else 'given'}:{name}", self.givens[name])

    def suppose(self, supposed, figure, carried, reason, argue):
        """A supposition (note 51): `figure` is the supposed figure's points,
        `carried` the outside facts the argument uses; `argue(sub, sup, args)`
        writes the argument in the sub-trace and must end in a contradiction."""
        sub = Trace(figure, scope=True)
        # an argument inside a proof is part of that proof: it cites only what comes before it, one step each
        sub.within = self._proof_within()
        sup = Ref("arg:0", supposed)
        args = [Ref(f"arg:{k + 1}", c.value) for k, c in enumerate(carried)]
        argue(sub, sup, args)
        assert P.PRODUCTIONS[sub.steps[-1]["rule"]].get("contradiction"), "a supposition ends in a contradiction"
        sid = f"s{len(self.steps) + 1}"
        result = ["not", supposed]
        st = {"id": sid, "rule": "suppose", "kind": "suppose", "inputs": [_ref_of(c, "suppose") for c in carried],
              "supposed": supposed, "figure": figure, "expansion": sub.steps, "calls": sub.calls,
              "result": result, "reason": reason}
        if self.open:
            st["in"] = list(self.open)
        self.steps.append(st)
        return Ref(f"step:{sid}", result)

    def step(self, rule, inputs, reason, result=None, decision=None, out=None, side=None, free=None):
        if rule in P.CASES:
            # a statement whose cases are separate skills: the case its inputs satisfy is the step's rule
            fits = []
            for r in P.CASES[rule]:
                try:
                    P.PRODUCTIONS[r]["run"]([i.value for i in inputs])
                    fits.append(r)
                except (AssertionError, ValueError, KeyError, IndexError, TypeError):
                    pass
            if len(fits) != 1:
                raise ValueError(f"{rule}: its inputs fit {len(fits)} of its cases {P.CASES[rule]}")
            rule = fits[0]
        prod = P.PRODUCTIONS[rule]
        if "triangles" in prod and len(inputs) == prod["triangles"][0]:
            # a proposition about a triangle: its vertices follow the facts
            tris = prod["triangles"][1]([i.value for i in inputs])
            inputs = list(inputs) + [self.points[c] for tr in tris for c in tr]
        if "extras" in prod:
            # the points the parallels are written with (P.extra_names)
            k = prod["extras"]
            inputs = list(inputs[:k]) + [self.points[n] for n in P.extra_names([i.value for i in inputs[:k]], k)]
        vals = [i.value for i in inputs]
        # a straight line a proposition proves (I.14) is known to a step that
        # cites it as an input, and to no other: the step reads it, so it
        # depends on it (note 61 F2)
        known = self.lines
        cited = [set(f[1]) for v in vals for f in (P.facts_of(v) if P.is_fact(v) or isinstance(v, list) else [])
                 if P.is_fact(f) and f[0] == "line"]
        if cited:
            known = [set(L) for L in self.lines]
            for L in cited:
                P.add_line(known, L)
        # the readings the production makes are held to the margin (note 62
        # G2); a supposition's figure is not drawn to scale (note 51)
        P.READING.update(scale=self.scale, log=None if self.scope else [],
                         known=None if self.scope else (dict(self.coords), known),
                         relations=self.relations, pars=list(self.pars))
        try:
            result = self._run(rule, prod, vals, result, out, side)
        finally:
            log, P.READING["log"], P.READING["known"] = P.READING["log"], None, None
            P.READING["relations"] = P.READING["pars"] = None
        # a reading within the margin is the method's failure: the box is
        # never cut for it (note 64 J6)
        near = [f"{k} {d:.3f}°" for k, d, at in (log or []) if P.within_margin(d)]
        if near:
            raise ValueError(f"{rule}: reads {near[0]} from its boundary, within the margin" + (f" {[x for x in log if P.within_margin(x[1])][0][2]}" if __import__("os").environ.get("DBG") else ""))
        if rule.startswith("case.") and self._proof_within() is None:
            raise ValueError(f"{rule}: which case the figure is in is read only inside a proposition's proof")
        if rule in PROOFS and (decision is None or rule.startswith("case.")):
            ref = self._cite(rule, inputs, result, reason)
            if ref is not None:
                return ref
            ref = self._record(rule, inputs, vals, result, reason, decision, free)
            self.steps[-1]["cites"] = rule
            return ref
        return self._record(rule, inputs, vals, result, reason, decision, free)

    @contextlib.contextmanager
    def use(self, name, reason, inputs=None, keeps=()):
        """A step that uses another skill as a whole, written by the solution: the steps written inside the
        `with` are that skill's solution on these inputs, beneath the one step (P step 2). `name` names the
        skill the same way wherever it is used (a lemma's name in tools/lemmas/), so the steps of every use
        are one skill's solutions. Given its `inputs`, the solution is written on the lemma's own figure, as a
        cited proposition's proof is (`_cite`): what it constructs ends with it, except the points named in
        `keeps`, which the lemma constructs for the solution that uses it."""
        cid = len(self.calls)
        self.calls.append({"id": cid, "name": name, "parent": self.open[-1] if self.open else None, "reason": reason})
        self.open.append(cid)
        saved = self._enter_figure(list(inputs), None, keeps) if inputs is not None else None
        ok = False
        try:
            yield cid
            ok = True
        finally:
            self.open.pop()
            if saved is not None:
                self._leave_figure(saved, None, ok)

    def _proof_within(self):
        """The proposition whose proof is being written here, if any."""
        return next((self.calls[c]["name"] for c in reversed(self.open) if self.calls[c]["name"] in PROOFS),
                    getattr(self, "within", None))

    def _cite(self, rule, inputs, result, reason):
        """The proposition `rule` used as a whole: a call whose steps are its proof on these inputs. What the
        proof concludes must be what the proposition states of them, fact by fact. Inside a proof only an
        earlier proposition is cited, so no proof assumes what it proves (P "No circular solutions")."""
        outer = self._proof_within()
        if outer is not None:
            if not book_order(rule) < book_order(outer):
                raise ValueError(f"the proof of {outer} cites {rule}, which does not come before it")
            # inside a proof, a cited proposition is one step: its own proof is written beneath its citations
            # in solutions, once a level, so a solution's trace holds each proof it cites and nothing deeper.
            # The production states the result and the figure checks it; the cited proof is checked wherever a
            # solution cites it, and so on down Book I's order
            return None
        cid = len(self.calls)
        self.calls.append({"id": cid, "name": rule, "parent": self.open[-1] if self.open else None,
                           "reason": reason})
        self.open.append(cid)
        saved = self._enter_figure(inputs, result, rule=rule)
        ok = False
        try:
            refs = PROOFS[rule](self, list(inputs), result)
            ok = True
        finally:
            self.open.pop()
            self._leave_figure(saved, result, ok)
        self.pars += P.pars_of(result)
        # the steps whose conclusions the call hands back to the figure that cites it
        self.calls[cid]["gives"] = [r.ref for r in (refs if isinstance(refs, (list, tuple)) else [refs])
                                    if isinstance(r, Ref) and r.ref]
        proved = [set(f[1]) for f in P.facts_of(result) if P.is_fact(f) and f[0] == "line"]
        for L in P.step_lines(rule, [i.value for i in inputs], result):
            if L not in proved:
                P.add_line(self.lines, L)
        facts = P.facts_of(result)
        if P.is_point(result):
            # a construction: its point is marked inside the proof, and its facts follow it
            pref = self.points[result["pt"]]
            refs = list(refs)
            assert len(refs) == len(facts), f"{rule}: the proof gives {len(refs)} of the {len(facts)} facts"
            for r, f in zip(refs, facts):
                assert r.value == f, f"{rule}: the proof concludes {r.value}, the construction states {f}"
            return Ref(pref.ref, result, parts=refs)
        if isinstance(result, dict) and isinstance(result.get("points"), dict):
            refs = list(refs)
            assert len(refs) == len(facts), f"{rule}: the proof gives {len(refs)} of the {len(facts)} facts"
            for r, f in zip(refs, facts):
                assert r.value == f, f"{rule}: the proof concludes {r.value}, the construction states {f}"
            return Ref(None, result, parts=refs)
        refs = list(refs)
        if not facts:
            assert len(refs) == 1 and refs[0].value == result, f"{rule}: the proof does not conclude {result}"
            return refs[0]
        assert len(refs) == len(facts), f"{rule}: the proof gives {len(refs)} of the {len(facts)} conclusions"
        for r, f in zip(refs, facts):
            assert r.value == f, f"{rule}: the proof concludes {r.value} where the proposition states {f}"
        if len(refs) == 1:
            return refs[0]
        return Ref(None, result, parts=refs)

    # ---- a cited proposition's figure
    #
    # A proof is written on the proposition's own figure: the points its inputs name, the straight lines drawn
    # between them and what is known of them. What the proof constructs on the way (its points, its lines, the
    # names it gives them) belongs to that figure and is gone when the proof ends, as Euclid's proof of I.5
    # leaves no F and G in the rider that cites it; only a construction's result is kept. The steps stay where
    # they are, beneath the citing step, each call's points named within its own figure.

    def _enter_figure(self, inputs, result, keeps=(), rule=None):
        saved = (dict(self.coords), dict(self.points), dict(self.segs), list(self.objs),
                 [set(L) for L in self.lines], list(self.pars))
        # no recognition made in the citing figure is known in this one (solve.ray_side's readings)
        self.__dict__.setdefault("_rays_stack", []).append(self.__dict__.get("rays", {}))
        self.__dict__["rays"] = {}
        names = set()
        read_as_facts = _fact_inputs(rule, [i.value for i in inputs]) if rule is not None else set()

        # the points the inputs name: a point input by its name (not the lines it was marked on, nor what its
        # construction states, which belong to the figure it was made in), a fact or an object by the letters of
        # its terms; a fact's kind ("par", "line", "=") names no point. A point that a cited proposition takes in a
        # fact's port stands for the fact its construction states (productions.port_ok): it names that fact's
        # points too
        def walk(v, as_fact=False):
            if isinstance(v, dict):
                if "pt" in v:
                    names.add(v["pt"])
                    if as_fact:
                        walk(v.get("facts", []))
                    return
                for x in v.values():
                    walk(x)
            elif isinstance(v, list):
                for k, x in enumerate(v):
                    if k == 0 and isinstance(x, str) and (x in ("=", ">", "<") or (len(x) > 1 and x.isalpha() and x.islower())):
                        continue
                    walk(x)
            elif isinstance(v, str):
                body = v.split(":", 1)[1] if re.match(r"^[A-Za-z]:", v) else v
                names.update(c for c in body if c in self.coords)
        for k, i in enumerate(inputs):
            walk(i.value, k in read_as_facts)
        keep = {k for k in names if k in self.coords}
        # changed in place: a helper that holds t.coords or t.points sees the figure it is working in
        _replace(self.coords, {k: v for k, v in self.coords.items() if k in keep})
        _replace(self.points, {k: v for k, v in self.points.items() if k in keep})
        _replace(self.objs, [o for o in self.objs if o[1] in keep and o[2] in keep])
        _replace(self.segs, {k: v for k, v in self.segs.items() if all(c in keep for c in k)})
        _replace(self.lines, [set(L) & keep for L in self.lines if len(set(L) & keep) >= 2])
        _replace(self.pars, [x for x in self.pars if all(c in keep for c in "".join(x[1:]))])
        # a straight line a proposition proved (I.14), among the inputs, is known in the proof's figure, as the
        # citing step knows it
        for i in inputs:
            v = i.value
            for f in (P.facts_of(v) if (P.is_fact(v) or isinstance(v, list)) else []):
                if P.is_fact(f) and f[0] == "line" and all(c in self.coords for c in f[1]):
                    P.add_line(self.lines, set(f[1]))
        # the construction's own result names are kept for it: no point of the proof takes them
        mine = ([p["pt"] for p in P.result_points(result)] + ([result["pt"]] if P.is_point(result) else [])
                if result is not None else []) + list(keeps)
        self.__dict__.setdefault("reserved", []).extend(mine)
        return saved + (keep, mine)

    def _leave_figure(self, saved, result, ok=True):
        self.__dict__["rays"] = self._rays_stack.pop()
        inner_coords, inner_points = dict(self.coords), dict(self.points)
        inner_lines = [set(L) for L in self.lines]
        entered, mine = saved[-2:]
        for cur, old in zip((self.coords, self.points, self.segs, self.objs, self.lines, self.pars), saved[:-2]):
            _replace(cur, old)
        for n in mine:
            self.reserved.remove(n)
        if not ok:
            return
        # each constructed point comes back as the construction states it (its facts in the terms of the citing
        # figure), not as the proof marked it, whose record names the proof's own points
        stated = {p["pt"]: p for p in P.result_points(result)} if result is not None else {}
        if P.is_point(result):
            stated[result["pt"]] = result
        for n in mine:
            assert n in inner_points, f"the proof does not mark the point {n} it constructs"
            self.coords[n] = inner_coords[n]
        for n in mine:
            v = dict(stated.get(n, inner_points[n].value), at=list(inner_coords[n]))
            if result is None:
                # a point a lemma constructs for the figure that uses it (Trace.use keeps) comes back with what its
                # record says of the points both figures share (those the lemma's inputs name, and the points it
                # keeps): a name of the lemma's own figure may name another point in the figure that uses it
                for k in ("on", "facts"):
                    if k in v:
                        v[k] = [o for o in v[k] if _names(o) <= set(entered) | set(mine)]
            self.points[n] = Ref(inner_points[n].ref, v, parts=inner_points[n].parts)
        if result is None:
            # and with the straight lines the lemma's figure knows it on, among those shared points
            for L in inner_lines:
                L &= set(entered) | set(mine)
                if L & set(mine) and len(L) >= 3:
                    P.add_line(self.lines, L)

    def _run(self, rule, prod, vals, result, out, side):
        if rule in ("g.mark", "g.point") and P.is_point(result) and vals and "on" not in result:
            # the objects the point is marked or taken on
            result = dict(result, on=vals[:2] if rule == "g.mark" else vals[:1])
        if prod.get("arity") is not None and prod["arity"] != len(vals):
            raise ValueError(f"{rule}: {len(vals)} inputs, arity {prod['arity']}")
        if "run" in prod:
            result = prod["run"](vals)
        elif result is None and "options" in prod:
            opts = prod["options"](vals)
            if out is not None:
                # keep the readings in which the term `out` is the one put out
                n = lambda f: sum(side.count(out) for side in f[1:])
                opts = [o for o in opts if n(o) < n(vals[0])]
            if side is not None:
                # keep the readings with this whole side (the learner writes it)
                opts = [o for o in opts if sorted(side) in o[1:]]
            if len(opts) != 1:
                raise ValueError(f"{rule}: {len(opts)} readings, write the result: {opts}")
            result = opts[0]
        elif not prod["check"](vals, result):
            raise ValueError(f"{rule} does not accept {result} on {vals}")
        return result

    def _record(self, rule, inputs, vals, result, reason, decision, free):
        sid = f"s{len(self.steps) + 1}"
        st = {"id": sid, "rule": rule, "inputs": [_ref_of(i, rule) for i in inputs], "result": result, "reason": reason}
        if self.open:
            st["in"] = list(self.open)
        if rule == "g.produce" and isinstance(result, dict) and "ray" in result:
            # where the produced line's ends are in the figure it is drawn in: a name may later name another
            # point, in another proof's figure
            self.__dict__.setdefault("produce_ends", {})[sid] = tuple(self.coords[c] for c in result["ray"])
        if free is not None:
            st["free"] = free
        if decision is not None and rule.startswith("case."):
            # which case of a proposition's proof the figure is in: the first option is the case taken
            options, feature = decision
            st.update(kind="decision", options=list(options), feature=feature, taken=options[0])
        elif decision is not None:
            options, feature = decision
            assert result in options
            st.update(kind="decision", options=list(options), feature=feature)
        if P.is_point(result):
            # one name, one place (productions.py): a point is never put where
            # another is (note 61 F3; trace review 8 M3)
            at = tuple(result["at"])
            ok = P.new_place(result["pt"], at, self.coords)
            if not ok:
                raise ValueError(f"{rule}: {result['pt']} would be at the place of {P.place_of(at, self.coords) or result['pt']}")
            self.coords[result["pt"]] = at
        made = [] if P.is_point(result) else P.result_points(result)
        for p in made:
            at = tuple(p["at"])
            if not P.new_place(p["pt"], at, self.coords):
                raise ValueError(f"{rule}: {p['pt']} would be at the place of {P.place_of(at, self.coords) or p['pt']}")
            self.coords[p["pt"]] = at
        if rule == "g.join" and self.drawn(*(i.value["pt"] for i in inputs)):
            # a step a learner does not take (trace review 5 S1)
            raise ValueError(f"g.join: {inputs[0].value['pt']}{inputs[1].value['pt']} is already drawn")
        for f in ([] if self.scope else P.facts_of(result)):
            if not numeric(f, self.coords):
                raise ValueError(f"step {sid} ({rule}) states {f}, false in the figure")
        self.steps.append(st)
        self.pars += P.pars_of(result)
        proved = [set(f[1]) for f in P.facts_of(result) if P.is_fact(f) and f[0] == "line"]
        for L in P.step_lines(rule, vals, result):
            if L not in proved:
                P.add_line(self.lines, L)
        ref = Ref(f"step:{sid}", result)
        if P.is_point(result):
            self.points.setdefault(result["pt"], ref)
        for p in made:
            self.points.setdefault(p["pt"], Ref(f"step:{sid}#{p['pt']}", p))
        if isinstance(result, dict) and "seg" in result:
            self.segs.setdefault(result["seg"], ref)
            self.objs.append(("seg", result["seg"][0], result["seg"][1], ref))
        if isinstance(result, dict) and "ray" in result:
            self.objs.append(("ray", result["ray"][0], result["ray"][1], ref))
        return ref

    def produce(self, a, b, reason, free=None):
        """Post. 2 on the finite straight line AB, joined first (Post. 1) if it is
        not drawn yet."""
        name = "".join(sorted(a.value["pt"] + b.value["pt"]))
        seg = self.segs.get(name) or self.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        return self.step("g.produce", [seg, a, b], reason, free=free)


    def dead_produces(self):
        """The produces no later step uses beyond their end (P.dead_produces,
        which the replay runs too)."""
        return P.dead_produces(self.givens, self.steps, ends=self.__dict__.get("produce_ends", {}))

    def plan(self, options, chosen, feature, reason):
        """The choice of method where the admitted methods part (note 54 C4)."""
        return self.step("plan", [], reason, result=chosen, decision=(options, feature))

    def tool(self, rule, inputs, name, reason, free=None, at=None):
        """A construction of Book I used as a tool: the new point and its facts.
        A construction whose point only names its line (P.FREE_ON) takes the
        point at `at` when given (note 61 F3). A construction that makes several
        points (P.MAKES) takes their names as one string, a letter each; a later
        step takes each point as the step's component "#X" (self.points)."""
        vals = [i.value for i in inputs]
        if rule in P.MAKES:
            assert at is None, f"{rule}: its points are fixed"
            ats, facts = P.WANT[rule](vals, name)
            res = {"points": {k: [round(ats[k][0], 12), round(ats[k][1], 12)] for k in name}, "facts": facts}
            return self.step(rule, inputs, reason, result=res, free=free)
        at0, facts = P.WANT[rule](vals, name)
        assert at is None or rule in P.FREE_ON, f"{rule}: its point is fixed"
        # a free point is placed by the one rule (note 61 F3; trace review 8 M2)
        assert at is not None or rule not in P.FREE_ON, f"{rule}: its point is free; place it by solve.free_point"
        at = at0 if at is None else at
        res = {"pt": name, "at": [round(at[0], 12), round(at[1], 12)], "facts": facts}
        return self.step(rule, inputs, reason, result=res, free=free)


# ---------------------------------------------------------------- numeric truth

def _angle(m, t):
    a, v, b = P.letters(t)
    u, w = P.sub(m[a], m[v]), P.sub(m[b], m[v])
    return math.atan2(abs(P.cross(u, w)), P.dot(u, w))


def _poly_area(m, vs):
    s = 0.0
    for i in range(len(vs)):
        x1, y1 = m[vs[i]]
        x2, y2 = m[vs[(i + 1) % len(vs)]]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def value(m, t):
    if t == "R":
        return math.pi / 2
    k, l = t.split(":")
    if k == "s":
        return P.dist(m[l[0]], m[l[1]])
    if k == "S":
        return P.dist(m[l[0]], m[l[1]]) ** 2
    if k == "a":
        return _angle(m, t)
    if k in ("t", "q", "n"):
        # a gnomon ("n", Book II Def. 2) is the rectilineal figure of its outline
        return _poly_area(m, l)
    if k == "r":
        # the rectangle contained by two straight lines (Book II Def. 1)
        return P.dist(m[l[0]], m[l[1]]) * P.dist(m[l[2]], m[l[3]])
    if k == "c":
        # a circle (centre, the point it was drawn through), measured by its radius
        return P.dist(m[l[0]], m[l[1]])
    if k == "u":
        # an arc (circle OA, ends B and C, X a point of it): its length
        o, a, b, x, c = (m[n] for n in l)
        th = math.atan2(P.cross(P.sub(b, o), P.sub(c, o)), P.dot(P.sub(b, o), P.sub(c, o)))
        tx = math.atan2(P.cross(P.sub(b, o), P.sub(x, o)), P.dot(P.sub(b, o), P.sub(x, o)))
        # the turn from B to C that passes through X
        full = th % (2 * math.pi) if (tx % (2 * math.pi)) < (th % (2 * math.pi)) else (th % (2 * math.pi)) - 2 * math.pi
        return abs(full) * P.dist(o, a)
    raise ValueError(t)


# Given points are stored rounded to 1e-9 in each coordinate, so each is off
# its exact place by at most E; a constructed point carries that error as its
# construction magnifies it. The guard bounds the error rounding puts into each
# term of a fact, allows a hundred times the sum for the magnification (the
# boxes keep angles at 1° or more and ratios within 1/5 to 5), and never less
# than 1e-6. A true fact then passes however short its lines (trace review 4
# B1), and a wrongly written rule, which is off by a whole angle or length, is
# still caught.
E = 2 ** 0.5 * 5e-10


def rounding_error(m, t):
    """A bound on the error that rounding the points puts into the term t."""
    if t == "R":
        return 0.0
    k, l = t.split(":")
    if k == "s":
        return 2 * E
    if k == "S":
        return 2 * E * 2 * (value(m, "s:" + l) + 2 * E)
    if k == "a":
        a, v, b = P.letters(t)
        return (2 * E) / max(P.dist(m[a], m[v]), 1e-12) + (2 * E) / max(P.dist(m[b], m[v]), 1e-12)
    if k in ("t", "q", "n"):
        # each vertex moves by E: the area changes by at most E times the perimeter
        return E * sum(P.dist(m[l[i]], m[l[(i + 1) % len(l)]]) for i in range(len(l))) + len(l) * E * E
    if k == "r":
        x, y = P.dist(m[l[0]], m[l[1]]), P.dist(m[l[2]], m[l[3]])
        return 2 * E * (x + y + 2 * E)
    if k == "c":
        return 2 * E
    if k == "u":
        o, a, b, x, c = (m[n] for n in l)
        r = P.dist(o, a)
        return 2 * math.pi * 2 * E + r * ((2 * E) / max(P.dist(b, o), 1e-12) + (2 * E) / max(P.dist(c, o), 1e-12))
    raise ValueError(t)


def numeric(f, m):
    try:
        if f[0] in ("=", ">"):
            a = sum(value(m, t) for t in f[1])
            b = sum(value(m, t) for t in f[2])
            tol = 1e-6 + 100 * sum(rounding_error(m, t) for t in f[1] + f[2])
            # equal within the figure's tolerance, greater only beyond it, so "not greater" holds of equals
            return abs(a - b) < tol if f[0] == "=" else a > b + tol
        if f[0] == "par":
            (a, b), (c, d) = f[1], f[2]
            return abs(P.cross(P.sub(m[b], m[a]), P.sub(m[d], m[c]))) < 1e-6
        if f[0] in ("sq", "pg", "rh"):
            return True
        if f[0] == "line":
            # a proved straight line (I.14): its three points on one line
            a, b, c = (m[x] for x in f[1])
            return abs(P.cross(P.sub(b, a), P.sub(c, a))) < 1e-6
        if f[0] in P.SUP_KINDS:
            return P.sup_numeric(f, m)
        if f[0] == "not" and f[1][0] == "falls":
            return not P.sup_numeric(f[1], m)
        if f[0] in P.CIRCLE_KINDS:
            # the circle statements (productions.py, the circle block)
            return P.circle_numeric(f, m)
        if f[0] == "not" and f[1][0] in P.CIRCLE_KINDS + (">",):
            return not numeric(f[1], m)
    except KeyError:
        return True   # a point not yet in the figure: checked when it is
    raise ValueError(f)


import props  # noqa: E402,F401  (registers PROOFS: props.py and each tools/props_*.py)
