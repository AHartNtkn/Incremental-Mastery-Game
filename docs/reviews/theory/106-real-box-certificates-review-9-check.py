"""Reproduces the figures of theory review 9 of note 106 (round 5, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-9-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught.
"""
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-5.json").read_text())
NOTE = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
S9 = NOTE.split("## 9. Round 5")[1]
flat = lambda s: re.sub(r"\s+", " ", s or "")

spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ask)
saved = {}
ask.save = lambda slug, d: saved.update(d=json.loads(json.dumps(d)))
ask.stage = lambda *a, **k: None

print("1. The draft's A1-A2 through ask.py on main:")
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(DRAFT["steps"][k])), d)
        d["steps"][k] = DRAFT["steps"][k]
        print(f"   {k}: parses")
    except SystemExit as e:
        print(f"   {k}: {str(e).splitlines()[0][:160]}")
        break
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit written equals the committed exit (date aside):", strip(saved["d"]["exit"]) == strip(DRAFT["exit"]))
print("   steps written equal the committed steps:", saved["d"]["steps"] == DRAFT["steps"])
rows = DRAFT["steps"]["A2"]["inputs"]
pend = [i["name"] for i in rows if i["source"].startswith("PENDING")]
print("   rows whose source is PENDING:", pend)

print("2. Quoted rows with a source lie in it (ask.enclosing):")
quoted = [i for i in rows if i.get("quote") and not i["source"].startswith("PENDING")]
bad = [i["name"] for i in quoted if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")]
print(f"   {len(quoted)} quoted rows, not found: {bad}")

print("3. Units of the three A1 rows, and their disposal:")
units = ask.units(DRAFT["steps"]["A1"]["rows"])
disp = {x["unit"]: x for x in DRAFT["steps"]["A2"]["disposal"]}
cited = [u for u in units if "input" in disp.get(u, {})]
dnb = [u for u in units if "does_not_bear" in disp.get(u, {})]
print(f"   units {len(units)}, cited {len(cited)}, does not bear {len(dnb)}")

print("4. Rule 11 ranks a covering realization before a release (unit of row rule12):")
r12 = next(i for i in rows if i["name"] == "rule12")
sec = flat(ask.source_text(r12["source"]))
print("   rule 11 'Feasibility first' lists 'parameter coverage (rule 12)':",
      "Feasibility first" in sec and "parameter coverage (rule 12)" in sec)
print("   rule 12: 'Θ′ is a different declared scope':", "Θ′ is a different declared scope" in sec)
res = flat(ask.enclosing(next(i for i in rows if i["name"] == "restriction")["source"], "If Θ is mandatory"))
print("   §6: 'Record it and seek another realization. A release on Θ′ is a different declared scope.':",
      "Record it and seek another realization. A release on Θ′ is a different declared scope." in res)
s39 = flat(ask.enclosing(next(i for i in rows if i["name"] == "scope_first")["source"], "A scope is a decision"))
print("   note 39: 'made before P runs':", "made before P runs" in s39)
print("   row release_scope says 'rank neither':", "rank neither" in next(i for i in rows if i["name"] == "release_scope")["source"])
print("   §9 cites rule 11:", "rule 11" in S9)

print("5. §9.3's order for release_scope, and what makes the measurement:")
sq = S9.split("### 9.3")[1]
print("   'taken up when a certificate first finds a failing cell':", "taken up when a certificate first finds a failing cell" in flat(sq))
c2 = [c for c in DRAFT["steps"]["A1"]["components"] if c["name"] == "failing cells"]
print("   A1 still holds component 'failing cells':", bool(c2))
print("   O0 (what runs meanwhile) makes no certificate:", next(o for o in DRAFT["steps"]["A1"]["options"] if o["label"] == "O0")["setting"]["certificate form"])
print("   §9 defines a failing cell (refuted vs undecided):", any(w in S9 for w in ("refuted", "undecided")))

print("6. A1's exclusions rest on the reading row proof_reach leaves open:")
c1 = next(c for c in DRAFT["steps"]["A1"]["components"] if c["name"] == "certificate form")
print("   excluded values sourced to CLAUDE.md:", [x["value"] for x in c1["excluded"] if x["source"] == "CLAUDE.md"])
pr = next(i for i in rows if i["name"] == "proof_reach")["quote"]
print("   proof_reach's second reading: 'no function the build runs decides':", "no function the build runs decides" in pr)
print("   §9 says the exclusions wait on proof_reach:", "exclu" in sq)

print("7. The recorded search and a decision on rounding error in Book I:")
srch = DRAFT["steps"]["A2"]["search"]
print("   landing files:", len(DRAFT["steps"]["A1"]["lands"]), "| searched components:", len(srch["components"]))
print("   productions.py among searched components:", any("productions" in c for c in srch["components"]))
dec = (ROOT / "docs/decisions.md").read_text()
print("   decision 'Book I's step builder and menu search after trace review 4' holds",
      "'The numeric guard allows exactly the rounding error':",
      "## 2026-11-26: Book I's step builder and menu search after trace review 4" in dec
      and "*The numeric guard allows exactly the rounding error*" in dec)
print("   decision 'Reproduce the first-cap probability bounds' uses outward rounding:",
      "Outward rounding on both calculations certifies" in dec)
fb = next(i for i in rows if i["name"] == "float_bound")["source"]
print("   row float_bound's source:", fb)

print("8. Note 111 'What runs' and §9.3:")
n111 = (ROOT / "docs/theory/111-a4-comparison-exits-resolution.md").read_text()
print("   note 111: 'naming S as dominated or naming the constraint row it fails':",
      "naming S as dominated or naming the constraint row it fails" in n111)
print("   §9.3 says whether O0 is dominated or fails a row:", "dominat" in sq or "fails" in sq)

print("9. Carried editorial items from review 8:")
g4 = "content/grade4/DOMAIN.md#what-the-bank-will-store-s4-s5"
print("   grade 4 S4/S5 reason:", disp[g4]["does_not_bear"])
print("   row grade4_precedent's source:", next(i for i in rows if i["name"] == "grade4_precedent")["source"])
t = json.loads((ROOT / "content/grade4/procedure/translation.json").read_text())["families"]
c = {}
for f in t.values():
    s = f.get("support", {})
    key = (s.get("method"), "restricted" in s)
    c[key] = c.get(key, 0) + 1
print("   grade 4 supports (method, restricted):", sorted(c.items(), key=str))
