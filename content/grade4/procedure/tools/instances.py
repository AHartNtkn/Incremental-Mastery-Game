"""P step 5's instances: the worked solutions of each family's posed pool, for the item compiler.

    python3 tools/instances.py            (from content/grade4/procedure; writes instances/<family>.json)

A compiled item poses its bank problem or another member of the family's pool (tools/pool.py). The gates
replay an item at its other stored problems (G4, G16), so the compiler needs those pool members with
their worked solutions (docs/tools/item-compiler-and-gates.md §1). This stage writes them,
by the same taught methods and checks as tools/build.py and tools/pool.py, for every family the record keeps:

  seeds   the family's sampled problems (with `problem`, the bank id, and their stored worked solutions)
          and then the pool's chosen problems. An item's seed 0 is its own bank problem, and it poses
          every seed but that one (interfaces/scripts/index_source.ts).

Each instance's traces are in the bank's format ({method, answer, steps}), every method solve_all
admits. The construction refuses, writing nothing, where the solver changes the givens, a trace does not
end with the answer, or the checker rejects the answer.

A written anchor (step:<rule>, one step posed alone) gets instances from its candidates: the input tuples, in every
form (arity) the step takes, at which that step occurs in the stored worked solutions (the bank's, as construct.anchor defines a written
anchor's Θ, and the pool's), plus any tuple the anchor stores. Where those hold fewer than SEEDS + 1 tuples
(the anchor's own and SEEDS more), it is filled from further draws of the families whose stored solutions
use the step, the same draws (tools/pool.py draw) under seeds "harvest:<family>:<k>", in round robin, until
it holds SEEDS + 1 tuples, or the draws' Good-Turing estimate of
the support they have not shown yet, the share of drawn occurrences whose tuple was drawn only once, is
zero (every tuple drawn so far was drawn at least twice), or pool.TRIES rounds (theory/128: so that one lesson
need not pose a problem twice where the sampled domain has enough; Anthony 2026-12-02 03:00). Each instance's step takes the result its stored
solution gives (or the production's run, for a stored tuple no solution shows), refused where the
production's run or check disagrees, and is written by split_anchor.single_step, the constructor of the
anchor itself, so its reason is in the anchor's own terms. Its seeds are up to SEEDS tuples, other than
the anchor's own, picked farthest first from those already picked (P.md §7.3: as different from each other
as possible), by the pool's distance (pool.far). An item poses several side by side where one decision alone is
too easy to guess (the item compiler's G14).

Each instance's commits ([problem][trace][step id] -> {size, listed}) are written to COMMITS under the
templates, R_T and trays the record stored, by the record's own function (tools/record.py commits), with
the item compiler's problem ids: <family>@<seed>.
"""
import collections, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import productions as P     # noqa: E402
import catalog as C         # noqa: E402

from pool import SEEDS   # the pool's chosen problems per family (theory/129)
import pool as PL           # noqa: E402
OUT = PROC / "instances"
COMMITS = PROC / "instance_commits.json"


def solved(fid, g, at):
    """The instance's worked solutions, as a bank problem stores them; refuses where a check fails."""
    cls = C.FAMILIES[fid]
    chk = P.CHECKERS[cls.checker]
    traces = []
    for method, t in cls.solve_all(g):
        if t.givens != g:
            raise SystemExit(f"instances: {fid} {at}: the solver changed the givens")
        if t.answer != [f"step:{t.steps[-1]['id']}"]:
            raise SystemExit(f"instances: {fid} {at}: the trace does not end with the answer")
        if not chk(g, {}, t.steps[-1]["result"]):
            raise SystemExit(f"instances: {fid} {at}: the checker rejects {t.steps[-1]['result']!r}")
        traces.append({"method": method, "answer": t.answer[0], "steps": t.steps})
    if not traces:
        raise SystemExit(f"instances: {fid} {at}: no worked solution")
    return traces


def family(fid):
    """The family's stored problems: its sampled problems, by their stored worked solutions (which their
    items pose), then the pool's chosen ones. Every item of the family poses all of them but its own."""
    p = json.loads((PROC / "pool" / f"{fid}.json").read_text())["pool"]
    sampled = [json.loads((PROC / "bank" / f"{e['problem']}.json").read_text()) for e in p["bank"]]
    seeds = [{"params": {}, "givens": q["givens"], "traces": q["traces"], "problem": q["id"]} for q in sampled]
    seeds += [{"params": e["theta"], "givens": e["givens"], "traces": solved(fid, e["givens"], f"seed {e['seed']}")} for e in p["seeds"]]
    return {"family": fid, "seeds": [{"seed": k + 1, **e} for k, e in enumerate(seeds)]}


def harvest(rule, fams, ok):
    """Fill `ok` (tuple key -> result) for `rule` from further draws of `fams` (module doc, theory/128)."""
    import pool as PL
    import translate as TR
    live = {f: PL.grid(C.FAMILIES[f]) for f in sorted(fams) if f in C.FAMILIES}
    k, seen = 0, collections.Counter()
    # the Good-Turing stop counts only once the draws hold as many occurrences as the pool needs tuples: fewer
    # occurrences than that cannot show that the support is smaller than the pool (fac.recall_pair stopped at
    # one to three tuples, where its draws show eleven; theory/136 §6)
    pr = P.PRODUCTIONS[rule]
    while len(ok) < SEEDS + 1 and live and k < PL.TRIES and (k == 0 or 1 in seen.values() or sum(seen.values()) < SEEDS + 1):
        k += 1
        probs = []
        for f, grid in live.items():
            g = PL.draw(C.FAMILIES[f], f"harvest:{f}:{k}", grid[k % len(grid)])
            if g is None:
                continue
            try:
                solutions = C.FAMILIES[f].solve_all(g)
            except Exception:       # its worked solution cannot be written and checked: not a problem (pool.run_instance)
                continue
            for method, t in solutions:
                probs.append({"id": f"{f}#harvest{k}", "family": f, "givens": g, "traces": [{"method": method, "steps": t.steps}]})
        # a tuple counts once per drawn problem: its methods (and a step repeated in one) are not independent
        # draws, and counting them apiece showed no tuple once after a few problems (theory/136 §6)
        drawn = set()
        for s, c in TR.contexts_of(probs).get(rule, []):
            key = json.dumps(c["inputs"], ensure_ascii=False)
            if (c["problem"], key) not in drawn:
                drawn.add((c["problem"], key))
                seen[key] += 1
            # a step with no run is a choice (several right results, its check judges each): the first drawn
            # is stored, as for the stored solutions (anchors)
            if ok.setdefault(key, s["result"]) != s["result"] and "run" in pr:
                raise SystemExit(f"instances: {rule} at {key}: two drawn solutions give different results")
    return ok


def anchors(occ, fam_of, posable=lambda q: True):
    """Each written anchor's instances, chosen from its candidate tuples (module doc). A tuple at which the
    step's template offers no wrong response (`posable` false) is passed over: random play passes it with
    probability 1, and no number of problems posed together brings 1ⁿ to MAX_GUESS (P §7.18 rule 9)."""
    import split_anchor as SA
    out = {}
    for path in sorted((PROC / "bank").glob("anchor-*.json")):
        a = json.loads(path.read_text())
        st = a["traces"][0]["steps"][0]
        rule, pr = st["rule"], P.PRODUCTIONS[st["rule"]]
        own = [a["givens"][f"in{i}"] for i in range(len(st["inputs"]))]
        seen = {}                                     # tuple -> result, from the stored worked solutions
        for s, c in occ.get(rule, []):
            if c["problem"].startswith("anchor-"):
                continue
            k = json.dumps(c["inputs"], ensure_ascii=False)
            if seen.setdefault(k, s["result"]) != s["result"] and "run" in pr:
                raise SystemExit(f"instances: {rule} at {k}: two stored solutions give different results")
        for t in a.get("theta") or []:
            k = json.dumps(list(t), ensure_ascii=False)
            if k not in seen and "run" in pr:
                seen[k] = pr["run"](list(t))
        ok = {}
        for k, r in seen.items():
            ins = json.loads(k)
            if "run" in pr and pr["run"](ins) != r:
                raise SystemExit(f"instances: {rule} at {k}: the stored result {r!r} is not the production's")
            if "check" in pr and not pr["check"](ins, r):
                raise SystemExit(f"instances: {rule} at {k}: the production's check refuses {r!r}")
            ok[k] = r
        ok.setdefault(json.dumps(own, ensure_ascii=False), st["result"])
        if len(ok) < SEEDS + 1:
            fams = {fam_of[c["problem"]] for _, c in occ.get(rule, []) if c["problem"] in fam_of}
            for k, r in harvest(rule, fams, dict(ok)).items():
                if "run" in pr and pr["run"](json.loads(k)) != r:
                    raise SystemExit(f"instances: {rule} at {k}: the drawn result {r!r} is not the production's")
                if "check" in pr and not pr["check"](json.loads(k), r):
                    raise SystemExit(f"instances: {rule} at {k}: the production's check refuses {r!r}")
                ok.setdefault(k, r)

        def inst(k, r):
            ins = json.loads(k)
            src = {"id": a["id"], "givens": {f"in{i}": v for i, v in enumerate(ins)},
                   "traces": [{"method": "taught", "steps": [dict(st, inputs=[f"given:in{i}" for i in range(len(ins))], result=r)]}]}
            w = SA.single_step((a["id"], "taught"), src["traces"][0]["steps"][0], [src])
            return w["givens"], w["traces"]
        keys = sorted(ok)
        picked, rest = [json.dumps(own, ensure_ascii=False)], [k for k in keys if k != json.dumps(own, ensure_ascii=False)]
        seeds = []
        while rest and len(seeds) < SEEDS:
            # farthest first in what the step demands, then in its inputs: a tuple whose result no picked
            # tuple has comes before one that repeats a result (theory/135 §3: a result the pool always
            # shows is a pattern, not the step), and among those the one farthest from every picked tuple
            k = max(rest, key=lambda k: (min((ok[k] != ok[p], PL.far(json.loads(k), json.loads(p))) for p in picked), -keys.index(k)))
            rest.remove(k)
            picked.append(k)
            g, tr = inst(k, ok[k])
            if not posable({"id": f"{a['family']}@{len(seeds) + 1}", "family": a["family"], "givens": g, "traces": tr,
                            "written_anchor": a["written_anchor"], "numbers": a["numbers"]}):
                continue
            seeds.append({"seed": len(seeds) + 1, "params": {}, "givens": g, "traces": tr})
        # a step with a declared finite domain is posed whole (note 137): every tuple of it, together
        dom = pr.get("domain")
        whole = bool(dom) and {json.dumps(list(t), ensure_ascii=False) for t in dom} <= set(picked) and len(seeds) == len(picked) - 1
        out[a["family"]] = {"family": a["family"], "anchor": a["id"], "seeds": seeds, **({"whole": True} if whole else {})}
    return out


def main():
    rec = json.loads((PROC / "translation.json").read_text())
    out = {}
    for fid, f in sorted(rec["families"].items()):
        if fid.startswith("step:") or f.get("refused"):
            continue
        out[fid] = family(fid)
    import record as RC
    R = {r: {x for lo, hi in v for x in range(lo, hi + 1)} for r, v in rec["results"].items()}
    types = {r: t for r, t in rec["types"].items() if t.get("template")}
    probs = []
    for fid, d in out.items():
        probs += [{"id": f"{fid}@{e['seed']}", "family": fid, "givens": e["givens"], "traces": e["traces"]} for e in d["seeds"]]
    bank = [json.loads(p.read_text()) for p in sorted((PROC / "bank").glob("*.json"))]
    seen = RC.contexts_of(bank + probs)
    fam_of = {q["id"]: q["family"] for q in bank + probs if not q["id"].startswith("anchor-")}
    def posable(q):
        try:
            RC.commits(RC.contexts_of([q]), types, R, rec["families"])
            return True
        except SystemExit:
            return False
    for fid, d in anchors(seen, fam_of, posable).items():
        if rec["families"].get(fid, {}).get("refused") or fid not in rec["families"]:
            continue
        out[fid] = d
        a = next(q for q in bank if q["id"] == d["anchor"])   # the anchor's layout is its source's (anchor_source_key)
        src = {"written_anchor": a["written_anchor"], "numbers": a["numbers"]}
        probs += [{"id": f"{fid}@{e['seed']}", "family": fid, "givens": e["givens"], "traces": e["traces"], **src} for e in d["seeds"]]
    occ = RC.contexts_of(probs)
    missing = sorted(r for r in occ if r not in types)
    if missing:
        raise SystemExit(f"instances: the record selects no template for {', '.join(missing)}, which an instance's worked solution uses")
    commits = RC.commits(occ, types, R, rec["families"])
    OUT.mkdir(exist_ok=True)
    for p in OUT.glob("*.json"):
        if p.stem not in out:
            p.unlink()
    for fid, d in out.items():
        (OUT / f"{fid}.json").write_text(json.dumps(d, separators=(",", ":"), ensure_ascii=False) + "\n")
    COMMITS.write_text("{\n" + ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, separators=(',', ':'), ensure_ascii=False)}"
                                           for k, v in sorted(commits.items())) + "\n}\n")
    print(f"instances: {len(out)} families, {sum(len(d['seeds']) for d in out.values())} instances")


if __name__ == "__main__":
    main()
