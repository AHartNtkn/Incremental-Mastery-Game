"""P step 5's instances: stored worked solutions of a family's other instances, for the item compiler.

    python3 tools/instances.py            (from content/grade4/procedure; writes instances/<family>.json)

A compiled item poses its bank problem. The gates replay an item at other seeds (G4: the worked example
must not pass them, and an item must solve at each) and at every parameter the record lists (G16), so
the compiler needs those instances with their worked solutions (docs/tools/item-compiler-and-gates.md
§5, "G16 and G4's copy test need instances other than the bank problem"). Only the subject's trace
builder writes worked solutions, so this stage writes them, by the same taught methods and the same
checks as tools/build.py and tools/certify.py, for every family the record keeps:

  seeds   1 to SEEDS (G4's fresh seeds): the family's own draw, seeded "instance:<family>:<k>", at
          θ = live[k mod len(live)], live the grid's arguments (tools/certify.py grid) at which the draw
          has an instance, or a proof family's cell representatives. Seed 0 is the bank problem.
  thetas  one entry per parameter the record lists (support.thetas, or each cell's representative):
          a cell's recorded instance, or the first instance of the draw's support at the parameter
          (tools/certify.py support, its choice paths in order). A parameter at which the draw has no
          instance (an argument combination the draw rejects on every path) is written with
          "instances": 0 and nothing to replay.

Each instance's traces are in the bank's format ({method, answer, steps}), every method solve_all
admits. The construction refuses, writing nothing, where the solver changes the givens, a trace does not
end with the answer, the checker rejects the answer, or no draw gives an instance. The written anchors
(step:<rule>) have one instance, the bank's, and get no file.
"""
import json, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import productions as P     # noqa: E402
import catalog as C         # noqa: E402
import certify as CE        # noqa: E402

SEEDS = 90          # gates.ts g4Solvable's fresh seeds, 1..fresh
TRIES = 10_000      # draws tried for one instance (tools/build.py instance)
OUT = PROC / "instances"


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


def draw(fid, key, kw):
    cls = C.FAMILIES[fid]
    r = random.Random(key)
    for _ in range(TRIES):
        g = cls.draw(r, **kw)
        if g:
            return g
    raise SystemExit(f"instances: {fid}: no instance in {TRIES:,} draws at {kw} ({key})")


def first(fid, kw):
    """The first instance of the draw's support at kw, or None where it has none."""
    cls = C.FAMILIES[fid]
    return next(iter(CE.support(cls.draw, kw, CE.LARGER.get(fid, CE.LIMIT))), None)


def family(fid, support):
    cls = C.FAMILIES[fid]
    if support.get("method") == "cells":
        # a proof family: its support is too large to enumerate, and each cell's recorded instance shows
        # the draw has one at the cell's representative
        at = {json.dumps(c["representative"], sort_keys=True): cls.finish(dict(c["instance"])) for c in support["cells"]}
    else:
        at = {json.dumps(kw, sort_keys=True): first(fid, kw) for kw in CE.grid(cls)}
    live = [json.loads(k) for k, g in at.items() if g is not None]
    if not live:
        raise SystemExit(f"instances: {fid}: the draw has no instance at any argument")
    seeds = []
    for k in range(1, SEEDS + 1):
        kw = live[k % len(live)]
        g = draw(fid, f"instance:{fid}:{k}", kw)
        seeds.append({"seed": k, "params": kw, "givens": g, "traces": solved(fid, g, f"seed {k}")})
    thetas = []
    if support.get("method") == "cells":
        for c in support["cells"]:
            g = cls.finish(dict(c["instance"]))
            thetas.append({"theta": c["representative"], "givens": g, "traces": solved(fid, g, f"cell {c['id']}")})
    else:
        for th in support.get("thetas") or []:
            key = json.dumps(th, sort_keys=True)
            g = at[key] if key in at else first(fid, th)
            if g is None:
                thetas.append({"theta": th, "instances": 0})
                continue
            thetas.append({"theta": th, "givens": g, "traces": solved(fid, g, f"θ {th}")})
    return {"family": fid, "seeds": seeds, "thetas": thetas}


def main():
    rec = json.loads((PROC / "translation.json").read_text())
    out = {}
    for fid, f in sorted(rec["families"].items()):
        if fid.startswith("step:") or f.get("refused"):
            continue
        out[fid] = family(fid, f["support"])
    OUT.mkdir(exist_ok=True)
    for p in OUT.glob("*.json"):
        if p.stem not in out:
            p.unlink()
    for fid, d in out.items():
        (OUT / f"{fid}.json").write_text(json.dumps(d, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(f"instances: {len(out)} families, {sum(len(d['seeds']) + len(d['thetas']) for d in out.values())} instances")


if __name__ == "__main__":
    main()
