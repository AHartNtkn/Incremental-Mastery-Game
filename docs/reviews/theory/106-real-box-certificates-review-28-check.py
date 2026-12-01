"""Reproduces the figures of theory review 28 of note 106 (round 14, reader B).

Run from the repository root at 1959b904: python3 docs/reviews/theory/106-real-box-certificates-review-28-check.py
It writes nothing.
"""
import importlib.util, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True)

print("1. The note's scripts at this commit")
print("  ", run("docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-14").stdout.strip().replace("\n", "\n   "))
r = run("docs/theory/106-measurements/search.py", "real-box-certificates-14")
print("   search.py exit status:", r.returncode, "|", r.stdout.strip().splitlines()[-1])

print("2. Dispositions that say an anchor has no declared Θ, against Book I's record")
spec = importlib.util.spec_from_file_location("search", ROOT / "docs/theory/106-measurements/search.py")
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
for h, why in S.DISPOSED.items():
    if "no declared Θ" in why:
        print(f"   {h[:90]}\n      reason: {why}")
rec = (ROOT / "content/euclid-book1/procedure/tools/record.py").read_text()
m = re.search(r'"covers": "([^"]*)"', rec)
print("   Book I tools/record.py, an anchor's support:", '"status": "certified", "method": "enumerated"' in rec, "|", m.group(1) if m else None)
DEC = (ROOT / "docs/decisions.md").read_text()
g4 = re.sub(r"\s+", " ", DEC.split("## 2026-11-26. Grade 4's record covers the anchors")[1].split("\n## ")[0])
print("   grade 4's record decision: 'a support certified over their one-instance Θ':", "a support certified over their one-instance Θ" in g4)
