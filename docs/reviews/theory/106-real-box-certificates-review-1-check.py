"""Theory review 1 of note 106 (round 1, reader C): reproduce the counts the review cites.

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-1-check.py

1. The families check.py --stage translate fails for an outstanding support (note 106: 29).
2. The shape dimension of each of those, by note 106's rule (a full-turn parameter and one overall
   length taken out; for coordinates 2n - 4), with sss_equal_in_every_respect's second turn kept
   as shape (the correction in §2), and the count with shape dimension at most 2.
3. The one cell construct.cells_from_cuts makes with no cuts, and what the family's solver and the
   box do at its representative (the least corner): kept and passing, left out by the box, or
   failing before the box decides.
4. The incidence tolerance the productions use (EPS), against §5's "about 10^-9".
"""
import collections
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path.cwd()
BOOK = ROOT / "content" / "euclid-book1" / "procedure"
sys.path.insert(0, str(ROOT / "procedure"))
sys.path.insert(0, str(BOOK / "tools"))

out = subprocess.run([sys.executable, "procedure/check.py", "content/euclid-book1", "--stage", "translate"],
                     capture_output=True, text=True).stdout
fails = [l.split("family ")[1].split(" ")[0] for l in out.splitlines() if "parameter support is 'outstanding'" in l]
print(f"1. families failing for an outstanding support: {len(fails)}")

fams = {f["id"]: f for f in json.loads((BOOK / "domain" / "families.json").read_text())}
COORD = re.compile(r"^[A-Z][xy]$")
TURN = {"turn_deg", "turn1_deg"}            # the one similarity rotation of the whole figure
LENGTH = {"side", "AB", "AC", "base", "width", "half_AC", "dist", "EA", "BA"}   # the overall length taken as scale
dims, unclassified = {}, []
for fid in fails:
    real = [k for k, v in fams[fid]["params"].items() if v.get("real")]
    if all(COORD.match(k) for k in real):
        dims[fid] = len(real) - 4
        continue
    if any(COORD.match(k) for k in real):
        unclassified.append(fid)
        continue
    d = len(real) - len([k for k in real if k in TURN])
    lengths = [k for k in real if k in LENGTH]
    d -= 1 if lengths else 0
    dims[fid] = d
hist = collections.Counter(dims.values())
print(f"2. shape dimension histogram {dict(sorted(hist.items()))}; unclassified {unclassified}; "
      f"at most 2: {sum(v for k, v in hist.items() if k <= 2)} of {len(fails)}")

sys.argv = ["x"]
import construct   # noqa: E402
import sweep       # noqa: E402
res = {}
for fid in fails:
    cells = construct.cells_from_cuts({**fams[fid], "id": fid}, {})
    assert len(cells) == 1
    r = sweep.run(fid, cells[0]["representative"])
    res[fid] = "kept, passes" if r == "pass" else ("left out by the box" if isinstance(r, tuple) else f"FAILS: {r}")
c = collections.Counter(v if not v.startswith("FAILS") else "fails before the box decides" for v in res.values())
print(f"3. at the one cell's representative (least corner): {dict(c)}")
for fid, v in res.items():
    if v.startswith("FAILS"):
        print(f"   {fid}: {v}")

src = (BOOK / "productions.py").read_text()
print("4. " + re.search(r"^EPS = .*$", src, re.M).group(0) + "; incidence test: "
      + re.search(r"on = abs\(cross.*$", src, re.M).group(0).strip())
