"""P step 5's instances for Book I: the worked solutions of each family's stored pool, for the item compiler.

    python3 tools/instances.py            (from content/euclid-book1/procedure; writes instances/<family>.json
                                           and instance_commits.json)
    python3 tools/instances.py --out DIR --commits FILE family ...     (a preview of some families)

A compiled item poses its bank problem or another member of the family's pool (tools/pool.py). The gates
replay an item at its other stored problems (G4, G16), so the compiler reads them with their worked
solutions (interfaces/scripts/compile_items.ts, index_source.ts), in grade 4's format:

  seeds   the family's sampled problem (with `problem`, the bank id, and its stored worked solutions), then
          the pool's chosen problems, with the worked solutions the pool stage wrote and step-checked as it
          chose them (tools/pool.py valid: the bank's replay, figure findings, checker and menus). An item's
          seed 0 is its own bank problem, and it poses every seed but that one (index_source.ts).

Every family the record keeps gets one; a family the record refuses (rule 7(d)) gets none.

A written anchor (bank/anchor.<atom>.json, one step posed alone on its own figure) gets instances from its
candidates: every occurrence of its step type in the stored worked solutions of the bank and of the pools,
built into a one-step problem by the anchor's own constructor (tools/anchors.py build) and kept when its
replay and figure have no finding (anchors._findings, as for the anchor itself). An anchor's item states
its family's goal, which is its own step's result (anchor_families.json), so a candidate is kept only when
it poses that same goal on the same givens' names: the same step taken on another figure. Its seeds are
up to SEEDS such problems other than the anchor's own, chosen farthest first from it by the pool's
distance (construct.far; P §7.3 step 1).

Each instance's commits ([problem][trace][step path] -> {listed, size, right}) are written to COMMITS for the
selected templates, by the record's own function (tools/record.py commits_of), under the item compiler's
problem ids <family>@<seed>; the kit reads them beside the record's (interfaces/src/kits/euclid-book1). The
file is {"lists": [...], "commits": {...}}: each distinct listed-responses list once, a commit's `listed` its
index there.
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import pool as PL       # noqa: E402
import anchors as AN    # noqa: E402
import record as RC     # noqa: E402

SEEDS = PL.SEEDS
OUT = PROC / "instances"
COMMITS = PROC / "instance_commits.json"


def family(fid):
    """The family's stored problems: its sampled problem, by its stored worked solutions (which its item
    poses), then the pool's chosen ones."""
    f = PROC / "pool" / f"{fid}.json"
    if not f.exists():
        raise SystemExit(f"instances: {fid} has no stored pool (run the pool stage)")
    p = json.loads(f.read_text())
    sampled = [json.loads((PROC / "bank" / f"{e['problem']}.json").read_text()) for e in p["bank"]]
    seeds = [{"params": q["params"], "givens": q["givens"], "traces": q["traces"], "problem": q["id"]} for q in sampled]
    seeds += [{"params": e["params"], "givens": e["givens"], "traces": e["traces"]} for e in p["seeds"]]
    return {"family": fid, "seeds": [{"seed": k + 1, **e} for k, e in enumerate(seeds)]}


def anchor(a, fam, problems):
    """A written anchor's instances (module doc). a: its bank problem; fam: its family (anchor_families.json);
    problems: {id: problem} of the stored worked solutions its candidates come from."""
    atom = a["written_anchor"]
    own = PL.key(a["givens"])
    cands, seen = [], {own}
    for qid in sorted(problems):
        for o in AN.occurrences(problems[qid]):
            st = o[0]
            if not (AN._matches(st, atom) and AN._usable(o[1])):
                continue
            # the goal build gives the anchor family (anchors.build), read before building
            goal = ({"decide": st.get("feature") or "", "plan": st["rule"] == "plan"}
                    if st.get("kind") == "decision" else st.get("result"))
            if goal != fam["goal"]:
                continue
            q, f = AN.build(problems, atom, atom, o, qid)
            # the same goal on the same givens' names: the item's prompt is the family's goal
            if f["goal"] != fam["goal"] or f["givens"] != fam["givens"] or PL.key(q["givens"]) in seen:
                continue
            seen.add(PL.key(q["givens"]))
            cands.append(q)
    gs = [q["givens"] for q in cands]
    known = {}
    while True:
        chosen, _, need = PL.choose([a["givens"]], gs, known)
        if not need:
            break
        for i in need:
            known[i] = "; ".join(AN._findings(cands[i])) or None
    return {"family": a["family"], "anchor": a["id"],
            "seeds": [{"seed": k + 1, "params": {}, "givens": cands[i]["givens"], "traces": cands[i]["traces"]}
                      for k, i in enumerate(chosen)]}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(OUT), help="the instances directory (a preview writes elsewhere)")
    ap.add_argument("--commits", default=str(COMMITS))
    ap.add_argument("families", nargs="*", help="only these families and anchors (a preview)")
    a = ap.parse_args(argv)
    out_dir, commits_file = pathlib.Path(a.out), pathlib.Path(a.commits)
    only = set(a.families)
    rec = json.loads((PROC / "translation.json").read_text())
    fams, anchor_fams = RC.families()
    stale = sorted(f for f in rec["families"] if f not in fams and f not in anchor_fams)
    if stale:
        raise SystemExit(f"instances: translation.json records {len(stale)} families that are neither domain families nor "
                         f"written anchors now (e.g. {stale[0]}): rerun the translate stage")
    out = {}
    for fid, f in sorted(rec["families"].items()):
        if fid in anchor_fams or f.get("refused") or (only and fid not in only):
            continue
        out[fid] = family(fid)
    # the stored worked solutions an anchor's candidates come from: the bank's and the pools'
    problems = {q["id"]: q for q in PL.bank_problems()}
    for fid, d in out.items():
        for e in d["seeds"]:
            if "problem" not in e:
                problems[f"{fid}@{e['seed']}"] = {"id": f"{fid}@{e['seed']}", "family": fid, "givens": e["givens"],
                                                  "traces": e["traces"]}
    for path in sorted((PROC / "bank").glob("anchor.*.json")):
        a = json.loads(path.read_text())
        if only and a["family"] not in only:
            continue
        if a["family"] not in rec["families"] or rec["families"][a["family"]].get("refused"):
            continue
        out[a["family"]] = anchor(a, anchor_fams[a["family"]], problems)
    probs = [{"id": f"{fid}@{e['seed']}", "family": fid, "givens": e["givens"], "traces": e["traces"]}
             for fid, d in out.items() for e in d["seeds"]]
    occ = RC.T.contexts(probs, {**fams, **anchor_fams})
    types = {r: t for r, t in rec["types"].items() if t.get("template")}
    missing = sorted(r for r in occ if r not in types)
    if missing:
        raise SystemExit(f"instances: the record selects no template for {', '.join(missing)}, which an instance's worked solution uses")
    commits = RC.commits_of(occ, types)
    out_dir.mkdir(parents=True, exist_ok=True)
    if not only:
        for p in out_dir.glob("*.json"):
            if p.stem not in out:
                p.unlink()
    for fid, d in out.items():
        (out_dir / f"{fid}.json").write_text(json.dumps(d, separators=(",", ":"), ensure_ascii=False) + "\n")
    # each distinct listed-responses list stored once ("lists"), a commit naming its list by index: the same
    # palette of cards is listed at most cite commits, so writing it at each made the file 85 MB
    lists, at = [], {}
    for k in sorted(commits):
        for tr in commits[k].values():
            for c in tr.values():
                key = json.dumps(c["listed"], ensure_ascii=False)
                if key not in at:
                    at[key] = len(lists)
                    lists.append(c["listed"])
                c["listed"] = at[key]
    commits_file.write_text('{"lists": [\n' + ",\n".join(json.dumps(x, separators=(",", ":"), ensure_ascii=False) for x in lists)
                            + '\n],\n"commits": {\n' + ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, separators=(',', ':'), ensure_ascii=False)}"
                                                         for k, v in sorted(commits.items())) + "\n}}\n")
    print(f"instances: {len(out)} families, {sum(len(d['seeds']) for d in out.values())} instances")


if __name__ == "__main__":
    main(sys.argv[1:])
