"""Each skill's problems: the finite set the game poses for one DAG node (P, "A skill's problems").

    python3 tools/problems.py [node ...]     (from content/grade4/procedure; writes solved/<node>.json)

A skill's problems are written for it in problems/<node>.json:

    {"node": "<node id>", "problems": [{"inputs": [...], "why": "..."}, ...]}

for a node that is one step posed alone (the step's inputs, or for a problem that asks several steps of the
skill at once its `page` and `steps`, as solve_steps reads them; `result` too where the step's production
has no `run` that computes it, and the production's check then accepts it; `options` and `feature` where
the step's definition leaves them to each problem, skills.json), and

    {"node": "aux:<key>", "problems": [{"kind": "...", "host": {...}, "method": "...", "at": 0, "why": "..."}, ...]}

for a where-step (a host problem the writer made up, tools/writer_hosts.py, the taught method worked on it,
and which of the method's choices is posed). `why` says what the problem
is for: the case it shows, the wrong method it is there to catch.

This tool writes nothing a writer types. For every problem it builds the worked solutions by the taught
methods (tools/teacher.py, every step step-checked as it is written) and checks the problem against the
locked section, refusing it loudly with the reason, for the writer to rewrite:

  - Made for this skill: each problem has its own prerequisite skills, the node's own and any others its
    worked solutions use (procedure/prereqs.py needs_of computes them and they are stored with the problem
    as `needs`, the skills beyond the node's own prerequisites; the game poses it only once all are
    learned), and it is not already a problem of a skill in that set.
  - It must take the skill to pass: no well-known wrong method of the skill (wrong.py, each with its
    source) reaches a passing answer on it.
  - The checker accepts the worked answer and refuses some perturbation of it.
  - No problem repeats another of the set.

Over the set it reports, without refusing:

  - the cases of the skill no problem shows (every unit the skill contains, every option of every
    decision in it, every taught method), and
  - SHORT by n where a player who has just opened the lesson and learns nothing more can be posed fewer than
    POOL_PROBLEMS problems, at the fewest (procedure/prereqs.py floor; theory/129): where some problem needs
    nothing beyond the node's own prerequisites, those that need nothing.

The worked example (seed 1) is a problem the lesson can open on (procedure/prereqs.py least), since it is
shown when the lesson opens.

solved/<node>.json holds each problem's worked solutions in the bank's format, as seeds 1..n.
"""
import json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import productions as P      # noqa: E402
import writer_hosts as WH     # noqa: E402
import wrong as W            # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import prereqs as PR         # noqa: E402
import construct as K        # noqa: E402

SRC = PROC / "problems"
# the skill side's handoff (procedure/definitions.py): each step posed alone
DEFS = json.loads((PROC.parent / "skills.json").read_text())
OUT = PROC / "solved"
# the player-facing words for each step type (../names.json, chosen inputs written by hand): one step posed
# alone states its goal in them, since a posing of one step has no family whose statement could say it
NAMES = json.loads((PROC.parent / "names.json").read_text())


def goal_of(rule):
    """The prompt of one step posed alone: its type's name as a sentence; a where-step's, its title (the words
    names.json gives the choice, as the dag stage writes them)."""
    if rule.startswith("aux:"):
        w = json.loads((PROC.parent / "dag.json").read_text())
        w = next(n["title"] for n in w["nodes"] if n["id"] == rule)
        return w[0].upper() + w[1:] + "."
    w = NAMES["types"].get(rule)
    if not w:
        raise SystemExit(f"names.json has no words for {rule}: write its name there")
    return w[0].upper() + w[1:] + "."
_CONST = (PROC.parents[2] / "game/src/core/constants.generated.ts").read_text()
POOL_PROBLEMS = int(re.search(r"export const POOL_PROBLEMS = (\d+);", _CONST).group(1))
MAX_GUESS = float(re.search(r"export const MAX_GUESS = ([\d.]+);", _CONST).group(1))


class Refused(Exception):
    pass


def dag():
    d = json.loads((PROC.parent / "dag.json").read_text())
    return {n["id"]: n for n in d["nodes"]}, set(d["base"])


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, default=str)


def _accepts(chk, g, w):
    try:
        return bool(chk(g, {}, w))
    except Exception:
        return False


def perturb(r):
    if isinstance(r, bool):
        return [not r]
    if isinstance(r, int):
        return [r + 1, r - 1, 10 * r + 1]
    if isinstance(r, str):
        return [r + "0", "x" + r]
    if isinstance(r, list) and r:
        return [r[:-1], r + [r[-1]]] + ([[r[1], r[0], *r[2:]]] if len(r) > 1 else [])
    return [None]


# ---- one step posed alone

def anchor_step(rule):
    """The step as the skill's definition states it (its options and deciding feature), from skills.json."""
    return DEFS["steps"][rule]["step"]


def solve_step(rule, prob):
    from single_step import single_step
    pr = P.PRODUCTIONS[rule]
    ins = prob["inputs"]
    if pr.get("arity") is not None and len(ins) != pr["arity"]:
        raise Refused(f"{rule} takes {pr['arity']} inputs, not {len(ins)}")
    if "in_bounds" in pr and not pr["in_bounds"](ins):
        raise Refused(f"{rule} does not apply to {ins}")
    if "run" in pr:
        r = pr["run"](ins)
        if "result" in prob and prob["result"] != r:
            raise Refused(f"the written result {prob['result']!r} is not the step's {r!r}")
    elif "result" in prob:
        r = prob["result"]
    elif pr.get("picks") is not None:
        r = pr["picks"]
    else:
        raise Refused(f"{rule} has no run: write the result")
    if "check" in pr and not pr["check"](ins, r):
        raise Refused(f"{rule} refuses {r!r} on {ins}")
    # what the definition leaves to each problem (an option set or deciding feature that differs between the
    # step's occurrences, procedure/definitions.py) the problem states
    defn = anchor_step(rule)
    own = {k: prob[k] for k in ("options", "feature") if k in prob and k not in defn}
    if defn.get("kind") == "decision" and "options" not in defn and "options" not in own:
        raise Refused(f"{rule} is a decision whose options differ between its occurrences: write the problem's options")
    if "options" in own and r not in own["options"]:
        raise Refused(f"the step's result {r!r} is not one of the written options")
    st = dict(defn, **own, id="s1", inputs=[f"given:in{i}" for i in range(len(ins))], result=r)
    src = {"id": "x", "givens": {f"in{i}": v for i, v in enumerate(ins)},
           "traces": [{"method": "taught", "steps": [st]}]}
    w = single_step(("x", "taught"), st, [src])
    g, traces = w["givens"], w["traces"]

    def passes(a):
        if "check" in pr and "run" not in pr:
            try:
                return bool(pr["check"](ins, a))
            except Exception:
                return False
        return key(a) == key(r)
    if all(passes(x) for x in perturb(r)) and st.get("kind") != "decision":
        raise Refused(f"every perturbation of {r!r} is also right")
    return g, traces, passes


def solve_steps(rule, prob):
    """A problem that asks several steps of the skill at once (P, "The problem writer is free": getting it right
    takes several correct decisions), scored as one result: right only when every step asked is right. `page`
    is what the page shows, in its stated order; each of `steps` names its inputs by their places on the page
    (and its `result` where the production has no `run`). Each step is worked as one step posed alone; an
    answer is one result per step, in the order written."""
    page, asked = prob.get("page"), prob.get("steps")
    if not isinstance(page, list) or not isinstance(asked, list) or len(asked) < 2:
        raise Refused("a problem of several steps writes its `page` and two or more `steps`")
    if any(not isinstance(i, int) or not 0 <= i < len(page) for st in asked for i in st.get("inputs", [])):
        raise Refused("a step's inputs name places on the page")
    if set(range(len(page))) - {i for st in asked for i in st["inputs"]}:
        raise Refused("every value on the page is an input of some step asked")
    steps, checks = [], []
    for k, st in enumerate(asked, 1):
        one = {"inputs": [page[i] for i in st["inputs"]], **{x: st[x] for x in ("result", "options", "feature") if x in st}}
        _, traces, passes = solve_step(rule, one)
        s = dict(traces[0]["steps"][0], id=f"s{k}", inputs=[f"given:in{i}" for i in st["inputs"]])
        steps.append(s)
        checks.append(passes)
    if len({key(sorted(st["inputs"])) for st in asked}) < len(asked):
        raise Refused("two steps asked take the same inputs, so one answer would do for both")
    g = {f"in{i}": v for i, v in enumerate(page)}
    traces = [{"method": "taught", "answer": [f"step:{s['id']}" for s in steps], "steps": steps}]

    def passes(a):
        return isinstance(a, list) and len(a) == len(checks) and all(c(x) for c, x in zip(checks, a))
    passes.each = checks
    return g, traces, passes


def wrong_rate(w, prob, passes):
    """How often a wrong method passes a problem: 1 or 0 where it gives one answer, the share of its ways
    that pass where it leaves a choice open (wrong.Any, each way equally likely). On a problem of several
    steps it is applied to each step, reading the step's inputs first and then the rest of the page (the
    statement it reads is the whole page), and passes the problem only where it passes every step: the
    product of its rates."""
    def one(arg, ok):
        try:
            a = w["answer"](arg)
        except Exception:
            return 0.0
        if isinstance(a, W.Any):
            return sum(1 for x in a.ways if ok(x)) / max(1, len(a.ways))
        return float(a is not None and ok(a))
    if "steps" not in prob:
        return one(prob.get("inputs"), passes)
    r = 1.0
    for st, ok in zip(prob["steps"], passes.each):
        rest = [v for i, v in enumerate(prob["page"]) if i not in st["inputs"]]
        r *= one([prob["page"][i] for i in st["inputs"]] + rest, ok)
    return r


# ---- a where-step: choosing an operation's inputs among the work on the page (note 151 §5)

def where_page(key, prob):
    """A where-step's problem, written as a host problem, the taught method run on it and which of the
    method's choices of `key` is posed (`at`, counted in the method's own order): the page is the host's
    givens and every result the method wrote before the choice, each a carrier on the page (note 151 §5:
    "every earlier step's result on the page as a given"); the posed steps are the one the choice is made
    for, or, for a choice made for a call whose values gave the operation several steps, the call's steps up
    to its result. Returns (page givens, posed steps, answer step id, the choice's binding)."""
    kind, host, method, at = prob["kind"], prob["host"], prob.get("method", "taught"), prob.get("at", 0)
    if kind not in WH.KINDS:
        raise Refused(f"no host kind {kind!r} (tools/writer_hosts.py)")
    try:
        runs = dict(WH.run_all(WH.KINDS[kind][1], host))
    except Exception as e:
        raise Refused(f"the taught method fails on the host: {type(e).__name__}: {e}")
    if method not in runs:
        raise Refused(f"the host has no method {method!r} (it has {', '.join(runs)})")
    t = runs[method]
    hits = [(i, s) for i, s in enumerate(t.steps) if key in K.aux_keys(s)]
    if at >= len(hits):
        raise Refused(f"the method makes the choice {key} {len(hits)} times on this host, not {at + 1}")
    i, st = hits[at]
    b = next(a for a in (st["aux"] if isinstance(st["aux"], list) else [st["aux"]]) if K._aux_one(st, a) == key)
    span = (b.get("call") or {}).get("span", 1)
    posed = [dict(x) for x in t.steps[i:i + span]]
    used = {k_ for x in posed for k_ in K.aux_keys(x)}
    page = dict(t.givens)
    for x in t.steps[:i]:
        if x["id"] in page:
            raise Refused(f"a given is named like the step {x['id']}")
        page[x["id"]] = x["result"]
    inside = {x["id"] for x in posed}
    for x in posed:
        x["inputs"] = [r if r.startswith(("given:", "place:")) or r.partition("#")[0][5:] in inside
                       else "given:" + r[5:] for r in x["inputs"]]
        x.pop("aux", None)
        if "after" in x:
            x["after"] = [a for a in x["after"] if a[5:] in inside]
            if not x["after"]:
                del x["after"]
    out = (b.get("call") or {}).get("out")
    ans_id = out[5:] if out and out.startswith("step:") and out.partition("#")[0][5:] in inside and "#" not in out else posed[-1]["id"]
    return page, posed, ans_id, used, b


def solve_where(key, prob):
    page, posed, ans_id, used, b = where_page(key, prob)
    r = next(x["result"] for x in posed if x["id"] == ans_id)
    traces = [{"method": "taught", "answer": f"step:{ans_id}", "steps": posed, "choices": sorted(used)}]
    # what the choice took and the operation it was for, for the writer's tools (not stored)
    solve_where.last = {"op": b.get("op") or posed[0]["rule"],
                        "inputs": [r if not r.startswith("step:") else "given:" + r[5:] for r in (b.get("call") or {}).get("inputs", posed[0]["inputs"])]
                        if b.get("call") else posed[0]["inputs"]}

    def passes(a):
        return json.dumps(a, sort_keys=True, default=str) == json.dumps(r, sort_keys=True, default=str)
    return page, traces, passes


# ---- what the record needs over the set (P §7.18 rule 12: every per-template property the build needs is
# computed over the problems the game poses)

def runs(vals):
    """A set of whole numbers as its maximal runs [[lo, hi], ...], ascending."""
    out = []
    for v in sorted(vals):
        if out and v == out[-1][1] + 1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return out


def posed(nodes=None):
    """Every problem the game poses, in the bank's format, from solved/: {id: <family>@<seed>, family, node,
    givens, traces}, and for one step posed alone the step's anchor (its definition: which step it is and
    where its product sits), never the anchor's inputs."""
    out = []
    for f in sorted(OUT.glob("*.json")) if OUT.exists() else []:
        d = json.loads(f.read_text())
        if nodes is not None and d["node"] not in nodes:
            continue
        extra = {"written_anchor": d["family"][5:]} if d["family"].startswith("step:") else {}
        for s in d["seeds"]:
            out.append({"id": f"{d['family']}@{s['seed']}", "family": d["family"], "node": d["node"],
                        "givens": s["givens"], "traces": s["traces"], **extra})
    return out


# ---- the set

def cases_of(node, nodes, traces_by_seed):
    """The skill's cases and the seeds that show each: every unit it contains, every option of every
    decision in it, every taught method. A where-step's own choice is shown by every problem of it (each is
    that choice made), and a choice's decision options are those of the step it is defined on."""
    want = {}
    units = set(node["components"]) | ({node["newUnit"]} if not node["composite"] else set())
    rule_of = {}
    for u in units:
        want[f"unit {u}"] = []
        d = anchor_step(u) if u in DEFS["steps"] else {}
        rule_of[u] = d.get("rule", u)
        for opt in d.get("options", []):
            want[f"{u} → {opt}"] = []
    for seed, traces in traces_by_seed.items():
        for tr in traces:
            want.setdefault(f"method {tr['method']}", []).append(seed)
            shown = {s["rule"] for s in tr["steps"]} | set(tr.get("choices", []))
            if node["newUnit"].startswith("aux:"):
                shown.add(node["newUnit"])
            for u in units:
                if u in shown and seed not in want[f"unit {u}"]:
                    want[f"unit {u}"].append(seed)
            for s in tr["steps"]:
                if s.get("kind") == "decision":
                    for u in units:
                        if rule_of[u] == s["rule"] and (u == s["rule"] or u in shown):
                            k = f"{u} → {s['result']}"
                            if k in want and seed not in want[k]:
                                want[k].append(seed)
    return want


def build(nid, nodes, base):
    node = nodes[nid]
    src = json.loads((SRC / f"{nid}.json").read_text())
    if src.get("node") != nid:
        raise SystemExit(f"problems/{nid}.json: names node {src.get('node')!r}")
    fid = node["families"][0]
    if node["composite"] or not fid.startswith("step:"):
        raise SystemExit(f"{nid}: not one step posed alone; every grade 4 skill is one (dag.json)")
    step = True
    wrongs = W.WRONG.get(nid, [])
    seeds, seen, refused = [], set(), []
    for i, p in enumerate(src["problems"], 1):
        try:
            if node["newUnit"].startswith("aux:"):
                g, traces, passes = solve_where(node["newUnit"], p)
                k = key([p["kind"], p["host"], p.get("method", "taught"), p.get("at", 0)])
            elif "steps" in p:
                g, traces, passes = solve_steps(node["newUnit"], p)
                k = key([p["page"], [st["inputs"] for st in p["steps"]]])
            else:
                g, traces, passes = solve_step(node["newUnit"], p)
                k = key(p["inputs"])
            if k in seen:
                raise Refused("it repeats an earlier problem of the set")
            # the problem's own prerequisites: every skill any of its worked solutions uses
            try:
                needs, inside = PR.needs_of(nodes, base, nid, {s["rule"] for tr in traces for s in tr["steps"]}
                                            | {k_ for tr in traces for k_ in tr.get("choices", [])})
            except PR.Refused as e:
                raise Refused(str(e))
            if node["composite"]:
                for tr in traces:
                    used = {s["rule"] for s in tr["steps"]}
                    for y in (nodes[x] for x in sorted(inside) if nodes[x]["composite"]):
                        if used <= set(y["components"]) | base:
                            raise Refused(f"method {tr['method']!r} is a problem of {y['id']}, which is in the problem's prerequisites")
            for w in wrongs:
                hit = wrong_rate(w, p, passes)
                # a wrong method passes as often as its ways that pass, and may do so no more often than
                # guessing may (MAX_GUESS); one that gives one answer passes always or never
                if hit > MAX_GUESS:
                    raise Refused(f"the wrong method '{w['name']}' passes it" + (f" {hit:.3g} of the time, above {MAX_GUESS}" if hit < 1 else ""))
            seen.add(k)
            seeds.append({"seed": len(seeds) + 1, "givens": g, "traces": traces, "why": p.get("why", ""),
                          **({"posed": {"requested": goal_of(node["newUnit"])}} if step else {}), **({"needs": needs} if needs else {})})
        except Refused as e:
            refused.append(f"problem {i} {json.dumps(p.get('inputs', p.get('page', p.get('givens'))), ensure_ascii=False)}: {e}")
    # the worked example (seed 1) is the problem that shows the most of the skill: the most of its units and
    # decision outcomes, among those the lesson can open on; the rest keep the order written
    def shows(e):
        return len({(st["rule"], st["result"] if st.get("kind") == "decision" else None) for tr in e["traces"] for st in tr["steps"]})
    # the worked example is shown when the lesson opens, so it is one of the problems the lesson can open on
    # (procedure/prereqs.py least): one that needs nothing beyond the skill's own prerequisites where any does
    own = PR.least([e.get("needs") for e in seeds])
    if own:
        first = max(own, key=lambda i: (shows(seeds[i]), -i))
        seeds = [seeds[first]] + seeds[:first] + seeds[first + 1:]
        for k, e in enumerate(seeds, 1):
            e["seed"] = k
    cases = cases_of(node, nodes, {s["seed"]: s["traces"] for s in seeds})
    return {"node": nid, "family": fid, "seeds": seeds,
            "uncovered": sorted(c for c, v in cases.items() if not v),
            "wrong": [w["name"] for w in wrongs],
            **({"short": POOL_PROBLEMS - posable} if (posable := PR.floor([e.get("needs") for e in seeds])) < POOL_PROBLEMS else {})}, refused


def main(argv):
    nodes, base = dag()
    todo = argv or sorted(p.stem for p in SRC.glob("*.json"))
    OUT.mkdir(exist_ok=True)
    if not argv:
        for f in OUT.glob("*.json"):
            if f.stem not in todo:
                f.unlink()
    bad = False
    for nid in todo:
        if nid not in nodes:
            raise SystemExit(f"problems/{nid}.json: no such node in the DAG")
        rec, refused = build(nid, nodes, base)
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
        print(f"{nid:30} {len(rec['seeds']):>3} problems, {len(rec['wrong'])} wrong methods" + ("  " + "  ".join(note) if note else ""))
    missing = sorted(set(nodes) - {p.stem for p in SRC.glob("*.json")})
    if not argv and missing:
        print(f"{len(missing)} of {len(nodes)} skills have no problems yet")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
