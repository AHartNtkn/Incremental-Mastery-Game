"""P step 4, Translate: each Book I family's stored pool (P §7.3 step 1; §7.18 rule 12; decision
2026-12-03 "No stored problem is made by a program").

A family's pool is the problems the game poses for it: the problems written for it by hand, one at a
time, in written/<family>.json (`[{"params": {...}, "why": "..."}]`:
the figure the writer chose, in the family's parameters, and why the problem is in the set; see
written/README.md). Its sampled problems (the bank) are examined only to find skills and are never posed
(P §7.18 rule 12); a written problem the same as a sampled one is refused. No program makes or picks a pool problem: this tool only writes each written
problem's worked solutions with the family's solver and checks them as the bank's are (tools/sweep.py
`findings`: the replay of every step, the figure findings, the family's checker; the menus at inference
sites, tools/menus.py; every step type one the sampled problems' stored worked solutions show). A
written problem that fails is refused loudly with its reason, and the writer rewrites it. A pool holding
fewer than POOL_PROBLEMS problems is reported short and is written for, never filled by a program.

Each pool problem is stored with its parameters (after the family's snap), its givens and its worked
solutions in the bank's format; tools/instances.py reads them.

Run from content/euclid-book1/procedure:
    python3 tools/pool.py [--jobs J] [family ...]      (writes pool/<family>.json)
"""
import argparse
import json
import multiprocessing as mp
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import sweep                   # noqa: E402
import menus as M              # noqa: E402
import construct               # noqa: E402

solve, P = sweep.solve, sweep.P
OUT = PROC / "pool"
# the pool holds POOL_PROBLEMS written problems: the distinct problems a
# skill poses to any player who never fails a review (theory/129; the game's constants stage)
POOL_PROBLEMS = int(re.search(r"export const POOL_PROBLEMS = (\d+);",
                              (PROC.parents[2] / "game/src/core/constants.generated.ts").read_text()).group(1))


def bank_problems(fid=None):
    """The sampled problems (written anchors excluded), of one family or all."""
    out = []
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if q.get("written_anchor") or q["family"].startswith("anchor."):
            continue
        if fid is None or q["family"] == fid:
            out.append(q)
    return out


_BANK_TYPES = None


def bank_types():
    """The step types of the sampled problems' stored worked solutions: the only ones with units."""
    global _BANK_TYPES
    if _BANK_TYPES is None:
        _BANK_TYPES = {x for ts in construct.rows(bank_problems(), P).values() for x in ts}
    return _BANK_TYPES


def support():
    """The families of the support with a sampled problem (anchor families are not in it)."""
    return sorted({q["family"] for q in bank_problems()} & set(solve.SOLVERS))


def key(g):
    return json.dumps(g, sort_keys=True, default=str)


def reason(why):
    """A refusal's reason grouped by kind: its message with the numbers and names taken out."""
    return re.sub(r"\b[A-Z][A-Za-z0-9]*\b", "X", sweep.why(why))[:100]


def solved(fid, params):
    """(params after the snap, givens, traces) of a draw, None where the box leaves it out, or the
    solver's failure as a string."""
    params = json.loads(json.dumps(params))   # the snap moves it in place
    P.RELATION_LOG.clear()
    try:
        g, traces = solve.SOLVERS[fid](params)
    except P.OutsideBox:
        return None
    except Exception as e:      # the worked solution cannot be written at this draw
        return f"solver: {type(e).__name__} {str(e)[:120]}"
    g.pop("goal", None)
    return params, g, traces


def valid(fid, params, g, traces):
    """(None, stored traces) where the problem's worked solutions pass the bank's checks and use only
    step types a sampled problem shows (module doc); (the reason, None) otherwise."""
    fam = sweep.FAMS[fid]
    f = sweep.findings(fid, params, g, traces)
    if f != "pass":
        return f, None
    palette = M.palette_of(fam)
    try:
        for _, t in traces:
            M.menus_for_trace(t.steps, g, palette,
                              P.read_by_check(fam, params, t.steps[-1]["result"], g, t.steps))
    except Exception as e:      # a menu that cannot be computed is a finding, as for the bank (tools/menus.py)
        return f"menus: {type(e).__name__} {str(e)[:120]}", None
    stored = [{"method": m, **({"case": t.case} if getattr(t, "case", None) else {}), "steps": t.steps}
              for m, t in traces]
    unsampled = sorted({x for tr in stored for x in construct.step_types(tr["steps"], P)} - bank_types())
    if unsampled:
        # Σ_D is the sampled problems' step types (§7.3): a step type only a candidate shows has no unit
        return "a step type no sampled problem shows: " + ", ".join(unsampled), None
    # a gesture's template is fixed by the conventions (TRANSLATE.md §1), so each such commit must be one
    # it can make: a mark outside the commit's frame cannot be placed (the frame), and the item could not
    # be posed (compile_items: no commit)
    import record as RC
    fams, anchor_fams = RC.families()
    occ = RC.T.contexts([{"id": f"{fid}@candidate", "family": fid, "givens": g, "traces": stored}], {**fams, **anchor_fams})
    for rule, os_ in sorted(occ.items()):
        if not (P.PRODUCTIONS.get(rule) or {}).get("gesture"):
            continue
        for st, ctx in os_:
            for t, _, m, why in RC.T.counts(rule, st, ctx):
                if m is None:
                    return f"{rule}: {t} cannot make the step: {why}", None
    return None, stored


WRITTEN = PROC / "written"


def written(fid):
    """The problems written by hand for a family (module doc)."""
    f = WRITTEN / f"{fid}.json"
    return json.loads(f.read_text()) if f.exists() else []


def check(job):
    """One written problem: (fid, k, reason or None, params after the snap, givens, stored)."""
    fid, k, w = job
    s = solved(fid, w["params"])
    if s is None:
        return fid, k, "the family's box leaves this figure out", None, None, None
    if isinstance(s, str):
        return fid, k, s, None, None, None
    params, g, traces = s
    why, stored = valid(fid, params, g, traces)
    return fid, k, why, params, g, stored


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=mp.cpu_count())
    ap.add_argument("families", nargs="*")
    a = ap.parse_args(argv)
    fams = a.families or support()
    unknown = sorted(set(fams) - set(support()))
    if unknown:
        raise SystemExit("pool: not a family of the support with a sampled problem: " + ", ".join(unknown))
    OUT.mkdir(exist_ok=True)
    if not a.families:
        for f in OUT.glob("*.json"):
            if f.stem not in fams:
                f.unlink()
    jobs = [(fid, k, w) for fid in fams for k, w in enumerate(written(fid))]
    with mp.Pool(a.jobs) as pl:
        res = list(pl.imap(check, jobs))
    refused, short = 0, 0
    for fid in fams:
        bank = bank_problems(fid)
        keys = {key(q["givens"]) for q in bank}
        seeds = []
        for f, k, why, params, g, stored in res:
            if f != fid:
                continue
            w = written(fid)[k]
            if why is None and key(g) in keys:
                why = "the same problem as a sampled one or one already in the pool"
            if why is not None:
                refused += 1
                print(f"pool: REFUSED {fid} written problem {k + 1} ({w.get('why', '')[:60]}): {why}", flush=True)
                continue
            keys.add(key(g))
            seeds.append({"seed": len(seeds) + 1, "params": params, "givens": g, "traces": stored,
                          "why": w.get("why", "")})
        rec = {"family": fid, "problems": len(seeds), "of": POOL_PROBLEMS,
               "bank": [{"problem": q["id"], "givens": q["givens"]} for q in bank], "seeds": seeds}
        (OUT / f"{fid}.json").write_text(json.dumps(rec, separators=(",", ":"), ensure_ascii=False) + "\n")
        if rec["problems"] < POOL_PROBLEMS:
            short += 1
            print(f"{fid:40} {rec['problems']:>3} of {POOL_PROBLEMS}  SHORT", flush=True)
    print(f"pool: {len(fams)} families, {short} short, {refused} written problems refused")


if __name__ == "__main__":
    main(sys.argv[1:])
