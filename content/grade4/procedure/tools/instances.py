"""P step 5's instances: the worked solutions of each family's posed pool, for the item compiler.

    python3 tools/instances.py            (from content/grade4/procedure; writes instances/<family>.json)

A compiled item poses its bank problem or another member of the family's pool (tools/pool.py). The gates
replay an item at other seeds (G4) and at every parameter θ (G16), so the compiler needs those pool
members with their worked solutions (docs/tools/item-compiler-and-gates.md §1). This stage writes them,
by the same taught methods and checks as tools/build.py and tools/pool.py, for every family the record keeps:

  seeds   the pool's fresh instances 1 to SEEDS. Seed 0 is the bank problem.
  thetas  the pool's instance at each declared θ, in the order of the record's "thetas"; a θ at which
          the draw has no instance is written with "instances": 0 and nothing to replay.

Each instance's traces are in the bank's format ({method, answer, steps}), every method solve_all
admits. The construction refuses, writing nothing, where the solver changes the givens, a trace does not
end with the answer, or the checker rejects the answer. The written anchors (step:<rule>) have one
instance, the bank's, and get no file.

Each instance's commits ([problem][trace][step id] -> {size, listed}) are written to COMMITS by the
record's own function (tools/record.py commits) under the record's selected templates, R_T and trays, with
the item compiler's problem ids: <family>@<seed> and <family>@θ<i>, i the θ's index in "thetas".
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import productions as P     # noqa: E402
import catalog as C         # noqa: E402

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


def family(fid, support):
    p = json.loads((PROC / "pool" / f"{fid}.json").read_text())["pool"]
    if [t["theta"] for t in p["thetas"]] != support["thetas"]:
        raise SystemExit(f"instances: {fid}: the pool's θs are not the record's; run the pool and record stages")
    seeds = [{"seed": e["seed"], "params": e["theta"], "givens": e["givens"],
              "traces": solved(fid, e["givens"], f"seed {e['seed']}")} for e in p["seeds"]]
    thetas = [{"theta": t["theta"], "instances": 0} if t["givens"] is None else
              {"theta": t["theta"], "givens": t["givens"], "traces": solved(fid, t["givens"], f"θ {t['theta']}")}
              for t in p["thetas"]]
    return {"family": fid, "seeds": seeds, "thetas": thetas}


def main():
    rec = json.loads((PROC / "translation.json").read_text())
    out = {}
    for fid, f in sorted(rec["families"].items()):
        if fid.startswith("step:") or f.get("refused"):
            continue
        out[fid] = family(fid, f["support"])
    import record as RC
    R = {r: {x for lo, hi in v for x in range(lo, hi + 1)} for r, v in rec["results"].items()}
    types = {r: t for r, t in rec["types"].items() if t.get("template")}
    probs = []
    for fid, d in out.items():
        probs += [{"id": f"{fid}@{e['seed']}", "family": fid, "givens": e["givens"], "traces": e["traces"]} for e in d["seeds"]]
        probs += [{"id": f"{fid}@θ{i}", "family": fid, "givens": e["givens"], "traces": e["traces"]}
                  for i, e in enumerate(d["thetas"]) if "givens" in e]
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
    print(f"instances: {len(out)} families, {sum(len(d['seeds']) + len(d['thetas']) for d in out.values())} instances")


if __name__ == "__main__":
    main()
