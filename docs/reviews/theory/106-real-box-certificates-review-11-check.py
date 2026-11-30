"""Reproduces the figures of theory review 11 of note 106 (round 6, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-11-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught.
"""
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-6.json").read_text())
D5 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-5.json").read_text())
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
        print(f"   {k}: {str(e).splitlines()[0][:200]}")
        break
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit written equals the committed exit (date aside):", strip(saved["d"]["exit"]) == strip(DRAFT["exit"]))
print("   steps written equal the committed steps:", saved["d"]["steps"] == DRAFT["steps"])
rows = DRAFT["steps"]["A2"]["inputs"]
R = {i["name"]: i for i in rows}
print("   rows whose source is PENDING:", [i["name"] for i in rows if i["source"].startswith("PENDING")])

print("2. Against round 5's draft:")
r5 = {i["name"]: i for i in D5["steps"]["A2"]["inputs"]}
print("   rows added:", sorted(set(R) - set(r5)), "| removed:", sorted(set(r5) - set(R)))
print("   rows changed:", sorted(n for n in set(R) & set(r5) if R[n] != r5[n]))
print("   A1 components:", [c["name"] for c in DRAFT["steps"]["A1"]["components"]],
      "| options:", [o["label"] for o in DRAFT["steps"]["A1"]["options"]])

print("3. Quoted rows with a source lie in it (ask.enclosing):")
quoted = [i for i in rows if i.get("quote") and not i["source"].startswith("PENDING")]
bad = [i["name"] for i in quoted if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")]
print(f"   {len(quoted)} quoted rows, not found: {bad}")
units = ask.units(DRAFT["steps"]["A1"]["rows"])
disp = {x["unit"]: x for x in DRAFT["steps"]["A2"]["disposal"]}
print(f"   units {len(units)}, cited {sum('input' in disp.get(u, {}) for u in units)},"
      f" does not bear {sum('does_not_bear' in disp.get(u, {}) for u in units)}")

print("4. Rule 12's text against §9.3 item 3 ('refuted ... stays outstanding, as rule 12 says now'):")
sec = flat(ask.source_text(R["rule12"]["source"]))
r12 = sec[sec.index("12. **Certify the whole"):sec.index("13. **The presentation")]
print("   rule 12 sends to outstanding: 'the uncovered cell or unproved implication':",
      "reports the uncovered cell or unproved implication as an outstanding obligation" in r12)
print("   rule 12 names a refuted/failing cell:", any(w in r12 for w in ("refut", "fail")))
print("   rule 11 lists 'parameter coverage (rule 12)' under 'Feasibility first':",
      "Feasibility first" in sec and "parameter coverage (rule 12)" in sec)
print("   §9.3 says refuted cells stay outstanding 'as rule 12 says now':",
      "undecided or refuted cell stays outstanding, as rule 12 says now" in flat(S9))
cs = (ROOT / "procedure/construct.py").read_text()
sel = cs[cs.index("def select("):]
sel = sel[:sel.index("\ndef ", 1)]
print("   construct.select reads parameter coverage:", any(w in sel for w in ("coverage", "support", "cell")))

print("5. float_bound's scope ('bears on exact algebra only') and the code's library calls:")
prod = (ROOT / "content/euclid-book1/procedure/productions.py").read_text()
calls = re.findall(r"math\.(sin|cos|tan|asin|acos|atan2|atan|hypot)\(", prod)
print("   libm calls in productions.py:", {c: calls.count(c) for c in sorted(set(calls))})
chk2 = (ROOT / "docs/reviews/theory/106-real-box-certificates-review-2-check.py").read_text()
print("   review 2's interval replay widens libm results by one nextafter:",
      "mk(dn(math.acos(hi)), up(math.acos(lo))" in chk2)
txt = " ".join(i.get("quote", "") + " " + i.get("value", "") + " " + i["source"] for i in rows)
print("   any row states libm's error bound or correct rounding:",
      any(w in txt for w in ("ulp", "correctly rounded", "libm", "IEEE")))
print("   row float_bound says 'bears on exact algebra only':", "bears on exact algebra only" in R["float_bound"]["quote"])
print("   §9.3: 'needed only if the option taken uses exact algebra':",
      "needed only if the option taken uses exact algebra" in flat(S9))
print("   §9.3: 'Whether O1 is strictly above it turns on `float_bound`':",
      "Whether O1 is strictly above it turns on `float_bound`" in flat(S9))
print("   A1's O1 sets:", next(o for o in DRAFT["steps"]["A1"]["options"] if o["label"] == "O1")["setting"])

print("6. proof_reach's quotes: rule 12 'whole' and what the ellipsis drops:")
cl = (ROOT / "CLAUDE.md").read_text()
cr = flat(cl[cl.index("12. **Construct, don't check**"):cl.index("13. **Tools are")])
print("   CLAUDE.md rule 12 lists 'a certificate's parameter set' among values computed, never typed:",
      "a certificate's parameter set" in cr)
print("   §9.2 proof_reach mentions it:", "parameter set" in flat(S9.split("**`proof_reach`")[1].split("**`float_bound`")[0]))
n56 = (ROOT / "docs/theory/56-correct-by-construction-resolution.md").read_text()
print("   note 56 §1 lists 'the parameter set a certificate covers' as derived:",
      "the parameter set a certificate covers" in flat(n56))
print("   note 56 P20 'Each cell has a proof file' is Kept:", "| P20 | Each cell has a proof file" in n56 and "**Kept**: presence checked" in n56)
print("   row proof_reach names rows:", re.findall(r"\(([^)]*)\) do not fix", R["proof_reach"]["quote"]))
print("   grade 4 certificates decision quoted in §9.2 proof_reach:",
      "Grade 4 certificates" in S9.split("**`proof_reach`")[1].split("**`float_bound`")[0])

print("7. §9.1 wording on reading (F):")
print("   'Under reading (F) at least the first and third would stand':",
      "Under reading (F) at least the first and third would stand" in flat(S9))

print("8. Search: landing files and terms:")
srch = DRAFT["steps"]["A2"]["search"]
print("   lands:", len(DRAFT["steps"]["A1"]["lands"]), "| components searched:", len(srch["components"]),
      "| productions.py, TRANSLATE.md among them:",
      any("productions" in c for c in srch["components"]), any("TRANSLATE" in c for c in srch["components"]))
dec = (ROOT / "docs/decisions.md").read_text()
heads = re.findall(r"^## (.*)$", dec, re.M)
body = re.split(r"^## .*$", dec, flags=re.M)[1:]
hits = [h for h, b in zip(heads, body) if re.search(r"rounding error|Outward rounding|tolerance", b)]
cited = {i["source"] for i in rows}
print("   decisions.md entries hitting 'rounding error|Outward rounding|tolerance':")
for h in hits:
    print("    ", h[:100], "| a row:", h in cited)
