"""P step 5's instances for Book I: the worked solutions of each family's stored pool, for the item compiler.

    python3 tools/instances.py            (from content/euclid-book1/procedure; writes instances/<family>.json
                                           and instance_commits.json)
    python3 tools/instances.py --out DIR --commits FILE family ...     (a preview of some families)

A compiled item poses its bank problem or another member of the family's pool (tools/pool.py). The gates
replay an item at its other stored problems (G4, G16), so the compiler reads them with their worked
solutions (interfaces/scripts/compile_items.ts, index_source.ts), in grade 4's format:

  seeds   the family's sampled problem (with `problem`, the bank id, and its stored worked solutions), then
          the problems written for the family by hand (tools/pool.py), with the worked solutions the pool
          stage wrote and step-checked (tools/pool.py valid: the bank's replay, figure findings, checker and
          menus). An item's
          seed 0 is its own bank problem, and it poses every seed but that one (index_source.ts).

Every family the record keeps gets one; a family the record refuses (rule 7(d)) gets none.

A written anchor (bank/anchor.<atom>.json, one step posed alone on its own figure) gets instances from its
candidates: every occurrence of its step type in the stored worked solutions of the bank and of the pools,
built into a one-step problem by the anchor's own constructor (tools/anchors.py build) and kept when its
replay and figure have no finding (anchors._findings, as for the anchor itself): the same step taken on
another figure. Each states its own step's result as its goal (`own`; the item poses it as that problem's
prompt), as the anchor states its own (anchor_families.json). Its seeds are
these problems other than the anchor's own: every one while they are at most SEEDS, else SEEDS of them
taken farthest first from it by the pool's distance (construct.far). They are steps of stored problems,
not new problems; nothing here makes a problem (decision 2026-12-03 "No stored problem is made by a
program").

Each instance's commits ([problem][trace][step path] -> {listed, size, right}) are written to COMMITS for the
selected templates, by the record's own function (tools/record.py commits_of), under the item compiler's
problem ids <family>@<seed>; the kit reads them beside the record's (interfaces/src/kits/euclid-book1). The
file is {"lists": [...], "commits": {...}}: each distinct listed-responses list once, a commit's `listed` its
index there.
"""
import argparse
import json
import multiprocessing
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import pool as PL       # noqa: E402
import anchors as AN    # noqa: E402
import relabel as RL    # noqa: E402
from relabel import points_of, renaming, rename  # noqa: E402
import record as RC     # noqa: E402

SEEDS = PL.POOL_PROBLEMS - 1
OUT = PROC / "instances"
COMMITS = PROC / "instance_commits.json"

def relabelled(fid, seeds, fam):
    """The seeds with every one but the sampled problems renamed (tools/relabel.py), each with its
    renaming (`names`) and its family's statement and goal renamed (`posed`, which the item compiler
    phrases as the prompt); each renamed problem replayed by the bank's checks."""
    rng = random.Random(f"relabel:{fid}")
    taken = set()
    out = []
    for e in seeds:
        if "problem" in e:
            out.append(e)
            continue
        # a written anchor's problem other than its own has its own goal (`own`, anchor below)
        fe = {**fam, **e.get("own", {})}
        # the family's letters too: a name the family declares can be one the problem's figure merges away
        fl = points_of({k: v for k, v in fe.items() if k not in RL.FAMILY_KEEP}, set())
        m = renaming(points_of({"g": e["givens"], "t": e["traces"]}, fl), rng, taken)
        if m is None:
            # a figure that names almost every letter (a pool problem with 25 points) has no other
            # order-keeping lettering: it is posed as the solver letters it, in the sampled problem's class
            out.append({**e, "posed": {k: fe[k] for k in ("requested", "goal") if fe.get(k) is not None}} if "own" in e else e)
            continue
        r = {**e, "params": rename(e.get("params") or {}, m), "givens": rename(e["givens"], m), "traces": rename(e["traces"], m), "names": m,
             "posed": {k: rename(fe[k], m) for k in ("requested", "goal") if fe.get(k) is not None}}
        if "own" in e:
            r["own"] = rename(e["own"], m)
        bad = AN._findings({"id": f"{fid}@{e['seed']}", "givens": r["givens"], "traces": r["traces"]})
        # and the family's own checker, on the family renamed the same way
        rf = RL.rename_family(fe, m)
        P_ = AN.P
        if not bad and rf.get("checker") in P_.CHECKERS:
            for t in r["traces"]:
                if not P_.CHECKERS[rf["checker"]](r["givens"], r["params"], t["steps"][-1]["result"], family=rf, steps=t["steps"]):
                    bad = [f"the family's checker fails ({t['method']})"]
                    break
        if bad:
            raise SystemExit(f"instances: {fid} seed {e['seed']} renamed by {m}: {bad[0][:200]}")
        out.append(r)
    return out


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


_ANCHORS = {}


def _anchor_at(i):
    a = _ANCHORS["todo"][i]
    return anchor(a, _ANCHORS["fams"][a["family"]], _ANCHORS["problems"], _ANCHORS["occs"])


def anchor(a, fam, problems, occs=None):
    """A written anchor's instances (module doc). a: its bank problem; fam: its family (anchor_families.json);
    problems: {id: problem} of the stored worked solutions its candidates come from; occs: their step
    occurrences [(id, occurrence)] in that order (anchors.occurrences), computed once for every anchor."""
    atom = a["written_anchor"]
    own = PL.key(a["givens"])
    cands, seen = [], {own}
    if occs is None:
        occs = [(qid, o) for qid in sorted(problems) for o in AN.occurrences(problems[qid])]
    for qid, o in occs:
        st = o[0]
        if not (AN._matches(st, atom) and AN._usable(o[1])):
            continue
        q, f = AN.build(problems, atom, atom, o, qid)
        if PL.key(q["givens"]) in seen:
            continue
        seen.add(PL.key(q["givens"]))
        # the same step on another figure, with its own result as its goal: the item poses each problem
        # with its own prompt (`posed`)
        q["own"] = {"goal": f["goal"], "givens": f["givens"]}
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
            "seeds": [{"seed": k + 1, "params": {}, "givens": cands[i]["givens"], "traces": cands[i]["traces"],
                       "own": cands[i]["own"]} for k, i in enumerate(chosen)]}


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
    todo = []
    for path in sorted((PROC / "bank").glob("anchor.*.json")):
        a = json.loads(path.read_text())
        if only and a["family"] not in only:
            continue
        if a["family"] not in rec["families"] or rec["families"][a["family"]].get("refused"):
            continue
        todo.append(a)
    if todo:
        # each anchor's instances are its own: built in parallel, on one list of the step occurrences
        _ANCHORS.update(problems=problems, fams=anchor_fams, todo=todo,
                        occs=[(qid, o) for qid in sorted(problems) for o in AN.occurrences(problems[qid])])
        with multiprocessing.get_context("fork").Pool() as pool_:
            for a, d in zip(todo, pool_.map(_anchor_at, range(len(todo)), chunksize=1)):
                out[a["family"]] = d
        _ANCHORS.clear()
    for fid, d in out.items():
        d["seeds"] = relabelled(fid, d["seeds"], fams.get(fid) or anchor_fams[fid])
    probs = [{"id": f"{fid}@{e['seed']}", "family": fid, "givens": e["givens"], "traces": e["traces"],
              **({"names": e["names"]} if "names" in e else {}), **({"own": e["own"]} if "own" in e else {})} for fid, d in out.items() for e in d["seeds"]]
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
