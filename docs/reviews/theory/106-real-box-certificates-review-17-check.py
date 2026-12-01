"""Reproduces the figures of theory review 17 of note 106 (round 9, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-17-check.py
It writes nothing: ask.py's save and stage are replaced in memory. Item 6 runs Book I's solver at
every declared parameter edge (about 1 minute on 4 cores); pass --quick to skip it.
"""
import importlib.util, json, multiprocessing as mp, pathlib, random, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D9 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-9.json").read_text())
D8 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-8.json").read_text())
ws = lambda s: re.sub(r"\s+", " ", s)
NOTE = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text())
S11 = NOTE.split("## 11. Round 9")[1]
BK = ROOT / "content/euclid-book1/procedure"
FILES = ("productions.py", "tools/solve.py", "tools/trace.py", "tools/translate.py")
SRC = {f: (BK / f).read_text() for f in FILES}
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = {s.splitlines()[0][3:]: ws(s) for s in re.split(r"\n(?=## )", DEC) if s.startswith("## ")}

print("1. ask.py on draft -9")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D9["steps"][k])), d); d["steps"][k] = D9["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:150])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D9["exit"]), "| steps equal:", saved["d"]["steps"] == D9["steps"])
print("   A1 keys changed from -8:", [k for k in D9["steps"]["A1"] if D9["steps"]["A1"][k] != D8["steps"]["A1"].get(k)])
R = {i["name"]: i for i in D9["steps"]["A2"]["inputs"]}; r8 = {i["name"]: i for i in D8["steps"]["A2"]["inputs"]}
print("   rows:", len(R), "| added:", sorted(set(R) - set(r8)), "| removed:", sorted(set(r8) - set(R)))
print("   changed:", sorted(n for n in set(R) & set(r8) if R[n] != r8[n]))
q = [i for i in R.values() if i.get("quote") and not i["source"].startswith("PENDING")]
print("   quoted sourced rows:", len(q), "| not found in source:", [i["name"] for i in q if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")])

print("2. The search components against A1's landing files")
comps = D9["steps"]["A2"]["search"]["components"]
lands = D9["steps"]["A1"]["lands"]
print("   A1 lands:", [l.split("/")[-1] for l in lands])
print("   a search component names tools/translate.py:", any("translate.py" in c for c in comps))
srcs = {i["source"] for i in R.values()}
disp = {x["unit"] for x in D9["steps"]["A2"].get("disposal", [])}
for h, t in SECS.items():
    if "translate.py" in t and ("euclid" in t.lower() or "Book I" in t):
        print("   ", "ROW " if h in srcs else ("DISPOSED " if any(h[:30] in u for u in disp) else "not entered:"), h[:110])

print("3. Row float_path against its source")
fp = R["float_path"]; print("   source:", fp["source"], "| kind:", fp["kind"])
chk = (ROOT / fp["source"]).read_text()
for cls, needle in [("the builtin sum, compensated since CPython 3.12", "compensated"), ("orders taken by float keys", "key="),
                    ("sign tests with no slack", "sign"), ("the least tolerance, 1e-15", "1e-15"),
                    ("complex arithmetic in snap_move", "complex("), ("the computed guard tolerance", "100 * sum(rounding_error"),
                    ("round(…, 9) in translate.places", "round(p[0], 9)")]:
    print(f"   {cls}: the source script tests it: {needle in chk}")
lits = {f: sorted(set(re.findall(r"\d(?:\.\d+)?e-\d+", t)), key=float) for f, t in SRC.items()}
print("   float literals on the path (least, greatest):", {f: (v[0], v[-1]) for f, v in lits.items()})
print("   builtin sum( in the four files:", {f: len(re.findall(r"(?<![\w.])sum\(", t)) for f, t in SRC.items()})

print("4. The box fix (row edge_fixed)")
h = next(h for h in SECS if "the box reads a stated bound with the stored figure's rounding error" in h)
print("   decision:", h[:90])
print("   it names the translate stage's certification as the finding's stage:",
      "the finding is the translate stage's certification of the parameter ranges" in SECS[h])
print("   §11.2 says '0 of 168 edges refuse':", "0 of 168 edges refuse" in S11,
      "| the measurement is refusals that pass without the rounding:", "refusals that pass without the rounding" in SECS[h])
print("   productions.py reads stated bounds with STORED and FLOAT:", "STORED = 2 ** 0.5 * 5e-10" in SRC["productions.py"])

print("5. Note 103 R3: defect and side fixes in two commits")
log = subprocess.run(["git", "log", "--format=%h %s", "-4", "--", "docs/theory/106-real-box-certificates-resolution.md"],
                     capture_output=True, text=True).stdout
print("  ", log.replace("\n", "\n   ").rstrip())
r3 = ws((ROOT / "docs/theory/103-defect-fix-method-resolution.md").read_text()) if (ROOT / "docs/theory/103-defect-fix-method-resolution.md").exists() else \
    ws(next(ROOT.glob("docs/theory/103-*.md")).read_text())
print("   R3 text present:", "commits fixes to defects on the question and fixes to side or citation items as two separate commits" in r3)
print("   review 15 E6 / review 16 E2 wording fixed in §11 ('Restriction of Θ' ends):", "“Restriction of Θ” ends" in S11 or "\"Restriction of Θ\" ends" in S11)

print("6. ask.py's A2 tests past the exit (the pending rows given a stand-in source in memory)")
a2 = json.loads(json.dumps(D9["steps"]["A2"]))
for i in a2["inputs"]:
    if i["source"].startswith("PENDING"):
        i.update(kind="parameter", value="stand-in", source="procedure/ask.py"); i.pop("quote", None)
msgs = []
ask.need = lambda c, m: c or msgs.append(m)
try:
    ask.parse("A2", a2, {"slug": "rerun", "steps": {"A1": D9["steps"]["A1"]}})
except SystemExit as e:
    msgs.append("exit: " + str(e)[:120])
for m in msgs:
    print("   -", m[:230])
print("   rule 12's text is in procedure/P.md:", "Certify the whole declared parameter set" in (ROOT / "procedure/P.md").read_text(),
      "| note 15 §7.18 is a pointer:", "Moved to [P 7.18]" in (ROOT / "docs/theory/15-skill-structure-formulation.md").read_text())

print("6b. Review 15 and 16 items, as stated in §11")
for s in ["The box and its coverage are the translate stage's certification",
          "So the split decision is a precondition of landing component 1",
          "`numeric_guard` is only its nearest precedent",
          "Round 9 gives the path and the classes, not counts",
          "an assumption no row sources"]:
    print(f"   {s[:70]!r}:", s in S11 or s in json.dumps(D9, ensure_ascii=False))

if "--quick" not in sys.argv:
    print("7. Every declared parameter edge, 40 draws each, with and without trace.pt's rounding")
    sys.path[:0] = [str(BK / "tools"), str(BK)]
    import sweep, solve  # noqa: E402

    def job(a):
        fid, k, end = a
        v = sweep.FAMS[fid]["params"][k]["range"][0 if end == "lo" else 1]
        orig, n, out, rnd = solve.pt, 0, 0, random.Random(f"{fid}{k}{end}")
        for _ in range(40):
            p = sweep.draw(fid, rnd); p[k] = v
            solve.pt = orig; x = sweep.run(fid, json.loads(json.dumps(p)))
            solve.pt = lambda name, X, Y: {"pt": name, "at": [X, Y]}; y = sweep.run(fid, json.loads(json.dumps(p)))
            solve.pt = orig
            n += x != "pass" and y == "pass"; out += x != "pass"
        return fid, k, end, n, out

    jobs = [(f, k, e) for f, fam in sweep.FAMS.items() for k, s in fam["params"].items()
            if "range" in s and not sweep.COORD.fullmatch(k) and s["range"][1] - s["range"][0] < 360 for e in ("lo", "hi")]
    with mp.Pool(4) as pool:
        res = pool.map(job, jobs)
    print(f"   {len(jobs)} edges; refused with the rounding, passed without:", [r for r in res if r[3]])
    print("   edges where some draw is not 'pass' with the rounding (any reason):", sum(1 for r in res if r[4]))
