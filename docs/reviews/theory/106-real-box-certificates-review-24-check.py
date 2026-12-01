"""Reproduces the figures of theory review 24 of note 106 (round 12, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-24-check.py
It writes nothing. Pass --edges to also run the note's edges.py (about a minute).
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D12 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-12.json").read_text())
R = {i["name"]: i for i in D12["steps"]["A2"]["inputs"]}
ROWS = {i["source"]: i["name"] for i in R.values()}
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = {s.splitlines()[0][3:]: re.sub(r"\s+", " ", s) for s in re.split(r"\n(?=## )", DEC) if s.startswith("## 2")}
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True).stdout.strip()

print("1. The note's scripts")
print("  ", run("docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-12").replace("\n", "\n   "))
print("  ", run("docs/theory/106-measurements/search.py").splitlines()[-1])
if "--edges" in sys.argv:
    print("  ", run("docs/theory/106-measurements/edges.py").replace("\n", "\n   "))

print("2. Book I entries recording a refusal fixed by narrowing a family's box")
import importlib.util
spec = importlib.util.spec_from_file_location("search", ROOT / "docs/theory/106-measurements/search.py")
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
for h, t in SECS.items():
    m = re.search(r"every refusal [^.]*fixed in [^.]*box[^.]*", t)
    if m and re.search(r"Book I|euclid-book1", t):
        state = f"row {ROWS[h]}" if h in ROWS else ("disposed" if h in S.DISPOSED else "neither")
        print(f"   {state:20} {h[:80]}\n      '{m.group(0).strip()[:160]}'")
        if h in S.DISPOSED:
            print("      disposal reason:", S.DISPOSED[h][:200])
        if h in ROWS:
            print("      the row quotes that sentence:", "box" in R[ROWS[h]].get("quote", ""))
note = re.sub(r"\s+", " ", (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text().split("## 12. Rounds 11")[1])
print("   §12 says 'Mandatory' has no definition for Book I:", 'has no definition for Book I' in note,
      "| §12 cites a box narrowed to fix a refusal:", bool(re.search(r"fixed in [^.]*box", note)))
