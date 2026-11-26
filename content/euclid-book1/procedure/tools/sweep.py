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
  - the named figure's angle stops (1 and 179 degrees) and its side ratio
    stop (1/5, note 65 K4);
  - each stated bound's ends (`productions.stated_bounds`,
    `productions.param_bounds`).
  A draw is placed in a strip from the given figure the box receives,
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

FAMS = {f["id"]: f for f in json.loads((HERE.parent / "domain" / "families.json").read_text())}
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
        if P.is_point(st["result"]):
            m[st["result"]["pt"]] = tuple(st["result"]["at"])
    ks = sorted(m)
    return [f"{a} and {b} at one place" for i, a in enumerate(ks) for b in ks[:i] if math.dist(m[a], m[b]) < 1e-7]


_CHECKER = None


def checker():
    global _CHECKER
    if _CHECKER is None:
        import check
        _CHECKER = check.Checker(str(HERE.parents[1]))
    return _CHECKER


def run(fid, params):
    """'pass', 'out' or the first failure, as a string."""
    fam = FAMS[fid]
    params = json.loads(json.dumps(params))   # the snap moves it in place, and the checker reads it
    try:
        g, traces = solve.SOLVERS[fid](params)
    except P.OutsideBox:
        return "out"
    except Exception as e:
        return f"solver: {type(e).__name__} {str(e)[:160]}"
    g.pop("goal", None)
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
        seen["g"] = json.loads(json.dumps(g))
        raise AtBox()
    P.box_check = spy
    try:
        solve.SOLVERS[fid](json.loads(json.dumps(params)))
    except AtBox:
        return seen["g"], None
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
        out += [("named figure's least angle", ("figure", "minang"), 1, 4),
                ("named figure's greatest angle", ("figure", "maxang"), 176, 179),
                ("named figure's side ratio", ("figure", "ratio"), 0.2, 0.2 * (1 + W))]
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


def measure(fid, g, key):
    fam = FAMS[fid]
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
    name, how, lo, hi = strip
    res = collections.Counter()
    fails = []
    t = 0
    while sum(res.values()) < n and t < tries:
        t += 1
        p = draw(fid, rnd)
        if how[0] == "param":
            p[how[1]] = rnd.uniform(lo, hi)
        elif how[0] == "pratio":
            a, c = FAMS[fid]["bounds"][how[1]]["param_ratio"]
            v = p[a] / p[c]
            if not lo <= v <= hi:
                continue
        else:
            g, early = given_figure(fid, p)
            if g is None:
                if early != "out":
                    res["fail"] += 1
                    fails.append({"why": early, "params": p})
                continue
            v = measure(fid, g, how[1])
            if v is None or not lo <= v <= hi:
                continue
        r = run(fid, p)
        res[r if r in ("pass", "out") else "fail"] += 1
        if r not in ("pass", "out"):
            fails.append({"why": r, "params": p})
    return {"family": fid, "strip": name, "lo": lo, "hi": hi, "draws": sum(res.values()), "out": res["out"],
            "fail": res["fail"], "tries": t, "failures": fails[:5]}


def work(job):
    kind, fid, arg, n, seed = job
    rnd = random.Random(f"{seed}:{fid}:{kind}:{arg}")
    if kind == "sweep":
        res = collections.Counter()
        fails = []
        for _ in range(n):
            p = draw(fid, rnd)
            r = run(fid, p)
            res[r if r in ("pass", "out") else "fail"] += 1
            if r not in ("pass", "out"):
                fails.append({"why": r, "params": p})
        return {"family": fid, "draws": n, "out": res["out"], "fail": res["fail"], "failures": fails[:5]}
    return grid(fid, strips(fid)[arg], n, rnd, tries=200 * n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=500)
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
             "strips reached": sum(1 for r in gr if r["draws"]), "grid draws": sum(r["draws"] for r in gr),
             "grid out": sum(r["out"] for r in gr), "grid failures": sum(r["fail"] for r in gr)}
    out = {"n": a.n, "seed": a.seed, "totals": total, "sweeps": sw, "grids": gr}
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(total))
    for r in sw + gr:
        if r["fail"]:
            print("FAIL", r["family"], r.get("strip", "sweep"), r["fail"], r["failures"][0]["why"][:120])
    sys.exit(1 if total["sweep failures"] or total["grid failures"] else 0)


if __name__ == "__main__":
    main()
