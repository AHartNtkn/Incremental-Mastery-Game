"""Reproduces the figures of theory review 22 of note 106 (round 11, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-22-check.py
It writes nothing. Pass --edges to also run the note's edges.py (about a minute).
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D11 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-11.json").read_text())
R = {i["name"]: i for i in D11["steps"]["A2"]["inputs"]}
srcs = {i["source"] for i in R.values()}
NOTE = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
S12 = re.sub(r"\s+", " ", NOTE.split("## 12. Round 11")[1])
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = {s.splitlines()[0][3:]: re.sub(r"\s+", " ", s) for s in re.split(r"\n(?=## )", DEC) if s.startswith("## 2")}
PROD = (ROOT / "content/euclid-book1/procedure/productions.py").read_text()

print("1. The note's own scripts")
r = subprocess.run([sys.executable, "docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-11"], capture_output=True, text=True)
print("  ", r.stdout.strip().replace("\n", "\n   "))
if "--edges" in sys.argv:
    r = subprocess.run([sys.executable, "docs/theory/106-measurements/edges.py"], capture_output=True, text=True)
    print("  ", r.stdout.strip().replace("\n", "\n   "))

print("2. Entries naming the joint selection, check.py's evidence check or construct.py's anchors")
def named(h):
    return h in srcs or any(re.sub(r"\s+", " ", h[12:12 + L]).rstrip(" .…") in S12 for L in (40, 30, 22))
for h in ["2026-11-30. Ranking e: the range exception", "2026-11-30. Note 91 adopted", "2026-11-26. A computed decision is one unit"]:
    full = next(k for k in SECS if k.startswith(h)); t = SECS[full]
    print(f"   {full[:90]}")
    print("      row or named in §12.2:", named(full),
          "| names joint_best:", "joint_best" in t, "| check.py's evidence check:", "check.py's evidence check" in t,
          "| construct.py anchor_order:", "procedure/construct.py split and anchor_order" in t)
t = SECS[next(k for k in SECS if k.startswith("2026-11-30. Note 91 adopted"))]
print("   note 91 entry: 'at every θ of the certified Θ':", "at every θ of the certified Θ" in t)
t = SECS[next(k for k in SECS if k.startswith("2026-11-26. A computed decision is one unit"))]
print("   note 77 entry: 'applies where Θ is enumerated or proof cells state the atoms':",
      "applies where Θ is enumerated or proof cells state the atoms" in t)
t = SECS[next(k for k in SECS if k.startswith("2026-11-30. Ranking e"))]
print("   note 98 entry: switch (a) is a context 'at which the item ... accepts every value of R_T':",
      "at which the item, by its verdict, accepts every value of R_T on every binding" in t)

print("3. param_bounds' slack and the box-fix decision")
fix = SECS[next(k for k in SECS if k.startswith("2026-11-30. Book I: the box reads a stated bound"))]
print("   param_bounds tests lo - 1e-9 <= p <= hi + 1e-9:", "lo - 1e-9 <= params[k] <= hi + 1e-9" in PROD,
      "| the fix's Governs line names param_bounds:", "param_bounds" in fix.split("**Governs:**")[1])
print("   review 16 (before the fix) found the 1e-9 in stated_bounds and param_bounds:",
      "1e-9 in `productions.stated_bounds` and `param_bounds`" in (ROOT / "docs/reviews/theory/106-real-box-certificates-review-16.md").read_text())
print("   §12 says the fix opened the admit direction by param_bounds' slack:",
      "The fix opened this direction by its slack: `param_bounds` holds 5e-10" in S12)
