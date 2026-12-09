"""Each skill's problems (P, "A skill's problems"), and the handoff that solves a problem writer's own givens.

    python3 tools/problems.py solve <node> '<givens as JSON>'     one problem: what the writer may see of it
    python3 tools/problems.py [node ...]                          the problems stage: writes solved/<node>.json

(from content/grade4/procedure). The skill side runs both; the making side (procedure/tasks.md, job 5) calls
them and reads only what they print and solved/. This tool reads the skill side's solver (tools/collected*.py)
and its sorting of the collected problems (procedure/dag.py), and prints of them only what crosses the wall
(procedure/tasks.md, "What crosses between them"): the worked solutions of the writer's own givens, the
problem's needs, and whether its givens match a collected problem, yes or no. It never prints a family, a
form's name, a collected value or a collected problem's wording.

A skill's problems are written for it in problems/<node>.json:

    {"node": "<node id>", "problems": [{"givens": {...}, "why": "..."}, ...]}

`givens` are the problem's givens as a page writes them, one per name the skill takes (skills.json `takes`),
each written as skills.json `givens[name].written` says (a fraction as "3/4", a mixed number as "2 1/4", a
whole number as 1250 or "1,250"). `why` says what the problem is for: the case it shows, the wrong method it
is there to catch.

For each problem the tool works the skill's taught method on the givens, as the trace stage works a collected
problem (tools/build.py: the form's solution, every step step-checked as it is written, and the choices no
learner can get wrong left out as they are among the collected problems), sorts the worked solutions by the
graph's own rules (procedure/dag.py Classifier), and checks the problem against "A skill's problems":

  - Made for this skill: a worked solution of it uses this skill's method (for a choice between methods: it
    is a problem of the form the choice is made for). Its own prerequisites are the skills its worked
    solutions use beyond the skill's own (procedure/prereqs.py needs_of), stored as `needs`; the game poses
    it only once all are learned. A problem one of whose prerequisites contains the skill is refused.
  - Not all base: a worked solution whose every step is in the base on its values is refused, since the base
    is never taught or checked and the problem asks nothing the skill adds.
  - It must take the skill to pass: the skill's checker accepts the worked answer and refuses some change of
    it, and no well-known wrong method of the skill listed in wrong.py passes it more often than guessing may
    (MAX_GUESS).
  - It is not a sampled problem: its givens, as its solution works on them, are compared by digest with every
    skill's `sampled` (procedure/definitions.py), so the collected problems are never read.
  - No problem repeats another of the set.

Over the set the stage reports, without refusing, the skill's cases no problem shows, as the collected
problems show them: each way its givens are written, each combination of its own steps and the other skills
one of its occurrences takes (an occurrence: a collected problem of the skill, or a step of a larger one that
uses the skill as a whole, whose solution beneath it starts from that step's inputs), and each outcome of each
of its own decisions, and SHORT by n where a player who has just opened the lesson and learns
nothing more can be posed fewer than POOL_PROBLEMS problems (procedure/prereqs.py floor; theory/129). Seed 1,
the worked example, is the problem that shows the most of the skill among those the lesson can open on.

What the skill side computes once (the collected problems worked and sorted) is kept in .cache/, under a
digest of everything it is computed from.
"""
import hashlib, json, pathlib, pickle, re, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
ROOT = PROC.parents[2]
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "procedure"))
import prereqs as PR         # noqa: E402
import construct as K        # noqa: E402
from definitions import digest  # noqa: E402

SRC = PROC / "problems"
OUT = PROC / "solved"
CACHE = PROC / ".cache" / "handoff.pickle"
SKILLS = json.loads((PROC.parent / "skills.json").read_text())
_CONST = (ROOT / "game/src/core/constants.generated.ts").read_text()
POOL_PROBLEMS = int(re.search(r"export const POOL_PROBLEMS = (\d+);", _CONST).group(1))
MAX_GUESS = float(re.search(r"export const MAX_GUESS = ([\d.]+);", _CONST).group(1))


class Refused(Exception):
    pass


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, default=str)


def dag():
    d = json.loads((PROC.parent / "dag.json").read_text())
    return {n["id"]: n for n in d["nodes"]}, set(d["base"])


# ---- the skill side, computed once

def _inputs_digest():
    h = hashlib.sha256()
    files = sorted(HERE.glob("*.py")) + [PROC / "productions.py", PROC / "checkers.py", PROC / "families.json",
                                         PROC / "domain/collect/solve_these.json", PROC / "domain/collect/base.json",
                                         PROC.parent / "dag.json", ROOT / "procedure/dag.py", ROOT / "procedure/construct.py"]
    for f in files + sorted((PROC / "bank").glob("*.json")):
        h.update(f.name.encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def _compute():
    """What sorting one more problem needs: the collected problems worked and finished (build.finish.known, what
    they contribute to leaving out the choices no learner can get wrong), the graph's sorting of them
    (dag.build.classifier), and per skill the cases and decision outcomes its collected problems show."""
    import build as B
    import dag as D
    fams_w, written, failed, _ = B.solve_all(B.COLLECTED)
    B.finish(written)
    known = B.finish.known
    P = K.signature(PROC)
    fams, items = D.load(PROC)
    graph, _ = D.build(fams, items, P, "grade4")
    C = D.build.classifier
    stored = json.loads((PROC.parent / "dag.json").read_text())
    # the durations stage writes each node's minutes into dag.json after the dag stage; they are not the graph's
    bare = lambda ns: [{k: v for k, v in n.items() if k != "minutes"} for n in ns]
    if bare(graph["nodes"]) != bare(stored["nodes"]):
        raise SystemExit("dag.json is not the graph the collected problems give: rerun the dag stage first")
    nodes = {n["id"]: n for n in graph["nodes"]}
    cases, outcomes, written = {}, {}, {}
    for v, fs in C.node_families.items():
        written[v] = {_written(fams[f]) for f in fs if f in fams}
    for qid, q in items.items():
        if not D.outside(q):
            continue
        fam = fams[q["family"]]
        for r, tr in zip(C.sort(fam, q["traces"], q.get("givens")), q["traces"]):
            # every occurrence of a skill is one of its cases: a problem of it, or a step of a larger problem that
            # uses it as a whole (its solution beneath that step starts from the step's inputs)
            for o in ([r] if r["skill"] else []) + r["inside"]:
                v = o["skill"]
                cases.setdefault(v, set()).add(_case(nodes[v], o))
                own = set(nodes[v].get("own_rules", []))
                for s in tr["steps"]:
                    if s.get("kind") == "decision" and s["rule"] in own:
                        outcomes.setdefault(v, set()).add((s["rule"], key(s["result"])))
    return {"known": known, "classifier": C, "cases": cases, "outcomes": outcomes, "written": written}


def _case(node, o):
    """A case of a skill: which of its own steps one occurrence of it takes and which other skills it uses (P
    "Find skills by solving problems": what a problem gives can make it need a step others don't)."""
    return (tuple(sorted(set(o["own"]) & set(node.get("own_rules", [])))), tuple(o["uses"]))


def _written(fam):
    from definitions import written_as
    return tuple(sorted((g, written_as(n)) for g, n in (fam.get("notation") or {}).items()))


_STATE = None


def state():
    global _STATE
    if _STATE is None:
        d = _inputs_digest()
        if CACHE.exists():
            try:
                c = pickle.loads(CACHE.read_bytes())
                if c.get("digest") == d:
                    _STATE = c
            except Exception:
                pass
        if _STATE is None:
            _STATE = {"digest": d, **_compute()}
            CACHE.parent.mkdir(exist_ok=True)
            CACHE.write_bytes(pickle.dumps(_STATE))
    return _STATE


# ---- one problem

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


def _answer(tr):
    last = tr["answer"][5:]
    return next(s["result"] for s in tr["steps"] if s["id"] == last)


def _families_of(nid):
    """The skill's families, read only to know which of the solver's forms to run (never printed)."""
    C = state()["classifier"]
    fams = {f["id"]: f for f in json.loads((PROC / "families.json").read_text())}
    return [fams[f] for f in C.node_families.get(nid, []) if f in fams]


def solve(nid, givens):
    """The worked solutions of a writer's givens for skill `nid`, sorted and checked. Returns a record:
    {"givens": as the solution works on them, "traces": the worked solutions of this skill, "needs",
    "sampled": bool, "checker": name, "others": [other skills' methods that also solve it]}; raises Refused."""
    import build as B
    import collected
    nodes, base = dag()
    if nid not in nodes:
        raise Refused(f"no skill {nid!r} in dag.json")
    st = state()
    C = st["classifier"]
    if not isinstance(givens, dict):
        raise Refused("givens are an object, one entry per name the skill takes")
    takes = SKILLS["skills"][nid].get("takes")
    fams = _families_of(nid)
    want = sorted(takes) if takes else None
    forms = sorted({f["id"].split("(")[0] for f in fams if sorted(f["givens"]) == sorted(givens)})
    if not forms:
        names = sorted({", ".join(sorted(f["givens"])) for f in fams})
        raise Refused(f"the skill's problems give {' or '.join(f'({n})' for n in names) if names else want}, "
                      f"not ({', '.join(sorted(givens))})")
    tried, why = [], []
    known_written = {_written(f) for f in fams}
    for name in forms:
        fam = B.family_of({"form": name, "givens": givens, "asks": None})[2]
        if _written(fam) not in known_written:
            exp = sorted({f"({', '.join(f'{g}: {w}' for g, w in wr)})" for wr in known_written})
            why.append(f"its givens are written ({', '.join(f'{g}: {w}' for g, w in _written(fam))}), not as this "
                       f"skill's problems write them: {' or '.join(exp)}")
            continue
        try:
            g = collected.FORMS[name].prepare(givens)
            ts = list(collected.FORMS[name].solve_all(g))
        except Exception as e:
            why.append(f"the taught method cannot work these givens: {type(e).__name__}: {e}")
            continue
        q = {"id": "new", "givens": g}
        try:
            B.finish([(q, ts)], st["known"])
        except ValueError as e:
            why.append(str(e))
            continue
        tried.append((fam, q, C.sort(fam, q["traces"], q.get("givens"))))
    if not tried:
        raise Refused("; ".join(dict.fromkeys(why)))
    choice = C.choice_form.get(nid)
    for fam, q, sorted_ in tried:
        unknown = sorted({u for r in sorted_ for u in r["unknown"]})
        if choice is not None:
            import dag as D
            mine = [i for i in range(len(sorted_))] if D.form_of(fam) == choice else []
        else:
            mine = [i for i, r in enumerate(sorted_) if r["skill"] == nid]
        if not mine:
            continue
        if unknown:
            raise Refused("its worked solution goes beyond the graph: " + "; ".join(unknown))
        used = {nid} | {u for i in mine for u in sorted_[i]["uses"]} | {sorted_[i]["skill"] for i in mine if sorted_[i]["skill"]}
        try:
            needs, inside = PR.needs_of(nodes, base, nid, used)
        except PR.Refused as e:
            raise Refused(str(e))
        traces = [q["traces"][i] for i in mine]
        return {"givens": q["givens"], "traces": traces, "needs": needs, "checker": fam["checker"],
                "sampled": digest(q["givens"]) in _sampled(),
                "others": sorted({r["skill"] for i, r in enumerate(sorted_) if i not in mine and r["skill"]}),
                "written": _written(fam), "uses": sorted(used - {nid}),
                "cases": {_case(nodes[nid], o) for i in mine for o in [sorted_[i]] + sorted_[i]["inside"] if o["skill"] == nid}}
    # not this skill's: say what it is instead, in the graph's own names
    got = sorted({r["skill"] for _, _, rs in tried for r in rs if r["skill"]})
    if got:
        raise Refused(f"its worked solutions are problems of {', '.join(got)}, not of {nid}")
    raise Refused("its worked solutions only use other skills one after another (practice of them, "
                  "P \"When a combination is its own skill\"), with nothing of this skill's own")


_SAMPLED = None
_LIB = None


def _library():
    global _LIB
    if _LIB is None:
        _LIB = K.signature(PROC)
    return _LIB


def _sampled():
    global _SAMPLED
    if _SAMPLED is None:
        _SAMPLED = {d for v in SKILLS["skills"].values() for d in v.get("sampled", [])}
    return _SAMPLED


def checks(nid, givens, rec):
    """The locked checks on one solved problem ("It must take the skill to pass"); raises Refused."""
    import wrong as W
    P = _library()
    chk = P.CHECKERS.get(rec["checker"])
    g = rec["givens"]

    def passes(a):
        try:
            return bool(chk(g, {}, a))
        except Exception:
            return False
    # Anything in the base is never taught or checked (P, "Where the graph starts"), and a problem exercises what
    # the skill adds to its prerequisites ("Made for this skill"): a worked solution whose every step is in the base,
    # on its values, asks nothing of the skill, and a player who has only the base passes it.
    for tr in rec["traces"]:
        if all(st.get("base") or st["rule"] in SKILLS["base"] for st in tr["steps"]):
            raise Refused(f"every step of method {tr['method']!r} is in the base on these values, so it asks nothing "
                          "of this skill (P, \"Made for this skill\"; \"Where the graph starts\")")
    for tr in rec["traces"]:
        a = _answer(tr)
        if not passes(a):
            raise Refused(f"the skill's checker refuses the worked answer of method {tr['method']!r}")
        if all(passes(x) for x in perturb(a)):
            raise Refused(f"every change tried of the answer {a!r} is also accepted, so it can be passed without the skill")
    for w in W.WRONG.get(nid, []):
        try:
            a = w["answer"](givens)
        except Exception:
            continue
        rate = (sum(1 for x in a.ways if passes(x)) / max(1, len(a.ways))) if isinstance(a, W.Any) else float(a is not None and passes(a))
        if rate > MAX_GUESS:
            raise Refused(f"the wrong method '{w['name']}' passes it" + (f" {rate:.3g} of the time, above {MAX_GUESS}" if rate < 1 else ""))


def handoff(nid, givens):
    """What the writer may see of one problem: the worked solutions of their givens, its needs, and whether it
    matches a sampled problem; or why it is refused."""
    try:
        rec = solve(nid, givens)
    except Refused as e:
        return {"skill": nid, "ok": False, "refused": str(e)}
    out = {"skill": nid, "ok": True, "needs": rec["needs"], "sampled": rec["sampled"],
           "worked": {"givens": rec["givens"], "traces": rec["traces"]}}
    if rec["others"]:
        out["also_solved_by"] = rec["others"]
    try:
        checks(nid, givens, rec)
    except Refused as e:
        out["ok"], out["refused"] = False, str(e)
    if rec["sampled"]:
        out["ok"], out["refused"] = False, "it matches a sampled problem, which the game never poses"
    return out


# ---- the set

def build_set(nid, nodes):
    src = json.loads((SRC / f"{nid}.json").read_text())
    if src.get("node") != nid:
        raise SystemExit(f"problems/{nid}.json: names node {src.get('node')!r}")
    seeds, seen, refused, shown = [], set(), [], []
    for i, p in enumerate(src["problems"], 1):
        g = p.get("givens")
        try:
            rec = solve(nid, g)
            checks(nid, g, rec)
            if rec["sampled"]:
                raise Refused("it matches a sampled problem, which the game never poses")
            k = key(rec["givens"])
            if k in seen:
                raise Refused("it repeats an earlier problem of the set")
            seen.add(k)
            seeds.append({"seed": len(seeds) + 1, "givens": rec["givens"], "traces": rec["traces"], "why": p.get("why", ""),
                          **({"needs": rec["needs"]} if rec["needs"] else {})})
            shown.append(rec)
        except Refused as e:
            refused.append(f"problem {i} {json.dumps(g, ensure_ascii=False)}: {e}")
    own = set(nodes[nid].get("own_rules", []))

    def shows(k):
        r = shown[k]
        return len({(s["rule"], key(s["result"]) if s.get("kind") == "decision" else None)
                    for tr in r["traces"] for s in tr["steps"] if s["rule"] in own})
    first = PR.least([e.get("needs") for e in seeds])
    if first:
        f = max(first, key=lambda i: (shows(i), -i))
        order = [f] + [i for i in range(len(seeds)) if i != f]
        seeds, shown = [seeds[i] for i in order], [shown[i] for i in order]
        for n, e in enumerate(seeds, 1):
            e["seed"] = n
    st = state()
    have_cases = set().union(*[r["cases"] for r in shown]) if shown else set()
    have_written = {r["written"] for r in shown}
    have_out = {(s["rule"], key(s["result"])) for r in shown for tr in r["traces"] for s in tr["steps"]
                if s.get("kind") == "decision" and s["rule"] in own}
    uncovered = sorted(f"givens written ({', '.join(f'{g}: {w}' for g, w in wr)})" for wr in st["written"].get(nid, set()) - have_written)
    uncovered += sorted(f"own steps {', '.join(o) if o else 'none'}, using {', '.join(us) if us else 'no other skill'}"
                        for o, us in st["cases"].get(nid, set()) - have_cases
                        if o or us)   # an occurrence with neither is all base, which no problem may be (checks)
    uncovered += sorted(f"{r} → {json.loads(o)}" for r, o in st["outcomes"].get(nid, set()) - have_out)
    posable = PR.floor([e.get("needs") for e in seeds])
    return {"node": nid, "seeds": seeds, "uncovered": uncovered,
            **({"short": POOL_PROBLEMS - posable} if posable < POOL_PROBLEMS else {})}, refused


def posed(nodes=None):
    """Every problem the game poses, from solved/: {id: <node>@<seed>, node, givens, traces}."""
    out = []
    for f in sorted(OUT.glob("*.json")) if OUT.exists() else []:
        d = json.loads(f.read_text())
        if nodes is not None and d["node"] not in nodes:
            continue
        for s in d["seeds"]:
            out.append({"id": f"{d['node']}@{s['seed']}", "node": d["node"], "family": d["node"],
                        "givens": s["givens"], "traces": s["traces"]})
    return out


def main(argv):
    if argv[:1] == ["solve"]:
        if len(argv) != 3:
            sys.exit(__doc__)
        try:
            givens = json.loads(argv[2])
        except json.JSONDecodeError as e:
            sys.exit(f"the givens are not JSON: {e}")
        out = handoff(argv[1], givens)
        print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
        sys.exit(0 if out["ok"] else 1)
    nodes, _ = dag()
    files = {p.stem: p for p in SRC.glob("*.json")}
    todo = argv or sorted(files)
    stale = sorted(n for n in todo if n not in nodes)
    for n in stale:
        print(f"problems/{n}.json: no skill {n!r} in the graph; not built")
    OUT.mkdir(exist_ok=True)
    if not argv:
        for f in OUT.glob("*.json"):
            if f.stem not in files or f.stem not in nodes:
                f.unlink()
    bad = bool(stale)
    for nid in todo:
        if nid in stale:
            continue
        rec, refused = build_set(nid, nodes)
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
        print(f"{nid:30} {len(rec['seeds']):>3} problems" + ("  " + "  ".join(note) if note else ""))
    missing = sorted(set(nodes) - set(files))
    if not argv and missing:
        print(f"{len(missing)} of {len(nodes)} skills have no problems yet")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
