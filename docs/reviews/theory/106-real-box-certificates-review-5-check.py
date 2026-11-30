#!/usr/bin/env python3
"""Review 5 of note 106 (round 3, reader A): reproduce the figures the review cites. Writes nothing.
Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-5-check.py"""
import collections, json, pathlib, re, sys
ROOT = pathlib.Path.cwd()
sys.path.insert(0, str(ROOT / "procedure"))
import ask  # noqa: E402

draft = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-3.json").read_text())
print("1. draft keys:", sorted(draft), "| exit:", draft.get("exit", {}).get("reason"))
d = {"slug": "x", "steps": {}}
for step in ["A1", "A2", "A3"]:  # A4 is not parsed here: its parse saves the exit
    ask.parse(step, draft["steps"][step], d)
    d["steps"][step] = draft["steps"][step]
    print("   ", step, "parses under ask.py as it stands")
print("   A4 verdict:", draft["steps"]["A4"]["verdict"], "| unseparated:", draft["steps"]["A4"]["unseparated"])

norm = lambda t: re.sub(r"\s+", " ", t)
print("2. quotes found verbatim in their source:")
for i in draft["steps"]["A2"]["inputs"]:
    if i.get("quote"):
        print("   ", i["name"], norm(i["quote"]) in norm(ask.source_text(i["source"])))
disp = draft["steps"]["A2"]["disposal"]
print("3. units:", len(disp), "| cited:", sum("input" in u for u in disp), "| does not bear:", sum("does_not_bear" in u for u in disp))
print("   units of the rows A1 names, by ask.py:", len(ask.units(draft["steps"]["A1"]["rows"])))
print("   A1 lands in:", draft["steps"]["A1"]["lands"])
print("   A1 values:", draft["steps"]["A1"]["components"][0]["values"])

readme = (ROOT / "procedure/README.md").read_text()
print("4. procedure/README.md states a restricted support:", "a restricted scope adds `restricted`, `lost`, `lost_mass`, `lost_thetas`" in readme)
chk = (ROOT / "procedure/check.py").read_text().splitlines()
print("   check.py lines reading a restricted support:", [n + 1 for n, l in enumerate(chk) if 'sup.get("restricted")' in l])
r38 = (ROOT / "docs/theory/38-hands-on-task-resolution.md").read_text()
print("   resolution 38 §6:", "In the cell procedure keep the passing cells" in r38)
dom = norm((ROOT / "content/euclid-book1/DOMAIN.md").read_text())
print("   Book I DOMAIN.md S4:", "step 4 records every one of them as `restricted`" in dom)
b1 = json.loads((ROOT / "content/euclid-book1/procedure/translation.json").read_text())
print("   Book I translation.json supports with 'restricted':",
      sum(1 for f in b1["families"].values() if (f.get("support") or {}).get("restricted")))

g4 = json.loads((ROOT / "content/grade4/procedure/translation.json").read_text())
c = collections.Counter(((f.get("support") or {}).get("method"), bool((f.get("support") or {}).get("restricted")))
                        for f in g4["families"].values())
print("5. grade 4 supports (method, restricted):", dict(c))
print("   grade 4 cell proofs:", sorted(p.name for p in (ROOT / "content/grade4/proofs").glob("*.md")))

dec = (ROOT / "docs/decisions.md").read_text()
print("6. decision 'Two independent reviewers': content keeps one:",
      "Content reviews keep one reviewer until content's detection is narrowed" in dec)
n56 = norm((ROOT / "docs/theory/56-correct-by-construction-resolution.md").read_text())
print("   note 56 §3(c):", "whether a cell's proof is valid" in n56 and "They stay with an independent reviewer." in n56)
note = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
print("   note 106 §8.5 rule 1 says two reviewers:", "read by two reviewers" in note)
