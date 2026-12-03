"""P step 4, Translate: each Book I family's stored pool (P §7.3 step 1; §7.18 rule 12; decision
2026-12-02 "A pool is chosen, not drawn").

A family's pool is the problems the game poses for it: its sampled problem (the bank) and stored
problems chosen to be as different from each other as possible (P §7.3 step 1). The family's own
parameter draw (tools/sweep.py `draw`, from its declared box) only proposes candidates: draws from one
source seeded "candidate:<family>", each solved by the family's solver, until CANDIDATES distinct
problems or TRIES draws in a row give none (a draw the box leaves out, or one already proposed, gives
none). The pool is then built farthest first: starting from the bank problem, each next problem is the
valid candidate farthest (construct.far, the distance grade 4's pool uses) from every problem already
chosen, until the pool holds POOL_PROBLEMS. A candidate is valid when its worked solutions are written
and step-checked by the bank's own machinery (tools/sweep.py `findings`: the replay of every step, the
figure findings, the family's checker, no two names at one place), its menus at inference sites are
computed as the bank's are (tools/menus.py), and every step type they use is one the sampled problems'
stored worked solutions show (construct.step_types, picks included); an invalid candidate is passed
over, its reason counted. The box bounds only what is explored; nothing is drawn by weight, and no
range is a property of the skill. The sweep (tools/sweep.py) stays a robustness check of the box; it is
not the pool.

Each chosen problem is stored with its parameters (after the family's snap), its givens and its worked
solutions in the bank's format; tools/instances.py reads them.

Run from content/euclid-book1/procedure:
    python3 tools/pool.py [--jobs J] [family ...]      (writes pool/<family>.json)
"""
import argparse
import collections
import json
import math
import multiprocessing as mp
import pathlib
import random
import re
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import sweep                   # noqa: E402
import menus as M              # noqa: E402
import construct               # noqa: E402
from construct import far      # noqa: E402

solve, P = sweep.solve, sweep.P
OUT = PROC / "pool"
# the pool holds POOL_PROBLEMS problems (the bank problem and SEEDS chosen ones): the distinct problems a
# skill poses to any player who never fails a review (theory/129; the game's constants stage)
POOL_PROBLEMS = int(re.search(r"export const POOL_PROBLEMS = (\d+);",
                              (PROC.parents[2] / "game/src/core/constants.generated.ts").read_text()).group(1))
SEEDS = POOL_PROBLEMS - 1
# draws in a row that propose nothing new before the family is taken to have shown what its box proposes,
# and candidates explored per family: both bound the run only (CLAUDE.md: an automated run under about
# 15 minutes), as grade 4's pool does; the pool is the farthest-first choice among the candidates
TRIES = 10_000
CANDIDATES = 1_000
LOG = None      # --log FILE: each check's start and end, to see where a run spends its time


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


def candidates(fid):
    """The draws' problems other than the sampled ones, in the order drawn (module doc), as
    (draw, givens), and the solver's refusals among the draws by reason."""
    t0 = time.time()
    r = random.Random(f"candidate:{fid}")
    keys = {key(q["givens"]) for q in bank_problems(fid)}
    out, idle, refused = [], 0, collections.Counter()
    while len(out) < CANDIDATES and idle < TRIES:
        d = sweep.draw(fid, r)
        s = solved(fid, d)
        if s is None:
            idle += 1
            continue
        if isinstance(s, str):
            idle = 0
            refused[reason(s)] += 1
            continue
        k = key(s[1])
        if k in keys:
            idle += 1
            continue
        idle = 0
        keys.add(k)
        out.append((d, s[1]))
    return fid, out, dict(refused.most_common()), time.time() - t0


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


def check(job):
    """One candidate's validity, from its draw: (fid, i, reason or None, params after the snap, stored,
    seconds)."""
    t0 = time.time()
    fid, i, d, g = job
    if LOG:
        with open(LOG, "a") as fh:
            fh.write(f"start {fid} {i} {time.strftime('%X')}\n")
    s = solved(fid, d)
    if isinstance(s, str) or s is None or key(s[1]) != key(g):
        return fid, i, "the draw does not give the same problem twice", None, None, time.time() - t0
    params, g2, traces = s
    why, stored = valid(fid, params, g2, traces)
    if LOG:
        with open(LOG, "a") as fh:
            fh.write(f"end {fid} {i} {time.time() - t0:.1f}s\n")
    return fid, i, reason(why) if why else None, params, stored, time.time() - t0


def choose(bank, cands, known, seeds=SEEDS):
    """Farthest first (module doc). bank: the sampled problems' givens; cands: the candidates' givens;
    known: candidate index -> its refusal's reason, or None where it is valid. A candidate whose
    validity is not known yet is taken as valid. Returns the chosen indices, the passed-over reasons and
    the chosen indices whose validity is not known. With every chosen and passed-over candidate known,
    the choice is exactly the one made by checking each candidate as it is reached, so the checks can
    run in parallel ahead of the choice (main)."""
    chosen = list(bank)
    rest = list(range(len(cands)))
    near = [min((far(cands[i], c) for c in chosen), default=math.inf) for i in rest]
    out, passed, unknown = [], collections.Counter(), []
    while rest and len(out) < seeds:
        j = max(range(len(rest)), key=lambda j: (near[j], -rest[j]))
        i = rest.pop(j)
        near.pop(j)
        if known.get(i, None) is not None:
            passed[known[i]] += 1
            continue
        if i not in known:
            unknown.append(i)
        out.append(i)
        near = [min(d, far(cands[k], cands[i])) for d, k in zip(near, rest)]
    return out, passed, unknown


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=mp.cpu_count())
    ap.add_argument("--log")
    ap.add_argument("families", nargs="*")
    a = ap.parse_args(argv)
    global LOG
    LOG = a.log
    fams = a.families or support()
    unknown = sorted(set(fams) - set(support()))
    if unknown:
        raise SystemExit("pool: not a family of the support with a sampled problem: " + ", ".join(unknown))
    OUT.mkdir(exist_ok=True)
    if not a.families:
        for f in OUT.glob("*.json"):
            if f.stem not in fams:
                f.unlink()
    t0 = time.time()
    with mp.Pool(a.jobs) as pl:
        cands, refused, cost = {}, {}, {}
        for fid, out, ref, sec in pl.imap_unordered(candidates, fams):
            cands[fid], refused[fid], cost[fid] = out, ref, sec
    print(f"pool: candidates proposed in {time.time() - t0:.0f}s", flush=True)
    bank = {fid: bank_problems(fid) for fid in fams}
    known = {fid: {} for fid in fams}
    made = {fid: {} for fid in fams}
    spent = collections.Counter()
    inflight = collections.defaultdict(set)

    def write(fid):
        gs = [g for _, g in cands[fid]]
        chosen, passed, _ = choose([q["givens"] for q in bank[fid]], gs, known[fid])
        seeds = [{"seed": k + 1, "params": made[fid][i][0], "givens": gs[i], "traces": made[fid][i][1]}
                 for k, i in enumerate(chosen)]
        rec = {"family": fid, "problems": len(bank[fid]) + len(seeds), "of": POOL_PROBLEMS,
               "candidates": len(gs), "solver_refused": refused[fid], "passed_over": dict(passed.most_common()),
               "checked": len(known[fid]),
               "bank": [{"problem": q["id"], "givens": q["givens"]} for q in bank[fid]], "seeds": seeds}
        (OUT / f"{fid}.json").write_text(json.dumps(rec, separators=(",", ":"), ensure_ascii=False) + "\n")
        short = "" if rec["problems"] >= POOL_PROBLEMS else "  SHORT"
        print(f"{fid:40} {rec['problems']:>3} of {POOL_PROBLEMS} from {len(gs):>4} candidates, {len(known[fid])} checked "
              f"in {spent[fid]:.0f}s, {sum(passed.values())} passed over; at {time.time() - t0:.0f}s{short}", flush=True)

    # each candidate a family's choice reaches is checked as soon as it is reached, the checks running in
    # parallel ahead of the choice (choose); a family is written once its choice reaches no unchecked one
    with mp.Pool(a.jobs) as pl:
        pending = {}

        def dispatch(fid):
            gs = [g for _, g in cands[fid]]
            _, _, need = choose([q["givens"] for q in bank[fid]], gs, known[fid])
            new = [i for i in need if i not in inflight[fid]]
            if not need:
                write(fid)
            for i in new:
                inflight[fid].add(i)
                pending[(fid, i)] = pl.apply_async(check, ((fid, i, cands[fid][i][0], gs[i]),))

        for fid in sorted(fams, key=lambda f: -cost[f]):    # the costliest families' checks go first
            dispatch(fid)
        while pending:
            done = [k for k, r in pending.items() if r.ready()]
            if not done:
                time.sleep(0.05)
                continue
            for k in done:
                fid, i, why, params, stored, sec = pending.pop(k).get()
                inflight[fid].discard(i)
                known[fid][i] = why
                spent[fid] += sec
                if why is None:
                    made[fid][i] = (params, stored)
                if not inflight[fid]:
                    dispatch(fid)
    print(f"pool: {len(fams)} families in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main(sys.argv[1:])
