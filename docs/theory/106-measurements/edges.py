"""Note 106 round 11: the box at Book I's declared parameter edges, in both directions.

Run from the repository root: python3 docs/theory/106-measurements/edges.py   (about a minute, 4 cores)
It writes nothing.

1. The reject direction (row edge_fixed): at every declared parameter edge of a sampled family with
   a real range (sweep.FAMS, the ranges sweep.py draws), 40 draws with the parameter set to the edge,
   run by sweep.run with trace.pt's rounding and without it. It counts the edges where some draw is
   refused with the rounding and passes without it, and the edges where some draw is not 'pass' at
   all. This is review 17's item 7, kept here so that an edit of the note cannot break it.
2. The admit direction (row box_slack): at each of those edges, whether productions.param_bounds
   holds for the parameter 5e-10 outside its declared range (half its 1e-9 slack), and the slack
   productions.FLOAT that stated_bounds and the ratio stop add to every bound.
"""
import json
import multiprocessing as mp
import pathlib
import random
import sys

ROOT = pathlib.Path.cwd()
BK = ROOT / "content/euclid-book1/procedure"
sys.path[:0] = [str(BK / "tools"), str(BK)]
import sweep  # noqa: E402
import solve  # noqa: E402

P = solve.P


def job(a):
    fid, k, end = a
    v = sweep.FAMS[fid]["params"][k]["range"][0 if end == "lo" else 1]
    orig, n, out, rnd = solve.pt, 0, 0, random.Random(f"{fid}{k}{end}")
    for _ in range(40):
        p = sweep.draw(fid, rnd)
        p[k] = v
        solve.pt = orig
        x = sweep.run(fid, json.loads(json.dumps(p)))
        solve.pt = lambda name, X, Y: {"pt": name, "at": [X, Y]}
        y = sweep.run(fid, json.loads(json.dumps(p)))
        solve.pt = orig
        n += x != "pass" and y == "pass"
        out += x != "pass"
    return fid, k, end, n, out


def edges():
    return [(f, k, e) for f, fam in sweep.FAMS.items() for k, s in fam["params"].items()
            if "range" in s and not sweep.COORD.fullmatch(k) and s["range"][1] - s["range"][0] < 360 for e in ("lo", "hi")]


if __name__ == "__main__":
    jobs = edges()
    print(f"declared parameter edges: {len(jobs)}")
    with mp.Pool(4) as pool:
        res = pool.map(job, jobs)
    print("1. reject: edges with a draw refused with the rounding and passed without:", sum(1 for r in res if r[3]))
    print("   edges where some draw is not 'pass' with the rounding (any reason):", sum(1 for r in res if r[4]))
    adm = 0
    for fid, k, end in jobs:
        fam = sweep.FAMS[fid]
        lo, hi = fam["params"][k]["range"]
        x = lo - 5e-10 if end == "lo" else hi + 5e-10
        got = [ok for ok, what, _ in P.param_bounds({k: x}, {"params": {k: fam["params"][k]}})]
        adm += all(got)
    print(f"2. admit: edges where param_bounds holds 5e-10 outside the declared range: {adm} of {len(jobs)}")
    print(f"   FLOAT, added to every stated bound and the ratio stop: {P.FLOAT}")
