"""Reproduces the figures of theory review 19 of note 106 (round 10, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-19-check.py
It writes nothing: ask.py's save and stage are replaced in memory. About 5 s.
"""
import importlib.util, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D10 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-10.json").read_text())
D9 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-9.json").read_text())
ws = lambda s: re.sub(r"\s+", " ", s)
NOTE = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text())
S11 = NOTE.split("## 11. Rounds 9 and 10")[1]
BK = ROOT / "content/euclid-book1/procedure"
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = {s.splitlines()[0][3:]: ws(s) for s in re.split(r"\n(?=## )", DEC) if s.startswith("## ")}

print("1. ask.py on draft -10, and its tests past the exit")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D10["steps"][k])), d); d["steps"][k] = D10["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:110])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D10["exit"]), "| steps equal:", saved["d"]["steps"] == D10["steps"],
      "| exit date:", D10["exit"]["date"])
out = subprocess.run([sys.executable, "docs/theory/106-measurements/a2_past_exit.py"], capture_output=True, text=True).stdout
print("   a2_past_exit.py:", out.strip().replace("\n", " / ")[:200])
R = {i["name"]: i for i in D10["steps"]["A2"]["inputs"]}; r9 = {i["name"]: i for i in D9["steps"]["A2"]["inputs"]}
print("   rows:", len(R), "| added:", sorted(set(R) - set(r9)), "| removed:", sorted(set(r9) - set(R)))
print("   changed:", sorted(n for n in set(R) & set(r9) if R[n] != r9[n]))

print("2. The search: decisions naming translate.py or bindings.py, and hits on the standing components")
srcs = {i["source"] for i in R.values()}
named = [h for h, t in SECS.items() if "translate.py" in t or "bindings.py" in t]
print("   naming translate.py or bindings.py:", len(named), "| rows:", sum(h in srcs for h in named))
for h, t in SECS.items():
    hit = ("cells_from_cuts" in t or "param_domain" in t or ("rule 12" in t and "7.18" in t))
    if hit and h not in srcs and h.split(". ", 1)[1][:35] not in NOTE:
        print("   not entered, not named in the note:", h[:110])
posed = next(t for h, t in SECS.items() if h.startswith("2026-12-01. Compiled items are posed on their family's stored instances"))
print("   'Compiled items are posed …' says G16 replays the recorded parameter support (§7.18 rule 12):",
      "G16 replays the recorded parameter support (§7.18 rule 12)" in posed,
      "| items posed on stored instances:", "A compiled item is posed on its family's stored instances" in posed)
look = next(t for h, t in SECS.items() if h.startswith("2026-11-26. A look that finds a wrong template"))
print("   'A look that finds a wrong template' governs P §7.18 rule 14 (not a grade 4 file):",
      "note 15 §7.18 rules 1, 8, 10, 11, 14" in look, "| listed under grade 4's files:",
      "Not bearing: grade 4's files" in S11 and "“A look that finds a wrong template" in S11 or "A look that finds a wrong template" in S11)

print("3. The box's slacks admit a figure outside a bound (the reverse direction)")
P = (BK / "productions.py").read_text()
for s in ["ok = (lo is None or v_ >= lo - e_) and (hi is None or v_ <= hi + e_)", "if r < 0.2 - FLOAT - err:",
          "out.append((lo - 1e-9 <= params[k] <= hi + 1e-9"]:
    print(f"   productions.py line {P[:P.index(s)].count(chr(10)) + 1}: {s[:60]!r}")
sys.path[:0] = [str(BK / "tools"), str(BK)]
import productions as PR  # noqa: E402
fams = json.loads((BK / "domain/families.json").read_text())
fam = fams["square_secant_exceeds_diagonal"] if isinstance(fams, dict) and "square_secant_exceeds_diagonal" in fams else \
    next(f for f in (fams["families"] if isinstance(fams, dict) else fams) if f.get("id") == "square_secant_exceeds_diagonal")
p = {k: sum(v["range"]) / 2 for k, v in fam["params"].items() if "range" in v}
p["BE_over_side"] = fam["params"]["BE_over_side"]["range"][0] - 5e-10
print("   param_bounds admits BE_over_side = lo − 5e-10:", all(ok for ok, *_ in PR.param_bounds(p, fam)))
print("   §11.1 places the open reverse direction on the margin readings only:",
      "The box's margin readings are still read on the rounded figure (the box-fix decision's residual), so this direction is open" in S11)
print("   §11.1 still says 'Row `edge_fixed` is one, already fixed':", "Row `edge_fixed` is one, already fixed" in S11)

print("4. Row code_trace against tools/trace.py")
T = (BK / "tools/trace.py").read_text()
print("   pt rounds to 9:", 'return {"pt": name, "at": [round(x, 9), round(y, 9)]}' in T,
      "| Trace.tool rounds constructed points to 12:", '"at": [round(at[0], 12), round(at[1], 12)]' in T)
print("   row code_trace says 'pt rounds … a constructed point's to 12':", "and a constructed point's to 12" in R["code_trace"]["value"])

print("5. Rows sourced to scripts reproduce")
sw = json.loads((BK / "sweep.json").read_text())
print("   sweep.json:", sw.get("n"), sw.get("seed"), sw["totals"]["sweep draws"], sw["totals"]["grid draws kept"],
      sw["totals"]["sweep failures"], sw["totals"]["grid failures"])
print("   note 103 R3, the commits:")
print("  ", subprocess.run(["git", "log", "--format=%h %s", "-3", "--", "docs/theory/106-real-box-certificates-resolution.md"],
                         capture_output=True, text=True).stdout.strip().replace("\n", "\n   "))
