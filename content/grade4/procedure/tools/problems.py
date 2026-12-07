"""Each skill's problems: the finite set the game poses for one DAG node (P, "A skill's problems").

    python3 tools/problems.py [node ...]     (from content/grade4/procedure; writes solved/<node>.json)

A skill's problems are written for it in problems/<node>.json:

    {"node": "<node id>", "problems": [{"givens": {...}, "why": "..."}, ...]}

for a node that is a family (its givens, as the family's statement names them), and

    {"node": "<node id>", "problems": [{"inputs": [...], "why": "..."}, ...]}

for a node that is one step posed alone (the step's inputs; `result` too where the step's production
has no `run` that computes it, and the production's check then accepts it; `options` and `feature` where
the step's definition leaves them to each problem, skills.json). `why` says what the problem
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
  - No problem repeats another of the set, and none is a sampled problem (those are examined only to
    find skills): compared by digest with the skill definitions' (../skills.json), never by reading the
    bank, which the problem side never sees (procedure/tasks.md).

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
import hashlib, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import productions as P      # noqa: E402
import catalog as C          # noqa: E402
import wrong as W            # noqa: E402
import translate as TR       # noqa: E402
import chart as CH           # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import prereqs as PR         # noqa: E402

SRC = PROC / "problems"
# the skill side's handoff (procedure/definitions.py): the families, each step posed alone, the sampled digests
DEFS = json.loads((PROC.parent / "skills.json").read_text())
OUT = PROC / "solved"
# the player-facing words for each step type (../names.json, chosen inputs written by hand): one step posed
# alone states its goal in them, since a posing of one step has no family whose statement could say it
NAMES = json.loads((PROC.parent / "names.json").read_text())


def goal_of(rule):
    """The prompt of one step posed alone: its type's name as a sentence."""
    w = NAMES["types"].get(rule)
    if not w:
        raise SystemExit(f"names.json has no words for {rule}: write its name there")
    return w[0].upper() + w[1:] + "."
POOL_PROBLEMS = int(re.search(r"export const POOL_PROBLEMS = (\d+);",
                              (PROC.parents[2] / "game/src/core/constants.generated.ts").read_text()).group(1))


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


# ---- a family's problem

def solve_family(fid, givens):
    cls = C.FAMILIES[fid]
    g = cls.finish(givens)
    chk = P.CHECKERS[cls.checker]
    try:
        runs = cls.solve_all(g)
    except Exception as e:
        raise Refused(f"no worked solution: {type(e).__name__}: {e}")
    traces = []
    for method, t in runs:
        if t.givens != g:
            raise Refused("the solver changed the givens")
        if t.answer != [f"step:{t.steps[-1]['id']}"]:
            raise Refused("the worked solution does not end with the answer")
        r = t.steps[-1]["result"]
        if not chk(g, {}, r):
            raise Refused(f"the checker rejects the worked answer {r!r}")
        if all(_accepts(chk, g, w) for w in perturb(r)):
            raise Refused(f"the checker accepts every perturbation of {r!r}")
        traces.append({"method": method, "answer": t.answer[0], "steps": t.steps})
    if not traces:
        raise Refused("no worked solution")
    return g, traces, lambda a: _accepts(chk, g, a)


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


def evidence(problems):
    """Over a family's posed problems: per step type the templates that can commit it at every problem
    (rule 7(d)), the least evidence per type and template, each type's whole-number results R_T, each drag
    template's whole-number responses, the inputs of each check type with whole-number results (note 78
    rule 4), the (type, template) pairs whose pick law fails at some problem (note 104 §6 step 5), and the
    place-value chart's tally (note 79 §2.2)."""
    least, results, resp, chk_in, inel, tpls = {}, {}, {}, {}, {}, {}
    tally = CH.Tally()
    for q in problems:
        occ = TR.contexts_of([q])
        avail = {}
        for rule, os_ in occ.items():
            for c in TR.candidates(rule, os_):
                if len(c) == 4 and c[3].startswith(TR.BINDING_REFUSALS):
                    inel.setdefault(f"{rule}|{c[1]}", {"reason": c[3], "givens": q["givens"]})
                if len(c) == 4 or c[2] is None:
                    continue
                avail.setdefault(rule, set()).add(c[1])
                if c[1] != "tile-to-cell":
                    k = (rule, c[1])
                    least[k] = min(least.get(k, 2), TR.evidence(c[2]))
                for _, ctx in os_:
                    v = TR.response_values(rule, c[1], ctx)
                    if v is not None:
                        resp.setdefault((rule, c[1]), set()).update(v)
            ints = {s["result"] for s, _ in os_ if TR._ints(s["result"])}
            if ints:
                results.setdefault(rule, set()).update(ints)
                if "check" in P.PRODUCTIONS[rule]:
                    chk_in.setdefault(rule, set()).update(json.dumps(ctx["inputs"], sort_keys=True, default=str) for _, ctx in os_)
        for r in occ:
            tpls[r] = tpls[r] & avail.get(r, set()) if r in tpls else set(avail.get(r, set()))
        tally.add([tr["steps"] for tr in q["traces"]])
    return {"least_evidence": {f"{r}|{t}": math.floor(e * 1e6) / 1e6 for (r, t), e in sorted(least.items())},
            "results": {k: runs(v) for k, v in sorted(results.items())},
            "largest_result": {k: max(v) for k, v in sorted(results.items())},
            "responses": {f"{r}|{t}": sorted(v) for (r, t), v in sorted(resp.items())},
            "check_inputs": {k: [json.loads(x) for x in sorted(v)] for k, v in sorted(chk_in.items())},
            "ineligible": dict(sorted(inel.items())),
            "templates": {r: sorted(v) for r, v in sorted(tpls.items())},
            "chart": tally.derive()}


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
    decision in it, every taught method."""
    want = {}
    units = set(node["components"]) | ({node["newUnit"]} if not node["composite"] else set())
    for u in units:
        want[f"unit {u}"] = []
        for opt in anchor_step(u).get("options", []) if u in DEFS["steps"] else []:
            want[f"{u} → {opt}"] = []
    for seed, traces in traces_by_seed.items():
        for tr in traces:
            want.setdefault(f"method {tr['method']}", []).append(seed)
            for s in tr["steps"]:
                k = f"unit {s['rule']}"
                if k in want and seed not in want[k]:
                    want[k].append(seed)
                if s.get("kind") == "decision":
                    k = f"{s['rule']} → {s['result']}"
                    if k in want and seed not in want[k]:
                        want[k].append(seed)
    return want


def sampled_digests():
    """Per family, the digests of its sampled problems' givens (procedure/definitions.py digest)."""
    return {f: set(v) for f, v in DEFS["sampled"].items()}


def digest(givens):
    return hashlib.sha256(key({k: v for k, v in givens.items() if k != "plan"}).encode()).hexdigest()


def build(nid, nodes, base, sampled):
    node = nodes[nid]
    src = json.loads((SRC / f"{nid}.json").read_text())
    if src.get("node") != nid:
        raise SystemExit(f"problems/{nid}.json: names node {src.get('node')!r}")
    step = not node["composite"] and node["families"][0].startswith("step:")
    fid = node["families"][0]
    wrongs = W.WRONG.get(nid, [])
    seeds, seen, refused = [], set(), []
    for i, p in enumerate(src["problems"], 1):
        try:
            if step:
                g, traces, passes = solve_step(node["newUnit"], p)
                k = key(p["inputs"])
            else:
                g, traces, passes = solve_family(fid, p["givens"])
                k = key(p["givens"])
                if digest(p["givens"]) in sampled.get(fid, ()):
                    raise Refused("it is a sampled problem; those are examined only to find skills")
            if k in seen:
                raise Refused("it repeats an earlier problem of the set")
            # the problem's own prerequisites: every skill any of its worked solutions uses
            try:
                needs, inside = PR.needs_of(nodes, base, nid, {s["rule"] for tr in traces for s in tr["steps"]})
            except PR.Refused as e:
                raise Refused(str(e))
            if node["composite"]:
                for tr in traces:
                    used = {s["rule"] for s in tr["steps"]}
                    for y in (nodes[x] for x in sorted(inside) if nodes[x]["composite"]):
                        if used <= set(y["components"]) | base:
                            raise Refused(f"method {tr['method']!r} is a problem of {y['id']}, which is in the problem's prerequisites")
            arg = p["inputs"] if step else g
            for w in wrongs:
                try:
                    a = w["answer"](arg)
                except Exception:
                    a = None
                if a is not None and passes(a):
                    raise Refused(f"the wrong method '{w['name']}' passes it (answer {a!r})")
            seen.add(k)
            seeds.append({"seed": len(seeds) + 1, "givens": g, "traces": traces, "why": p.get("why", ""),
                          **({"posed": {"requested": goal_of(node["newUnit"])}} if step else {}), **({"needs": needs} if needs else {})})
        except Refused as e:
            refused.append(f"problem {i} {json.dumps(p.get('inputs', p.get('givens')), ensure_ascii=False)}: {e}")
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
    probs = [{"id": f"{fid}@{s['seed']}", "family": fid, "givens": s["givens"], "traces": s["traces"],
              **({"written_anchor": node["newUnit"]} if step else {})}
             for s in seeds]
    return {"node": nid, "family": fid, "seeds": seeds, "evidence": evidence(probs),
            "uncovered": sorted(c for c, v in cases.items() if not v),
            "wrong": [w["name"] for w in wrongs],
            **({"short": POOL_PROBLEMS - posable} if (posable := PR.floor([e.get("needs") for e in seeds])) < POOL_PROBLEMS else {})}, refused


def main(argv):
    nodes, base = dag()
    sampled = sampled_digests()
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
        rec, refused = build(nid, nodes, base, sampled)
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
