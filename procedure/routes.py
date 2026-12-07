"""The bounded route search over the step library (P §7.3; §7.15 items 10-12; §7.16 rule 11; note 158).

A route of a problem is a sequence of steps, each applying one registered production of the subject's step
library (`productions.py`) to carriers already on the page (the givens, the cells of a structured value, and
the products of earlier steps), the production's ports, bounds and run (or check) judging it as the step check
judges a stored step (`construct.judge`). A route passes when its last result passes the problem's end state.
Nothing here reads a name or a sampled problem's family, and every skill is searched the same way, whatever
its structure (CLAUDE.md ruling 7).

The search is forward chaining over carriers. A step never removes a carrier and a production's results are a
function of its inputs, so the carriers any route reaches are the closure of the givens under the allowed
productions, and a passing route exists exactly when some carrier of that closure passes. The closure grows
one carrier at a time, each tuple of carriers tried once (when its last carrier arrives), until a carrier
passes, the closure is complete ("finished"), or LIMIT moves have been tried ("stopped"). A search that stops
is not a failure and finds nothing wrong; it certifies nothing either (P §7.15 item 12; questions.md
Q-FORCING, "Answers removed").

What it is run for (`separation`, from dag.py for every node): a route of the node's gate, under the gate's
mask (the base, what a player holds when the gate is posed, and the node's unit; P §7.15 item 10), that never
makes the node's new unit and passes is a shortcut (§7.16 rule 11), when it derives its answer: a move (an act
whose result is one of its inputs) computes nothing, so an answer picked out of what the page shows is a guess,
G14's (P §7.18 rule 9); a step posed alone is replayed on its other stored instances, and a route that fails on
one is a coincidence of the anchor's numbers, as is one ending on the one value every instance has; a
where-step's gate is its operation done on a choice, which no route without the operation reaches (note 158
§1). A gate item's route set is certified when that search finishes with none over every valid derivation
(note 158 §3). Each route found is returned in the
stored trace format, so it can be checked against the stored traces; the search never supplies a trace.

The seeds (P §7.3, "the route search over the step library that P §7.3 seeds with the traces"): the stored
traces fix what the library leaves open. A production whose ports take a run of any length (`<sort>*`) is
tried at the lengths the stored traces apply it with; a production that checks a result rather than
computing one is tried with the results its declaration lists (`picks`, `options`) and those the problem's
own stored steps of that production give; where it lists none, a finished closure is not every valid
derivation and certifies nothing.

A production that declares `ends` (its reason) writes the answer: its result is the end state and no step
reads it. The search tries it only as a route's last step, so its products are judged and not kept as
carriers, and it fills the answer boxes the problem has: as many inputs as the stored answer has parts
(`answer_boxes`).

A subject whose step builder completes a step beyond its inputs (Book I supplies a triangle's vertices and a
construction's new points) supplies `tools/routes_hook.py` with `apply(rule, vals, page) -> [results]`; a
subject whose checkers judge a trace's steps rather than its end state supplies `end_state(family, problem)
-> judge(givens, params, result) or None` there; the hook names in `FREE` the productions that take a place
from a continuum and in `CHOICES` those apply gives nothing for, and a mask allowing one certifies nothing.
Without them the search refuses to certify (`separation`):
a closure that cannot apply every production it allows, or an end state judged by the steps, is not a
search over every valid derivation (decision 2026-12-01 "Items are playgrounds": an attempt is judged by
its end state).
"""
import importlib.util
import inspect
import itertools
import json
import pathlib

import construct

# The fixed limit of P §7.15 item 12, in moves tried (a move is a production on a tuple of carriers whose
# sorts its ports take). A convention, not a derived number (docs/questions.md, "Answers removed",
# Q-ROUTES: "Bounded search, default 20,000 states"); note 158 §3.
LIMIT = 20_000

# Step kinds that open a scope or call another node: the closure does not make them, so where a subject's
# traces use one, a finished closure is not every valid derivation (note 158 §2).
SCOPED = ("suppose", "call")


def _key(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str)


def components(v):
    """The cells of a structured value a step may read as `#k` (check.py `steps_ok` reads the same): a list's
    entries; a construction's facts; a construction's named points."""
    if isinstance(v, list):
        return [(str(k), x) for k, x in enumerate(v)]
    if isinstance(v, dict):
        out = []
        if isinstance(v.get("facts"), list):
            out += [(str(k), x) for k, x in enumerate(v["facts"])]
        if isinstance(v.get("points"), dict):
            out += [(k, {"pt": k, "at": at}) for k, at in v["points"].items()]
        return out
    return []


def walk_steps(steps):
    for s in steps:
        yield s
        yield from walk_steps(s.get("expansion") or [])


def load_hook(proc):
    """The subject's tools/routes_hook.py, or None."""
    f = pathlib.Path(proc) / "tools" / "routes_hook.py"
    if not f.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"routes_hook_{pathlib.Path(proc).parent.name}", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Library:
    """The step library as the search applies it: each production's input lengths and per-position sorts,
    and the seeds the stored traces give."""

    def __init__(self, P, bank, hook=None):
        self.P, self.hook = P, hook
        self.prods = P.PRODUCTIONS
        self.sorts = getattr(P, "SORTS", None) or {}
        self.lengths, self.scoped = {}, set()
        for q in bank:
            for t in q.get("traces") or []:
                for s in walk_steps(t.get("steps") or []):
                    if s.get("kind") in SCOPED:
                        self.scoped.add(s["kind"])
                    r = s.get("rule")
                    if r not in self.prods or s.get("kind") in SCOPED:
                        continue
                    self.lengths.setdefault(r, set()).add(len(s.get("inputs") or []))
        for r, p in self.prods.items():
            if p.get("arity") is not None:
                self.lengths.setdefault(r, set()).add(p["arity"])
        self.completes = {r for r, p in self.prods.items() if p.get("extras") is not None}
        # the forms an operation takes: where a method's text calls an operation by one name and the values
        # pick the production (the subject's `canonical`, P §7.9 rule 3), a where-step on that operation is
        # made applying any of them (note 151 §4); read off the stored steps that carry a where-step
        self.forms = {}
        canon = getattr(P, "canonical", None)
        for q in bank:
            for t in q.get("traces") or []:
                for s, vals in _resolved(t.get("steps") or [], q.get("givens") or {}):
                    for ax in (s["aux"] if isinstance(s.get("aux"), list) else [s.get("aux")]):
                        if not isinstance(ax, dict) or not ax.get("op") or ax["op"] == s.get("rule"):
                            continue
                        # a call the operation did in one step on the operands it chose: that step is a form of
                        # it (the method's text picks the form by the values, as `canonical` does for a name)
                        c = ax.get("call") or {}
                        if c.get("span") == 1 and c.get("inputs") == s.get("inputs"):
                            self.forms.setdefault(ax["op"], set()).add(s["rule"])
                        try:
                            if callable(canon) and vals is not None and canon(ax["op"], vals) == s.get("rule"):
                                self.forms.setdefault(ax["op"], set()).add(s["rule"])
                        except Exception:
                            pass
        self._pos = {}

    def open_results(self, rule):
        """True for a production that checks a result it does not compute and lists none (`picks`, `options`):
        the search can try it only with the stored results."""
        p = self.prods[rule]
        if self.hook is not None and hasattr(self.hook, "apply"):
            return False
        return "run" not in p and "check" in p and not isinstance(p.get("picks"), str) and not callable(p.get("options"))

    def position_sorts(self, rule, n):
        """For inputs of length n: per position, the sorts some signature of `rule` takes there (None: any)."""
        k = (rule, n)
        if k not in self._pos:
            sigs = self.prods[rule].get("ports")
            if not sigs or not self.sorts:
                self._pos[k] = [None] * n
            else:
                per = [set() for _ in range(n)]
                for sig in sigs:
                    toks = [construct.parse_token(t) for t in sig]
                    for layout in _layouts(toks, n):
                        for i, srt in enumerate(layout):
                            per[i].add(srt)
                self._pos[k] = per
        return self._pos[k]

    def results(self, rule, vals, page, seeds=None):
        """The results the production gives on vals (none when they are outside its arity, ports or bounds)."""
        p = self.prods[rule]
        if self.hook is not None and hasattr(self.hook, "apply"):
            try:
                return list(self.hook.apply(rule, vals, page))
            except Exception:
                return []
        if p.get("arity") is not None and p["arity"] != len(vals):
            return []
        try:
            if "ports" in p and self.sorts and not construct.fits(self.P, rule, vals):
                return []
            if "in_bounds" in p and not p["in_bounds"](vals):
                return []
            if "run" in p:
                r = p["run"](vals)
                return [] if r is None else [r]
            if "check" in p:
                cands = []
                if isinstance(p.get("picks"), str):
                    cands.append(p["picks"])
                if callable(p.get("options")):
                    cands += list(p["options"](vals))
                cands += list((seeds or {}).get(rule, {}).values())
                seen, out = set(), []
                for c in cands:
                    kc = _key(c)
                    if kc not in seen and p["check"](vals, c):
                        seen.add(kc)
                        out.append(c)
                return out
        except Exception:     # a production applied to values of the wrong shape: outside its ports
            return []
        return []


def _layouts(toks, n):
    """Each way the signature's tokens take exactly n inputs: the sort at each position."""
    out = []

    def go(i, acc):
        if i == len(toks):
            if len(acc) == n:
                out.append(list(acc))
            return
        srt, _, lo, hi = toks[i]
        room = n - len(acc)
        top = room if hi is None else min(hi, room)
        for m in range(lo, top + 1):
            go(i + 1, acc + [srt] * m)

    go(0, [])
    return out


class Closure:
    """The carriers reachable from a problem's givens under a set of productions, grown one at a time."""

    def __init__(self, lib, givens, allowed, limit=LIMIT, boxes=None, seeds=None):
        self.lib, self.limit = lib, limit
        self.boxes, self.seeds = boxes, seeds or {}
        ends = {r for r in allowed if lib.prods[r].get("ends")}
        self.may = set(allowed)
        self.canon = getattr(lib.P, "canonical", None)
        self.allowed = sorted(set(allowed) - ends)
        self.ends = sorted(ends)
        self.vals, self.prov, self.keys, self.sorts_at = [], [], {}, []
        self.tried = 0
        for name, v in givens.items():
            self._add(v, ("given", name))

    def _add(self, v, prov):
        k = _key(v)
        if k in self.keys:
            return None
        j = len(self.vals)
        self.keys[k] = j
        self.vals.append(v)
        self.prov.append(prov)
        self.sorts_at.append({s for s, f in self.lib.sorts.items() if _safe(f, v)})
        if prov[0] != "cell":      # a cell is read off a given or a product, never off another cell (`#k` once)
            for c, x in components(v):
                self._add(x, ("cell", j, c))
        return j

    def _type(self, rule, vals):
        """The step type of an act (the subject's `canonical`, P §7.9 rule 3: a quotient that fits exactly is the
        fact, whichever name the act was made under): an act whose type is not allowed is not in the closure."""
        if not callable(self.canon):
            return rule
        try:
            return self.canon(rule, vals)
        except Exception:
            return rule

    def _fits_at(self, j, srts):
        return srts is None or bool(self.sorts_at[j] & srts)

    def run(self, passes, holds=None):
        """Grow the closure. ("passed", route) when a route passes (and `holds(route)`, where given), ("finished",
        None) when the closure is complete with none, ("stopped", None) at the limit."""
        j = 0
        while j < len(self.vals):
            for rule in self.allowed + self.ends:
                last = rule in self.ends
                ns = self.boxes if last and self.boxes else self.lib.lengths.get(rule, ())
                for n in sorted(ns):
                    if n == 0:
                        continue
                    per = self.lib.position_sorts(rule, n)
                    if not any(self._fits_at(j, s) for s in per):
                        continue
                    for tup in self._tuples(j, per, n):
                        if self.tried >= self.limit:
                            return "stopped", None
                        self.tried += 1
                        vals = [self.vals[t] for t in tup]
                        if self._type(rule, vals) not in self.may:
                            continue
                        rs = self.lib.results(rule, vals, self.vals, self.seeds)
                        # several results on the same inputs: the step chooses one (a number to try, an order)
                        chosen = len(rs) > 1 and not all(passes(x) for x in rs)
                        for r in rs:
                            # judged as the last step of a route, whether or not the value is already on the page;
                            # a route whose answer is chosen, not derived, is a guess (note 158 §3)
                            if passes(r):
                                if not chosen and not self._guess(rule, tup, r):
                                    route = self._route(rule, tup, r)
                                    if holds is None or holds(route):
                                        return "passed", route
                            if not last:
                                self._add(r, ("step", rule, tup, len(rs) > 1))
            j += 1
        return "finished", None

    def _tuples(self, j, per, n):
        """Ordered n-tuples over carriers 0..j whose largest entry is j, each entry of a sort its position
        takes: every tuple is tried once, when its last carrier arrives."""
        lower = [[t for t in range(j) if self._fits_at(t, per[i])] for i in range(n)]
        upto = [lw + [j] if self._fits_at(j, per[i]) else lw for i, lw in enumerate(lower)]
        for p in range(n):
            if not self._fits_at(j, per[p]):
                continue
            pools = [lower[i] for i in range(p)] + [[j]] + [upto[i] for i in range(p + 1, n)]
            yield from itertools.product(*pools)

    def _moves(self, rule, vals, r):
        """True for an application whose result is one of its inputs, or its inputs written out in order: it
        hands on a value already there and makes none (a copy; an answer written from the page; a digit brought
        down past a 0; a number divided by 1). Which value it hands on is a choice, not something it computes."""
        k = _key(r)
        return any(k == _key(x) for x in vals) or k == _key(list(vals))

    def _computed(self, j):
        """True when carrier j is the whole result of a step that is not a move and gives that one result on its
        inputs, or a move of such a result: a value derived, not chosen. A given, a cell of anything (one part
        picked out of a value), one of several results a step accepts (a number to try) and a move of any of
        them are chosen."""
        while True:
            pv = self.prov[j]
            if pv[0] != "step" or pv[3]:      # a given, a cell, or one of several results the step chose among
                return False
            ins = [self.vals[t] for t in pv[2]]
            if not self._moves(pv[1], ins, self.vals[j]):
                return True
            k = _key(self.vals[j])
            same = [t for t in pv[2] if _key(self.vals[t]) == k]
            if not same:        # the inputs written out together: derived when one of them is
                return any(self._computed(t) for t in pv[2])
            j = same[0]

    def _guess(self, rule, tup, r):
        """True when the route ending in r (a step of `rule` on carriers tup) does not derive r. A move computes
        nothing: what it writes is chosen (copy's own declaration: "which value and where are separate
        steps"). So a route derives its answer when the answer is the result of a step that is not a move, or a
        move of such a result, or (an answer of several parts) the parts written together with at least one of
        them derived. Otherwise the answer is picked out of what the page shows (a given, a part of a value),
        which is a guess among them, not a derivation; how often a guess passes is gate G14's (P §7.18 rule 9),
        and the search is over derivations (note 158 §3)."""
        vals = [self.vals[t] for t in tup]
        if not self._moves(rule, vals, r):
            return False
        k = _key(r)
        same = [t for t in tup if _key(self.vals[t]) == k]
        if same:
            return not self._computed(same[0])
        return not any(self._computed(t) for t in tup)

    def _route(self, rule, tup, r):
        """The route ending in a step of `rule` on carriers tup (an answer step, not kept as a carrier)."""
        steps = self._steps(set(tup))
        ids = {s["_at"]: s["id"] for s in steps}
        last = {"id": f"r{len(steps) + 1}", "rule": rule, "inputs": [self._ref(t, ids) for t in tup], "result": r}
        return [{k: v for k, v in s.items() if k != "_at"} for s in steps] + [last]

    def route(self, j):
        """The steps that make carrier j, in the stored trace format, in the order they were made."""
        return [{k: v for k, v in s.items() if k != "_at"} for s in self._steps({j})]

    def _steps(self, roots):
        need, stack = set(), list(roots)
        while stack:
            x = stack.pop()
            pv = self.prov[x]
            if pv[0] == "cell":
                stack.append(pv[1])
            elif pv[0] == "step" and x not in need:
                need.add(x)
                stack.extend(pv[2])
        ids = {x: f"r{k + 1}" for k, x in enumerate(sorted(need))}
        return [{"_at": x, "id": ids[x], "rule": self.prov[x][1],
                 "inputs": [self._ref(t, ids) for t in self.prov[x][2]], "result": self.vals[x]}
                for x in sorted(need)]

    def _ref(self, x, ids):
        pv = self.prov[x]
        if pv[0] == "given":
            return f"given:{pv[1]}"
        if pv[0] == "cell":
            return self._ref(pv[1], ids) + f"#{pv[2]}"
        return f"step:{ids[x]}"


def _safe(f, v):
    try:
        return bool(f(v))
    except Exception:
        return False


def end_state(P, hook, family, problem):
    """passes(result) judging a route's last result as the problem's end state, or (None, why) when no
    end-state judgment is declared for it. A checker that reads the steps judges a method, not an end state,
    and the subject's hook must give the end state for it."""
    g, params = problem.get("givens", {}), problem.get("params", {})
    if hook is not None and hasattr(hook, "end_state"):
        j = hook.end_state(family, problem)
        if j is not None:
            return (lambda r: _ok(j, g, params, r)), None
    chk = P.CHECKERS.get(family.get("checker"))
    if chk is None:
        return None, f"its checker {family.get('checker')!r} is not defined"
    if {"family", "steps"} & set(inspect.signature(chk).parameters):
        return None, (f"its checker {family.get('checker')!r} judges the steps, not the end state, and the "
                      f"subject's tools/routes_hook.py gives no end state for it")
    return (lambda r: _ok(chk, g, params, r)), None


def _ok(f, g, params, r):
    try:
        return bool(f(g, params, r))
    except Exception:
        return False


def seeds_of(problem):
    """{production: {key: result}}: the results the problem's own stored steps give, the values its traces seed
    the search with for a production that checks a result rather than computing one."""
    out = {}
    for t in problem.get("traces") or []:
        for s in walk_steps(t.get("steps") or []):
            if s.get("kind") not in SCOPED and s.get("rule"):
                out.setdefault(s["rule"], {})[_key(s.get("result"))] = s.get("result")
    return out


def answer_boxes(problem):
    """The number of answer boxes the problem has: the parts of each stored method's answer (its `answer` step,
    else its last), one where the answer is not a list."""
    out = set()
    for t in problem.get("traces") or []:
        steps = t.get("steps") or []
        if not steps:
            continue
        a = str(t.get("answer") or "").split("#")[0]
        st = next((x for x in steps if a == f"step:{x.get('id')}"), steps[-1])
        r = st.get("result")
        out.add(len(r) if isinstance(r, list) and r else 1)
    return out


def instances(bank):
    """{rule: [givens]}: each stored application of a production on the sampled problems, its inputs as the
    givens `in0`, `in1`, ... of a problem that poses that step alone (a column's place as its number)."""
    out, seen = {}, set()
    for q in bank:
        if q.get("written_anchor"):
            continue
        for t in q.get("traces") or []:
            res = {}
            for s in t.get("steps") or []:
                vals = []
                for ref in s.get("inputs") or []:
                    base, _, comp = str(ref).partition("#")
                    kind, _, name = base.partition(":")
                    v = (int(name) if kind == "place" else q.get("givens", {}).get(name) if kind == "given"
                         else res.get(name) if kind == "step" else None)
                    if v is not None and comp:
                        v = dict(components(v)).get(comp)
                    vals.append(v)
                res[s.get("id")] = s.get("result")
                if s.get("kind") in SCOPED or not s.get("rule") or any(v is None for v in vals):
                    continue
                k = _key([s["rule"], vals])
                if k not in seen:
                    seen.add(k)
                    out.setdefault(s["rule"], []).append({f"in{i}": v for i, v in enumerate(vals)})
    return out


def _resolved(steps, givens):
    """(step, its input values or None) through a trace's top level, reading `given:`, `step:` and one `#k`."""
    res = {}
    for s in steps:
        vals = []
        for ref in s.get("inputs") or []:
            base, _, comp = str(ref).partition("#")
            kind, _, name = base.partition(":")
            v = givens.get(name) if kind == "given" else res.get(name) if kind == "step" else None
            if v is not None and comp:
                v = dict(components(v)).get(comp)
            if v is None:
                vals = None
                break
            vals.append(v)
        yield s, vals
        res[s.get("id")] = s.get("result")


def unit_steps(unit, split, gate_steps, forms=None):
    """The productions whose application makes `unit` on a route: a production unit's own step types; a pick
    (pick:<goal>:<card>) is made applying its card; a where-step (aux:...) applying the operation whose
    inputs it chooses (the gate trace's `aux` op, else the step's rule; note 151 §4), in any of the forms the
    values give it (`Library.forms`)."""
    if unit in split["atoms"] and not unit.startswith(("pick:", "aux:")):
        return set(split["atoms"][unit]["steps"])
    if unit.startswith("pick:"):
        return {unit.split(":")[-1]}
    if unit.startswith("aux:"):
        ops = set()
        for s in walk_steps(gate_steps):
            for a in construct.aux_keys(s):
                if a == unit:
                    axs = s["aux"] if isinstance(s.get("aux"), list) else [s.get("aux")]
                    for ax in axs:
                        if isinstance(ax, dict) and construct._aux_one(s, ax) == unit:
                            ops.add(ax.get("op") or s.get("rule"))
        return ops | {f for o in ops for f in (forms or {}).get(o, ())}
    return {unit}


def replay(lib, route, givens, passes):
    """Does the route, its steps on the same places, pass on another problem's givens? A step that gives several
    results tries each."""
    def val(ref, res):
        base, _, comp = str(ref).partition("#")
        kind, _, name = base.partition(":")
        v = givens.get(name) if kind == "given" else res.get(name)
        for c in comp.split("#") if comp else []:
            v = dict(components(v)).get(c) if v is not None else None
        return v

    def go(k, res):
        if k == len(route):
            return False
        st = route[k]
        vals = [val(r, res) for r in st["inputs"]]
        if any(v is None for v in vals):
            return False
        for r in lib.results(st["rule"], vals, []):
            if k == len(route) - 1:
                if passes(r):
                    return True
            elif go(k + 1, {**res, st["id"]: r}):
                return True
        return False
    return go(0, {})


def separation(lib, P, hook, problem, family, allowed, made_by, limit=LIMIT, others=()):
    """Does the gate problem separate its unit? Searches for a route under `allowed` (the gate's mask, P §7.15
    item 10) that never applies a production in `made_by` and passes. Returns a dict:
      status  "separated" (the closure finished with no such route), "shortcut" (one found: `route`),
              "stopped" (the limit came first), "unsearched" (`why`)
      moves   the moves tried."""
    passes, why = end_state(P, hook, family, problem)
    if passes is None:
        return {"status": "unsearched", "why": why, "moves": 0}
    why = None
    if lib.scoped:
        why = (f"the subject's traces open scopes ({', '.join(sorted(lib.scoped))}) and the search does not, so a "
               f"finished closure is not every valid derivation")
    missing = sorted(r for r in allowed if r not in lib.prods)
    if missing:
        return {"status": "unsearched", "why": f"the mask names productions not in the library: {missing}", "moves": 0}
    if lib.completes & set(allowed) and (lib.hook is None or not hasattr(lib.hook, "apply")):
        why = (f"the step builder completes {sorted(lib.completes & set(allowed))} beyond their inputs and the "
               f"subject's tools/routes_hook.py gives no apply")
    # productions the hook's apply cannot give every result of: steps that take a place from a continuum
    # (`FREE`) and choices it returns nothing for (`CHOICES`); with one in the mask the closure is not every
    # valid derivation
    partial = sorted((set(getattr(hook, "FREE", ())) | set(getattr(hook, "CHOICES", ()))) & (set(allowed) - set(made_by)))
    if partial and not why:
        why = f"the subject's hook cannot give every result of {partial} (FREE, CHOICES), which the mask allows"
    # a production that checks a result it does not compute, with no declared results, is tried only with the
    # stored results (the seeds): its other results are not in the closure, so a finished closure is not every
    # valid derivation
    unlisted = sorted(r for r in set(allowed) - set(made_by) if lib.open_results(r))
    if unlisted and not why:
        why = (f"{unlisted} check a result they do not compute and declare no results, so the search tries only "
               f"the stored ones")
    cl = Closure(lib, problem.get("givens", {}), set(allowed) - set(made_by), limit, answer_boxes(problem),
                 seeds_of(problem))
    # the skill's other instances (its step's other stored applications): a route is a shortcut when it passes
    # on each of them too, a way to pass without the unit and not a coincidence of this problem's numbers; how
    # often a coincidence passes is gate G14's, as a guess's is. Where the answer it ends on is right on every
    # instance (the skill's answer is one value, as 0 ÷ n is 0), making that value is no more than writing it:
    # a guess of the one value (note 158 §3)
    ends = []
    for g in others:
        f = end_state(P, hook, family, {**problem, "givens": g})[0]
        if f is not None:
            ends.append((g, f))

    def holds(rt):
        r = rt[-1]["result"]
        return not all(f(r) for _, f in ends) and all(replay(lib, rt, g, f) for g, f in ends)
    holds = holds if ends else None
    status, route = cl.run(passes, holds)
    if status == "passed":
        return {"status": "shortcut", "route": route, "moves": cl.tried}
    if status == "finished":
        if why:
            return {"status": "unsearched", "why": why, "moves": cl.tried}
        return {"status": "separated", "moves": cl.tried}
    return {"status": "stopped", "moves": cl.tried}


def stored(route, problem):
    """True when the route is one of the problem's stored methods (the same steps on the same inputs)."""
    def sig(steps):
        return sorted(_key([s["rule"], s.get("result")]) for s in walk_steps(steps))
    return any(sig(t.get("steps") or []) == sig(route) for t in problem.get("traces") or [])


# ---------------------------------------------------------------- the search for every gate of a graph

_CTX = {}


def _job(job):
    v, i, unit, held = job
    c = _CTX
    q = c["problems"].get(i)
    if q is None:
        return (v, i), {"status": "unsearched", "why": f"gate {i} is not in the bank", "moves": 0}
    fam = c["families"].get(q.get("family")) or {"id": q.get("family"), "checker": q.get("family")}
    gate_steps = (q.get("traces") or [{}])[0].get("steps") or []
    made_by = unit_steps(unit, c["split"], gate_steps, c["lib"].forms)
    if unit.startswith("aux:") and made_by:
        # a where-step's end state is its operation done on a choice of inputs, the choice judged by what the
        # operation gives on it (note 151 §5): a route that never does the operation makes no choice and does
        # not reach it, whatever value it ends on. How often a wrong choice passes is the anchor's `passing` and
        # gate G14's, not a route's.
        return (v, i), {"status": "separated", "moves": 0, "made_by": sorted(made_by),
                        "why": "a choice of the operation's inputs: no route without the operation reaches it"}
    if not made_by:
        return (v, i), {"status": "unsearched", "why": f"no production makes the unit {unit} on the gate's trace", "moves": 0}
    aof, P = c["aof"], c["P"]
    hold = set(held) | {unit}
    # the gate's mask (P §7.15 item 10): the base, the units held, and the node's own; a family's declared mask
    # withholds its productions as well
    masked = set((fam.get("palette") or {}).get("mask") or []) if isinstance(fam.get("palette"), dict) else set()
    allowed = {p for p in P.PRODUCTIONS if (p in P.BASE or aof.get(p) in hold) and p not in masked}
    # a step posed alone (`step:<production>`): its other instances are the production's other stored
    # applications with as many inputs
    others = []
    if str(q.get("family", "")).startswith("step:") and not unit.startswith(("aux:", "pick:")):
        rule = q["family"][5:]
        others = [g for g in c["inst"].get(rule, []) if len(g) == len(q.get("givens") or {})]
    r = separation(c["lib"], P, c["hook"], q, fam, allowed, made_by, others=others)
    r["made_by"] = sorted(made_by)
    if r.get("route"):
        r["stored"] = stored(r["route"], q)
    return (v, i), r


def separate_all(proc, P, split, jobs, workers=None):
    """{(node, gate item): separation result} for build's jobs, searched in parallel."""
    import multiprocessing as mp
    import os
    proc = pathlib.Path(proc)
    bank = [json.loads(f.read_text()) for f in sorted((proc / "bank").glob("*.json"))]
    fams = {}
    for name in ("families.json", "anchor_families.json"):
        f = proc / name
        if f.exists():
            fams.update({x["id"]: x for x in json.loads(f.read_text())})
    hook = load_hook(proc)
    _CTX.update(P=P, hook=hook, lib=Library(P, bank, hook), split=split, aof=construct.atom_of(split), inst=instances(bank),
                problems={q["id"]: q for q in bank}, families=fams)
    n = workers or min(len(jobs), os.cpu_count() or 1) or 1
    if n <= 1 or "fork" not in mp.get_all_start_methods():
        return dict(_job(j) for j in jobs)
    with mp.get_context("fork").Pool(n) as pool:
        return dict(pool.map(_job, jobs, chunksize=1))
