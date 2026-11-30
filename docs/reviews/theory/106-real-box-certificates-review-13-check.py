"""Reproduces the figures of theory review 13 of note 106 (round 7, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-13-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught. Item 6
runs Book I's solver and box (tools/sweep.py's run) on 400 draws, with and without the solvers'
9-place rounding of coordinates, in memory.
"""
import importlib.util
import json
import pathlib
import random
import re
import sys

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-7.json").read_text())
D6 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-6.json").read_text())
NOTE = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
S10 = NOTE.split("## 10. Round 7")[1]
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
        print(f"   {k}: {str(e).splitlines()[0][:120]}")
        break
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit written equals the committed exit (date aside):", strip(saved["d"]["exit"]) == strip(DRAFT["exit"]))
print("   steps written equal the committed steps:", saved["d"]["steps"] == DRAFT["steps"])
rows = DRAFT["steps"]["A2"]["inputs"]
R = {i["name"]: i for i in rows}
print(f"   {len(rows)} rows; PENDING:", [i["name"] for i in rows if i["source"].startswith("PENDING")])
quoted = [i for i in rows if i.get("quote") and not i["source"].startswith("PENDING")]
bad = [i["name"] for i in quoted if i["quote"] not in (ask.enclosing(i["source"], i["quote"]) or "")]
print(f"   {len(quoted)} quoted sourced rows, not found in their source: {bad}")

print("2. Against round 6's draft:")
r6 = {i["name"]: i for i in D6["steps"]["A2"]["inputs"]}
print("   added:", len(set(R) - set(r6)), sorted(set(R) - set(r6)))
print("   removed:", sorted(set(r6) - set(R)), "| changed:", sorted(n for n in set(R) & set(r6) if R[n] != r6[n]))
print("   A1:", [c["name"] for c in DRAFT["steps"]["A1"]["components"]], [o["label"] for o in DRAFT["steps"]["A1"]["options"]])

print("3. Library calls (row libm) in the productions and in the solvers that make the figure:")
prod = (ROOT / "content/euclid-book1/procedure/productions.py").read_text()
solv = (ROOT / "content/euclid-book1/procedure/tools/solve.py").read_text()
fn = r"math\.(sin|cos|tan|asin|acos|atan2|atan|hypot|exp|log)\("
for name, src in (("productions.py", prod), ("tools/solve.py", solv)):
    c = re.findall(fn, src)
    print(f"   {name}:", {k: c.count(k) for k in sorted(set(c))})
print("   row libm says asin 4:", "asin 4" in R["libm"]["value"], "| names cos or tan:", bool(re.search(r"\b(cos|tan)\b", R["libm"]["value"])))
print("   solve.pt rounds coordinates to 9 places:", "round(x, 9), round(y, 9)" in (ROOT / "content/euclid-book1/procedure/tools/trace.py").read_text(),
      "| solve.py imports pt from trace:", "from trace import P, Ref, Trace, pt" in solv)

print("4. The slacks of productions.py's tests against §10.2's list (EPS scaled, 1e-9 at bounds, 1e-6 at the margin's edge):")
lines = prod.splitlines()
def where(pat):
    return [i + 1 for i, L in enumerate(lines) if re.search(pat, L)]
print("   1e-6 tests other than within_margin:", [n for n in where(r"1e-6") if "MARGIN_DEG" not in lines[n - 1]])
print("   1e-15:", where(r"1e-15"), "| 1e-7 literal:", where(r"< 1e-7"))
print("   EPS unscaled (dist/dot/abs against EPS, no max(1.0, ...)):",
      [n for n in where(r"(> EPS|< -EPS|< EPS|>= EPS)") if "max(1.0" not in lines[n - 1]])
print("   zero-slack sign tests:", where(r"(\) < 0\)|x > 0 for|t > 0 for|\) > 0 for k|\) < 0 for k|0 < t_ < 1|\) > 0\s+#)"))

print("5. Rule 12's 'one forward error bound below its slack' and the 9-place rounding:")
print("   §10.2's derivation names the 9-place rounding:", "9 places" in S10 or "rounded to 9" in S10)
print("   row code states it:", "coordinates rounded to 9 places" in R["code"]["value"])

print("6. A declared θ on Θ's edge: square_secant_exceeds_diagonal, BE_over_side = 0.2 (declared [0.2, 0.8]),")
print("   stated bound BE/AB in [0.2, 5] with slack 1e-9; side and turn drawn, 400 draws, seed 1:")
F = json.loads((ROOT / "content/euclid-book1/procedure/domain/families.json").read_text())
fams = F if isinstance(F, list) else F.get("families", F)
fam = fams["square_secant_exceeds_diagonal"] if isinstance(fams, dict) else next(f for f in fams if f.get("id") == "square_secant_exceeds_diagonal")
print("   declared:", fam["params"]["BE_over_side"], [b for b in fam["bounds"] if "ratio" in b])
TOOLS = ROOT / "content/euclid-book1/procedure/tools"
sys.path[:0] = [str(TOOLS), str(TOOLS.parent)]
import sweep  # noqa: E402
import solve  # noqa: E402
import productions as P  # noqa: E402

def go():
    random.seed(1)
    out, worst = {}, 0.0
    for _ in range(400):
        p = {"side": random.uniform(0.2, 0.5), "turn_deg": random.uniform(0, 360), "BE_over_side": 0.2, "mirror": random.random() < 0.5}
        r = sweep.run("square_secant_exceeds_diagonal", p)
        k = r if isinstance(r, str) else "out: " + r[1][:40]
        out[k] = out.get(k, 0) + 1
    return out
orig = solve.pt
print("   with the 9-place rounding:", go())
solve.pt = lambda name, x, y: {"pt": name, "at": [x, y]}
print("   without it:", go())
solve.pt = orig
random.seed(1)
low = 0.0
for _ in range(400):
    p = {"side": random.uniform(0.2, 0.5), "turn_deg": random.uniform(0, 360), "BE_over_side": 0.2, "mirror": random.random() < 0.5}
    seen, err = sweep.given_figure("square_secant_exceeds_diagonal", p)
    if seen:
        m = {k: v["at"] for k, v in seen["g"].items() if P.is_point(v)}
        X = "B" if not p["mirror"] else "D"
        r = P.dist(tuple(m[X]), tuple(m["E"])) / P.dist(tuple(m["A"]), tuple(m[X]))
        low = min(low, r - 0.2)
print(f"   least computed BE/AB - 0.2 over those draws: {low:.3e} (slack 1e-9)")

print("7. The refuted-cell route:")
cs = (ROOT / "procedure/construct.py").read_text()
sel = cs[cs.index("def select("):]
sel = sel[:sel.index("\ndef ", 1)]
print("   construct.select refuses the whole build when no joint candidate is feasible:",
      "no recorded joint candidate is feasible" in sel and "raise ConstructionError" in sel)
print("   the solver's box runs before any mode or template (sweep.run calls solve.SOLVERS directly):",
      "solve.SOLVERS[fid](params)" in (TOOLS / "sweep.py").read_text())
s6 = flat((ROOT / "docs/theory/38-hands-on-task-resolution.md").read_text())
print("   §6 conditions 'seek another realization' on 'mandatory':",
      "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization." in s6)
print("   row another_realization quotes the antecedent:", "mandatory" in R["another_realization"]["quote"])
print("   §10.1 says re-selection holds whatever 'mandatory' is (refuted = infeasible; mandatory only when none remains):",
      "The family is left uncertified only when no feasible realization remains" in flat(S10))

print("8. Book I's bound route: 'sourced the way grade 4's TRANSLATE.md sources LIMIT':")
cert = (ROOT / "content/grade4/procedure/tools/certify.py").read_text()
tr = flat((ROOT / "content/grade4/TRANSLATE.md").read_text())
i = tr.index("2,000,000")
print("   TRANSLATE.md around it:", tr[i - 60:i + 90])
print("   certify.py LARGER (enumerated past LIMIT):", re.search(r"LARGER = \{[^}]*\}", cert).group(0)[:200])
