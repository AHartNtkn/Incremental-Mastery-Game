"""Each skill's problems for Book I: the finite set the game poses for one DAG node (P, "A skill's problems").

    python3 tools/problems.py [--jobs J] [node ...]     (from content/euclid-book1/procedure; writes solved/<node>.json)

A skill's problems are written for it in problems/<node>.json, {"node": "<node id>", "problems": [...]}, each
in the form the skill's definition gives it (../skills.json, procedure/definitions.py):

  - a node whose skill is a family (a proof or construction on a figure): {"params": {...}, "why": "..."},
    the figure in the family's declared parameters (skills.json families[F].params);
  - a node whose skill is one step posed alone (a written anchor's family, kind "anchor"):
    {"from": "<family>", "params": {...}, "occurrence": k, "why": "..."}, the k-th (from 1) application of the
    step in the worked solutions of a figure of any family, posed alone on its own figure by the anchor's
    constructor (tools/anchors.py build): its premises become the givens and the step is the whole worked
    solution.

`why` says what the problem is for. This tool writes nothing a writer types. For every problem it writes the
worked solutions with the family's taught methods (tools/solve.py) and checks them as every stored worked
solution is checked (tools/sweep.py findings: the replay of every step, the figure findings, the family's
checker; the menus at inference sites, tools/menus.py; every gesture a commit the published conventions can
make), refusing a problem loudly with the reason, for the writer to rewrite:

  - Made for this skill: each problem has its own prerequisite skills, the node's own and any others its
    worked solutions use (procedure/prereqs.py needs_of computes them and they are stored with the problem
    as `needs`, the skills beyond the node's own prerequisites; the game poses it only once all are
    learned), and a family's problem is not already a problem of a skill in that set.
  - No problem repeats another of the set, and none is a sampled problem (those are examined only to find
    skills): compared by digest with skills.json's "sampled", never by reading the bank, which the problem
    side never sees (procedure/tasks.md). A step's problem taken from a sampled figure is refused too.

Over the set it reports, without refusing, the cases of the skill no problem shows (every unit it contains,
every option of every decision in it, every taught method) and SHORT by n where a player who has just opened
the lesson and learns nothing more can be posed fewer than POOL_PROBLEMS problems, at the fewest
(procedure/prereqs.py floor; theory/129).

solved/<node>.json holds each problem's worked solutions in the bank's format, as seeds 1..n. Seed 1, the
worked example, is the problem that shows the most of the skill among those the lesson can open on (procedure/prereqs.py
least: it is shown when the lesson opens), lettered as the family states it; every
other problem's points are renamed (tools/relabel.py: a set that letters every figure alike is passed by
copying the worked example's gestures, note 139), with its family's statement renamed the same way
(`posed`) and replayed by the same checks. A step's problem states its own goal (`own`).
"""
import argparse
import json
import multiprocessing as mp
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import sweep                   # noqa: E402
import menus as M              # noqa: E402
import anchors as AN           # noqa: E402
import relabel as RL           # noqa: E402
import construct               # noqa: E402
import prereqs as PR           # noqa: E402
from definitions import digest  # noqa: E402

solve, P = sweep.solve, sweep.P
SRC = PROC / "problems"
OUT = PROC / "solved"
# the skill side's handoff (procedure/definitions.py): the families, each step posed alone, the sampled digests
DEFS = json.loads((PROC.parent / "skills.json").read_text())
POOL_PROBLEMS = int(re.search(r"export const POOL_PROBLEMS = (\d+);",
                              (PROC.parents[2] / "game/src/core/constants.generated.ts").read_text()).group(1))


class Refused(Exception):
    pass


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, default=str)


def dag():
    d = json.loads((PROC.parent / "dag.json").read_text())
    return {n["id"]: n for n in d["nodes"]}, set(d["base"])


def is_step(fid):
    return (DEFS["families"].get(fid) or {}).get("kind") == "anchor"


# ---- a figure's worked solutions

def solved(fid, params):
    """(params after the snap, givens, traces) of a figure of the family, by its taught methods."""
    if fid not in solve.SOLVERS or is_step(fid):
        raise Refused(f"{fid} is not a family with taught methods")
    params = json.loads(json.dumps(params))   # the snap moves it in place
    P.RELATION_LOG.clear()
    try:
        g, traces = solve.SOLVERS[fid](params)
    except P.OutsideBox as e:
        raise Refused(f"the family's box leaves this figure out: {sweep.why(e)}")
    except Exception as e:      # the worked solution cannot be written at this figure
        raise Refused(f"no worked solution: {type(e).__name__} {str(e)[:160]}")
    g.pop("goal", None)
    if digest(g) in DEFS["sampled"].get(fid, ()):
        raise Refused("it is a sampled problem; those are examined only to find skills")
    return params, g, traces


def gestures_ok(fid, fam, g, stored):
    """Every gesture of the worked solutions is a commit its published template can make (the frame,
    TRANSLATE.md §1): a mark outside the commit's frame cannot be placed, and the item could not be posed."""
    import record as RC
    occ = RC.T.contexts([{"id": f"{fid}@candidate", "family": fid, "givens": g, "traces": stored}], {fid: fam})
    for rule, os_ in sorted(occ.items()):
        if not (P.PRODUCTIONS.get(rule) or {}).get("gesture"):
            continue
        for st, ctx in os_:
            for t, _, m, why in RC.T.counts(rule, st, ctx):
                if m is None:
                    raise Refused(f"{rule}: {t} cannot make the step: {why}")


def family_problem(fid, prob):
    params, g, traces = solved(fid, prob["params"])
    f = sweep.findings(fid, params, g, traces)
    if f != "pass":
        raise Refused(f)
    fam = sweep.FAMS[fid]
    try:
        for _, t in traces:
            M.menus_for_trace(t.steps, g, M.palette_of(fam),
                              P.read_by_check(fam, params, t.steps[-1]["result"], g, t.steps))
    except Exception as e:      # a menu that cannot be computed is a finding (tools/menus.py)
        raise Refused(f"menus: {type(e).__name__} {str(e)[:120]}")
    stored = [{"method": m, **({"case": t.case} if getattr(t, "case", None) else {}), "steps": t.steps}
              for m, t in traces]
    gestures_ok(fid, fam, g, stored)
    return {"params": params, "givens": g, "traces": stored}


def step_problem(fid, prob):
    """One step posed alone (module doc): the occurrence-th application of the step in the worked solutions of
    a figure of family `from`, built into a one-step problem by the anchor's constructor."""
    atom = fid[len("anchor."):]
    src = prob.get("from")
    if not src or src not in solve.SOLVERS:
        raise Refused(f"'from' names no family with taught methods: {src!r}")
    k = prob.get("occurrence", 1)
    _, g, traces = solved(src, prob["params"])
    q = {"id": "source", "family": src, "givens": g,
         "traces": [{"method": m, "steps": t.steps} for m, t in traces]}
    occ = [o for o in AN.occurrences(q) if AN._matches(o[0], atom) and AN._usable(o[1])]
    if not 1 <= k <= len(occ):
        raise Refused(f"the figure's worked solutions apply {atom} {len(occ)} times, so there is no occurrence {k}")
    a, f = AN.build({"source": q}, atom, atom, occ[k - 1], "source")
    bad = AN._findings(a)
    if bad:
        raise Refused(f"the step alone on its figure: {bad[0][:160]}")
    own = {"goal": f["goal"], "givens": f["givens"]}
    fam = {**DEFS["families"][fid], **own, "palette": {"full": True, "mask": []}}
    gestures_ok(fid, fam, a["givens"], a["traces"])
    return {"params": {}, "givens": a["givens"], "traces": a["traces"], "own": own}


def check(job):
    """One written problem: (node, k, the stored problem or the refusal's reason)."""
    nid, fid, k, prob = job
    try:
        if fid is None:
            # a generated gate (dag.py C3) defines its step by its forms, with no figure to pose it on
            raise Refused("the skill's definition names no family, so no problem of it can be built here; "
                          "report it to the skill side (procedure/tasks.md §3)")
        return nid, k, (step_problem if is_step(fid) else family_problem)(fid, prob)
    except Refused as e:
        return nid, k, str(e)


# ---- the set

def contained(node, nodes, base, stored):
    """The problem's prerequisites beyond the node's own (procedure/prereqs.py needs_of); refuses a problem
    whose worked solutions are not made for the node (module doc)."""
    nid = node["id"]
    try:
        needs, inside = PR.needs_of(nodes, base, nid, {u for tr in stored["traces"] for u in construct.step_types(tr["steps"], P)})
    except PR.Refused as e:
        raise Refused(str(e))
    lower = [nodes[x] for x in sorted(inside) if nodes[x]["composite"]]
    for tr in stored["traces"]:
        used = set(construct.step_types(tr["steps"], P))
        if node["composite"]:
            for y in lower:
                if used <= set(y["components"]) | base | {y["newUnit"]}:
                    raise Refused(f"method {tr['method']!r} is a problem of {y['id']}, which is in the problem's prerequisites")
    return needs


def shows(e):
    """What a problem shows of its skill: its step types and decision outcomes."""
    return {(st["rule"], key(st["result"]) if st.get("kind") == "decision" else None)
            for tr in e["traces"] for st, _, _ in M.walk(tr["steps"], e["givens"])}


def cases_of(node, seeds):
    """The skill's cases and the seeds that show each: every unit it contains, every option of every
    decision in it, every taught method."""
    want = {}
    # a composite skill's own unit is its node: its own memory, not a step type (check.py dag_units)
    for u in set(node["components"]) | (set() if node["composite"] else {node["newUnit"]}):
        want[f"unit {u}"] = []
        for opt in (DEFS["steps"].get(u) or {}).get("step", {}).get("options") or []:
            want[f"{u} → {opt}"] = []
    for e in seeds:
        for tr in e["traces"]:
            want.setdefault(f"method {tr['method']}", []).append(e["seed"])
            for u in construct.step_types(tr["steps"], P):
                if f"unit {u}" in want:
                    want[f"unit {u}"].append(e["seed"])
            for st, _, _ in M.walk(tr["steps"], e["givens"]):
                if st.get("kind") == "decision" and f"{st['rule']} → {st['result']}" in want:
                    want[f"{st['rule']} → {st['result']}"].append(e["seed"])
    return want


def relabelled(fid, seeds):
    """Every seed but the first with its points renamed (module doc), each replayed by the same checks."""
    if not seeds:
        return []
    fam = DEFS["families"][fid]
    rng = random.Random(f"relabel:{fid}")
    taken, out = set(), []
    for e in seeds:
        fe = {**fam, **e.get("own", {})}
        posed = {k: fe[k] for k in ("requested", "goal") if fe.get(k) is not None}
        m = None
        if e["seed"] > 1:
            # the family's letters too: a name the family declares can be one the problem's figure merges away
            fl = RL.points_of({k: v for k, v in fe.items() if k not in RL.FAMILY_KEEP}, set())
            m = RL.renaming(RL.points_of({"g": e["givens"], "t": e["traces"]}, fl), rng, taken)
        if m is None:
            # the worked example, or a figure that names almost every letter: posed as the solver letters it
            out.append({**e, "posed": posed} if "own" in e else e)
            continue
        r = {**e, "params": RL.rename(e.get("params") or {}, m), "givens": RL.rename(e["givens"], m),
             "traces": RL.rename(e["traces"], m), "names": m,
             "posed": {k: RL.rename(v, m) for k, v in posed.items()}}
        if "own" in e:
            r["own"] = RL.rename(e["own"], m)
        bad = AN._findings({"id": f"{fid}@{e['seed']}", "givens": r["givens"], "traces": r["traces"]})
        rf = RL.rename_family(fe, m)
        if not bad and rf.get("checker") in P.CHECKERS:
            for t in r["traces"]:
                if not P.CHECKERS[rf["checker"]](r["givens"], r["params"], t["steps"][-1]["result"], family=rf, steps=t["steps"]):
                    bad = [f"the family's checker fails ({t['method']})"]
                    break
        if bad:
            raise SystemExit(f"problems: {fid} seed {e['seed']} renamed by {m}: {bad[0][:200]}")
        out.append(r)
    return out


def build(node, nodes, base, written, got):
    fid = (node.get("families") or [None])[0]
    seeds, seen, refused = [], set(), []
    for k, p in enumerate(written):
        r = got[k]
        try:
            if isinstance(r, str):
                raise Refused(r)
            needs = contained(node, nodes, base, r)
            if key(r["givens"]) in seen:
                raise Refused("it repeats an earlier problem of the set")
            seen.add(key(r["givens"]))
            seeds.append({**r, "why": p.get("why", ""), **({"needs": needs} if needs else {})})
        except Refused as e:
            refused.append(f"problem {k + 1} ({p.get('why', '')[:60]}): {e}")
    # the worked example is shown when the lesson opens, so it is one of the problems the lesson can open on
    # (procedure/prereqs.py least): one that needs nothing beyond the skill's own prerequisites where any does
    own = PR.least([e.get("needs") for e in seeds])
    if own:
        first = max(own, key=lambda i: (len(shows(seeds[i])), -i))
        seeds = [seeds[first]] + seeds[:first] + seeds[first + 1:]
    seeds = [{"seed": k, **e} for k, e in enumerate(seeds, 1)]
    cases = cases_of(node, seeds)
    seeds = relabelled(fid, seeds)
    return {"node": node["id"], "family": fid, "seeds": seeds,
            "uncovered": sorted(c for c, v in cases.items() if not v),
            **({"short": POOL_PROBLEMS - posable} if (posable := PR.floor([e.get("needs") for e in seeds])) < POOL_PROBLEMS else {})}, refused



def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=mp.cpu_count())
    ap.add_argument("nodes", nargs="*")
    a = ap.parse_args(argv)
    nodes, base = dag()
    todo = a.nodes or (sorted(p.stem for p in SRC.glob("*.json")) if SRC.exists() else [])
    OUT.mkdir(exist_ok=True)
    if not a.nodes:
        for f in OUT.glob("*.json"):
            if f.stem not in todo:
                f.unlink()
    written = {}
    for nid in todo:
        if nid not in nodes:
            raise SystemExit(f"problems/{nid}.json: no such node in the DAG")
        src = json.loads((SRC / f"{nid}.json").read_text())
        if src.get("node") != nid:
            raise SystemExit(f"problems/{nid}.json: names node {src.get('node')!r}")
        written[nid] = src["problems"]
    jobs = [(nid, (nodes[nid].get("families") or [None])[0], k, p) for nid in todo for k, p in enumerate(written[nid])]
    with mp.get_context("fork").Pool(a.jobs) as pl:
        res = pl.map(check, jobs, chunksize=1) if jobs else []
    got = {}
    for nid, k, r in res:
        got.setdefault(nid, {})[k] = r
    bad = False
    for nid in todo:
        rec, refused = build(nodes[nid], nodes, base, written[nid], got.get(nid, {}))
        for r in refused:
            print(f"{nid}: REFUSED {r}")
        bad |= bool(refused)
        if refused:
            continue
        (OUT / f"{nid}.json").write_text(json.dumps(rec, separators=(",", ":"), ensure_ascii=False) + "\n")
        note = []
        if (k := sum(bool(e.get("needs")) for e in rec["seeds"])):
            note.append(f"{k} with prerequisites of their own")
        if rec.get("short"):
            note.append(f"SHORT by {rec['short']} posable from the lesson")
        if rec["uncovered"]:
            note.append("cases no problem shows: " + "; ".join(rec["uncovered"]))
        print(f"{nid:40} {len(rec['seeds']):>3} problems" + ("  " + "  ".join(note) if note else ""))
    missing = sorted(set(nodes) - set(todo))
    if not a.nodes and missing:
        print(f"{len(missing)} of {len(nodes)} skills have no problems yet")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
