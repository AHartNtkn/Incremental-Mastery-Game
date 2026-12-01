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
end with the answer, or the checker rejects the answer.

A written anchor (step:<rule>, one step posed alone) gets instances over its Θ: the input tuples at which
that step occurs in the stored worked solutions (the bank's, as construct.anchor defines a written
anchor's Θ, and the pool's), plus any Θ the anchor stores. Each instance's step takes the result its stored
solution gives (or the production's run, for a stored Θ tuple no solution shows), refused where the
production's run or check disagrees, and is written by split_anchor.single_step, the constructor of the
anchor itself, so its reason is in the anchor's own terms. Its seeds are up to SEEDS tuples, other than
the anchor's own, picked farthest first from those already picked (P.md §7.3: as different from each other
as possible); its thetas are every tuple. An item poses several side by side where one decision alone is
too easy to guess (the item compiler's G14).

Each instance's commits ([problem][trace][step id] -> {size, listed}) are written to COMMITS under the
templates, R_T and trays the record stored, with the item compiler's problem ids: <family>@<seed> and
<family>@θ<i>, i the θ's index in "thetas". A template's count at a commit is translate.py's candidate
count for it; a field template the record selected that translate.py no longer offers (no text input,
2026-12-01; ItemView builds the field from tiles) is counted over the field's language, as the record
counted it when it selected it (stored_count). Run on the bank, this reproduces every stored commit.
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import productions as P     # noqa: E402
import catalog as C         # noqa: E402

SEEDS = 10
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


def field_count(rule, tpl, s, c):
    """A field template's (m, a) at one commit: its language and the responses it accepts, as translate.py
    counted it when the record selected it (before 2026-12-01's no-text change)."""
    import translate as TR
    pr, D = P.PRODUCTIONS[rule], TR.DIGITS
    if tpl == "word-field":
        if pr.get("role") == "choose":
            return (len(s.get("options") or []), 1)
        if rule in TR.VOCAB:
            return (len(TR.VOCAB[rule]), 1)
        if rule == "pv.place_of":
            return (7, 1)
        if rule == "name.periods":
            return (len(str(c["inputs"][0]).replace(",", " ").replace("-", " ").split()), 1)
    if rule in TR.WRITTEN and tpl == TR.WRITTEN[rule]:
        return TR.field_m(tpl, s)
    if tpl == "answer-field":
        return (10 ** D, 1)
    if tpl == "count-unit-field":
        return (2 * 10 ** D, 1)
    if tpl == "pair-field":
        return (10 ** (2 * D), 1)
    if tpl == "relation-field":
        return (len(TR.RELS) * 10 ** D, 1)
    if tpl == "number-field":
        if rule in ("ord.by_digit", "ord.by_places"):
            return (10 ** len(s["result"]), 1)
        if "check" in pr:
            return (10 ** D, max(1, TR.accepted_in(rule, c["inputs"], 0, 10 ** D)))
        return (10 ** D, 1)
    raise SystemExit(f"instances: no count for {rule} under the stored template {tpl}")


def stored_commits(occ, types, R, families):
    """record.commits, with each type counted under its stored template: translate.py's candidates, given
    the stored field template's count where translate.py no longer offers it (so a ports law still
    multiplies it by the binding groups)."""
    import translate as TR, record as RC
    orig = TR._candidates

    def with_stored(rule, os_):
        out = orig(rule, os_)
        tpl = types.get(rule, {}).get("template")
        if tpl and not any(x[1] == tpl and len(x) == 3 and x[2] for x in out):
            out.append(("entry", tpl, [field_count(rule, tpl, s, c) for s, c in os_]))
        return out
    TR._candidates = with_stored
    try:
        return RC.commits(occ, types, R, families)
    finally:
        TR._candidates = orig


def _far(a, b):
    """How different two input tuples are: log distance between numbers, 1 for any other difference."""
    import math
    fa, fb = json.dumps(a), json.dumps(b)
    if fa == fb:
        return 0.0
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return sum(_far(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return abs(math.log1p(abs(a)) - math.log1p(abs(b)))
    return 1.0


def anchors(occ):
    """Each written anchor's instances over its Θ (module doc)."""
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
            if len(ins) != len(own):
                continue
            if "run" in pr and pr["run"](ins) != r:
                raise SystemExit(f"instances: {rule} at {k}: the stored result {r!r} is not the production's")
            if "check" in pr and not pr["check"](ins, r):
                raise SystemExit(f"instances: {rule} at {k}: the production's check refuses {r!r}")
            ok[k] = r
        ok.setdefault(json.dumps(own, ensure_ascii=False), st["result"])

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
            k = max(rest, key=lambda k: (min(_far(json.loads(k), json.loads(p)) for p in picked), -keys.index(k)))
            rest.remove(k)
            picked.append(k)
            g, tr = inst(k, ok[k])
            seeds.append({"seed": len(seeds) + 1, "params": {}, "givens": g, "traces": tr})
        thetas = []
        for k in keys:
            g, tr = inst(k, ok[k])
            thetas.append({"theta": json.loads(k), "givens": g, "traces": tr})
        out[a["family"]] = {"family": a["family"], "anchor": a["id"], "seeds": seeds, "thetas": thetas}
    return out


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
    bank = [json.loads(p.read_text()) for p in sorted((PROC / "bank").glob("*.json"))]
    seen = RC.contexts_of(bank + probs)
    for fid, d in anchors(seen).items():
        if rec["families"].get(fid, {}).get("refused") or fid not in rec["families"]:
            continue
        out[fid] = d
        a = next(q for q in bank if q["id"] == d["anchor"])   # the anchor's layout is its source's (anchor_source_key)
        src = {"written_anchor": a["written_anchor"], "numbers": a["numbers"]}
        probs += [{"id": f"{fid}@{e['seed']}", "family": fid, "givens": e["givens"], "traces": e["traces"], **src} for e in d["seeds"]]
        probs += [{"id": f"{fid}@θ{i}", "family": fid, "givens": e["givens"], "traces": e["traces"], **src}
                  for i, e in enumerate(d["thetas"])]
    occ = RC.contexts_of(probs)
    missing = sorted(r for r in occ if r not in types)
    if missing:
        raise SystemExit(f"instances: the record selects no template for {', '.join(missing)}, which an instance's worked solution uses")
    commits = stored_commits(occ, types, R, rec["families"])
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
