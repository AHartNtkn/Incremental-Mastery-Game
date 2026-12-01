"""Reproduces the figures of theory review 26 of note 106 (round 13, reader B).

Run from the repository root at a00dc04f: python3 docs/reviews/theory/106-real-box-certificates-review-26-check.py
It writes nothing.
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True)
D13 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-13.json").read_text())
names = [i["name"] for i in D13["steps"]["A2"]["inputs"]]
NOTE = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
S13 = NOTE.split("## 13. Round 13")[1]

print("1. Past the exit")
print("  ", run("docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-13").stdout.strip().replace("\n", "\n   "))
print("   every row is named in §13:", all(n in S13 for n in names if not n.startswith("margin_tr")), "(margin_tr7 to margin_tr13 named as a range)", f"({len(names)} rows)")

print("2. search.py at this tree")
r = run("docs/theory/106-measurements/search.py", "real-box-certificates-13")
print("   exit status:", r.returncode)
for l in r.stdout.splitlines():
    if l.startswith("UNDISPOSED") or l.startswith("entries named"):
        print("  ", l[:170])
print("   §13.2 states '73 entries':", "73 entries of `decisions.md` name a component" in NOTE)
log = subprocess.run(["git", "log", "--format=%h %ad %cd %s", "--date=iso", "-3"], capture_output=True, text=True).stdout
print("   history (author date, commit date):\n     " + log.strip().replace("\n", "\n     "))
