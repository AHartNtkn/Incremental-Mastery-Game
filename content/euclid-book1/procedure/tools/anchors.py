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
    if t.startswith("pick:"):
        pk = st.get("pick")
        return isinstance(pk, dict) and f"pick:{pk.get('goal')}:{st.get('rule')}" == t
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


def build(bank, atom, t, o, qid):
    """A written anchor's problem and family: the step of occurrence `o` (as
    `occurrences` yields it) of problem `qid` of `bank`, posed alone on its
    own figure (module doc). tools/instances.py builds an anchor's other
    stored problems by it too."""
    st, vals, fig, drawn = o
    made = {}

    def made_points(sts):
        for x in sts:
            r = x.get("result")
            if P.is_point(r):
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
    for v in vals:
        for k in sorted(points_in(v)):
            if k not in givens and k in where:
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
    for k in ("kind", "options", "feature", "pick", "free"):
        if k in st:
            step[k] = st[k]
    if not t.startswith("pick:"):
        step.pop("pick", None)   # one application of the rule on its premises: no rival to pick among
    steps = [step]
    # a straight line the step speaks of between two points of the
    # figure, and not drawn, is joined after it: joining is base, so the
    # anchor still isolates its one atom (§7.16 rule 1; P step 4)
    res = step.get("result")
    # the points the step makes: one point, or each point of a construction
    # that makes several, which a later step takes as "step:s1#X"
    made = {x["pt"] for x in P.result_points(res)}
    several = not P.is_point(res)
    for _ in range(12):
        pairs = []
        joined = {"".join(sorted(x["result"]["seg"])) for x in steps[1:]}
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
            steps.append({"id": f"s{len(steps) + 1}", "rule": "g.join",
                          "inputs": [f"given:{x}" if x in givens else ("step:s1#" + x if several else "step:s1") for x in pr],
                          "result": {"seg": pr}, "reason": f"join {pr}"})
    aid = f"anchor.{atom}"
    problem = {"id": aid, "family": aid, "item": None, "anchor_of": st["rule"], "written_anchor": atom,
                    "taken_from": qid, "params": {}, "givens": givens,
                    "traces": [{"method": "one_step", "steps": steps}]}
    fam = {"id": aid, "kind": "anchor", "rule": st["rule"], "givens": sorted(givens),
           "about": f"one application of {st['rule']} on given premises (P step 4 anchor, outside the support of D)",
           # the player's goal is the step's result as the trace stores it, phrased by the kit's goal()
           # (note 15 §7.18 rule 1); a decision's result is its answer, so its goal is what it decides
           "requested": None,
           "goal": {"decide": step.get("feature") or "", "plan": step["rule"] == "plan"}
           if step.get("kind") == "decision" else step.get("result"),
           "params": {}, "constraints": [], "fixed": {}, "checker": "anchor"}
    return problem, fam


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

    def write(atom, row, t):
        if t == "suppose":
            return None     # a scope has steps of its own: no single-step anchor (note 51)
        qid, method = row.split("/", 1)
        q = bank[qid]
        # the row's own occurrences first, then the bank's
        cands = [(qid, o) for o in occurrences({**q, "traces": [x for x in q["traces"] if x.get("method", "?") == method]})
                 if _matches(o[0], t) and _usable(o[1])]
        cands += [(k, o) for k in sorted(bank) for o in occurrences(bank[k]) if _matches(o[0], t) and _usable(o[1])]
        # the first occurrence whose anchor replays cleanly on its own figure
        # (at its own scale a reading the source made can fall within the
        # margin); the first one otherwise, for the check to report
        built = None
        for k, o in cands:
            built = build(bank, atom, t, o, k)
            if not _findings(built[0]):
                break
        else:
            built = build(bank, atom, t, cands[0][1], cands[0][0])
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
    (PROC / "anchor_families.json").write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    (PROC / "split.json").write_text(json.dumps(spl, indent=1) + "\n")
    (PROC / "anchors.json").write_text(json.dumps({"order": an["order"], "anchors": an["anchors"]}, indent=1) + "\n")
    print(f"{len(spl['atoms'])} atoms; {len(an['order']) - len(an['problems'])} anchored by sampled problems; "
          f"{len(written)} anchors written ({len(written) - len(an['problems'])} for atoms a sampled problem anchors)")


if __name__ == "__main__":
    main()
