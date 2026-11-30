#!/usr/bin/env python3
"""Note 94 §1, measurement M9: the detection d of a full review, by
capture–recapture between the record's reviews and M7's blind checks, on
the defects made in M7's 40 sampled fix windows.

Two captures of the defects a window made:
- R, the record: M1 rows judged defects (not carried) whose introducing
  commit lies in the window, of any origin (fix or added). R1 keeps those
  the next review found (one full review, the d note 94 uses); R* keeps
  those any later review found.
- C, the blind check: findings m7-match.csv judges defects. A finding
  matched to record rows counts as those rows; an unmatched defect counts
  as one defect only C caught.

With m = |R ∩ C|, the record's detection is d = m / |C| (Lincoln–Petersen
conditioned on C), with an exact 95% interval for a binomial proportion;
the check's own detection is m / |R|, and Chapman's estimate of the
defects made is N = (|R|+1)(|C|+1)/(m+1) − 1.

Independence assumption: given that a window made a defect, whether the
review finds it and whether the blind check finds it are independent, and
every defect of a class has the same chance of being caught by each.
Defects that are easier to see for both (heterogeneity) make the captures
positively dependent, so d is then overstated and N understated. Findings
made after reading later text (prior_exposure) depend on the record by
construction; every result is given with them and without them (C then
drops them, and a record defect they alone reported is not in C).

Two further choices are reported both ways: check findings that match
record defects M1 attributes to another window are left out (they are not
in the window's R) or counted in both captures; undetermined findings are
left out.

Usage: python3 docs/process-measurements/92/m9.py [--repo PATH] [--sets m7,m7b]
"""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402
import m7  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--sets", default="m7", help="blind sets to pool, e.g. m7,m7b")
    a = ap.parse_args()
    repo = Path(a.repo)
    R, win, match, findings = m7.load(repo, a.sets.split(","))
    from m8 import windows
    nxt = {w["review"]: w["next"] for w in windows(repo, R)}
    ans = {wid: w["answers"] for wid, w in win.items()}

    print(f"M9 at {m1.git(repo, 'rev-parse', '--short', 'HEAD').strip()}: capture–recapture on {len(win)} windows ({a.sets})\n")
    for prior_label, keep in (("all check findings", lambda c: True),
                              ("without the prior-exposure findings", lambda c: not c["prior_exposure"])):
        for other_label, count_other in (("other-window matches left out", False),
                                         ("other-window matches counted in both", True)):
            print(f"== {prior_label}; {other_label}")
            for scope, only_next in (("R1, the next full review", True), ("R*, any later review", False)):
                print(f"  {scope}:")
                for k in ("theory", "content"):
                    nR = nC = m = 0
                    for wid, w in win.items():
                        if w["kind"] != k:
                            continue
                        rec = [r for r in w["fix"] + w["added"]
                               if not only_next or r["review_file"] == nxt[ans[wid]]]
                        rid = {id(r) for r in rec}
                        caught, only_c = set(), 0
                        extra = set()
                        for c in w["findings"]:
                            if not keep(c) or match[c["finding_id"]]["defect"] != "yes":
                                continue
                            if not c["refs"]:
                                only_c += 1
                            for r in c["refs"]:
                                if id(r) in rid:
                                    caught.add(id(r))
                                elif count_other and (not only_next or r["review_file"] == nxt[ans[wid]]):
                                    extra.add(id(r))
                        nR += len(rec) + len(extra)
                        m += len(caught) + len(extra)
                        nC += len(caught) + len(extra) + only_c
                    if not any(w["kind"] == k for w in win.values()):
                        continue
                    if nC == 0:
                        print(f"    {k:8} no check defects")
                        continue
                    lo, hi = m7.clopper_pearson(m, nC)
                    N = (nR + 1) * (nC + 1) / (m + 1) - 1
                    print(f"    {k:8} |R| {nR:3}  |C| {nC:3}  m {m:3}  d = m/|C| {m / nC:.3f} [{lo:.3f}, {hi:.3f}]  "
                          f"check m/|R| {m / nR if nR else float('nan'):.3f}  Chapman N {N:6.1f}")
            print()


if __name__ == "__main__":
    main()
