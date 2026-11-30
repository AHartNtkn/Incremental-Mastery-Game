"""Reproduces the figures of theory review 15 of note 106 (round 8, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-15-check.py
It writes nothing: ask.py's save and stage are replaced in memory. About 2 s.
"""
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-8.json").read_text())
D7 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-7.json").read_text())
NOTE = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
S10 = NOTE.split("## 10. Rounds 7 and 8")[1]
DEC = (ROOT / "docs/decisions.md").read_text()
B1 = ROOT / "content/euclid-book1/procedure"
SRC = {n: (B1 / n).read_text() for n in ("productions.py", "tools/solve.py", "tools/trace.py")}
flat = lambda s: re.sub(r"\s+", " ", s or "")

spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ask)
saved = {}
ask.save = lambda slug, d: saved.update(d=json.loads(json.dumps(d)))
ask.stage = lambda *a, **k: None

print("1. A1-A2 of draft -8 through ask.py on main:")
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(DRAFT["steps"][k])), d)
        d["steps"][k] = DRAFT["steps"][k]
        print(f"   {k}: parses")
    except SystemExit as e:
        print(f"   {k}: {str(e).splitlines()[0][:120]}")
        break
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit written equals the committed exit (date aside):", strip(saved["d"]["exit"]) == strip(DRAFT["exit"]))
print("   steps written equal the committed steps:", saved["d"]["steps"] == DRAFT["steps"])
rows = DRAFT["steps"]["A2"]["inputs"]
R = {i["name"]: i for i in rows}
print(f"   {len(rows)} rows; PENDING:", [i["name"] for i in rows if i["source"].startswith("PENDING")])
quoted = [i for i in rows if i.get("quote") and not i["source"].startswith("PENDING")]
bad = [i["name"] for i in quoted if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")]
print(f"   {len(quoted)} quoted sourced rows; not in their source: {bad}")
r7 = {i["name"]: i for i in D7["steps"]["A2"]["inputs"]}
print("   against -7: added", len(set(R) - set(r7)), "| removed", sorted(set(r7) - set(R)),
      "| changed", sorted(n for n in set(R) & set(r7) if R[n] != r7[n]), "| A1 unchanged:", DRAFT["steps"]["A1"] == D7["steps"]["A1"])

print("2. Library calls on the path, by grep, against row libm:")
for n, s in SRC.items():
    c = re.findall(r"\bmath\.(\w+)\(", s)
    print(f"   {n}:", {k: c.count(k) for k in sorted(set(c))}, "| builtin sum(:", len(re.findall(r"(?<![.\w])sum\(", s)))
print("   row libm names degrees or radians:", bool(re.search(r"degrees|radians", R["libm"]["value"])),
      "| §10.2 names them:", bool(re.search(r"degrees|radians", S10)))
print("   solve.rot's first operation on θ is math.radians:", "t = math.radians(turn_deg)" in SRC["tools/solve.py"])
print("   gap_deg (every margin test) is math.degrees(math.asin(...)):", "return math.degrees(math.asin(min(1.0, gap / scale)))" in SRC["productions.py"])
sm = SRC["productions.py"][SRC["productions.py"].index("def snap_move("):]
sm = sm[:sm.index("\ndef ", 1)]
print("   snap_move uses complex numbers and abs() of them:", "complex(*before[k])" in sm, len(re.findall(r"\babs\(", sm)), "abs( calls")
print("   the solver runs snap_move for every snapped family:", "P.snap_move(pts_(before), pts_(after)" in SRC["tools/solve.py"])
print("   §10.2 names complex arithmetic, abs of a complex or sum:", bool(re.search(r"complex|abs\(|`sum`|\bsum\b", S10)))

print("3. Tolerance lines and slacks:")
def lines(n, pat):
    return [i + 1 for i, L in enumerate(SRC[n].splitlines()) if re.search(pat, L) and not L.strip().startswith("#")]
p = SRC["productions.py"].splitlines()
tol = lines("productions.py", r"\bEPS\b|\d+e-\d+")
print("   productions.py lines naming EPS or a literal tolerance:", len(tol), "(line 60 is EPS's definition):", tol[:3], "...")
for lit in ("1e-12", "1e-15", "1e-9", "1e-7"):
    print(f"   tools/solve.py {lit}:", lines("tools/solve.py", re.escape(lit)))
print("   tools/trace.py:", lines("tools/trace.py", r"\d+e-\d+"), "| its tolerance is computed:",
      "tol = 1e-6 + 100 * sum(rounding_error(m, t)" in SRC["tools/trace.py"])
print("   §10.2 gives slacks for solve.py or trace.py:", bool(re.search(r"1e-12|solve\.py[^.]*1e-15|100 \*", S10)))
print("   order tests by a float key (sorted/min/max with key=):",
      {n: lines(n, r"(sorted|min|max)\([^)]*key=") for n in SRC})
print("   a sign test in solve.py with no slack (line 140):", "0 < s_ < 1 else" in SRC["tools/solve.py"])
print("   §10.2 on sign tests:", re.search(r"Sign tests[^.]*\.", S10).group(0))

print("4. Where realization-independent refutations go:")
print("   §10.1 sends them to the trace stage:", "fixed at their stage (Book I's trace stage" in S10)
k = DEC.index("## 2026-11-26. A review answers its declared question")
print("   decision 'A review answers its declared question': box coverage is the translate stage's:",
      "Margins of a figure's measurement and the coverage of a parameter box are properties of the rendered item and its certified range (§7.18 rules 10 and 12), so the translate stage reviews them." in DEC[k:k + 4000])
k = DEC.index("## 2026-11-26. Book I: trace review 14's box findings")
print("   trace review 14's box findings 'handed on to the translate stage's certification':",
      "hands on to the translate stage's certification of the parameter ranges" in flat(DEC[k:k + 3000]))
n83 = flat((ROOT / "docs/theory/83-declared-relations-and-one-angle-stop-resolution.md").read_text())
print("   note 83: 'The translate stage's certification takes it up with the rest of the box':",
      "The translate stage's certification takes it up with the rest of the box." in n83)
print("   row numeric_guard's decision names the guard in tools/trace.py (numeric), not the box's stated bounds:",
      "*The numeric guard allows exactly the rounding error*" in DEC and "(`tools/trace.py`, `numeric`)" in DEC)
print("   the stated-bound slack is productions.stated_bounds' 1e-9:", "ok = (lo is None or v_ >= lo - 1e-9)" in SRC["productions.py"])

print("5. The interim after a landed certificate records a refuted cell:")
print("   round 7's coverage in construct.select still lands with component 1:", "Coverage in `construct.select`" in S10)
print("   §10.1: 'One thing lands with component 1':", "One thing lands with component 1" in S10)
print("   §10.3 item 3 opens the split decision only after a landed certificate records one:",
      "The split decision opens when a landed certificate first records one" in S10)
print("   row record_stage covers supports only 'until its cell proofs over the real ranges exist':",
      R["record_stage"]["quote"].endswith("until its cell proofs over the real ranges exist"))

print("6. Sources point 3 leaves out:")
k = DEC.index("## 2026-11-30. Book I record stage")
print("   record stage decision: 'It refuses each type with no feasible candidate, and each family using one, with lost mass':",
      "It refuses each type with no feasible candidate, and each family using one, with lost mass" in DEC[k:k + 2000],
      "| quoted in a row:", any("refuses each type" in (i.get("quote") or "") for i in rows))
r38 = (ROOT / "docs/theory/38-hands-on-task-resolution.md").read_text()
print("   resolution 38's Result: 'A problem for which this construction fails has a reportable obstruction.':",
      "A problem for which this construction fails has a reportable obstruction." in r38,
      "| in note or draft:", "reportable obstruction" in NOTE or "reportable obstruction" in json.dumps(DRAFT))
print("   §6's 'Evaluate each common assignment separately and then test the retained family jointly' cited:",
      "Evaluate each common assignment" in S10)
print("   'construct.select' hits in decisions.md (search component added this round):",
      [h for h in re.findall(r"^## .*$", DEC, re.M) if "construct.select" in DEC[DEC.index(h):DEC.index(h) + 3000].split("\n## ")[0]])

print("7. Editorial checks:")
print("   row code still says incidences are scaled and reach tests are 1e-9:", R["code"]["value"][:110])
print("   row libm's source:", R["libm"]["source"], "| CPython named in its value:", "CPython" in R["libm"]["value"])
import subprocess
n7 = subprocess.run(["git", "show", "da61025:docs/theory/106-real-box-certificates-resolution.md"], capture_output=True, text=True).stdout
print("   round 7's §10.2 named review 2's 1-ulp assumption:", "review 2's interval replay (row `interval_cost`) assumes 1 ulp" in n7,
      "| round 8's §10 does:", "assumes 1 ulp" in S10)
print("   '§6 reads, whole:' in §10.1:", "§6 reads, whole:" in S10)
print("   'every option refutes the cells at those edges':", "every option refutes the cells at those edges" in S10)
