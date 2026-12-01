"""Reproduces the figures of theory review 29 of note 106 (round 15, reader A).

Run from the repository root at the reviewed commit: python3 docs/reviews/theory/106-real-box-certificates-review-29-check.py
It writes nothing. About 5 s.
"""
import collections, importlib.util, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D15 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-15.json").read_text())
D14 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-14.json").read_text())

print("1. ask.py on draft -15, its tests past the exit, and the diff from -14")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D15["steps"][k])), d); d["steps"][k] = D15["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:100])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D15["exit"]), "| steps equal:", saved["d"]["steps"] == D15["steps"],
      "| steps unchanged from -14:", D15["steps"] == D14["steps"])
r = subprocess.run([sys.executable, "docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-15"], capture_output=True, text=True)
print("   a2_past_exit.py:", " / ".join(r.stdout.strip().splitlines()[:2])[:120])

print("2. search.py at this commit, and its counts by component")
r = subprocess.run([sys.executable, "docs/theory/106-measurements/search.py"], capture_output=True, text=True)
print("   exit status:", r.returncode, "|", r.stdout.strip().splitlines()[-1][:150])
sys.argv = ["search"]; sys.path.insert(0, str(ROOT / "docs/theory/106-measurements"))
import search as S  # noqa: E402
c = collections.Counter()
for l in r.stdout.splitlines():
    if not (l.startswith("row") or l.startswith("disposed")):
        continue
    p = [x.strip() for x in l.split(" | ")]  # " | " separates fields; a title may hold "|R_T|"
    if len(p) < 3:
        continue
    for comp in [x.strip() for x in p[2].split(",") if x.strip()]:
        c[(comp, l.split()[0])] += 1
for comp in sorted({a for a, _ in c}):
    print(f"   {comp}: {c[(comp, 'row')] + c[(comp, 'disposed')]} ({c[(comp, 'row')]}, {c[(comp, 'disposed')]})")

print("3. The four anchor dispositions against Book I's record.py and their entries")
rec = (ROOT / "content/euclid-book1/procedure/tools/record.py").read_text()
print("   record.py certifies an anchor by enumeration over one instance:",
      '"status": "certified", "method": "enumerated", "thetas": [{}], "instances": 1' in rec,
      "| refuses a parameter an anchor should not have:", "refuses a parameter an anchor should not have" in rec)
SEC = dict(S.SECS)
for h, why in S.DISPOSED.items():
    if "anchor" in why and "one stored instance" in why:
        words = [w for w in ("Θ", "θ", "parameter", "range", "certif", "enumerat") if w in SEC[h]]
        print(f"   {h[:70]:70} | words that could contradict: {words}")
