"""Reproduces the figures of theory review 18 of note 106 (round 9, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-18-check.py
It writes nothing: ask.py's save and stage are replaced in memory. Item 6 runs Book I's solver at
every declared parameter edge (about 1 minute on 4 cores); pass --quick to skip it.
"""
import importlib.util, json, multiprocessing as mp, pathlib, random, re, sys

ROOT = pathlib.Path.cwd()
D9 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-9.json").read_text())
D8 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-8.json").read_text())
ws = lambda s: re.sub(r"\s+", " ", s)
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = {s.splitlines()[0][3:]: ws(s) for s in re.split(r"\n(?=## )", DEC) if s.startswith("## 2")}
BK = ROOT / "content/euclid-book1/procedure"


def load_ask():
    spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
    ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
    ask.save = lambda *a, **k: None; ask.stage = lambda *a, **k: None
    return ask


ask = load_ask()
R = {i["name"]: i for i in D9["steps"]["A2"]["inputs"]}
R8 = {i["name"]: i for i in D8["steps"]["A2"]["inputs"]}

print("1. ask.py on draft -9, as committed")
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d)))
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D9["steps"][k])), d); d["steps"][k] = D9["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:110])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal (date aside):", strip(saved["d"]["exit"]) == strip(D9["exit"]), "| steps equal:", saved["d"]["steps"] == D9["steps"])
print("   A1 changed from -8:", [k for k in D9["steps"]["A1"] if D9["steps"]["A1"][k] != D8["steps"]["A1"].get(k)])
print("   rows:", len(R), "| added:", sorted(set(R) - set(R8)), "| removed:", sorted(set(R8) - set(R)))
print("   changed:", sorted(n for n in set(R) & set(R8) if R[n] != R8[n]))

print("2. A2's remaining checks, run past the exit (the two PENDING rows given a resolving stand-in)")
d = {"slug": "x", "steps": {}}
ask.parse("A1", json.loads(json.dumps(D9["steps"]["A1"])), d); d["steps"]["A1"] = D9["steps"]["A1"]
a2 = json.loads(json.dumps(D9["steps"]["A2"]))
for i in a2["inputs"]:
    if i["source"].startswith("PENDING"):
        i.update(source="procedure/ask.py", kind="model", value="stand-in"); i.pop("quote", None)
errs = []; orig = ask.need
ask.need = lambda c, m: None if c else errs.append(m)
try:
    ask.parse("A2", a2, d)
except SystemExit as e:
    errs.append("EXIT " + str(e)[:200])
ask.need = orig
for e in errs:
    print("   refused:", e[:230])
print("   note 15's §7.18 and §7.2 sections hold only a pointer to procedure/P.md:",
      all("Moved to [P 7." in (ask.source_text(R[n]["source"]) or "") for n in ("rule12", "domain_D", "feasibility_first")))
P = ws((ROOT / "procedure/P.md").read_text())
print("   the three quotes lie in procedure/P.md:", all(ws(R[n]["quote"]) in P for n in ("rule12", "domain_D", "feasibility_first")))

print("3. Row float_path against its source")
src = (ROOT / R["float_path"]["source"]).read_text()
for claim, probe in [("compensated sum", "3.12"), ("orders by float keys", "min("), ("sign tests", "sign"),
                     ("1e-15 tolerance", "1e-15")]:
    print(f"   {claim}: in the row {probe.strip('(') in R['float_path']['value'] or claim.split()[0] in R['float_path']['value']}"
          f" | computed or named by {R['float_path']['source'].split('/')[-1]}: {probe in src}")
print("   row code's source:", R["code"]["source"], "| its value names solve.py, trace.py, translate.py:",
      all(f in R["code"]["value"] for f in ("solve.py", "trace.py", "translate.py")))

print("4. A2 search: A1 now lands in tools/translate.py")
comps = D9["steps"]["A2"]["search"]["components"]
print("   translate.py in A1 lands:", any("translate.py" in x for x in D9["steps"]["A1"]["lands"]),
      "| in the search components:", any("translate.py" in c for c in comps),
      "| search unchanged from -8:", D9["steps"]["A2"]["search"] == D8["steps"]["A2"]["search"])
srcs = {i["source"] for i in R.values()}
terms = D9["steps"]["A2"]["search"]["terms"]
for h, t in SECS.items():
    if "translate.py" in t and ("euclid-book1" in t or "Book I" in t):
        print("   ", "ROW " if h in srcs else "not entered:", h[:100], [x for x in terms if x in t][:4])
fr = SECS[next(h for h in SECS if h.startswith("2026-11-29. Book I types stage: tool review 2"))]
print("   tool review 2's entry: the frame is the box of the visible points, PAD 0.25; place-on only inside it:",
      "widened on each side by a quarter of its larger extent (PAD = 0.25 in tools/translate.py)" in fr)

print("5. Interpreter and library: nothing the setup reads pins them")
pins = [ROOT / "procedure/env-setup.sh", ROOT / "README.md", ROOT / "CLAUDE.md"]
print("   a Python version named:", any(re.search(r"[Pp]ython ?3\.\d+", p.read_text()) for p in pins))
print("   §10 bannered superseded, and §11 points to §10.2 for proof_reach's texts and 'What runs':",
      "> **Superseded by §11 (round 9).**" in (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text(),
      "quoted in §10.2" in ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()))

if "--quick" not in sys.argv:
    print("6. Every declared parameter edge, 40 draws each, with and without trace.pt's rounding (review 16 item 6)")
    sys.path[:0] = [str(BK / "tools"), str(BK)]
    import sweep, solve  # noqa: E402

    def job(a):
        fid, k, end = a
        v = sweep.FAMS[fid]["params"][k]["range"][0 if end == "lo" else 1]
        orig, n, rnd = solve.pt, 0, random.Random(f"{fid}{k}{end}")
        for _ in range(40):
            p = sweep.draw(fid, rnd); p[k] = v
            solve.pt = orig; x = sweep.run(fid, json.loads(json.dumps(p)))
            solve.pt = lambda name, X, Y: {"pt": name, "at": [X, Y]}; y = sweep.run(fid, json.loads(json.dumps(p)))
            solve.pt = orig
            n += x != "pass" and y == "pass"
        return fid, k, end, n

    jobs = [(f, k, e) for f, fam in sweep.FAMS.items() for k, s in fam["params"].items()
            if "range" in s and not sweep.COORD.fullmatch(k) and s["range"][1] - s["range"][0] < 360 for e in ("lo", "hi")]
    with mp.Pool(4) as pool:
        hits = [r for r in pool.map(job, jobs) if r[3]]
    print(f"   {len(jobs)} edges; refused with the rounding, passed without:", hits)
