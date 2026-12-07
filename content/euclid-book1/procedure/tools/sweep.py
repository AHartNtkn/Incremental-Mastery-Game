"""Sweeps and stop grids over every family's box (note 70 L5; trace review
12 M5).

- A sweep draws N parameter sets per family, uniformly within the declared
  ranges and values, and runs the family's solver on each: the box leaves
  some out, and every trace of the rest is checked (the replay of its
  steps, the figure findings and the family's checker).
- A stop grid is a strip within three margins inside one stated bound of
  the box. The strips are built from the declarations alone
  (families.json "params", "figure" "named" and "bounds"):
  - each parameter range's ends, except a full turn and the points'
    coordinates, whose ends bound nothing;
  - the named figure's angle stop, its collapse by the bend (note 83 R3),
    and its side ratio stop (1/5, note 65 K4);
  - each declared relation the family snaps, within the margin and just
    outside, measured before the snap by the snap's own measure (note 83
    R6);
  - each stated bound's ends (`productions.stated_bounds`,
    `productions.param_bounds`).
  - each declared collapse (its measure in 1° to 4°), and the least of the
    item's readings (the same).
  A strip counts only draws the rest of the box keeps; one short of N says
  why, from its counts (note 83 R6). Each sweep records the least ratio of
  a reading read as a relation through constructed points to the
  relation's own measure (note 83 R2's oracle). A draw is placed in a strip from the given figure the box receives,
  never from the method's run: the solver stops where the box is first
  applied, the strip's measure is read there, and only a draw in the strip
  is run in full. A run that fails before the box is reached is counted as
  a failure, never skipped.

Writes sweep.json and exits 1 if any draw fails.
Usage: python3 tools/sweep.py [--n N] [--seed S] [--jobs J] [--out FILE] [family ...]
"""
import argparse
import collections
import json
import math
import multiprocessing
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3] / "procedure"))

import solve                                  # noqa: E402
from trace import P                           # noqa: E402

FAMS = {f["id"]: f for f in json.loads((HERE.parent / "families.json").read_text())}
W = 3 * math.sin(math.radians(1))             # three margins, as a fraction of a length
COORD = re.compile(r"[A-Z][xy]|[xy]\d+")


class AtBox(Exception):
    """Raised by the box spy: the given figure has been made."""


def draw(fid, rnd):
    p = {}
    for k, spec in FAMS[fid]["params"].items():
        p[k] = rnd.choice(spec["values"]) if "values" in spec else rnd.uniform(*spec["range"])
    p.update(FAMS[fid].get("fixed") or {})
    return p


def places(givens, steps):
    """Two names at one place in a trace's figure (one name, one place)."""
    m = {k: tuple(v["at"]) for k, v in givens.items() if P.is_point(v)}
    for st in steps:
        for q in P.result_points(st["result"]):
            m[q["pt"]] = tuple(q["at"])
    ks = sorted(m)
    return [f"{a} and {b} at one place" for i, a in enumerate(ks) for b in ks[:i] if math.dist(m[a], m[b]) < 1e-7]


_CHECKER = None


def checker():
    global _CHECKER
    if _CHECKER is None:
        import check
        _CHECKER = check.Checker(str(HERE.parents[1]))
    return _CHECKER


def why(e):
    """The box's reason for leaving a draw out, grouped by declaration: its
    message with the numbers taken out (trace review 13 M1)."""
    return re.sub(r"-?\d+(\.\d+)?", "#", str(e))[:120]


def run(fid, params):
    """'pass', ('out', the box's reason) or the first failure, as a string."""
    params = json.loads(json.dumps(params))   # the snap moves it in place, and the checker reads it
    P.RELATION_LOG.clear()
    try:
        g, traces = solve.SOLVERS[fid](params)
    except P.OutsideBox as e:
        return ("out", why(e))
    except Exception as e:
        return f"solver: {type(e).__name__} {str(e)[:160]}"
    g.pop("goal", None)
    return findings(fid, params, g, traces)


def findings(fid, params, g, traces):
    """'pass', or the first failure of a solver's worked solutions: the
    replay of their steps, the figure findings, the family's checker and two
    names at one place (the bank's checks; tools/pool.py reads it too)."""
    fam = FAMS[fid]
    C = checker()
    for m, t in traces:
        C.errors = []
        C.steps_ok("sweep", t.steps, {"given": g}, P)
        if C.errors:
            return f"steps ({m}): {C.errors[0][:160]}"
        ff = P.figure_findings(g, t.steps, family=fam)
        if ff:
            return f"figure ({m}): {ff[0][:160]}"
        if not P.CHECKERS[fam["checker"]](g, params, t.steps[-1]["result"], family=fam, steps=t.steps):
            return f"checker fails ({m})"
        pl = places(g, t.steps)
        if pl:
            return f"place ({m}): {pl[0]}"
    return "pass"


def given_figure(fid, params):
    """The given figure the box receives, or the failure before it."""
    orig = P.box_check
    seen = {}

    def spy(g):
        # the box's own measures, read where the box reads them: each declared
        # collapse after the one-name renaming, and the least item reading
        seen["g"] = json.loads(json.dumps(g))
        fam = P.BOX.get("family") or {}
        ren = P._given_names(fam, {k for k, v in g.items() if P.is_point(v)})
        seen["collapse"] = [P.collapse_gap(g, [ren.get(c, c) for c in pts_]) for pts_ in (P.BOX.get("collapse") or [])]
        seen["named"] = min((P.collapse_gap(g, list(poly)) for poly in P.named_figures(g, fam)), default=None)
        P.RELATION_LOG.clear()
        rs = P.box_readings(g)
        seen["reading"] = min(d for d, _ in rs) if rs else None
        # note 83 R2's oracle: a reading read as a relation through constructed
        # points, against the relation's own measure
        seen["ratio"] = min((own / rel for own, rel, _ in P.RELATION_LOG if rel > 0), default=None)
        raise AtBox()
    P.box_check = spy
    try:
        solve.SOLVERS[fid](json.loads(json.dumps(params)))
    except AtBox:
        return seen, None
    except P.OutsideBox:
        return None, "out"
    except Exception as e:
        return None, f"before the box: {type(e).__name__} {str(e)[:160]}"
    finally:
        P.box_check = orig
    return None, "the box was never applied"


def angles(m, poly):
    out = []
    for i in range(len(poly)):
        a, b, c = m[poly[i - 1]], m[poly[i]], m[poly[(i + 1) % len(poly)]]
        u, w = P.sub(a, b), P.sub(c, b)
        out.append(math.degrees(math.atan2(abs(P.cross(u, w)), P.dot(u, w))))
    return out


def strips(fid):
    """(name, how, lo, hi): how is ("param", key) or ("figure", measure)."""
    fam = FAMS[fid]
    out = []
    for k, spec in fam["params"].items():
        if "range" not in spec or COORD.fullmatch(k):
            continue
        lo, hi = spec["range"]
        if hi - lo >= 360:
            continue                              # a full turn bounds nothing
        idx = re.fullmatch(r"[a-z]+(\d+)", k)
        if idx and idx.group(1) != "1":
            continue                              # one of a list: its first stands for all
        w = 3 if k.endswith("_deg") or idx else W * max(abs(lo), abs(hi))
        out += [(f"{k} low end", ("param", k), lo, lo + w), (f"{k} high end", ("param", k), hi - w, hi)]
    if (fam.get("figure") or {}).get("named"):
        # the named figure's angle stop is its collapse, by the bend (note 83 R3)
        out += [("named figure's collapse", ("named", None), 1, 4),
                ("named figure's side ratio", ("figure", "ratio"), 0.2, 0.2 * (1 + W))]
    for i, rel in enumerate(fam.get("relations") or []):
        # each declared relation the family snaps, measured before the snap by
        # the snap's own measure: within the margin, and just outside (note 83 R6)
        what = " ".join(f"{k} {''.join(v) if isinstance(v, list) and k != 'lines' else v}" for k, v in rel.items() if k != "lines")
        out += [(f"relation {what}, snapped", ("relation", i), 0, 1), (f"relation {what}, outside", ("relation", i), 1, 4)]
    for i, pts_ in enumerate(fam.get("collapse") or []):
        out.append((f"collapse of {''.join(pts_)}", ("collapse", i), 1, 4))
    out.append(("least item reading", ("reading", None), 1, 4))
    for i, b in enumerate(fam.get("bounds") or []):
        if "differ" in b:
            out.append((f"{b['differ'][0]} unlike {b['differ'][1]}", ("figure", i), 1, 4))
        elif "round" in b or "angles" in b:
            w_ = f"round {b['round']}" if "round" in b else f"of {b['angles']}"
            out += [(f"least angle {w_}", ("figure", (i, 0)), b["range"][0], b["range"][0] + 3),
                    (f"greatest angle {w_}", ("figure", (i, 1)), b["range"][1] - 3, b["range"][1])]
        elif "range" in b:
            lo, hi = b["range"]
            what = b.get("ratio") or b.get("length") or b.get("param_ratio")
            how = ("pratio", i) if "param_ratio" in b else ("figure", i)
            if lo:
                out.append((f"{what} low end", how, lo, lo * (1 + W)))
            if hi is not None:
                out.append((f"{what} high end", how, hi * (1 - W), hi))
    return out


def measure(fid, seen, how):
    fam = FAMS[fid]
    if how[0] == "collapse":
        return seen["collapse"][how[1]]
    if how[0] == "reading":
        return seen["reading"]
    if how[0] == "named":
        return seen["named"]
    key = how[1]
    g = seen["g"]
    m = {k: tuple(v["at"]) for k, v in g.items() if P.is_point(v)}
    if key in ("minang", "maxang", "ratio"):
        vals = []
        for poly in P.named_figures(g, fam):
            vals.append({"minang": min(angles(m, poly)), "maxang": max(angles(m, poly)),
                         "ratio": P.side_ratio(g, poly)}[key])
        if not vals:
            return None
        return max(vals) if key == "maxang" else min(vals)
    i, part = key if isinstance(key, tuple) else (key, None)
    one = dict(fam, bounds=[fam["bounds"][i]])
    (_, _, v), = P.stated_bounds(g, one)
    return v[part] if part is not None else v


def grid(fid, strip, n, rnd, tries):
    """Draws within the strip until n of them are kept by the rest of the box
    (each run in full), or the tries run out. A strip short of n says why:
    no draw fell in it (the ranges do not reach it), or the box left out
    those that did (trace review 13 S3)."""
    name, how, lo, hi = strip
    kept, out_ = collections.Counter(), collections.Counter()
    fails = []
    placed = t = 0
    while kept["pass"] + kept["fail"] < n and t < tries:
        t += 1
        p = draw(fid, rnd)
        if how[0] == "param":
            p[how[1]] = rnd.uniform(lo, hi)
        elif how[0] == "relation":
            # before the snap, on the figure the snap reads
            v = P.relation_measure(FAMS[fid]["relations"][how[1]], solve.FIGURE[fid](json.loads(json.dumps(p))))
            if not (lo <= v < hi if lo == 0 else lo <= v <= hi):
                continue
        elif how[0] == "pratio":
            # the bound's own measure (param_bounds), never a reimplementation
            one = dict(FAMS[fid], params={}, bounds=[FAMS[fid]["bounds"][how[1]]])
            (_, _, v), = P.param_bounds(p, one)
            if not lo <= v <= hi:
                continue
        else:
            seen, early = given_figure(fid, p)
            if seen is None:
                if early != "out":
                    placed += 1
                    kept["fail"] += 1
                    fails.append({"why": early, "params": p})
                continue
            v = measure(fid, seen, how)
            if v is None or not lo <= v <= hi:
                continue
        placed += 1
        r = run(fid, p)
        if isinstance(r, tuple):
            out_[r[1]] += 1
        elif r == "pass":
            kept["pass"] += 1
        else:
            kept["fail"] += 1
            fails.append({"why": r, "params": p})
    k = kept["pass"] + kept["fail"]
    # the reason from the counts (note 83 R6)
    o = sum(out_.values())
    short = (None if k >= n else "no draw falls in it within the ranges" if not placed
             else f"the box leaves out {o} of the {placed} draws placed in it" if o
             else "the try budget ran out, with the box keeping every draw placed in it")
    return {"family": fid, "strip": name, "lo": lo, "hi": hi, "kept": k, "placed": placed, "out": sum(out_.values()),
            "fail": kept["fail"], "tries": t, "short": short, "out_why": dict(out_.most_common()), "failures": fails[:5]}


def work(job):
    kind, fid, arg, n, seed = job
    rnd = random.Random(f"{seed}:{fid}:{kind}:{arg}")
    if kind == "sweep":
        res, out_ = collections.Counter(), collections.Counter()
        fails = []
        ratio = None
        for _ in range(n):
            p = draw(fid, rnd)
            r = run(fid, p)
            for own, rel, what in P.RELATION_LOG:
                if rel > 0 and (ratio is None or own / rel < ratio[0]):
                    ratio = (own / rel, what)
            if isinstance(r, tuple):
                res["out"] += 1
                out_[r[1]] += 1
            elif r == "pass":
                res["pass"] += 1
            else:
                res["fail"] += 1
                fails.append({"why": r, "params": p})
        out = {"family": fid, "draws": n, "out": res["out"], "fail": res["fail"], "out_why": dict(out_.most_common()),
               "failures": fails[:5]}
        if ratio:
            out["constructed_ratio"] = {"least": round(ratio[0], 4), "reading": ratio[1]}
        return out
    return grid(fid, strips(fid)[arg], n, rnd, tries=200 * n)


def main():
    ap = argparse.ArgumentParser()
    # 20 draws per family and per strip: the stage runs in about 13 minutes on four cores, and an automated run
    # much longer than fifteen means the procedure is wrong (CLAUDE.md, "Output comes first"); 500 took hours
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--seed", type=int, default=12)
    ap.add_argument("--jobs", type=int, default=multiprocessing.cpu_count())
    ap.add_argument("--out", default=str(HERE.parent / "sweep.json"))
    ap.add_argument("families", nargs="*")
    a = ap.parse_args()
    fids = a.families or sorted(solve.SOLVERS)
    jobs = [("sweep", f, None, a.n, a.seed) for f in fids]
    jobs += [("grid", f, i, a.n, a.seed) for f in fids for i in range(len(strips(f)))]
    with multiprocessing.Pool(a.jobs) as pool:
        results = pool.map(work, jobs, chunksize=1)
    sw = [r for j, r in zip(jobs, results) if j[0] == "sweep"]
    gr = [r for j, r in zip(jobs, results) if j[0] == "grid"]
    total = {"sweep draws": sum(r["draws"] for r in sw), "sweep out": sum(r["out"] for r in sw),
             "sweep failures": sum(r["fail"] for r in sw), "strips": len(gr),
             "strips at n": sum(1 for r in gr if not r["short"]),
             "strips short, the box leaving out their draws": sum(1 for r in gr if r["short"] and r["out"]),
             "strips short, the try budget spent": sum(1 for r in gr if r["short"] and r["placed"] and not r["out"]),
             "strips no draw reaches": sum(1 for r in gr if not r["placed"]),
             "grid draws kept": sum(r["kept"] for r in gr), "grid out": sum(r["out"] for r in gr),
             "grid failures": sum(r["fail"] for r in gr)}
    out = {"n": a.n, "seed": a.seed, "totals": total, "sweeps": sw, "grids": gr}
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(total))
    for r in gr:
        if r["short"]:
            print("SHORT", r["family"], r["strip"], r["kept"], r["short"])
    for r in sw + gr:
        if r["fail"]:
            print("FAIL", r["family"], r.get("strip", "sweep"), r["fail"], r["failures"][0]["why"][:120])
    sys.exit(1 if total["sweep failures"] or total["grid failures"] else 0)


if __name__ == "__main__":
    main()
