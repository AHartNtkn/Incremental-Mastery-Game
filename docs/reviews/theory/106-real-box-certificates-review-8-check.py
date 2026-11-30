"""Reproduces the figures of theory review 8 of note 106 (round 4, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-8-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught.
"""
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-4.json").read_text())
NOTE = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
RULE = NOTE.split("### 8.5 Rule")[1].split("### 8.6")[0]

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
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit written equals the committed exit (date aside):", strip(saved["d"]["exit"]) == strip(DRAFT["exit"]))
print("   steps written equal the committed steps:", saved["d"]["steps"] == DRAFT["steps"])

print("2. Every quoted row lies in its source (ask.enclosing):")
rows = DRAFT["steps"]["A2"]["inputs"]
quoted = [i for i in rows if i.get("quote")]
bad = [i["name"] for i in quoted if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")]
print(f"   {len(quoted)} quoted rows, not found: {bad}")

print("3. Units of the three A1 rows, and their disposal:")
units = ask.units(DRAFT["steps"]["A1"]["rows"])
disp = {x["unit"]: x for x in DRAFT["steps"]["A2"]["disposal"]}
srcs = {i["source"] for i in rows}
cited = [u for u in units if u in srcs or "input" in disp.get(u, {})]
dnb = [u for u in units if "does_not_bear" in disp.get(u, {})]
print(f"   units {len(units)}, cited {len(cited)}, does not bear {len(dnb)}")
g4 = "content/grade4/DOMAIN.md#what-the-bank-will-store-s4-s5"
print("   grade 4 S4/S5 unit's reason:", disp[g4]["does_not_bear"])

print("4. Grade 4: supports by method, and how its cell families are certified:")
t = json.loads((ROOT / "content/grade4/procedure/translation.json").read_text())["families"]
c = {}
for f in t.values():
    s = f.get("support", {})
    key = (s.get("method"), "restricted" in s)
    c[key] = c.get(key, 0) + 1
print("   (method, restricted):", sorted(c.items(), key=str))
cert = (ROOT / "content/grade4/procedure/tools/certify.py").read_text().split("\n")
print("   certify.py lines 20-21:", cert[19].strip(), "|", cert[20].strip())
am = (ROOT / "content/grade4/proofs/add_multi.md").read_text()
print("   add_multi's Θ is finite (digit counts 3 to 6):", "from 3 to 6" in am)
n56 = ask.source_text("docs/theory/56-correct-by-construction-resolution.md#3-what-stays-a-check-and-why")
print("   note 56 §3(c) keeps a cell's proof as judgment, with prove.py's replays:",
      "whether a cell's proof is valid" in n56 and "grade 4 `prove.py`" in n56)
a4 = DRAFT["steps"]["A4"]["derivation"]
print("   A4's compute assumption:", "No input row bounds the build's compute" in a4,
      "| real closed fields:", "real closed fields is decidable" in a4)

print("5. Rule 12's restriction clause and row conditioning's paragraph against §8.5 rule 2:")
r12 = next(i for i in rows if i["name"] == "rule12")
r12t = ask.enclosing(r12["source"], r12["quote"])
print("   rule 12 says 'recompute rule 4's checks on the retained domain':",
      "recompute rule 4's checks on the retained domain" in re.sub(r"\s+", " ", r12t))
cond = next(i for i in rows if i["name"] == "conditioning")
ct = ask.enclosing(cond["source"], cond["quote"])
print("   row conditioning's paragraph: 'An anchor may disappear':", "An anchor may disappear" in ct,
      "| 'last separator is lost':", "last separator is lost" in ct)
r2 = RULE.split("2. **Failing cells.**")[1].split("3. **")[0]
print("   §8.5 rule 2 names rule 4 or a recompute:", "rule 4" in r2 or "recompute" in r2)
print("   §8.5 rule 2 says what a failing cell is (decided failing vs undecided):",
      any(w in r2 for w in ["undecided", "decided fail", "P(θ)"]))
print("   rule 12's limit sentence (incomplete search: not certified):",
      "the family is not certified" in re.sub(r"\s+", " ", r12t))
print("   A4: under the box reading 'So the twins tie':", "So the twins tie" in a4)

print("6. What the second method of §8.5 rule 1 decides, against what the code tests:")
prod = (ROOT / "content/euclid-book1/procedure/productions.py").read_text()
print("   EPS =", re.search(r"^EPS = (.*)$", prod, re.M).group(1),
      "| comparisons with a 1e-9 tolerance:", len(re.findall(r"1e-9", prod)))
r1 = RULE.split("1. **O13R.**")[1].split("2. **")[0]
print("   rule 1 decides the replay's remainder 'by exact algebra over the reals':", "exact algebra over the reals" in r1,
      "| names rounding or a float error bound:", any(w in r1 for w in ["round", "float", "error bound", "tolerance"]))
r3 = RULE.split("3. **First build step.**")[1].split("4. **")[0]
print("   first build step changes the productions only for 'how each point is made':", "how each point is made" in r3,
      "| names tolerance tests of identities:", any(w in r3 for w in ["identit", "tolerance", "symmetry"]))
