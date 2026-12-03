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

A written anchor (step:<rule>, one step posed alone) gets instances from the input tuples at which its step
occurs in the stored worked solutions (the bank's and the family pools', every one a sampled problem or
written by hand), any tuple the anchor stores (note 137's declared domain), and the inputs written for the
step by hand in written/steps.json (theory/128 §2, §4; decision 2026-12-03 "No stored problem is made by a
program"). Nothing is drawn or enumerated. Each instance's step takes the result its stored solution gives
(or the production's run), refused where the production's run or check disagrees, and is written by
split_anchor.single_step. Where there are more than SEEDS such tuples, the seeds are picked farthest first
among them (pool.far); where there are fewer, the pool is reported short.

Each instance's commits ([problem][trace][step id] -> {size, listed}) are written to COMMITS under the
templates, R_T and trays the record stored, by the record's own function (tools/record.py commits), with
the item compiler's problem ids: <family>@<seed>.
"""
import collections, json, math, pathlib, sys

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
    seeds += [{"params": {}, "givens": e["givens"], "traces": solved(fid, e["givens"], f"seed {e['seed']}"), "written": True} for e in p["seeds"]]
    return {"family": fid, "seeds": [{"seed": k + 1, **e} for k, e in enumerate(seeds)]}


def written_steps():
    """The inputs written by hand for each step: {rule: [{"inputs": [...], "why": ...}]}."""
    path = PROC / "written" / "steps.json"
    return json.loads(path.read_text()) if path.exists() else {}


def chosen(ok, written, start):
    """Farthest first (P §7.3 step 1) from the tuples `start` among the stored and hand-written tuples `ok`
    (key -> result): a tuple whose result no picked tuple has before one that repeats a result (theory/135
    §3), then the one farthest (pool.far) from every tuple picked. It only orders problems already stored
    or written by hand; it makes none."""
    import pool as PL
    keys = sorted(ok)
    at = {k: i for i, k in enumerate(keys)}
    val = {k: json.loads(k) for k in keys}
    picked = list(start)
    rest = [k for k in keys if k not in set(picked)]
    near = {k: min(((ok[k] != ok[p], PL.far(val[k], json.loads(p))) for p in picked), default=(True, math.inf)) for k in rest}
    while rest:
        k = max(rest, key=lambda k: (near[k], -at[k]))
        rest.remove(k)
        yield k
        for x in rest:
            near[x] = min(near[x], (ok[x] != ok[k], PL.far(val[x], val[k])))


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
        wrote = set()
        for w in written_steps().get(rule, []):
            k = json.dumps(w["inputs"], ensure_ascii=False)
            if k in ok:
                raise SystemExit(f"instances: {rule}: written input {k} repeats a stored one")
            if "run" in pr:
                r = pr["run"](w["inputs"])
            elif "pick" in pr:
                r = pr["pick"](w["inputs"])
            else:
                r = pr["picks"]
            if "in_bounds" in pr and not pr["in_bounds"](w["inputs"]) or ("check" in pr and not pr["check"](w["inputs"], r)):
                raise SystemExit(f"instances: {rule}: written input {k} is refused by the production; rewrite it")
            ok[k] = r
            wrote.add(k)

        def inst(k, r):
            ins = json.loads(k)
            src = {"id": a["id"], "givens": {f"in{i}": v for i, v in enumerate(ins)},
                   "traces": [{"method": "taught", "steps": [dict(st, inputs=[f"given:in{i}" for i in range(len(ins))], result=r)]}]}
            w = SA.single_step((a["id"], "taught"), src["traces"][0]["steps"][0], [src])
            return w["givens"], w["traces"]
        own_k = json.dumps(own, ensure_ascii=False)
        picked, seeds = [own_k], []
        for k in chosen(ok, wrote, [own_k]):
            if len(seeds) >= SEEDS:
                break
            picked.append(k)
            g, tr = inst(k, ok[k])
            if not posable({"id": f"{a['family']}@{len(seeds) + 1}", "family": a["family"], "givens": g, "traces": tr,
                            "written_anchor": a["written_anchor"], "numbers": a["numbers"]}):
                continue
            seeds.append({"seed": len(seeds) + 1, "params": {}, "givens": g, "traces": tr, **({"written": True} if k in wrote else {})})
        # a step with a declared finite domain is posed whole (note 137): every tuple of it, together
        dom = pr.get("domain")
        whole = bool(dom) and {json.dumps(list(t), ensure_ascii=False) for t in dom} <= set(picked) and len(seeds) == len(picked) - 1
        short = 0 if dom else max(0, SEEDS - len(seeds))
        if short:
            print(f"instances: {a['family']} SHORT by {short}: write inputs for {rule} in written/steps.json", flush=True)
        out[a["family"]] = {"family": a["family"], "anchor": a["id"], "seeds": seeds, **({"whole": True} if whole else {}), **({"short": short} if short else {})}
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
