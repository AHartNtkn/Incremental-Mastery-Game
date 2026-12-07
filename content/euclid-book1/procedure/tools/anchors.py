"""P steps 3 and 4 for Book I: split and anchor (note 15 §7.3).

    python3 content/euclid-book1/procedure/tools/anchors.py

Split and anchor are procedure/construct.py's (construct.split and
construct.anchor_order, the one implementation of §7.3 steps 3-4 for every
subject; note 56). Every step type is its own atom: executions, inferences
and recognitions are never merged (§7.15 item 9, §7.17 item 2). The order
uses sampled problems first and asks for a written anchor only where no
sampled problem isolates an atom on top of those already placed.

An atom a sampled problem anchors gets a written anchor too: the DAG's
edges are containment (§7.13), so the atom is its own node, and its gate
needs a concrete item (§7.15 item 7).

This file supplies only the written anchor (`write` below): one
application of the rule on given premises, taken from the step's
occurrence on the row the construction names (or, when that occurrence
reads a supposed position, the first usable occurrence in the bank): the
step's inputs become the givens, with the figure the step was taken in, and
the step is the whole worked solution. Supposing a scope cannot be a single
step: the construction anchors it by a sampled problem.

Writes bank/anchor.<rule>.json, the anchor families in
anchor_families.json (kind "anchor", checker "anchor"), split.json and
anchors.json. Rerun after any change to the bank's traces.
"""
import copy
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
from trace import P  # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import construct  # noqa: E402


def occurrences(q):
    """Yield (step, value of each input, figure points, what is drawn) over a
    problem's traces, scopes included. What is drawn is every straight line
    and circle on the figure when the step is made: the given ones and those
    earlier steps drew."""
    for t in q["traces"]:
        drawn = [v for v in q["givens"].values() if _is_drawn(v)]
        yield from _walk(t["steps"], q["givens"], {}, None, None, drawn)


def suppositions(q):
    """Like `occurrences`, for each supposition made at the top level of q's traces (which `_walk` enters
    rather than yields)."""
    for t in q["traces"]:
        drawn = [v for v in q["givens"].values() if _is_drawn(v)]
        byid = {}
        for st in t["steps"]:
            if st.get("kind") == "suppose":
                try:
                    yield st, _values(st, q["givens"], byid), None, list(drawn)
                except (ValueError, KeyError):
                    pass
            byid[st["id"]] = st
            if _is_drawn(st.get("result")):
                drawn.append(st["result"])


def _is_drawn(v):
    return isinstance(v, dict) and any(k in v for k in ("seg", "ray", "circle"))


def _walk(steps, givens, res, args, fig, drawn):
    for st in steps:
        vals = []
        for ref in st["inputs"]:
            ref, _, comp = str(ref).partition("#")
            kind, _, name = ref.partition(":")
            v = {"given": lambda: givens[name], "step": lambda: res[name],
                 "arg": lambda: args[int(name)], "fig": lambda: fig[name]}[kind]()
            if comp:
                v = P.component(v, comp) if isinstance(v, dict) else v[int(comp)]
            vals.append(v)
        if st.get("kind") == "suppose":
            yield from _walk(st["expansion"], givens, {}, [st["supposed"]] + vals, st["figure"], list(drawn))
        else:
            yield st, vals, (fig if fig is not None else None), list(drawn)
        res[st["id"]] = st["result"]
        if _is_drawn(st.get("result")):
            drawn.append(st["result"])


def points_in(v):
    if P.is_point(v):
        return {v["pt"]}
    if isinstance(v, dict):
        out = set()
        for k in ("seg", "ray", "circle"):
            if k in v:
                out |= set("".join(v[k]))
        for f in v.get("facts", []):
            out |= points_in(f)
        return out
    return set()


def _usable(vals):
    # a supposed position is an input only inside its scope (note 52)
    return not any(isinstance(v, list) and v and isinstance(v[0], str) and v[0] in P.POSITIONAL_FACTS for v in vals)


def _matches(st, t):
    if t.startswith("aux:"):
        return construct.aux_key(st) == t
    if t.startswith("pick:"):
        return t in construct.pick_keys(st)
    return st.get("rule") == t


def _findings(q):
    """What the procedure check would report of one anchor problem's trace:
    its replay and its figure (procedure/check.py, the one replay)."""
    import check
    c = check.Checker(str(PROC.parent))
    c.errors = []
    env = {"given": q["givens"]}
    for t in q["traces"]:
        try:
            c.steps_ok(q["id"], t["steps"], env, P)
        except Exception as e:      # a replay that cannot run is a finding
            c.errors.append(str(e))
        c.errors += P.figure_findings(q["givens"], t["steps"])
    return c.errors


def build(bank, atom, t, o, qid, extra=()):
    """A written anchor's problem and family: the step of occurrence `o` (as
    `occurrences` yields it) of problem `qid` of `bank`, posed alone on its
    own figure (module doc). `extra`: statements the source held at the step,
    given beside its premises so that a rival card has a binding (a pick's
    gate, `_gate`). tools/instances.py builds an anchor's other stored
    problems by it too."""
    st, vals, fig, drawn = o
    inner = None
    # a step concluding the impossible from premises about a figure is posed inside the supposition it closes:
    # no figure shows premises that cannot hold together, and the supposition's figure is drawn for them
    # (note 51). One on statements alone (ax.absurd) is posed on the statements, with no figure.
    closes = (fig is not None and P.PRODUCTIONS.get(st["rule"], {}).get("contradiction")
              and any(P.is_point(v) for v in vals) and not t.startswith("pick:"))
    if closes or (t.startswith("aux:") and (st.get("aux") or {}).get("for") == "suppose"):
        # a choice made for the supposition it refutes is posed with the supposition, taken whole with its
        # scope (note 147 §4): the supposition's premises are given, and only the choice keeps its field
        trace = next(tr["steps"] for tr in bank[qid]["traces"] if _holds(tr["steps"], st))
        _, scope = _container(trace, st)
        if len(scope) != 1:
            raise ValueError("a choice inside a supposition within a supposition")
        S = next(x for x in trace if x["id"] == scope[0])
        k0 = trace.index(S)
        vals = _values(S, bank[qid]["givens"], {x["id"]: x for x in trace[:k0]})
        drawn = [v for v in bank[qid]["givens"].values() if _is_drawn(v)] + \
            [x["result"] for x in trace[:k0] if _is_drawn(x.get("result"))]
        inner, st, fig = st, S, None
    after = None
    if inner is None and not t.startswith(("aux:", "pick:")):
        # a step whose premise is a denial of a denial reads what only a supposition brings (no statement of the
        # domain states a double denial; the supposition of a denial concludes one): it is posed after the
        # supposition, taken whole, so supposing comes before it as in every use (round-7 review F2)
        trace = next(tr["steps"] for tr in bank[qid]["traces"] if _holds(tr["steps"], st))
        _, scope = _container(trace, st)
        src = trace if not scope else None
        prem = [str(i).partition("#")[0][5:] for i in st.get("inputs") or [] if str(i).startswith("step:")]
        S = next((x for x in (src or []) if x["id"] in prem and x.get("kind") == "suppose"
                  and P.is_fact(x.get("result")) and x["result"][0] == "not" and P.is_fact(x["result"][1])
                  and x["result"][1][0] == "not"), None)
        if S is not None and len(st.get("inputs") or []) == 1:
            k0 = trace.index(S)
            vals = _values(S, bank[qid]["givens"], {x["id"]: x for x in trace[:k0]})
            drawn = [v for v in bank[qid]["givens"].values() if _is_drawn(v)] + \
                [x["result"] for x in trace[:k0] if _is_drawn(x.get("result"))]
            after, st, fig = st, S, None
    made = {}

    def made_points(sts):
        for x in sts:
            for r in P.result_points(x.get("result")):     # each point of a construction that makes several
                made.setdefault(r["pt"], {k: r[k] for k in ("pt", "at", "on") if k in r})
            made_points(x.get("expansion") or [])
    def holds(sts):
        return any(x is st or holds(x.get("expansion") or []) for x in sts)
    # the points of the one trace the step is taken from: each method
    # draws its own figure
    made_points(next(tr["steps"] for tr in bank[qid]["traces"] if holds(tr["steps"])))
    where = {**made, **{k: v for k, v in bank[qid]["givens"].items() if P.is_point(v)}, **(fig or {})}
    givens, refs, nf, no = {}, [], 0, 0
    for v in vals:
        if P.is_point(v):
            name = v["pt"]
        elif isinstance(v, dict):
            no += 1
            name = f"o{no}"
        else:
            nf += 1
            name = f"h{nf}"
        givens[name] = v
        refs.append(f"given:{name}")
    for v in extra:
        nf += 1
        givens[f"h{nf}"] = v
    for v in list(vals) + list(extra):
        # a statement given beside the premises brings the points it speaks of
        spoken = set(re.findall(r"[A-Z]", json.dumps(v))) if isinstance(v, list) and any(v is e for e in extra) else set()
        for k in sorted(points_in(v) | spoken):
            if k not in givens and k in where:
                givens[k] = where[k]
    # an auxiliary construction is posed with what it is for (note 147 §4); the figure is the one the step it
    # is for was taken in
    tail = []
    if t.startswith("aux:") and inner is None:
        tail, drawn = _slice(bank, qid, st, givens, where, holds, drawn)
    # a point the step's own reason speaks of is on the figure (§7.16 rule 1)
    said = " ".join((x.get("reason") or "").split(", so that: ")[0] for x in [st] + tail)
    makes = {p_["pt"] for x in [st] + tail for p_ in P.result_points(x.get("result"))}

    def made_in(sts):
        for x in sts:
            makes.update(p_["pt"] for p_ in P.result_points(x.get("result")))
            made_in(x.get("expansion") or [])
    made_in([st] + tail)
    # (a magnitude a given statement names is on the problem already, and an anchor of statements alone has
    # no figure to put a point on)
    stated = set(re.findall(r"[A-Z]", json.dumps([v for v in givens.values() if isinstance(v, list)])))
    figure = any(P.is_point(v) for v in givens.values())
    for w in re.findall(r"\b[A-Z]+\b", said) if figure else []:
        if set(w) <= set(where) | set(givens) and not set(w) <= stated:
            for k in w:
                at = tuple(where[k]["at"])
                if k not in givens and k not in makes and not any(
                        P.same_place(at, tuple(v["at"])) for v in givens.values() if P.is_point(v)):
                    givens[k] = where[k]
    # the straight lines and circles drawn on those points when the step
    # was made, so that what the step speaks of is on the figure (§7.16
    # rule 1)
    # and the stated straight lines through them (a datum, note 61 F2):
    # each one through two of the step's points comes with its own points
    lines = [v for v in bank[qid]["givens"].values()
             if isinstance(v, list) and v and v[0] in P.POSITIONAL_FACTS]
    # and the straight lines the source's constructions put their points on
    # before the step (P.step_lines: a point cut off from a line lies on it),
    # which the source figure holds exactly, so they are data here too
    src = next(tr["steps"] for tr in bank[qid]["traces"] if holds(tr["steps"]))
    for x, xv, _, _ in _walk(src, bank[qid]["givens"], {}, None, None, []):
        if x is st:
            break
        for L in P.step_lines(x["rule"], xv, x.get("result")):
            if len(L) >= 3 and L <= set(where):
                o = ["line", P.order_on_line(sorted(L), {k: tuple(where[k]["at"]) for k in L})]
                if not any(set(o[1]) <= set(m[1]) for m in lines):
                    lines.append(o)
    # nothing given speaks of a point the slice itself makes: that would give the point away
    ours = {x["pt"] for y in [st] + tail for x in P.result_points(y.get("result"))} if tail else set()
    if ours:
        lines = [L for L in lines if not set(L[1]) & ours]
        drawn = [d for d in drawn if not points_in(d) & ours]
        where = {k: v for k, v in where.items() if k not in ours}
    have = {k for k, v in givens.items() if P.is_point(v)}
    nd = nl = 0
    grew = True
    while grew:
        grew = False
        for o in drawn + lines:
            ps = points_in(o) if not isinstance(o, list) else set(o[1])
            # a drawn straight line passes through every point a stated
            # line puts on it
            on = set(ps)
            if not isinstance(o, list) and "circle" not in o:
                for L in lines:
                    if len(set(L[1]) & ps) >= 2:
                        on |= set(L[1])
            if not isinstance(o, list):
                # and through every point marked or taken on it
                on |= {k for k, v in where.items() if o in (v.get("on") or [])}
            if len(on & have) >= 2 and o not in givens.values() and ps <= set(where):
                for k in sorted(ps - have):
                    givens[k] = where[k]
                have |= ps
                if isinstance(o, list):
                    nl += 1
                    givens[f"l{nl}"] = o
                else:
                    nd += 1
                    givens[f"d{nd}"] = o
                grew = True
    # a given premise comes with the straight lines it speaks of: in the source they were on the figure when
    # it was used, drawn there by a given segment or by the construction that made it (a figure a
    # construction draws whole, such as a square, is no segment of the drawn list)
    segs = lambda: [("seg", v["seg"][0], v["seg"][-1]) for v in givens.values() if isinstance(v, dict) and "seg" in v]
    m_ = {k: tuple(v["at"]) for k, v in givens.items() if P.is_point(v)}
    for v in [v for v in list(givens.values()) if isinstance(v, list)]:
        for f in P.facts_of(v):
            for x, y in P._lines_named(f):
                if x in m_ and y in m_ and not P._covered(m_, segs(), x, y):
                    nd += 1
                    givens[f"d{nd}"] = {"seg": x + y}
    # the incidences the source figure holds on those straight lines (a
    # point marked or taken on one, a construction's point on one, a
    # stated line) become stated lines here: the anchor's figure is the
    # source's, so they are data, not readings (note 61 F2). A point lies
    # on a line here only where the source put it there exactly.
    pts_ = {k: tuple(v["at"]) for k, v in givens.items() if P.is_point(v)}
    # a line produced is given as drawn: from its start to the farthest of
    # the figure's points it reaches (a given ray is no drawn line here)
    for k, v in list(givens.items()):
        if k.startswith("d") and isinstance(v, dict) and "ray" in v and all(x in pts_ for x in v["ray"]):
            a, b = v["ray"]
            u = P.sub(pts_[b], pts_[a])
            far = max((x for x, q in pts_.items()
                       if abs(P.cross(u, P.sub(q, pts_[a]))) <= 1e-9 * max(1.0, P.dot(u, u))),
                      key=lambda x: P.dot(P.sub(pts_[x], pts_[a]), u))
            givens[k] = {"seg": "".join(sorted(a + far))}
    # a given may be one fact or several (a step's conjunction carried in)
    stated = [set(f[1]) for v in givens.values() if isinstance(v, list)
              for f in P.facts_of(v) if f[0] in P.POSITIONAL_FACTS]
    for o in [v for v in list(givens.values()) if isinstance(v, dict) and ("seg" in v or "ray" in v)]:
        a, b = (o.get("seg") or o.get("ray"))[0], (o.get("seg") or o.get("ray"))[-1]
        if a not in pts_ or b not in pts_:
            continue
        u = P.sub(pts_[b], pts_[a])
        on = [k for k, q in pts_.items()
              if abs(P.cross(u, P.sub(q, pts_[a]))) <= 1e-9 * max(1.0, P.dot(u, u))]
        if len(on) >= 3 and not any(set(on) <= L for L in stated):
            on.sort(key=lambda k: P.dot(P.sub(pts_[k], pts_[a]), u))
            nl += 1
            givens[f"l{nl}"] = ["line", "".join(on)]
            stated.append(set(on))
    step = {"id": "s1", "rule": st["rule"], "inputs": refs, **{k: st[k] for k in ("result", "reason") if k in st}}
    for k in ("kind", "options", "feature", "pick", "free", "aux"):
        if k in st:
            step[k] = copy.deepcopy(st[k])
    if st.get("kind") == "suppose":
        # a supposition is posed whole: what it supposes, its figure and its argument (note 51)
        for k in ("supposed", "figure"):
            if k in st:
                step[k] = copy.deepcopy(st[k])
        step["expansion"] = _bring_in(st["expansion"], bank[qid]["givens"], givens)
        if inner is not None:
            # only the choice keeps its field (its id is its source id: the scope is copied whole)
            aux = copy.deepcopy(inner.get("aux"))
            _plain(step["expansion"])
            if aux and t.startswith("aux:"):
                next(z for z in step["expansion"] if z["id"] == inner["id"])["aux"] = aux
    if not t.startswith("pick:"):
        step.pop("pick", None)   # one application of the rule on its premises: no rival to pick among
    elif isinstance(step.get("pick"), dict):
        # the anchor poses the one kind it anchors: a source step using several kinds of the card's
        # conclusion carries one unit per kind (note 149 R1), and the anchor isolates this one
        step["pick"] = dict(step["pick"], goal=t[len("pick:"):].rsplit(":", 1)[0])
    if not t.startswith("aux:"):
        step.pop("aux", None)
    if after is not None:
        tail = [{"id": "s2", "rule": after["rule"], "inputs": ["step:s1"],
                 **{k: after[k] for k in ("result", "reason") if k in after}}]
    steps = [step] + tail
    # a straight line the step speaks of between two points of the
    # figure, and not drawn, is joined once both its ends are there: joining is base, so the
    # anchor still isolates its one atom (§7.16 rule 1; P step 4)
    res = step.get("result")
    # the points the step makes: one point, or each point of a construction
    # that makes several, which a later step takes as "step:s1#X"
    # (and, in an auxiliary construction's slice, each point a later step makes)
    maker = {}
    for x in steps:
        r = x.get("result")
        for p in P.result_points(r):
            maker.setdefault(p["pt"], f"step:{x['id']}" + ("" if P.is_point(r) else "#" + p["pt"]))
    made = set(maker)
    for _ in range(12):
        pairs = []
        joined = {"".join(sorted(x["result"]["seg"])) for x in steps[1:] if x["rule"] == "g.join" and "seg" in (x.get("result") or {})}
        for f in P.figure_findings(givens, steps):
            if f.startswith("given "):
                continue        # a premise's lines come with the figure, above
            m = re.search(r"straight line ([A-Z]{2}), which is not drawn", f) or \
                re.search(r"whose side ([A-Z]{2}) is not drawn", f)
            if m and set(m.group(1)) <= set(givens) | made:
                pr = "".join(sorted(m.group(1)))
                if pr not in pairs and pr not in joined:
                    pairs.append(pr)
        if not pairs:
            break
        for pr in pairs:
            # drawn as soon as both its ends are on the figure, before any step that speaks of it
            ins = [f"given:{x}" if x in givens else maker[x] for x in pr]
            at = max([1] + [1 + next(n for n, z in enumerate(steps) if z["id"] == r.partition("#")[0][5:])
                            for r in ins if r.startswith("step:")])
            steps.insert(at, {"id": "new", "rule": "g.join", "inputs": ins, "result": {"seg": pr}, "reason": f"join {pr}"})
            new = {z["id"]: f"s{n + 1}" for n, z in enumerate(steps) if z["id"] != "new"}
            for n, z in enumerate(steps):
                z["inputs"] = [(f"step:{new[r[5:].partition('#')[0]]}" + ("#" + r.partition("#")[2] if "#" in r else ""))
                               if r.startswith("step:") else r for r in z["inputs"]]
            for n, z in enumerate(steps):
                z["id"] = f"s{n + 1}"
            maker = {k: (f"step:{new[v[5:].partition('#')[0]]}" + ("#" + v.partition("#")[2] if "#" in v else ""))
                     for k, v in maker.items()}
    aid = f"anchor.{atom}"
    problem = {"id": aid, "family": aid, "item": None, "anchor_of": st["rule"], "written_anchor": atom,
                    "taken_from": qid, "params": {}, "givens": givens,
                    "traces": [{"method": "one_step", "steps": steps}]}
    _own_text(steps, givens)
    fam = {"id": aid, "kind": "anchor", "rule": (inner or after or st)["rule"], "givens": sorted(givens),
           **({"rival_givens": [k for k, v in givens.items() if any(v is e for e in extra)]} if extra else {}),
           "about": (f"{(inner or st)['rule']} with what it is made for, and the steps between, on given premises "
                     f"(note 147 §4)" if t.startswith("aux:") else
                     f"one application of {after['rule']} on the supposition that brings its premise (P step 4 anchor, "
                     f"outside the support of D)" if after is not None else
                     f"one application of {st['rule']} on given premises (P step 4 anchor, outside the support of D)"),
           # the player's goal is the step's result as the trace stores it, phrased by the kit's goal()
           # (note 15 §7.18 rule 1); a decision's result is its answer, so its goal is what it decides
           "requested": None,
           "goal": {"decide": step.get("feature") or "", "plan": step["rule"] == "plan"}
           if step.get("kind") == "decision" else (tail[-1] if tail else step).get("result"),
           "params": {}, "constraints": [], "fixed": {},
           **({"within": "suppose"} if inner is not None and not t.startswith("aux:") else {}),
           **({"after": "suppose"} if after is not None else {}),
           "checker": "aux" if t.startswith("aux:") else "suppose" if t == "suppose" else "anchor"}
    return problem, fam


def _holds(sts, st):
    return any(x is st or _holds(x.get("expansion") or [], st) for x in sts)


def _own_text(steps, givens):
    """An anchor's reasons say only what its own steps do: the purpose a source step's reason carried (the
    step of the source it was made for) is cut, and `_gate` writes the anchor's own; a note on a free choice
    stays only where every point it names is on the anchor's figure (P §7.16 rules 1, 2)."""
    names = {k for k, v in givens.items() if P.is_point(v)}
    for z in steps:
        for r in P.result_points(z.get("result")):
            names.add(r["pt"])

    def walk(sts):
        for z in sts:
            yield z
            yield from walk(z.get("expansion") or [])
    every = list(walk(steps))
    for z in every:
        names |= set((z.get("figure") or {}).keys()) if isinstance(z.get("figure"), dict) else set()
    for z in every:
        if isinstance(z.get("reason"), str):
            z["reason"] = z["reason"].split(", so that: ")[0]
        if "free" in z and not all(set(w) <= names for w in re.findall(r"\b[A-Z]+\b", z["free"])):
            z.pop("free")


def _walk_all(sts):
    for z in sts:
        yield z
        yield from _walk_all(z.get("expansion") or [])


def _path(sts, target, pre=()):
    for z in sts:
        if z is target:
            return pre + (z["id"],)
        got = _path(z.get("expansion") or [], target, pre + (z["id"],))
        if got:
            return got
    return None


def _at_path(sts, path):
    z = next(x for x in sts if x["id"] == path[0])
    return z if len(path) == 1 else _at_path(z.get("expansion") or [], path[1:])


def _source_facts(bank, qid, st):
    """The statements true on the source's figure when step st is made: its givens' and those its top-level
    steps concluded before st, or before the supposition st lies in (a supposition's statements are not true
    on the figure). Where points lie is the figure, not a statement, and is left out."""
    import menus
    trace = next(tr["steps"] for tr in bank[qid]["traces"] if _holds(tr["steps"], st))
    top = next(x for x in trace if x is st or _holds(x.get("expansion") or [], st))
    out = []
    for v in bank[qid]["givens"].values():
        out += [f for f in P.facts_of(v) or [] if f[0] not in P.POSITIONAL_FACTS]
    for x in trace[:trace.index(top)]:
        if x.get("kind") != "suppose":
            out += [f for f in P.facts_of(x.get("result")) or [] if f[0] not in P.POSITIONAL_FACTS]
    seen, res = set(), []
    for f in out:
        if json.dumps(f) not in seen:
            seen.add(json.dumps(f))
            res.append(f)
    return res


def _pick_menu(q, t):
    """The anchored pick's menu computed on the anchor itself: the card and each of the library's rivals for
    the key (definitions_hook.rivals) that has a binding there concluding a statement of the needed kind.
    None when no rival has one."""
    import menus
    import definitions_hook
    steps = q["traces"][0]["steps"]
    target = next(z for z in _walk_all(steps) if "pick" in z)
    goal = t[len("pick:"):].rsplit(":", 1)[0]
    kinds = P.kinds_of(target["result"]) if goal == "any" else frozenset(goal.split("+"))
    # what is accessible on the anchor is a part of what was at the source step, and a binding only needs
    # more as it reads more, so only a rival on the source's menu can bind here
    src_menu = set((target.get("pick") or {}).get("menu") or [])
    cards = [c for c in definitions_hook.rivals(t) if c in src_menu]
    found, unsettled = menus.bindings_at(steps, q["givens"], target, cards, frozenset(kinds))
    if not found:
        return None, target
    pk = {"goal": goal, "menu": sorted({target["rule"]} | set(found))}
    if unsettled:
        pk["complete"] = False
    return pk, target


def _tiers(q, bank, qid, st):
    """The statements to give beside an anchor's premises, tried in turn: none; those the source held at the
    step on points the anchor already has; all the source held there (`_source_facts`)."""
    src = _source_facts(bank, qid, st)
    given = [json.dumps(v) for v in q["givens"].values()]
    have = {k for k, v in q["givens"].items() if P.is_point(v)}
    fresh = [f for f in src if json.dumps(f) not in given and json.dumps([f]) not in given]
    near = [f for f in fresh if set(re.findall(r"[A-Z]", json.dumps(f))) <= have]
    return [()] + ([tuple(near)] if near else []) + ([tuple(fresh)] if len(fresh) > len(near) else [])


def _aux_made(q, t):
    """None when the anchor's where-step chooses on the anchor itself, else why not: its purpose recomputed
    there (tools/purposes.py) still makes it a choice, and it has a binding there other than the solution's
    (a search that cannot settle this does not refuse). Writes the recomputed purpose and reason."""
    import purposes
    steps = q["traces"][0]["steps"]
    target = next(z for z in _walk_all(steps) if construct.aux_key(z) == t)
    path = _path(steps, target)
    c = copy.deepcopy(q)
    purposes.annotate(c)
    mine = _at_path(c["traces"][0]["steps"], path)
    if construct.aux_key(mine) != t:
        return "the step makes no choice on the anchor"
    target["aux"], target["reason"] = mine["aux"], mine["reason"]
    if purposes._forced(steps, q["givens"], target):
        return "the step has one possible binding on the anchor"
    return None


def _gate(built, t, bank, atom, o, qid):
    """A written anchor certifies its unit only where the choice is made on the anchor itself (P §7.15 items 7,
    13; note 147 §4): a pick's menu, recomputed on the anchor, holds a rival, and a where-to-apply step, its
    purpose recomputed on the anchor, still chooses, with a binding there other than the one the solution
    takes. Where the premises alone leave no rival or no other binding, the anchor is posed with the
    statements the source held at the step (`_tiers`), the wrong bindings among them. Raises ValueError
    otherwise, so that another occurrence is taken."""
    if not (t.startswith("pick:") or t.startswith("aux:")):
        return built
    q, fam = built
    why = None
    for extra in _tiers(q, bank, qid, o[0]):
        if extra:
            q, fam = build(bank, atom, t, o, qid, extra)
            if _findings(q):
                continue
        if t.startswith("pick:"):
            pk, target = _pick_menu(q, t)
            if pk is not None:
                target["pick"] = pk
                return q, fam
            why = "no rival card has a binding on the anchor"
        else:
            why = _aux_made(q, t)
            if why is None:
                return q, fam
    raise ValueError(f"{t}: {why}")


def _values(x, givens, byid):
    """The value of each input of a top-level step (a supposition, which `_walk` enters rather than yields)."""
    out = []
    for ref in x["inputs"]:
        r, _, comp = str(ref).partition("#")
        kind, _, name = r.partition(":")
        if kind not in ("given", "step"):
            raise ValueError("a supposition within a supposition reads its scope's own inputs")
        v = givens[name] if kind == "given" else byid[name]["result"]
        out.append((P.component(v, comp) if isinstance(v, dict) else v[int(comp)]) if comp else v)
    return out


def _fresh(pre, givens):
    """The next name o# or h# not yet among the givens."""
    n = 1
    while f"{pre}{n}" in givens:
        n += 1
    return f"{pre}{n}"


def _bring_in(expansion, source, givens):
    """A copy of a scope's steps, which read the source problem's givens by name, reading them under this
    figure's names instead: each one comes in as a given here (a point by its letter, an object or a fact
    under the next free o# or h#, or the name it already has)."""
    out = copy.deepcopy(expansion)

    def rename(sts):
        for z in sts:
            for n_, ref in enumerate(z.get("inputs") or []):
                r, _, comp = str(ref).partition("#")
                if not r.startswith("given:"):
                    continue
                v = source[r[6:]]
                if P.is_point(v):
                    name = v["pt"]
                    v = {q: v[q] for q in ("pt", "at", "on") if q in v}
                else:
                    name = next((k for k, w in givens.items() if w == v), None)
                    if name is None:
                        name = _fresh("o" if isinstance(v, dict) else "h", givens)
                givens.setdefault(name, v)
                z["inputs"][n_] = f"given:{name}" + (f"#{comp}" if comp else "")
            rename(z.get("expansion") or [])
    rename(out)
    return out


def _plain(sts):
    """The steps without their picks and choices, in every scope."""
    for z in sts:
        z.pop("pick", None)
        z.pop("aux", None)
        _plain(z.get("expansion") or [])
    return sts


def _container(steps, st, scope=()):
    """The list of steps that holds st, and the path of supposition ids to it."""
    for x in steps:
        if x is st:
            return steps, scope
        if x.get("expansion"):
            got = _container(x["expansion"], st, scope + (x["id"],))
            if got:
                return got
    return None


def _slice(bank, qid, st, givens, where, holds, drawn):
    """An auxiliary construction is posed with what it is made for (note 147 §4): the steps of the source from
    the construction to the step it is for, each one the construction reaches and that step reads, with every
    other input given. Only the construction carries `aux`; no step keeps a pick (its premises are given)."""
    trace = next(tr["steps"] for tr in bank[qid]["traces"] if holds(tr["steps"]))
    occ = {id(x): xv for x, xv, _, _ in _walk(trace, bank[qid]["givens"], {}, None, None, [])}
    # the steps of the construction's own scope (a construction made inside a supposition is posed on the
    # supposition's figure, its premises given), and the step it is for among them; a step inside a further
    # supposition is reached through that supposition, which the slice takes whole
    src, scope = _container(trace, st)
    path = st["aux"]["at"].split("/")
    if path[:len(scope)] != list(scope) or len(path) == len(scope):
        raise ValueError("the step the construction is for is outside its scope")
    at = path[len(scope)]
    byid = {x["id"]: x for x in src}
    anc, todo = set(), [at]
    while todo:
        y = todo.pop()
        if y in anc or y not in byid:
            continue
        anc.add(y)
        todo += [str(i).partition("#")[0][5:] for i in byid[y].get("inputs") or [] if str(i).startswith("step:")]
    k = next(n for n, x in enumerate(src) if x is st)
    if at == st["id"]:
        # the step ends its scope's argument (it refutes the supposition): it is posed alone, on what was drawn
        return [], drawn
    # the steps the choice reaches (note 147 §4: through its product, or a joined line's two ends); a step the
    # purpose reads that the choice does not reach is no part of doing it, and its result is given
    ends = set(st["result"]["seg"]) if st["rule"] == "g.join" and isinstance(st.get("result"), dict) \
        and "seg" in st["result"] else set()
    reached = {st["id"]}
    for x in src[k + 1:]:
        refs = {str(i).partition("#")[0][5:] for i in x.get("inputs") or [] if str(i).startswith("step:")}
        vals = occ[id(x)] if id(x) in occ else []
        pts = {v["pt"] for v in vals if P.is_point(v)}
        if refs & reached or (ends and ends <= pts):
            reached.add(x["id"])
    anc = {y for y in anc if y in reached or y == at}
    ids = {st["id"]: "s1"}
    steps = [None]
    for x in src[k + 1:]:
        # the steps the purpose reads, and the base drawing on what the slice has made before it (the lines the
        # purpose speaks of through the construction's points, drawn as the source drew them)
        drawing = x["rule"] in P.BASE and any(str(i).partition("#")[0][5:] in ids
                                              for i in x.get("inputs") or [] if str(i).startswith("step:"))
        if x["id"] not in anc and not drawing:
            continue
        ins = []
        for ref, v in zip(x["inputs"], occ[id(x)] if id(x) in occ else _values(x, bank[qid]["givens"], byid)):
            r, _, comp = str(ref).partition("#")
            if r.startswith("step:") and r[5:] in ids:
                ins.append(f"step:{ids[r[5:]]}" + (f"#{comp}" if comp else ""))
                continue
            if isinstance(v, dict) and "pt" in v:
                # a point a construction made comes with the facts it guarantees, which a later step may read
                name = v["pt"]
                v = {q: v[q] for q in ("pt", "at", "on", "facts") if q in v}
            else:
                name = _fresh("o" if isinstance(v, dict) else "h", givens)
            givens.setdefault(name, v)
            if isinstance(v, dict) and v.get("facts") and P.is_point(givens[name]):
                givens[name].setdefault("facts", v["facts"])   # the point given before without them
            ins.append(f"given:{name}")
            # the points a given fact speaks of are on the figure, so the lines it speaks of can be drawn there
            spoken = set(re.findall(r"[A-Z]", json.dumps(v))) if isinstance(v, list) else set()
            for p in sorted(points_in(v) | spoken):
                if p not in givens and p in where:
                    givens[p] = where[p]
        sid = f"s{len(steps) + 1}"
        ids[x["id"]] = sid
        y = {"id": sid, "rule": x["rule"], "inputs": ins, **{q: x[q] for q in ("result", "reason") if q in x}}
        for q in ("kind", "options", "feature", "free", "supposed", "figure"):
            if q in x:
                y[q] = copy.deepcopy(x[q])
        if x.get("expansion"):
            # an argument the slice takes whole keeps no pick or choice of its own: only the construction is posed
            y["expansion"] = _plain(_bring_in(x["expansion"], bank[qid]["givens"], givens))
        steps.append(y)
        if x["id"] == at:
            # what was drawn before the step it is for, less what the slice itself draws
            # and less anything through a point the slice makes, which would give that point away
            made = [st.get("result")] + [z.get("result") for z in steps[1:]]
            pts = {p["pt"] for r in made for p in P.result_points(r)}
            before = drawn + [z["result"] for z in src[k:src.index(x)] if _is_drawn(z.get("result"))]
            return steps[1:], [d for d in before if d not in made and not points_in(d) & pts]
    raise ValueError("the step the construction is for is not after it")


def main():
    for f in (PROC / "bank").glob("anchor.*.json"):
        f.unlink()
    bank = {}
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        bank[q["id"]] = q
    # the anchor families are this stage's own output, apart from the domain's
    # chosen families (note 66 §6 item 4)
    fams = []
    rws = construct.rows([bank[k] for k in sorted(bank)], P)
    spl = construct.split(rws, P)

    cache = {}

    def write(atom, row, t):
        # the problem written for an atom is a function of the atom alone (below), so each is built once
        if (atom, t) not in cache:
            cache[(atom, t)] = _write(atom, row, t)
        return cache[(atom, t)]

    def _write(atom, row, t):
        if t == "suppose":
            # supposing the contrary is posed with the argument it opens: each supposition made at the top of
            # a stored solution, its premises given (note 51); the one holding the fewest other skills is taken
            cands = [(k, o) for k in sorted(bank) for o in suppositions(bank[k])]
        else:
            # every occurrence in the bank, in one order whatever row placed the atom, so that the problem
            # written for an atom is a function of the atom alone (the check rebuilds the order from the stored
            # problem); a step carrying fewer picks first, so that a pick is posed on a step that makes it alone
            # where one does (note 149 R1: a step using several conclusion kinds carries one key per kind)
            cands = [(k, o) for k in sorted(bank) for o in occurrences(bank[k]) if _matches(o[0], t) and _usable(o[1])]
            # an occurrence outside any supposition first: its premises hold on the figure it is posed on
            cands.sort(key=lambda c: (c[1][2] is not None, len(construct.pick_keys(c[1][0]))))
        # the first occurrence whose anchor replays cleanly on its own figure
        # (at its own scale a reading the source made can fall within the
        # margin); the first one otherwise, for the check to report
        # A choice made for a later step (note 147 §4) is posed by the clean occurrence whose slice holds the
        # fewest other skills: what lies between the choice and what it is for differs from one occurrence to
        # the next, and the skill comes after only what doing it always involves (P, locked: "A comes before
        # B when doing B always involves doing A").
        built, first, best, always = None, None, None, None  # always: a choice posed from several uses
        for k, o in cands:
            try:
                built = _gate(build(bank, atom, t, o, k), t, bank, atom, o, k)
            except ValueError:
                continue        # an occurrence that cannot be posed alone, or whose choice its anchor does not make
            first = first or built
            if not _findings(built[0]):
                if not (t.startswith("aux:") or t == "suppose"):
                    break
                types = set(construct.step_types(built[0]["traces"][0]["steps"], P))
                always = True
                if best is None or len(types) < best[0]:
                    best = (len(types), built)
        else:
            built = best[1] if best else first
        if built is None:
            return None
        if always is not None and built is (best and best[1]):
            # The skill comes after only what every use of it involves (P, locked). Its rule's argument is the
            # step it serves (note 151 §4 (b)), which ranges over the subject, not over the bank: what one use
            # involves beyond the operation itself varies with that step, and an intersection over the bank's
            # few uses would be co-occurrence (§7.15 item 9). So every use involves the operation (where it is
            # not base) and nothing else; the rest of the posed slice is this problem's own prerequisites
            # beyond the skill's (design A5: posed once the player has them), never edges. A supposition is
            # closed by whatever contradiction its argument reaches, so it fixes nothing beyond itself.
            own = {t} | ({t[4:]} if t.startswith("aux:") else set())
            beyond = sorted(set(construct.step_types(built[0]["traces"][0]["steps"], P)) - own)
            if beyond:
                built[0]["beyond"] = beyond
        if built[1].get("within") or built[1].get("after"):
            # posed inside the supposition it closes, or after the supposition that brings its premise: the
            # supposition comes before it (doing it always involves supposing), and the argument's other steps are this problem's own prerequisites, not edges
            beyond = sorted(set(construct.step_types(built[0]["traces"][0]["steps"], P)) - {t, "suppose"})
            if beyond:
                built[0]["beyond"] = beyond
        fams.append(built[1])
        return built[0]

    an = construct.anchor_order(rws, construct.atom_of(spl), write, P)
    written = list(an["problems"])
    # An atom a sampled problem anchors is still a node of the DAG, whose edges are containment (§7.13): that
    # problem's family contains far more than the atom, so the atom's own node has a generated gate, which
    # needs one concrete item (§7.15 item 7). Its written single step is that item.
    own = {q["id"] for q in written}
    for a, qid in sorted(an["anchors"].items()):
        if qid in own or len(spl["atoms"][a]["steps"]) != 1:
            continue
        t = spl["atoms"][a]["steps"][0]
        rows_ = [r for r in sorted(rws) if r.split("/", 1)[0] == qid and t in rws[r]]
        q = write(a, rows_[0], t) if rows_ else None
        if q is not None:
            written.append(q)
    for q in written:
        (PROC / "bank" / f"{q['id']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
    # write() runs each time the order tries an atom; the family of each written anchor is kept once
    kept = {q["family"] for q in written}
    fams = list({f["id"]: f for f in fams if f["id"] in kept}.values())
    (PROC / "anchor_families.json").write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    (PROC / "split.json").write_text(json.dumps(spl, indent=1) + "\n")
    (PROC / "anchors.json").write_text(json.dumps({"order": an["order"], "anchors": an["anchors"]}, indent=1) + "\n")
    print(f"{len(spl['atoms'])} atoms; {len(an['order']) - len(an['problems'])} anchored by sampled problems; "
          f"{len(written)} anchors written ({len(written) - len(an['problems'])} for atoms a sampled problem anchors)")


if __name__ == "__main__":
    main()
