"""P step 4, Translate: each family's posed pool and the template evidence over it (note 15 §7.18 rule 12 as
amended by decision 2026-12-01 "Items pose a certified pool, not the whole parameter range").

A family's pool is every instance an item can pose: its sampled problems (the bank), one instance at each
value θ of its declared parameters where the draw has one (seeded "theta:<family>:<θ>"), and fresh draws
1..SEEDS (seeded "instance:<family>:<k>", at θ = live[k mod len(live)], live the θs with an instance).
Items pose only from the pool, so the pool is the range the selection must serve. For every pool instance
this tool

  - writes the worked solutions (every step is step-checked as it is written, tools/teacher.py),
  - checks each answer with the family's checker, and that the checker rejects some perturbation of it,
  - computes, for every step, the responses each candidate template could give there (the same counts
    as tools/translate.py), keeping the least evidence per step type and template, each type's
    whole-number results (R_T) and the chart tally.

An instance that fails a check is recorded as a failure and the family is not certified. The run takes
seconds: about a hundred instances per family.

Run from content/grade4/procedure:
    python3 tools/pool.py            (writes pool/<family>.json)
"""
import csv, hashlib, re, inspect, itertools, json, math, multiprocessing as mp, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC))
import catalog as C          # noqa: E402
import productions as P      # noqa: E402
import translate as TR       # noqa: E402
import chart as CH           # noqa: E402

OUT = PROC / "pool"
# fresh instances per family: the pool holds POOL_PROBLEMS problems (the bank problem and SEEDS draws), the
# distinct problems a skill poses to any player who never fails a review (theory/129; game constants stage)
POOL_PROBLEMS = int(re.search(r"export const POOL_PROBLEMS = (\d+);",
                              (PROC.parents[2] / "game/src/core/constants.generated.ts").read_text()).group(1))
SEEDS = POOL_PROBLEMS - 1
TRIES = 10_000      # draws tried for one instance


def draw_args(cls):
    """The draw's own keyword arguments (the family decorator wraps it)."""
    f = cls.draw
    for c in (f.__closure__ or []):
        v = c.cell_contents
        if callable(v) and getattr(v, "__name__", "") == "draw":
            f = v
    return [p for p in inspect.signature(f).parameters if p != "r"]


def grid(cls):
    """The parameter values Θ ranges over that are arguments of the draw: one draw per combination."""
    args = set(draw_args(cls))
    keys = [k for k in cls.params if k in args]
    vals = []
    for k in keys:
        v = cls.params[k]
        vals.append(list(v["values"]) if "values" in v else list(range(v["range"][0], v["range"][1] + 1)))
    return [dict(zip(keys, combo)) for combo in itertools.product(*vals)] or [{}]


def runs(vals):
    """A set of whole numbers as its maximal runs [[lo, hi], ...], ascending: how certificates store a
    result set, so a set like 200..1,999,998 stays one pair."""
    out = []
    for v in sorted(vals):
        if out and v == out[-1][1] + 1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return out


def run_instance(fid, g, stored=None):
    """Solve (or take a bank problem's stored worked solutions, which are what its item poses), check, and count. Returns (ok, why, per-(rule, template) least e, per-rule set of whole-number
    results, more): more holds each drag template's whole-number responses (note 78 rule 4), the inputs of
    each check type with whole-number results, and the chart tally (note 79 §2.2)."""
    cls = C.FAMILIES[fid]
    try:
        traces = stored or [{"method": m, "steps": t.steps} for m, t in cls.solve_all(g)]
    except Exception as e:     # the worked solution cannot be written at this instance
        return False, f"solver: {type(e).__name__}: {e}", {}, {}, {}
    if not traces:
        return False, "no worked solution", {}, {}, {}
    chk = P.CHECKERS[cls.checker]
    for tr in traces:
        r = tr["steps"][-1]["result"]
        if not chk(g, {}, r):
            return False, f"checker rejects {r!r}", {}, {}, {}
        if all(_accepts(chk, g, w) for w in wrong(r)):
            return False, f"the checker accepts every perturbation of {r!r}", {}, {}, {}
    occ = TR.contexts_of([{"id": "x", "givens": g, "traces": traces}])
    unsampled = sorted(set(occ) - bank_types())
    if unsampled:
        # Σ_D is taken over the whole support (§7.3): a step type the support uses must be shown by a
        # sampled problem, or it has no unit and no template. The bank is extended by the generator
        # (§7.3 step 1; tools/extend.py), never the support narrowed.
        return False, "a step type no sampled problem shows: " + ", ".join(unsampled) + " (extend the bank: tools/extend.py)", {}, {}, {}
    least, top, resp, chk_in, inel, avail = {}, {}, {}, {}, {}, {}
    for rule, os_ in occ.items():
        for c in TR.candidates(rule, os_):
            if len(c) == 4 and c[3].startswith(TR.BINDING_REFUSALS):
                inel.setdefault(f"{rule}|{c[1]}", c[3])    # the pick law fails at this instance (note 104 §6 step 5)
            if len(c) == 4 or c[2] is None:
                continue
            avail.setdefault(rule, set()).add(c[1])
            if c[1] != "tile-to-cell":       # its m is the family's tray, which the record sets (note 79 §2.1)
                least[(rule, c[1])] = TR.evidence(c[2])
            for _, ctx in os_:
                v = TR.response_values(rule, c[1], ctx)
                if v is not None:
                    resp.setdefault((rule, c[1]), set()).update(v)
        ints = {s["result"] for s, _ in os_ if TR._ints(s["result"])}
        if ints:
            top[rule] = ints           # the whole-number results this instance gives (note 78 §7.1: R_T)
            if "check" in P.PRODUCTIONS[rule]:
                chk_in[rule] = {json.dumps(ctx["inputs"], sort_keys=True, default=str) for _, ctx in os_}
    tally = CH.Tally()
    tally.add([tr["steps"] for tr in traces])      # one instance, all its worked solutions (note 101)
    return True, "", least, top, {"responses": resp, "check_inputs": chk_in, "chart": tally, "ineligible": inel,
                          "templates": {r: avail.get(r, set()) for r in occ}}


_BANK_TYPES = None


def bank_types():
    """The step types of the sampled problems' stored worked solutions: the only ones with units."""
    global _BANK_TYPES
    if _BANK_TYPES is None:
        _BANK_TYPES = {s["rule"] for f in sorted((PROC / "bank").glob("*.json"))
                       for tr in json.loads(f.read_text()).get("traces", []) for s in tr["steps"]}
    return _BANK_TYPES


def _accepts(chk, g, w):
    try:
        return bool(chk(g, {}, w))
    except Exception:
        return False


def key(g):
    return json.dumps(g, sort_keys=True, default=str)


def digest(g):
    """A 128-bit digest of an instance: two instances share one with probability about 2^-128 per pair."""
    return hashlib.blake2b(key(g).encode(), digest_size=16).digest()


def floor6(e):
    """e to six places, never rounded up (a record must not overstate e)."""
    return math.floor(e * 1e6) / 1e6


def wrong(r):
    """Perturbations of an answer, at least one of which the checker must reject. A whole number is
    moved by one either way and also far off (ten times, plus one), since an answer chosen from a range
    has right neighbours."""
    if isinstance(r, bool):
        return [not r]
    if isinstance(r, int):
        return [r + 1, r - 1, 10 * r + 1]
    if isinstance(r, str):
        return [r + "0", "x" + r]
    if isinstance(r, list) and r:
        out = [r[:-1], r + [r[-1]]]
        if len(r) > 1:
            out.append([r[1], r[0], *r[2:]])
        out += [[*r[:i], v, *r[i + 1:]] for i, x in enumerate(r) for v in wrong(x)[:1]]
        return out
    return [None]


def instance(q):
    """A bank problem's instance of Θ: its givens, less a stated method (`plan`, note 72 rule 2), which
    restricts the admitted methods and is not a parameter of the draw."""
    return {k: v for k, v in q["givens"].items() if k != "plan"}


def in_scope():
    with open(PROC / "domain" / "items.csv", newline="") as f:
        return sorted({r["family"] for r in csv.DictReader(f) if r["in_scope"] == "yes"})



def draw(cls, seed, kw):
    """The draw's first instance from a random source seeded with `seed`, or None in TRIES draws."""
    r = random.Random(seed)
    for _ in range(TRIES):
        g = cls.draw(r, **kw)
        if g:
            return g
    return None


def pool(fid):
    """The family's posed pool: {"bank": [{problem, givens}], "thetas": [{theta, givens|None}],
    "seeds": [{seed, theta, givens}]}."""
    cls = C.FAMILIES[fid]
    bank = []
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if q.get("family") == fid:
            bank.append({"problem": q["id"], "givens": instance(q)})
    thetas = [{"theta": kw, "givens": draw(cls, f"theta:{fid}:{key(kw)}", kw)} for kw in grid(cls)]
    live = [t["theta"] for t in thetas if t["givens"] is not None]
    if not live:
        raise SystemExit(f"pool: {fid}: the draw has no instance at any θ in {TRIES:,} draws")
    # every seed is a problem not yet in the pool (theory/131 §1): a repeat of the bank problem or of an
    # earlier seed would pose a problem twice while an unseen one is left, and a copy of the worked example
    # would pass it. The draw at seed k tries the live θs from live[k mod len(live)] on; where none gives a
    # new problem in TRIES draws, the draws' support is exhausted and the pool stops there.
    seen = {key(e["givens"]) for e in bank}
    seeds, drew = [], False
    for k in range(1, SEEDS + 1):
        new = None
        for j in range(len(live)):
            kw = live[(k + j) % len(live)]
            r = random.Random(f"instance:{fid}:{k}")
            for _ in range(TRIES):
                g = cls.draw(r, **kw)
                drew = drew or bool(g)
                if g and key(g) not in seen:
                    new = (kw, g)
                    break
            if new:
                break
        if new is None:
            # the support is exhausted, even when the bank's problems are all of it (a family whose
            # givens are fixed, such as circle_degrees); a draw that gives nothing at all is an error
            if not drew:
                raise SystemExit(f"pool: {fid}: no instance in {TRIES:,} draws (seed {k})")
            break
        seen.add(key(new[1]))
        seeds.append({"seed": k, "theta": new[0], "givens": new[1]})
    return {"bank": bank, "thetas": thetas, "seeds": seeds}


def members(p):
    """The pool's distinct instances, in order."""
    seen, out = set(), []
    for e in p["bank"] + p["thetas"] + p["seeds"]:
        g = e["givens"]
        if g is not None and key(g) not in seen:
            seen.add(key(g))
            out.append(g)
    return out


def evaluate(fid):
    """The family's pool and the evidence over it."""
    p = pool(fid)
    least, top, results, fails, n = {}, {}, {}, [], 0
    resp, chk_in, tally, inel, tpls = {}, {}, CH.Tally(), {}, {}
    # a bank problem counts by its stored worked solutions: its item poses those, and the solver may write
    # another route (MCAS-2025-22's stored trace uses pv.all_zero, the solver's does not)
    stored = {key(e["givens"]): json.loads((PROC / "bank" / f"{e['problem']}.json").read_text())["traces"] for e in p["bank"]}
    for g in members(p):
        ok, why, le, tp, more = run_instance(fid, g, stored.get(key(g)))
        n += 1
        if not ok:
            fails.append({"givens": g, "why": why})
            continue
        for k, e in le.items():
            if e < least.get(k, 2):
                least[k] = e
        for k, v in tp.items():
            top[k] = max(top.get(k, max(v)), max(v))
            results.setdefault(k, set()).update(v)
        for k, v in more["responses"].items():
            resp.setdefault(k, set()).update(v)
        for k, v in more["check_inputs"].items():
            chk_in.setdefault(k, set()).update(v)
        for k, v in more["ineligible"].items():
            inel.setdefault(k, {"reason": v, "givens": g})
        for r, v in more["templates"].items():
            tpls[r] = tpls[r] & v if r in tpls else set(v)
        tally.merge(more["chart"])
    return {"family": fid, "grid": grid(cls_of(fid)), "instances": n, "failures": len(fails), "failed": fails[:20],
            "least_evidence": {f"{r}|{t}": floor6(e) for (r, t), e in sorted(least.items())},
            "largest_result": dict(sorted(top.items())),
            # each type's whole-number results over the pool, as runs: R_T (note 78 §7.1)
            "results": {k: runs(v) for k, v in sorted(results.items())},
            # each drag template's whole-number responses, and the distinct inputs of each check type with
            # whole-number results: the record ranks e over R_T from them (note 78 rule 4)
            "responses": {f"{r}|{t}": sorted(v) for (r, t), v in sorted(resp.items())},
            "check_inputs": {k: [json.loads(x) for x in sorted(v)] for k, v in sorted(chk_in.items())},
            # each (type, template) whose pick law fails at some pool instance, with the first such instance
            # (rule 7(a); note 104 §6 step 5)
            "ineligible": dict(sorted(inel.items())),
            # each step type the pool uses, with the templates that can commit it at every instance where it
            # occurs: one template per step type serves every occurrence (rule 7(d))
            "templates": {r: sorted(v) for r, v in sorted(tpls.items())},
            # the place-value chart: each key's row and the cells per column and row (note 79 §2.2)
            "chart": tally.derive(),
            "bank": {"problems": len(p["bank"])},
            "pool": p}


def cls_of(fid):
    return C.FAMILIES[fid]


def main(argv):
    fams = argv or in_scope()
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.json"):
        if f.stem not in fams and not argv:
            f.unlink()
    with mp.Pool(4) as pl:
        for rec in pl.imap_unordered(evaluate, fams):
            (OUT / f"{rec['family']}.json").write_text(json.dumps(rec, indent=1, default=str) + "\n")
            print(f"{rec['family']:28} {rec['instances']:>4} instances  {rec['failures']} failed", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
