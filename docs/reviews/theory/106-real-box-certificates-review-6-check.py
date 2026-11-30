"""Reproduces the figures of theory review 6 of note 106 (round 3, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-6-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught.
"""
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-3.json").read_text())

spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ask)
saved = {}
ask.save = lambda slug, d: saved.update(d=json.loads(json.dumps(d)))
ask.stage = lambda *a, **k: None

print("1. The draft's A1-A4 through ask.py on main:")
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2", "A3", "A4"]:
    try:
        ask.parse(k, json.loads(json.dumps(DRAFT["steps"][k])), d)
        d["steps"][k] = DRAFT["steps"][k]
        print(f"   {k}: parses")
    except SystemExit as e:
        print(f"   {k}: {str(e).splitlines()[0]}")
        break
print("   exit written equals the committed exit (date aside):",
      {k: v for k, v in saved["d"]["exit"].items() if k != "date"} == {k: v for k, v in DRAFT["exit"].items() if k != "date"})
print("   steps written equal the committed steps:", saved["d"]["steps"] == DRAFT["steps"])

print("2. Grade 4's sampled-family supports (row grade4_precedent says 'by enumeration'):")
t = json.loads((ROOT / "content/grade4/procedure/translation.json").read_text())["families"]
by = {}
for fid, f in t.items():
    by.setdefault(f.get("support", {}).get("method"), []).append(fid)
for m, fs in sorted(by.items(), key=lambda x: str(x[0])):
    print(f"   method {m}: {len(fs)}")
cert = (ROOT / "content/grade4/procedure/tools/certify.py").read_text().split("\n")
print("   certify.py line 21:", cert[20].strip())
print("   proof files:", sorted(p.name for p in (ROOT / "content/grade4/proofs").glob("*.md")))

print("3. Decision 'Two independent reviewers ...': the sentence on content reviews, and where row detection's quote lies:")
body = ask.decision_body("2026-11-30. Two independent reviewers read each review round of a theory note (note 96, note 92 C2)")
print("   'Content reviews keep one reviewer' in the decision:", "Content reviews keep one reviewer" in body)
det = next(i for i in DRAFT["steps"]["A2"]["inputs"] if i["name"] == "detection")
encl = ask.enclosing(det["source"], det["quote"])
print("   the rendered paragraph of row detection holds that sentence:", "Content reviews keep one reviewer" in encl)
print("   rule 1 of §8.5 says 'read by two reviewers':",
      "read by two reviewers" in (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text().split("### 8.5")[1].split("### 8.6")[0])

print("4. Row computed's rendered item names what a written proof may cover:")
comp = next(i for i in DRAFT["steps"]["A2"]["inputs"] if i["name"] == "computed")
print("   'judgment and proof that no function can decide' in it:",
      "judgment and proof that no function can decide" in ask.enclosing(comp["source"], comp["quote"]))

print("5. §5's measured comparisons on the simplest family that no construction step makes:")
n = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
m = re.search(r"18 compare two\s+angles that are equal by the figure's symmetry, and 4 compare equal\s+lengths", n)
print("   present:", bool(m))

print("6. Units of the A1 rows; procedure/README.md's unit names the cells' record and a proof per cell:")
us = ask.units(DRAFT["steps"]["A1"]["rows"])
print("   units:", len(us))
readme = ask.source_text("procedure/README.md#what-every-subject-must-store")
print("   'representative, proof}' in it:", "representative, proof}" in readme)
