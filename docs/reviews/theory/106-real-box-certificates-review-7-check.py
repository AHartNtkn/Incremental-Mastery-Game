#!/usr/bin/env python3
"""Review 7 of note 106 (round 4, reader A): reproduce the figures the review cites. Writes nothing.
Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-7-check.py"""
import collections, importlib.util, json, pathlib, re

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-4.json").read_text())
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ask)
saved = {}
ask.save = lambda slug, d: saved.update(d=json.loads(json.dumps(d)))
ask.stage = lambda *a, **k: None

print("1. The draft's A1-A4 through ask.py on main (save and stage replaced in memory):")
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2", "A3", "A4"]:
    try:
        ask.parse(k, json.loads(json.dumps(DRAFT["steps"][k])), d)
        d["steps"][k] = DRAFT["steps"][k]
        print(f"   {k}: parses")
    except SystemExit as e:
        print(f"   {k}: {str(e).splitlines()[0]}")
        break
strip = lambda x: {k: v for k, v in x.items() if k != "date"}
print("   exit equals the committed exit:", strip(saved["d"]["exit"]) == strip(DRAFT["exit"]))
print("   steps equal the committed steps:", saved["d"]["steps"] == DRAFT["steps"])

print("2. Quotes lie in their sources (ask.enclosing):")
bad = []
for i in DRAFT["steps"]["A2"]["inputs"]:
    if i.get("quote"):
        try:
            ask.enclosing(i["source"], i["quote"])
        except SystemExit:
            bad.append(i["name"])
print("   quoted rows:", sum(1 for i in DRAFT["steps"]["A2"]["inputs"] if i.get("quote")), "| not found:", bad)
disp = DRAFT["steps"]["A2"]["disposal"]
print("   units:", len(ask.units(DRAFT["steps"]["A1"]["rows"])), "| disposed:", len(disp),
      "| cited:", sum("input" in u for u in disp), "| does not bear:", sum("does_not_bear" in u for u in disp))

rows = {i["name"]: i for i in DRAFT["steps"]["A2"]["inputs"]}
encl = lambda n: ask.enclosing(rows[n]["source"], rows[n]["quote"])
print("3. Row restriction's paragraph prescribes another realization:",
      "Record it and seek another realization." in encl("restriction"))
print("   ... and the evaluated failing-cells values:", DRAFT["steps"]["A1"]["components"][1]["values"])
tr = json.loads((ROOT / "content/euclid-book1/procedure/translation.json").read_text())
print("   Book I step types by number of recorded candidates:",
      dict(collections.Counter(len(v) for v in tr["candidates"]["types"].values())))

print("4. Row rule12 asks a release to recompute rule 4's checks:",
      "recompute rule 4's checks on the retained domain" in encl("rule12"))
print("   row conditioning names what a release can lose:",
      "An anchor may disappear or a more expensive gate may be selected." in encl("conditioning"))
a4 = DRAFT["steps"]["A4"]
print("   free guarantee:", a4["free_guarantee"])
print("   derivation says no row makes the release worse:", "No row makes the release worse" in a4["derivation"])
note = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
rule = note.split("### 8.5")[1].split("### 8.6")[0]
print("   §8.5 names a recompute of rule 4:", "rule 4" in rule, "| names refinement across a threshold:", "refin" in rule)

print("5. Rule 12 on an incomplete search:",
      "an incomplete search reports the uncovered cell or unproved implication as an outstanding obligation, and the family is not certified" in encl("rule12"))
print("   §8.5 rule 2 opens:", re.search(r"2\. \*\*Failing cells\.\*\* ([^(]*)", rule).group(1))

print("6. Real parameters in degrees among kept families' boxes:")
fams = json.loads((ROOT / "content/euclid-book1/procedure/domain/families.json").read_text())
fams = fams.get("families", fams) if isinstance(fams, dict) else {f["id"]: f for f in fams}
deg = sum(1 for k, v in fams.items() if k in tr["families"]
          and any(a.endswith("_deg") and isinstance(s, dict) and s.get("real") for a, s in (v.get("params") or {}).items()))
print("   kept sampled families with a real *_deg parameter:", deg)

g4 = json.loads((ROOT / "content/grade4/procedure/translation.json").read_text())["families"]
print("7. grade 4 supports (method, restricted):",
      dict(collections.Counter(((f.get("support") or {}).get("method"), bool((f.get("support") or {}).get("restricted"))) for f in g4.values())))
print("8. The note's hits that bear:", re.search(r"The hits that bear are rows ([^.]*)\.", note).group(1))
print("   decision rows in A2:", [n for n, i in rows.items() if re.match(r"\d{4}-\d\d-\d\d", i["source"])])
