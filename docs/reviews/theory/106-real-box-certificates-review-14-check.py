"""Reproduces the figures of theory review 14 of note 106 (round 7, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-14-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught.
"""
import importlib.util, json, pathlib, re

ROOT = pathlib.Path.cwd()
D7 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-7.json").read_text())
D6 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-6.json").read_text())
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
ws = lambda s: re.sub(r"\s+", " ", s)
NOTE = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text())
S10 = NOTE.split("## 10. Round 7")[1]
PROD = (ROOT / "content/euclid-book1/procedure/productions.py").read_text()

print("1. ask.py on draft -7")
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D7["steps"][k])), d); d["steps"][k] = D7["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:160])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D7["exit"]), "| steps equal:", saved["d"]["steps"] == D7["steps"])
r7 = {i["name"]: i for i in D7["steps"]["A2"]["inputs"]}; r6 = {i["name"]: i for i in D6["steps"]["A2"]["inputs"]}
print("   rows:", len(r7), "| added:", len(set(r7) - set(r6)), sorted(set(r7) - set(r6)), "| removed:", sorted(set(r6) - set(r7)))
q = [i for i in r7.values() if i.get("quote") and not i["source"].startswith("PENDING")]
print("   quoted sourced rows:", len(q), "| not found:", [i["name"] for i in q if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")])
print("   pending:", [n for n, i in r7.items() if i["source"].startswith("PENDING")])
units = ask.units(D7["steps"]["A1"]["rows"]); disp = {x["unit"]: x for x in D7["steps"]["A2"]["disposal"]}
print("   units:", len(units), "| cited:", sum("input" in disp.get(u, {}) for u in units), "| does not bear:", sum("does_not_bear" in disp.get(u, {}) for u in units))

print("2. The library calls (row libm) against productions.py")
for f in ["hypot", "atan2", "asin", "acos", "sin", "cos", "tan", "sqrt"]:
    print(f"   math.{f}: {len(re.findall(rf'math\.{f}\(', PROD))}", end="")
print()
print("   row libm says asin 4:", "asin 4" in r7["libm"]["value"], "| §10.2 says asin 4:", "`asin` 4" in S10)
print("   '** 0.5' (C pow, not sqrt):", PROD.count("** 0.5"), "| '** 2':", PROD.count("** 2"))
dist = re.search(r"def dist\(p, q\):\n    return (.*)", PROD).group(1)
print("   dist:", dist, "| same_place uses dist:", "return dist(p, q) < EPS" in PROD)
print("   row libm or §10.2 names pow or '**':", any(w in r7["libm"]["value"] + S10 for w in ("pow(", " pow", "** 0.5", "** 2")))
math_rst_hypot = "Improved the algorithm's accuracy so that the maximum error is under 1 ulp"
print("   CPython 3.10+ math.hypot doc ('" + math_rst_hypot + "'), cited by any row:",
      any("ulp" in json.dumps(i) for i in r7.values()))

print("3. The slacks of productions.py's tolerance tests against §10.2's list (1e-7 scaled, 1e-9, 1e-6 at the margin's edge)")
for pat, what in [(r"abs\(den\) < 1e-15", "meet: parallel at 1e-15 absolute"),
                  (r"abs\(dist\(obj\[1\], p\) - obj\[2\]\) < 1e-6", "_on circle: 1e-6 absolute"),
                  (r"return dist\(p, q\) < EPS", "same_place: 1e-7 absolute, unscaled"),
                  (r"_area\(x, m\) \+ _area\(y, m\) - whole\) > 1e-6", "area cut: 1e-6 absolute"),
                  (r"dist\(tuple\(r\[\"at\"\]\), at\) < 1e-6", "placement: 1e-6 absolute")]:
    print(f"   {what}: present {bool(re.search(pat, PROD))}")
print("   §10.2 slack list:", re.search(r"The slacks are [^.]*\.[^.]*\.", S10).group(0)[:200])
print("   _on, same_place, meet log a reading (_read) in their body:",
      [n for n in ("def _on(", "def same_place(") if "_read(" in PROD[PROD.index(n):PROD.index("\ndef ", PROD.index(n) + 1)]])
print("   §10.2 shows, test by test, that each exact relation a test reads is margin-separated:",
      "test by test" in S10 or "each test in" in S10)

print("4. A2's search: decisions on productions.py hit by round 7's own term 'margin', not entered")
dec = (ROOT / "docs/decisions.md").read_text()
srcs = json.dumps([i["source"] for i in r7.values()], ensure_ascii=False)
for s in re.split(r"\n(?=## )", dec):
    h = s.splitlines()[0][3:]; t = ws(s)
    if "margin" in t and "productions" in t and "Superseded" not in t[:400]:
        print("   ", ("ROW " if h in srcs else "not entered: ") + h[:100])
held = next(ws(s) for s in re.split(r"\n(?=## )", dec) if "every reading is held to the margin" in s.splitlines()[0])
print("   'every reading is held to the margin': step builder refuses / replay reports:",
      "The step builder refuses a step whose reading lies within the margin, and the replay reports the same" in held)

print("5. Resolution 38 §6's 'seek another realization' and its condition")
n38 = ws((ROOT / "docs/theory/38-hands-on-task-resolution.md").read_text())
print("   conditional sentence present:", "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization." in n38)
print("   §6 keeps passing cells for a fixed template:", "In the cell procedure keep the passing cells" in n38)
print("   row another_realization quote:", r7["another_realization"]["quote"])
print("   §10.1 says 'mandatory' is open for Book I:", "No searched text defines the term or applies it to Book I" in S10)
print("   §10.1 opens the mandatory question only when no realization remains:", "When no realization remains, it is open whether" in S10)
n15 = ws((ROOT / "docs/theory/15-skill-structure-formulation.md").read_text())
print("   rule 11 lists parameter coverage (rule 12) under feasibility:", "Feasibility first: rules 1–10, H1–H8 of note 38, P's anchors, compulsory gates, conformance, forcing, acyclicity and lesson availability, parameter coverage (rule 12)" in n15)
print("   row feasibility_first quote:", repr(r7["feasibility_first"]["quote"]), "| row grade4_by_proof quote:", repr(r7["grade4_by_proof"]["quote"]))

print("6. A project precedent for correctly rounded transcendental functions in a certificate")
c49 = (ROOT / "docs/theory/certificates/49-course-bounds.py").read_text()
print("   49-course-bounds.py: 'Decimal's ln and exp are correctly rounded':", "Decimal's ln and exp are correctly rounded" in c49,
      "| named in note 106:", "49-course-bounds" in NOTE)
print("7. The gap's length: §10.2 'shortest given length' against productions.figure_scale")
print("   figure_scale is max(min, max/5):", "return max(min(lengths), max(lengths) / 5)" in PROD)
