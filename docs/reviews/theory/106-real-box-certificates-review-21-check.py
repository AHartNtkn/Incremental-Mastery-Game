"""Reproduces the figures of theory review 21 of note 106 (round 11, reader A).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-21-check.py
It writes nothing: ask.py's save and stage are replaced in memory. About 5 s; the edge measurements
are the note's own (python3 docs/theory/106-measurements/edges.py, about a minute), not rerun here.
"""
import importlib.util, json, math, pathlib, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D11 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-11.json").read_text())
D10 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-10.json").read_text())
ws = lambda s: re.sub(r"\s+", " ", s)
S12 = ws((ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()).split("## 12. Round 11")[1]
BK = ROOT / "content/euclid-book1/procedure"
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = {s.splitlines()[0][3:]: ws(s) for s in re.split(r"\n(?=## )", DEC) if s.startswith("## ")}

print("1. ask.py on draft -11, its tests past the exit, and the diff from -10")
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec); spec.loader.exec_module(ask)
saved = {}; ask.save = lambda s, d: saved.update(d=json.loads(json.dumps(d))); ask.stage = lambda *a, **k: None
d = {"slug": "rerun", "steps": {}}
for k in ["A1", "A2"]:
    try:
        ask.parse(k, json.loads(json.dumps(D11["steps"][k])), d); d["steps"][k] = D11["steps"][k]; print("  ", k, "parses")
    except SystemExit as e:
        print("  ", k, "exit:", str(e).splitlines()[0][:100])
strip = lambda e: {k: v for k, v in e.items() if k != "date"}
print("   exit equal:", strip(saved["d"]["exit"]) == strip(D11["exit"]), "| steps equal:", saved["d"]["steps"] == D11["steps"])
out = subprocess.run([sys.executable, "docs/theory/106-measurements/a2_past_exit.py", "real-box-certificates-11"],
                     capture_output=True, text=True).stdout
print("   a2_past_exit.py:", out.strip().replace("\n", " / ")[:150])
R = {i["name"]: i for i in D11["steps"]["A2"]["inputs"]}; r10 = {i["name"]: i for i in D10["steps"]["A2"]["inputs"]}
print("   rows:", len(R), "| added:", sorted(set(R) - set(r10)), "| removed:", sorted(set(r10) - set(R)))
print("   changed:", sorted(n for n in set(R) & set(r10) if R[n] != r10[n]))

print("2. The search: entries that name a component, neither a row nor named in §12.2")
srcs = {i["source"] for i in R.values()}
def listed(h):
    t = h.split(". ", 1)[1]
    return any(t[:n].rstrip(" .…") in S12 for n in (60, 40, 25))
COMPS = {
    "rule 12": lambda t: "rule 12" in t,
    "check.py": lambda t: "check.py" in t and "translate" in t,
    "productions.py": lambda t: "productions.py" in t and ("Book I" in t or "each subject" in t or "euclid" in t),
    "translate.py/bindings.py": lambda t: "translate.py" in t or "bindings.py" in t,
    "families.json": lambda t: "families.json" in t,
    "cells_from_cuts/param_domain": lambda t: "cells_from_cuts" in t or "param_domain" in t,
}
for c, f in COMPS.items():
    hits = [h for h, t in SECS.items() if f(t)]
    un = [h for h in hits if h not in srcs and not listed(h)]
    print(f"   {c}: {len(hits)} hits, {sum(h in srcs for h in hits)} rows, not accounted: {len(un)}")
    for h in un:
        print("     -", h[:110])
n91 = next(t for h, t in SECS.items() if h.startswith("2026-11-30. Note 91 adopted"))
print("   'Note 91 adopted …' governs check.py's evidence check:", "check.py's evidence check" in n91,
      "| defines a free commit 'at every θ of the certified Θ':", "at every θ of the certified Θ" in n91)
print("   §12.2 says every entry a component names is a row or listed:",
      "Every entry of `decisions.md` a component names is a row, or is listed here with why it does not bear" in S12)
print("   a script in 106-measurements computes the search:",
      any("decisions.md" in p.read_text() for p in (ROOT / "docs/theory/106-measurements").glob("*.py")))

print("3. The admit direction of the 1/5 ratio stop: how far outside does it admit?")
sys.path[:0] = [str(BK / "tools"), str(BK)]
import productions as P  # noqa: E402
h, dd = 0.49, 4.9e-10
b0, best = 0.2 * h / math.sqrt(0.96), None
for k in range(-20000, 20000):
    b = round(b0 + k * 1e-12, 9)
    g = {"A": {"pt": "A", "at": [0.0, 0.0]}, "B": {"pt": "B", "at": [b, 0.0]}, "C": {"pt": "C", "at": [0.0, h]}}
    r, err = P.side_ratio(g, "ABC", with_error=True)
    if r >= 0.2 - P.FLOAT - err:                       # productions.py: refused only if r < 0.2 - FLOAT - err
        A, B, C = (dd, 0.0), (b - dd, 0.0), (-dd, h + dd)  # each coordinate within 4.9e-10, rounds to the stored one
        L = [math.dist(A, B), math.dist(B, C), math.dist(C, A)]
        if best is None or min(L) / max(L) < best[0]:
            best = (min(L) / max(L), r, err, b)
rx, r, err, b = best
print(f"   stored triangle (0,0), ({b},0), (0,{h}): ratio {r:.12f}, its error bound {err:.2e}: passes the stop")
print(f"   an exact figure that rounds to it: ratio {rx:.12f}, {0.2 - rx:.2e} below 1/5, against FLOAT = {P.FLOAT:.0e}")
print("   rounds to the stored figure:", [round(v, 9) for v in (dd, b - dd, -dd, h + dd)] == [0.0, b, -0.0, h])
print("   row box_slack says 'admits a figure outside a bound by up to that slack' (FLOAT):",
      "so the box admits a figure outside a bound by up to that slack" in R["box_slack"]["value"])
src = (ROOT / R["box_slack"]["source"]).read_text()
print("   its source measures a stated bound or the ratio stop (calls stated_bounds, side_ratio or box_check):",
      any(w in src for w in ("stated_bounds(", "side_ratio(", "box_check(")))

print("4. 'Such a θ can be drawn, stored and played (row posed_instances)'")
pj = json.loads((BK / "pipeline.json").read_text())
names = [s.get("id") for s in (pj.get("stages") or [])] if isinstance(pj, dict) else []
print("   Book I's pipeline stages:", names)
print("   an instances stage:", any("instance" in (n or "") for n in names),
      "| the draw is uniform within each declared range (sweep.draw):",
      "rnd.uniform(*spec[\"range\"])" in (BK / "tools/sweep.py").read_text())
