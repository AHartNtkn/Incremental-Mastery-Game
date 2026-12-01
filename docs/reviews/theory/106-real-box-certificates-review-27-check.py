"""Reproduces the figures of theory review 27 of note 106 (round 14, reader A).

Run from the repository root at the reviewed commit: python3 docs/reviews/theory/106-real-box-certificates-review-27-check.py
It writes nothing. About 5 s.
"""
import importlib.util, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D14 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-14.json").read_text())
D13 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-13.json").read_text())

print("1. ask.py on draft -14, its tests past the exit, and the diff from -13")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D14["steps"][k])), d); d["steps"][k] = D14["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:100])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D14["exit"]), "| steps equal:", saved["d"]["steps"] == D14["steps"],
      "| A1 unchanged from -13:", D14["steps"]["A1"] == D13["steps"]["A1"])
r = subprocess.run([sys.executable, "docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-14"], capture_output=True, text=True)
print("   a2_past_exit.py:", r.stdout.strip().splitlines()[1][:80])
R = {i["name"]: i for i in D14["steps"]["A2"]["inputs"]}; r13 = {i["name"]: i for i in D13["steps"]["A2"]["inputs"]}
print("   rows:", len(R), "| added:", sorted(set(R) - set(r13)), "| changed:", sorted(n for n in set(R) & set(r13) if R[n] != r13[n]))
for n in ("layout_maxima", "certified_results"):
    print(f"   {n}'s quote in its entry:", bool(ask.enclosing(R[n]["source"], R[n]["quote"])))

print("2. search.py at this commit")
r = subprocess.run([sys.executable, "docs/theory/106-measurements/search.py"], capture_output=True, text=True)
print("   exit status:", r.returncode, "|", r.stdout.strip().splitlines()[-1][:150])

print("3. Each disposed entry: the words that could contradict its reason")
sys.argv = ["search"]; sys.path.insert(0, str(ROOT / "docs/theory/106-measurements"))
import search as S  # noqa: E402
SEC = dict(S.SECS)
for h, why in S.DISPOSED.items():
    words = [w for w in ("Θ", "θ", "certified", "parameter", "support", "proof cell") if w in SEC[h]]
    print(f"   {h[:70]:70} | {words} | {why[:60]}")
