#!/usr/bin/env python3
"""Note 92 §2.4 and note 94 §2, measurement M7: the blind checks of fix
windows (m7-checks.csv, written by a thread that had not read the later
reviews) matched against the record's key.

Inputs:
- m7-sample.csv (m8.py --m7-sample): the 40 sampled windows and each
  round's full-review time;
- m7-checks.csv (the blind thread): its findings per window, check_minutes
  per window, and prior_exposure for findings made after reading later text;
- m7b-sample.csv, m7b-checks.csv and m7b-match.csv: the same for M7b's 12
  theory windows, pooled with --sets m7,m7b;
- m7-match.csv (hand-written, after the checks): for each finding, the
  record defects it reports (review file and label, any round of the
  series), whether it is a defect under W1 (yes / no / undetermined), and
  the basis and reason. A finding with no match is judged by measurement
  of the artefact at the window's end where the claim is checkable, else
  by its argument.

Computed here, from m1.py's record:
- the key: each window's fix-made defects (M1 rows judged defects, not
  carried, origin fix, introduced inside the window), as in m8.py;
- d_f = fix-made defects the check reported / all fix-made defects in the
  sampled windows, per artefact class, with an exact (Clopper-Pearson)
  95% interval; also the recall of defects M1 calls "added" in the window;
- λ_d = findings that are not defects, per window, per class (undetermined
  findings counted both ways);
- t_d/t_r = the window's check_minutes over the round's full-review
  minutes (last fix commit to the next review commit), median and
  interquartile range per class;
- each of these with and without the findings marked prior_exposure (for
  t_d/t_r, without the windows that hold one);
- the check findings that are defects the record never found.

Usage: python3 docs/process-measurements/92/m7.py [--repo PATH] [--sets m7,m7b]
"""
import argparse
import csv
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402
import m8  # noqa: E402


def binom_cdf(k, n, p):
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def clopper_pearson(k, n, conf=0.95):
    a = (1 - conf) / 2

    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(100):
            mid = (lo + hi) / 2
            if f(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    lower = 0.0 if k == 0 else solve(lambda p: 1 - binom_cdf(k - 1, n, p) < a)
    upper = 1.0 if k == n else solve(lambda p: binom_cdf(k, n, p) > a)
    return lower, upper


def quartiles(xs):
    if len(xs) < 2:
        return (xs[0], xs[0], xs[0]) if xs else (float("nan"),) * 3
    q = statistics.quantiles(xs, n=4, method="inclusive")
    return q[0], statistics.median(xs), q[2]


def load(repo, sets=("m7",)):
    """The sampled windows with their key, check findings and matches, pooled
    over the blind sets named (m7: m7-sample/checks/match.csv; m7b: m7b-…)."""
    R = m1.record(repo)
    rows = R["rows"]
    W = {w["review"]: w for w in m8.windows(repo, R)}
    sample, checks, match = [], [], {}
    for tag in sets:
        sample += list(csv.DictReader(open(HERE / f"{tag}-sample.csv", newline="")))
        checks += list(csv.DictReader(open(HERE / f"{tag}-checks.csv", newline="")))
        match.update({m["finding_id"]: m for m in csv.DictReader(open(HERE / f"{tag}-match.csv", newline=""))})
    findings = [c for c in checks if c["finding_id"]]
    if {c["finding_id"] for c in findings} != set(match):
        sys.exit("the match files do not cover exactly the findings of the checks files")
    bad = [k for k, m in match.items() if m["defect"] not in ("yes", "no", "undetermined")
           or (m["matches"] and m["defect"] != "yes")]
    if bad:
        sys.exit(f"m7-match.csv: bad defect value, or a match not judged a defect: {bad}")

    defects = [r for r in rows if r["defect"] == "yes" and r["class"] != "carried"]
    win = {}
    for s in sample:
        w = W[s["answers_review"]]
        inwin = [r for r in defects if r["series"] == w["series"] and r.get("_intro")
                 and w["start"] <= r["_intro"][0] < w["end"]]
        mins = {float(c["check_minutes"]) for c in checks if c["window"] == s["window"]}
        if len(mins) != 1:
            sys.exit(f"{s['window']}: check_minutes missing or not one value")
        win[s["window"]] = dict(kind=s["artefact_kind"], series=w["series"], answers=s["answers_review"],
                                fix=[r for r in inwin if r["origin"] == "fix"],
                                added=[r for r in inwin if r["origin"] != "fix"],
                                t_d=mins.pop(), t_r=float(s["full_review_minutes"]),
                                findings=[c for c in findings if c["window"] == s["window"]])

    def resolve(wid, ref):
        name, label = ref.rsplit(" ", 1)
        s = win[wid]["series"]
        hit = [r for r in rows if r["series"] == s and r["review_file"].endswith("/" + name) and r["label"] == label]
        if len(hit) != 1:
            sys.exit(f"{wid}: match {ref!r} names {len(hit)} record rows")
        return hit[0]

    for wid, w in win.items():
        for c in w["findings"]:
            c["refs"] = [resolve(wid, x) for x in match[c["finding_id"]]["matches"].split(";") if x]

    return R, win, match, findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--sets", default="m7", help="blind sets to pool, e.g. m7,m7b")
    a = ap.parse_args()
    repo = Path(a.repo)
    R, win, match, findings = load(repo, a.sets.split(","))

    print(f"M7 ({a.sets}) at {m1.git(repo, 'rev-parse', '--short', 'HEAD').strip()}: {len(win)} windows, "
          f"{len(findings)} findings ({sum(1 for c in findings if c['prior_exposure'])} with prior exposure)\n")
    for label, keep in (("all findings", lambda c: True), ("without prior exposure", lambda c: not c["prior_exposure"])):
        print(f"== {label}")
        print("d_f: fix-made defects in the sampled windows that the check reported (exact 95% interval)")
        for k in ("theory", "content"):
            n = rep = 0
            n_add = rep_add = 0
            for w in win.values():
                if w["kind"] != k:
                    continue
                got = {id(r) for c in w["findings"] if keep(c) for r in c["refs"]}
                n += len(w["fix"])
                rep += sum(id(r) in got for r in w["fix"])
                n_add += len(w["added"])
                rep_add += sum(id(r) in got for r in w["added"])
            if not n:
                continue
            lo, hi = clopper_pearson(rep, n)
            print(f"  {k:8} {rep:3} / {n:3} = {rep / n:.3f}  [{lo:.3f}, {hi:.3f}]"
                  + (f"   (defects M1 calls added in the window: {rep_add} / {n_add})" if n_add else ""))
        print("λ_d: findings that are not defects under W1, per window (undetermined counted as not / as defects)")
        for k in ("theory", "content"):
            ws = [w for w in win.values() if w["kind"] == k]
            if not ws:
                continue
            no = sum(1 for w in ws for c in w["findings"] if keep(c) and match[c["finding_id"]]["defect"] == "no")
            und = sum(1 for w in ws for c in w["findings"] if keep(c) and match[c["finding_id"]]["defect"] == "undetermined")
            yes = sum(1 for w in ws for c in w["findings"] if keep(c) and match[c["finding_id"]]["defect"] == "yes")
            print(f"  {k:8} windows {len(ws):2}  findings {yes + no + und:3} (defects {yes}, not {no}, undetermined {und})  "
                  f"λ_d {(no + und) / len(ws):.3f} to {no / len(ws):.3f}")
        print("t_d/t_r: check minutes over the round's full-review minutes (median [IQR])")
        for k in ("theory", "content"):
            xs = sorted(w["t_d"] / w["t_r"] for w in win.values() if w["kind"] == k and w["t_r"] > 0
                        and all(keep(c) for c in w["findings"]))
            if not xs:
                continue
            q1, md, q3 = quartiles(xs)
            print(f"  {k:8} windows {len(xs):2}  median {md:.3f}  IQR [{q1:.3f}, {q3:.3f}]")
        print()

    print("Check findings that are defects the record never found (no matching record row):")
    for wid, w in win.items():
        for c in w["findings"]:
            m = match[c["finding_id"]]
            if m["defect"] == "yes" and not c["refs"]:
                print(f"  {c['finding_id']} ({w['kind']}, {m['basis']}){' prior' if c['prior_exposure'] else ''}: "
                      f"{m['reason'][:150]}")
    print("\nReported record defects outside the window's key (M1 attributes them to another window):")
    for wid, w in win.items():
        for c in w["findings"]:
            for r in c["refs"]:
                if not any(r is x for x in w["fix"] + w["added"]):
                    print(f"  {c['finding_id']}: {r['review_file'].split('/')[-1]} {r['label']} (origin {r['origin']})")


if __name__ == "__main__":
    main()
