"""Reproduces the figures of theory review 12 of note 106 (round 6, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-12-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught.
"""
import importlib.util, json, pathlib, re
ROOT = pathlib.Path.cwd()
D6 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-6.json").read_text())
D5 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-5.json").read_text())
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
ws = lambda s: re.sub(r"\s+", " ", s)

print("1. ask.py on draft -6")
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D6["steps"][k])), d); d["steps"][k] = D6["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:200])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D6["exit"]), "| steps equal:", saved["d"]["steps"] == D6["steps"])

print("2. against round 5")
print("   A1 keys changed:", sorted(k for k in D6["steps"]["A1"] if D6["steps"]["A1"][k] != D5["steps"]["A1"].get(k)))
print("   components now:", [c["name"] for c in D6["steps"]["A1"]["components"]], "| options:", [o["label"] for o in D6["steps"]["A1"]["options"]])
print("   excluded, sourced to CLAUDE.md:", [x["value"] for x in D6["steps"]["A1"]["components"][0]["excluded"] if x["source"] == "CLAUDE.md"])
r5 = {i["name"]: i for i in D5["steps"]["A2"]["inputs"]}; r6 = {i["name"]: i for i in D6["steps"]["A2"]["inputs"]}
print("   rows added:", sorted(set(r6) - set(r5)), "(", len(set(r6) - set(r5)), ") removed:", sorted(set(r5) - set(r6)))
q = [i for i in r6.values() if i.get("quote") and not i["source"].startswith("PENDING")]
print("   quoted sourced rows:", len(q), "not found:", [i["name"] for i in q if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")])
print("   pending:", [n for n, i in r6.items() if i["source"].startswith("PENDING")])

print("3. proof_reach's texts")
pr = r6["proof_reach"]["quote"]
lst = re.search(r"rows quoted \(([^)]*)\)", pr).group(1)
print("   rows proof_reach lists:", lst, "| includes row obligations:", "obligations" in lst)
print("   row obligations:", r6["obligations"]["quote"])
n106 = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text())
s92 = n106.split("### 9.2")[1].split("### 9.3")[0]
print("   §9.2 quotes §6's 'decidable language or ... proof':", "decidable language" in s92)
g4t = ws((ROOT / "content/grade4/TRANSLATE.md").read_text())
m = re.search(r"\*\*By proof\.\*\* A support too large to enumerate is certified by a written proof over finitely many cells", g4t)
print("   grade 4 TRANSLATE.md 'By proof' paragraph:", bool(m), "| its 2,000,000 bound:", "more than 2,000,000 choice paths" in g4t)
print("   note 106 §9 cites grade 4 TRANSLATE.md:", "grade4/TRANSLATE" in n106.split("## 9.")[1] or "grade 4's TRANSLATE" in n106.split("## 9.")[1])
print("   §9.1 sentence:", re.search(r"Under reading \(F\)[^.]*\.", n106).group(0))
print("   §9.2 count sentence:", re.search(r"and (\w+) rows round 6 adds", n106).group(0))

print("4. A2 search hits for the components and terms the draft records, not entered")
dec = (ROOT / "docs/decisions.md").read_text()
secs = {s.splitlines()[0][3:]: ws(s) for s in re.split(r"\n(?=## )", dec)}
srcs = json.dumps([i["source"] for i in r6.values()], ensure_ascii=False)
want = {
    "2026-11-26: Book I's step builder after trace review 6": "one tolerance and one function",
    "2026-11-26. Book I: trace review 11 applied": "the check's tolerance is the coordinates' precision",
    "2026-11-30. Book I record stage: tools/record.py writes translation.json, with supports outstanding until cell proofs exist": "until its cell proofs over the real ranges exist",
    "2026-11-26. Book I: trace review 14's box findings applied as input to translate's certification": "as the input to the translate stage's certification of the parameter ranges",
}
for h, phrase in want.items():
    t = secs.get(h, "")
    comp = [c for c in ["productions", "record.py", "TRANSLATE", "families.json", "translate stage"] if c in t]
    terms = [w for w in D6["steps"]["A2"]["search"]["terms"] if w in t]
    print("   ", h[:70], "| present:", phrase in t, "| components:", comp, "| terms:", terms, "| a row's source:", h in srcs)
prod = ws((ROOT / "content/euclid-book1/procedure/productions.py").read_text())
print("   productions.py docstring cites note 61 F4's snap:", "snaps to every other exact relation it comes within the margin of (notes 60 E1, 61 F4)" in prod)
n61 = ws((ROOT / "docs/theory/61-reading-and-proving-coincidences-resolution.md").read_text())
print("   note 61 F4 'A figure snaps to an exact relation it fails by less than the domain's angle margin':", "A figure snaps to an exact relation it fails by less than the domain's angle margin" in n61)
print("   note 106 §9 mentions note 61:", "note 61" in n106.split("## 9.")[1])
