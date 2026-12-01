"""Reproduces the figures of theory review 23 of note 106 (round 12, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-23-check.py
It writes nothing. About 5 s. The edge measurements are the note's own
(python3 docs/theory/106-measurements/edges.py, about a minute), not rerun here.
"""
import importlib.util, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D12 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-12.json").read_text())
D11 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-11.json").read_text())
ws = lambda s: re.sub(r"\s+", " ", s)
S12 = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()).split("## 12. Rounds 11 and 12")[1]

print("1. ask.py on draft -12, its tests past the exit, and the diff from -11")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D12["steps"][k])), d); d["steps"][k] = D12["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:100])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D12["exit"]), "| steps equal:", saved["d"]["steps"] == D12["steps"],
      "| A1 unchanged from -11:", D12["steps"]["A1"] == D11["steps"]["A1"])
for script in ("a2_past_exit.py", "search.py"):
    r = subprocess.run([sys.executable, f"docs/theory/106-measurements/{script}", "real-box-certificates-12"], capture_output=True, text=True)
    print(f"   {script} (exit {r.returncode}):", r.stdout.strip().splitlines()[-1][:160])
R = {i["name"]: i for i in D12["steps"]["A2"]["inputs"]}; r11 = {i["name"]: i for i in D11["steps"]["A2"]["inputs"]}
print("   rows:", len(R), "| added:", sorted(set(R) - set(r11)), "| changed:", sorted(n for n in set(R) & set(r11) if R[n] != r11[n]))

print("2. P §7.18: A1 lands in the whole section; the search takes rule 12 only")
sys.argv = ["search"]; sys.path.insert(0, str(ROOT / "docs/theory/106-measurements"))
import search as S  # noqa: E402
print("   A1 lands:", [l for l in D12["steps"]["A1"]["lands"] if "P.md" in l], "| search component:", list(S.COMPONENTS)[0])
print("   §12.2 takes construct.py and check.py whole because 'A1 lands in both files':", "takes `construct.py` and `check.py` whole (A1 lands in both files)" in S12)
hits = set()
for p in S.COMPONENTS.values():
    hits |= {h for h, s in S.SECS if re.search(p, s)}
for p in S.BOOK_FILES.values():
    hits |= {h for h, s in S.SECS if re.search(p, s) and re.search(S.BOOK, s)}
outside = [h for h, s in S.SECS if re.search(r"§ ?7\.18", s) and h not in S.ROWS and h not in hits]
print(f"   entries naming P §7.18 that are neither rows nor hits of search.py: {len(outside)}")
SEC = dict(S.SECS)
route = next(h for h in outside if "A route's success includes the method's scored work" in h)
print("   -", route[:90])
print("     'never by narrowing the support':", "never by narrowing the support" in SEC[route],
      "| 'resolution §6 allows Θ′ only where a template's own predicates fail':",
      "resolution §6 allows Θ′\n    only where a template's own predicates fail" in SEC[route] or
      "only where a template's own predicates fail" in ws(SEC[route]))
look = next(h for h in outside if "A look that finds a wrong template" in h)
print("   -", look[:90], "| governs rule 14:", "rules 1, 8, 10, 11, 14" in SEC[look],
      "| disposed of in round 11's §12.2 text, absent from search.py:", look not in S.DISPOSED)
refused = next(h for h in outside if "The interfaces stage builds no family the record refuses" in h)
print("   -", refused[:90], "| 'reportable obstruction' (§7.18 rule 11):", "reportable obstruction' (§7.18 rule 11)" in SEC[refused])

print("3. The admit extent (row box_slack, code_productions)")
P = (ROOT / "content/euclid-book1/procedure/productions.py").read_text()
print("   stop refuses only under 0.2 - FLOAT - err:", "if r < 0.2 - FLOAT - err:" in P,
      "| stated bound passes v_ >= lo - e_, e_ = FLOAT + error:", "ok = (lo is None or v_ >= lo - e_)" in P and "e_ = FLOAT + ratio_error(" in P)
print("   param_bounds' 1e-9 is outside the box fix's Governs line:",
      "param_bounds" not in next(s for h, s in S.SECS if "the box reads a stated bound with the stored figure's rounding error" in h).split("**Governs:**")[1])
