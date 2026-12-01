"""Reproduces the figures of theory review 16 of note 106 (round 8, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-16-check.py
It writes nothing: ask.py's save and stage are replaced in memory. Item 6 runs Book I's solver at
every declared parameter edge (about 1 minute on 4 cores); pass --quick to skip it.
"""
import importlib.util, json, multiprocessing as mp, pathlib, random, re, sys

ROOT = pathlib.Path.cwd()
D8 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-8.json").read_text())
D7 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-7.json").read_text())
ws = lambda s: re.sub(r"\s+", " ", s)
NOTE = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text())
S10 = NOTE.split("## 10. Rounds 7 and 8")[1]
BK = ROOT / "content/euclid-book1/procedure"
SRC = {f: (BK / f).read_text() for f in ("productions.py", "tools/solve.py", "tools/trace.py", "tools/translate.py")}
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = {s.splitlines()[0][3:]: ws(s) for s in re.split(r"\n(?=## )", DEC)}

print("1. ask.py on draft -8")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D8["steps"][k])), d); d["steps"][k] = D8["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:150])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D8["exit"]), "| steps equal:", saved["d"]["steps"] == D8["steps"],
      "| A1 unchanged from -7:", D8["steps"]["A1"] == D7["steps"]["A1"])
R = {i["name"]: i for i in D8["steps"]["A2"]["inputs"]}; r7 = {i["name"]: i for i in D7["steps"]["A2"]["inputs"]}
print("   rows:", len(R), "| added:", sorted(set(R) - set(r7)), "| removed:", sorted(set(r7) - set(R)))
print("   changed:", sorted(n for n in set(R) & set(r7) if R[n] != r7[n]))
q = [i for i in R.values() if i.get("quote") and not i["source"].startswith("PENDING")]
print("   quoted sourced rows:", len(q), "| not found in source:", [i["name"] for i in q if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")])

print("2. Library calls on the path, against row libm")
for f, t in SRC.items():
    calls = {c: n for c in ("hypot", "atan2", "asin", "acos", "sin", "cos", "tan", "sqrt", "dist", "degrees", "radians", "pi")
             if (n := len(re.findall(rf"math\.{c}\b", t)))}
    print(f"   {f}: {calls}")
print("   row libm names degrees, radians or pi:", any(w in R["libm"]["value"] for w in ("degrees", "radians", " pi")),
      "| names translate.py:", "translate" in R["libm"]["value"])
print("   snap_move does complex arithmetic (complex abs, product, quotient):", "z = [complex(*before[k]) for k in ks]" in SRC["productions.py"])
print("   row libm or §10.2 names complex arithmetic:", "complex" in R["libm"]["value"] or "complex" in S10)
print("   round(x, 12) of constructed points: trace.py", SRC["tools/trace.py"].count("round(at[0], 12)"),
      "| solve.py", SRC["tools/solve.py"].count("round(x, 12)"), "| §10.2 names a 12-place rounding:", "12" in S10.split("*Library calls")[0].split("*The certified object*")[1])
print("   row libm's source:", R["libm"]["source"], "| that file mentions ulp or 3.13:",
      any(w in SRC["productions.py"] for w in ("ulp", "3.13")))
pins = [p for p in ROOT.glob("procedure/*.sh")] + [ROOT / "README.md", ROOT / "CLAUDE.md"]
print("   an interpreter version pinned in env-setup, README or CLAUDE.md:",
      any(re.search(r"[Pp]ython ?3\.1\d", p.read_text()) for p in pins if p.exists()))

print("3. Tolerance lines (a literal 1e-N or EPS, not a definition or comment)")
for f, t in SRC.items():
    lines = [l for l in t.splitlines() if re.search(r"\d e-\d+|\bEPS\b".replace(" ", ""), l)
             and not l.strip().startswith("#") and not re.match(r"^(EPS|E) = ", l)]
    print(f"   {f}: {len(lines)}")
print("   §10.2 says 34 / 13 / 4, 51 in all, and lands float_bound in 'productions.py and the solvers':",
      "34 in `productions.py`, 13 in `solve.py` and 4 in `trace.py`" in S10, "lands in `productions.py` and the solvers" in NOTE)
tr = SRC["tools/translate.py"]
print("   translate.py: places deduplicated by round(.., 9):", "k = (round(p[0], 9), round(p[1], 9))" in tr,
      "| 'gives' compares points at 1e-6:", "abs(x - y) < 1e-6 for x, y in zip(r[\"at\"], result[\"at\"])" in tr,
      "| place counts truncated by int():", "n = int(reach / step)" in tr)
print("   round 3 of this note: 'bound the evidence counts m and a over rotation':",
      "has to bound the evidence counts m and a over rotation" in NOTE)
n91 = ws((ROOT / "docs/theory/91-free-commits-carry-no-evidence-resolution.md").read_text())
print("   note 91 §5 rule 5 'Freeness is certified over Θ by the record stage':",
      "Freeness is certified over Θ by the record stage, not only at the bank's instance" in n91,
      "| cited by the draft:", "91" in json.dumps(D8))

print("4. A2 search: the new component 'construct.py select'")
srcs = {i["source"] for i in R.values()}; terms = D8["steps"]["A2"]["search"]["terms"]
for h, t in SECS.items():
    if ("construct.py" in t or "construct.select" in t) and re.search(r"\bselect", t):
        print("   ", "ROW " if h in srcs else "not entered:", h[:100], [x for x in terms if x in t])
print("   'margin' on productions.py, every hit a row:",
      all(h in srcs for h, t in SECS.items() if "margin" in t and "productions" in t))

print("5. The home of a box finding")
tr14 = next(t for h, t in SECS.items() if "trace review 14's box findings" in h)
print("   trace review 14's decision hands box findings to translate's certification:",
      "Trace review 14's findings concern the box and its grids, which the decision 'A review answers its declared question; other findings are handed on to their stage' hands on to the translate stage's certification of the parameter ranges" in tr14)
print("   that decision is row sweep_input's source:", R["sweep_input"]["source"][:80])
print("   §10.2 sends the edge defect to 'Book I's trace stage (book1-tools)':", "Its home is Book I's trace stage (book1-tools)" in S10)
print("   row numeric_guard is the tolerance of a fact's check (trace.numeric), the box's bound slack is productions' 1e-9:",
      "tol = 1e-6 + 100 * sum(rounding_error(m, t)" in SRC["tools/trace.py"], "v_ >= lo - 1e-9" in SRC["productions.py"])
s6 = ws((ROOT / "docs/theory/38-hands-on-task-resolution.md").read_text())
print("   §6's P(θ) includes 'geometric bounds' and 'complete replay at θ':",
      "geometric bounds, rounding/readability, one-drag limits, evidence, valid layout and complete replay at θ" in s6)
print("   §10.1 settles: a realization-independent refutation 'is a defect in those inputs. It is fixed at their stage':",
      "It is a defect in those inputs. It is fixed at their stage" in S10)
sw = json.loads((BK / "sweep.json").read_text())["totals"]
print("   sweep: draws of declared ranges the box leaves out:", sw["sweep out"], "of", sw["sweep draws"])

if "--quick" not in sys.argv:
    print("6. Every declared parameter edge, 40 draws each, with and without trace.pt's rounding")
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
