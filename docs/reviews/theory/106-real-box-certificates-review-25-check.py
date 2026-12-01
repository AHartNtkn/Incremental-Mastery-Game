"""Reproduces the figures of theory review 25 of note 106 (round 13, reader A).

Run from the repository root at the reviewed commit: python3 docs/reviews/theory/106-real-box-certificates-review-25-check.py
It writes nothing. About 5 s. The edge measurements are the note's own
(python3 docs/theory/106-measurements/edges.py, about a minute), not rerun here.
"""
import importlib.util, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D13 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-13.json").read_text())
D12 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-12.json").read_text())
ws = lambda s: re.sub(r"\s+", " ", s)
S13 = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()).split("## 13. Round 13")[1]

print("1. ask.py on draft -13, its tests past the exit, and the diff from -12")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D13["steps"][k])), d); d["steps"][k] = D13["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:100])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D13["exit"]), "| steps equal:", saved["d"]["steps"] == D13["steps"],
      "| A1 unchanged from -12:", D13["steps"]["A1"] == D12["steps"]["A1"])
r = subprocess.run([sys.executable, "docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-13"], capture_output=True, text=True)
print("   a2_past_exit.py:", r.stdout.strip().splitlines()[1][:80])
R = {i["name"]: i for i in D13["steps"]["A2"]["inputs"]}; r12 = {i["name"]: i for i in D12["steps"]["A2"]["inputs"]}
print("   rows:", len(R), "| added:", sorted(set(R) - set(r12)), "| changed:", sorted(n for n in set(R) & set(r12) if R[n] != r12[n]))

print("2. search.py at this commit")
r = subprocess.run([sys.executable, "docs/theory/106-measurements/search.py"], capture_output=True, text=True)
print("   exit status:", r.returncode)
print("   ", r.stdout.strip().splitlines()[-1][:160])
for l in r.stdout.splitlines():
    if l.startswith("UNDISPOSED"):
        print("    ", l[:150])
print("   §13.2 says 73 entries, none left:", "73 entries of `decisions.md` name a component" in S13)
log = subprocess.run(["git", "log", "--format=%h %s", "-2", "--", "docs/decisions.md"], capture_output=True, text=True).stdout
print("   last commits to decisions.md:", log.strip().replace("\n", " / "))

print("3. A P §7.18 disposition against its entry")
sys.argv = ["search"]; sys.path.insert(0, str(ROOT / "docs/theory/106-measurements"))
import search as S  # noqa: E402
h = next(h for h in S.DISPOSED if h.startswith("2026-11-26. Column digits are committed at their chart cell"))
text = ws(dict(S.SECS)[h])
print("   disposed of as:", S.DISPOSED[h][:120])
print("   the entry: '… maxima over the certified Θ, recorded by certify.py or stated by proof cells':",
      "are maxima over the certified Θ, recorded by certify.py or stated by proof cells" in text,
      "| 'drawn at every parameter':", "drawn at every parameter" in text,
      "| governs §7.18 rule 10:", "**Governs:** note 15 §7.18 rule 10" in text)
cu = R["computed_unit"]["quote"]
print("   the like entry entered as a row (computed_unit) ends:", cu[-60:])
