"""What each auxiliary construction of a stored worked solution is for (note 147 §4; P §7.15 item 6).

    import purposes; purposes.annotate(q)      # tools/solve.py runs it on every bank problem it writes

Choosing where to apply a construction is a step of its own (P §7.15 item 6; the base productions'
declarations: "which points to join is a separate step"), and in a rider it is the step beyond its parts
that makes the combination a skill (the project lead, 12-07 00:18; note 147 C1). A base construction
(joining, producing, describing a circle, taking a point) is made for the first step its objects reach
that is a proposition, a taught construction or a lemma (productions.py PURPOSEFUL): a definition, an
axiom, a reading of the figure or a recognition only restates what the construction made, so the
search passes through them, as it passes through the base steps (marking a meeting) the construction
feeds. A construction reaches a step when the step takes its product, or the product of a step it
reached, as an input; a straight line joined is reached by a step that takes both its ends.

The step gets `aux: {"for": <that rule>, "at": <that step's path of ids>}` (a step inside a supposition is
reached through what the supposition takes in) and its reason says what it is for.
The unit is `aux:<construction>` (construct.aux_key): one rule, whose argument is the step it is for,
makes every such choice (note 151 §4), so the purpose goes into the reason and the anchor, not the key. A base gesture that reaches no such step
gets the first non-base step it reaches; one that reaches nothing is not a choice and gets no field. A
proposition-level step that reaches no later one is for the goal of its scope (the trace's last step, or
the supposition it refutes), unless the goal is its result or restates that result alone: every later step
that reads it reads nothing else but where points lie, neither a concluded statement nor a hypothesis
(note 147 §4).
A join that draws a straight line the taught construction making one of its ends
states (the perpendicular it drops, the parallel it draws, a side of the square it describes) carries
that construction out and is no choice either; nor is a step that has, where it is made, no binding but
the one taken (`_forced`).
Nothing here is typed by hand: rerun the trace stage.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trace import P  # noqa: E402

# the base gestures. A reading (rec.*) chooses nothing: no step takes it as an input (a production reads
# the positions it needs off the drawn figure), and which reading a step needs is that step's premises,
# its own skill (note 151 §4)
CONSTRUCTIONS = ("g.join", "g.produce", "g.circle", "g.point", "g.mark")


def chooses(rule):
    """Whether a step of this rule chooses where it applies (note 147 §4): a base gesture (which points to
    join, which meeting to mark), or a proposition, taught construction or lemma (which instance of it
    to bring about: its binding). A restatement's instance is fixed by the statement it is wanted for, which
    its pick unit tests (note 149)."""
    return rule in CONSTRUCTIONS or P.PURPOSEFUL(rule)


def _nodes(steps, givens, scope=(), outer=None, args=None):
    """Every step of a trace, scopes included, in order, as (key, step, what it reads): the key is its path of
    step ids (a scope's steps restart their ids), and what it reads is the set of step keys and the set of
    point names its inputs come from. Inside a supposition `arg:0` is the supposition itself, `arg:k` the
    scope's k-th input, and `fig:X` the point X of its figure."""
    out = []
    outer = {} if outer is None else outer
    for st in steps:
        key = scope + (st["id"],)
        keys, pts = set(), set()
        for i in st.get("inputs") or []:
            r, _, comp = str(i).partition("#")
            kind, _, name = r.partition(":")
            if kind == "given":
                if P.is_point(givens.get(name)):
                    pts.add(name)
            elif kind == "step":
                k = scope + (name,)
                keys.add(k)
                res = outer.get(k)
                pt = P.component(res, comp) if comp and isinstance(res, dict) else (None if comp else res)
                if P.is_point(pt):
                    pts.add(pt["pt"])
            elif kind == "arg" and args is not None:
                a = args[int(name)]
                keys |= a[0]
                pts |= a[1]
            elif kind == "fig" and len(name) == 1 and name.isupper():
                pts.add(name)
        out.append((key, st, keys, pts))
        outer[key] = st.get("result")
        if st.get("expansion"):
            # each input of the scope, apart: arg:k reads only what the scope's k-th input reads
            sub = [({key}, set())]
            for i in st.get("inputs") or []:
                one = _nodes([{"id": "_", "rule": "_", "inputs": [i]}], givens, scope, outer, args)[0]
                sub.append((one[2], one[3]))
            out += _nodes(st["expansion"], givens, key, outer, sub)
    return out


def _step_refs(st):
    return {str(i).partition("#")[0].partition(":")[2] for i in st.get("inputs") or [] if str(i).startswith("step:")}


def purpose(nodes, n, givens=None):
    """(rule, key) the construction nodes[n] is made for, or None."""
    ck, c, _, _ = nodes[n]
    reached = {ck}
    ends = set(c["result"]["seg"]) if c["rule"] == "g.join" and isinstance(c.get("result"), dict) and "seg" in c["result"] else None
    first = None
    # a base gesture made for nothing proposition-level is for the first taught step it reaches
    base = c["rule"] in CONSTRUCTIONS
    results = {k: st.get("result") for k, st, _, _ in nodes}
    for key, t, keys, pts in nodes[n + 1:]:
        if not (keys & reached or (ends and ends <= pts and _uses_line(t, keys, results, ends, givens or {}))):
            continue
        if t["rule"] in P.BASE or not P.PURPOSEFUL(t["rule"]):
            reached.add(key)
            if base and first is None and t["rule"] not in P.BASE and t["rule"] != "suppose":
                first = (t["rule"], key)
            continue
        return t["rule"], key
    if base or first is not None:
        return first
    # a proposition-level step no later one reaches: its instance is fixed only where its result is the
    # goal, or the goal restates that result alone (each later step reaching it reads nothing else but where
    # points lie: no concluded statement and no hypothesis). Otherwise the goal names the end of a chain whose middle the step chooses (the
    # magnitude a transitivity passes through, the instance that contradicts a supposition), and the step
    # is for the goal of its scope: the supposition it refutes, or the trace's last step
    if len(ck) > 1:
        # posed with the rest of the argument, to the step that ends it
        return "suppose", [k for k, _, _, _ in nodes if k[:-1] == ck[:-1]][-1]
    last = max((k for k, _, _, _ in nodes if len(k) == 1), key=lambda k: [x for x, *_ in nodes].index(k))
    if last == ck:
        return None
    # the chain of later steps that read the result, followed to the goal: the step is for the goal only if
    # the chain reaches it, and a step on the way combined the result with another statement
    chain, combined = {ck}, False
    for key, t, keys, pts in nodes[n + 1:]:
        if len(key) == 1 and keys & chain:
            if keys - chain or _reads_given_fact(t, givens or {}):
                combined = True
            chain.add(key)
    return ("goal", last) if combined and last in chain else None


def _reads_given_fact(t, givens):
    """Whether step t reads a given statement other than where points lie: a hypothesis is combined with the
    step's result as much as a concluded statement is, and the instance it needs is no more fixed by the goal."""
    for i in t.get("inputs") or []:
        r = str(i).partition("#")[0]
        if r.startswith("given:"):
            fs = P.facts_of(givens.get(r[6:]))
            if fs and any(f[0] not in P.POSITIONAL_FACTS for f in fs):
                return True
    return False


def _facts(r):
    if isinstance(r, list) and r and P.is_fact(r):
        return [r]
    if isinstance(r, list):
        return [f for f in r if P.is_fact(f)]
    if isinstance(r, dict):
        return [f for f in r.get("facts") or [] if P.is_fact(f)]
    return []


def _uses_line(t, keys, results, ends, givens):
    """Whether step t, which takes both ends of a joined straight line, uses that line: a fact it
    states or reads speaks of a straight line lying along it (a segment, an arm, a side, one of two
    parallels), or it takes a given line along it. Taking both points is not enough: a parallel drawn
    through one of them to another line takes both and never uses the line between them."""
    at = {k: tuple(v["at"]) for k, v in givens.items() if P.is_point(v)}
    for r in results.values():
        if isinstance(r, dict) and P.is_point(r):
            at[r["pt"]] = tuple(r["at"])
        elif isinstance(r, dict) and isinstance(r.get("points"), dict):
            at.update({k: tuple(v) for k, v in r["points"].items()})
    a, b = sorted(ends)
    if a not in at or b not in at:
        return True                      # nothing to read the line by: keep the reach
    along = lambda x: x in ends or (x in at and P.collinear(at[a], at[b], at[x]))
    facts = _facts(t.get("result"))
    for k in keys:
        facts += _facts(results.get(k))
    for i in t.get("inputs") or []:
        i = str(i)
        if i.startswith("given:"):
            v = givens.get(i[6:].partition("#")[0])
            facts += _facts(v)
            if isinstance(v, dict) and "seg" in v:
                facts.append(["line", "".join(v["seg"])])
    def squares(x):
        # a square on a line (S:XY) speaks of that line for this purpose: the square is described on it
        if isinstance(x, str):
            return [(x[2], x[3])] if len(x) == 4 and x[:2] in ("S:", "s:") else []
        return [p_ for y in x for p_ in squares(y)] if isinstance(x, list) else []
    for f in facts:
        pairs = _named(f) + squares(f) + ([(f[1][0], f[1][-1])] if f[0] == "line" and isinstance(f[1], str) else [])
        if any(along(x) and along(y) and x != y for x, y in pairs):
            return True
    return False


FIGURES = ("sq", "pg", "rh")


def _named(f):
    """The straight lines (as point pairs) a fact speaks of."""
    if not isinstance(f, list) or not f:
        return []
    if f[0] in FIGURES and len(f) == 2 and isinstance(f[1], str):
        v = f[1]
        return [(v[i], v[(i + 1) % len(v)]) for i in range(len(v))]
    if f[0] == "par" and all(isinstance(x, str) for x in f[1:]):
        return [(x[0], x[-1]) for x in f[1:]]
    return P._lines_named(f)


def _draws_its_figure(c, byid):  # byid: the results of the steps of c's own scope
    """Whether the join c draws a straight line that the construction making one of its ends states (the
    perpendicular it drops, the parallel it draws, a side of the square it describes): that carries out the
    taught construction, whose lines are drawn by joining, and is not a choice."""
    if c["rule"] != "g.join" or not isinstance(c.get("result"), dict) or "seg" not in c["result"]:
        return False
    x, y = c["result"]["seg"]
    for r in _step_refs(c):
        for f in P.facts_of((byid.get(r) or {}).get("result")) or []:
            if any({a, b} == {x, y} for a, b in _named(f)):
                return True
    return False


def _canon(r):
    """A result as what it brings about, whatever binding named it: its statements, its points' places and the
    objects it draws (a straight line by its two ends, either way)."""
    import json
    fs = sorted(json.dumps(P.norm(f)) for f in P.facts_of(r) or [])
    pts = sorted(tuple(round(c, 9) for c in p["at"]) for p in P.result_points(r))
    obj = None
    if isinstance(r, dict) and not P.is_point(r):
        obj = json.dumps({k: ("".join(sorted(v)) if k == "seg" else v) for k, v in r.items() if k in ("seg", "ray", "circle")},
                         sort_keys=True)
    return json.dumps([fs, pts, obj])


def _forced(steps, givens, s):
    """Whether step s has, where it is made, no binding but the one taken: then nothing is chosen there (a
    choice needs another option; note 147 §4). A search that cannot settle it (a production the search
    cannot run, or its budget spent) leaves the choice standing."""
    import menus
    ref = _canon(s.get("result"))
    found, unsettled = menus.bindings_at(steps, givens, s, [s["rule"]], lambda r: _canon(r) != ref)
    return not found and not unsettled


def annotate(q):
    """Give every auxiliary construction of q's traces its `aux` field and its reason's purpose."""
    for tr in q["traces"]:
        nodes = _nodes(tr["steps"], q["givens"])
        bykey = {key: st for key, st, _, _ in nodes}
        for n, (key, s, _, _) in enumerate(nodes):
            if not chooses(s["rule"]):
                continue
            got = purpose(nodes, n, q["givens"])
            s.pop("aux", None)
            byid = {k[-1]: v for k, v in bykey.items() if k[:-1] == key[:-1]}
            if got is None or _draws_its_figure(s, byid) or _forced(tr["steps"], q["givens"], s):
                continue
            rule, at = got
            # the step it is for, by its path of ids ("s6/s2": step s2 of the scope s6)
            s["aux"] = {"for": rule, "at": "/".join(at)}
            why = bykey[at].get("reason") or rule
            if " so that: " not in s["reason"]:
                s["reason"] = f"{s['reason']}, so that: {why}"
    return q
