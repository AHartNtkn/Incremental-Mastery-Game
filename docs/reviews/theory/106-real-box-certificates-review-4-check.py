"""Reproduces the figures of theory review 4 of note 106 (round 2, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-4-check.py
It writes nothing: ask.py's parse is called on in-memory copies, and its exit path is caught.
"""
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path.cwd()
DRAFT = json.loads((ROOT / "docs/ask-drafts/real-box-certificates.json").read_text())


def load_ask(src_text, name):
    p = pathlib.Path("/tmp") / f"{name}.py"
    p.write_text(src_text.replace('ROOT = pathlib.Path(__file__).resolve().parent.parent',
                                  f'ROOT = pathlib.Path({str(ROOT)!r})'))
    spec = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.save = lambda *a, **k: None   # write nothing
    m.stage = lambda *a, **k: None
    return m


def run_steps(ask, label):
    d = {"slug": "rerun", "steps": {}}
    for k in ["A1", "A2", "A3", "A4"]:
        try:
            ask.parse(k, json.loads(json.dumps(DRAFT["steps"][k])), d)
            d["steps"][k] = DRAFT["steps"][k]
            print(f"  {label} {k}: parses")
        except SystemExit as e:
            print(f"  {label} {k}: {e}")
            return d
    return d


print("1. The committed draft: steps", list(DRAFT["steps"]), "; exit recorded:", "exit" in DRAFT)
print("2. ask.py as committed in round 2 (6f65bd19, after 8a39309 'Implement note 105'):")
head = (ROOT / "procedure/ask.py").read_text()
run_steps(load_ask(head, "ask_head"), "HEAD")
print("3. ask.py before 8a39309 (the pre-note-105 tool):")
old = subprocess.run(["git", "show", "8a39309^:procedure/ask.py"], capture_output=True, text=True, cwd=ROOT).stdout
d = run_steps(load_ask(old, "ask_old"), "old")
print("   exit key written by the old tool's A4 exit:", "exit" in d)

print("4. Row rule12 against note 15 §7.18 rule 12:")
n15 = (ROOT / "docs/theory/15-skill-structure-formulation.md").read_text()
src = n15[n15.index("12. **Certify the whole declared parameter set.**"):n15.index("13. **The presentation gate.**")]
row = next(i for i in DRAFT["steps"]["A2"]["inputs"] if i["name"] == "rule12")["value"]
for phrase in ["to the cases a template supports", "condition the law", "recompute rule 4's checks"]:
    print(f"   {phrase!r}: in source {phrase in ' '.join(src.split())}, in row {phrase in row}")

print("5. Bank parameters of the sampled families (tools/bank_params.json):")
bp = json.loads((ROOT / "content/euclid-book1/procedure/tools/bank_params.json").read_text())
vals = [v for e in bp.values() for v in e["params"].values() if isinstance(v, (int, float))]
coarse = [v for v in vals if abs(round(v * 100) - v * 100) < 1e-9]
print(f"   {len(bp)} problems, {len(vals)} numeric parameters, {len(coarse)} on a 0.01 grid")

print("6. Governing texts on the target with no A2 row:")
dec = (ROOT / "docs/decisions.md").read_text()
names = {i["source"] for i in DRAFT["steps"]["A2"]["inputs"]}
for t, where in [("## 2026-11-26: Book I target weights", dec),
                 ("**S3. A declared scope filters by the publisher's tags", (ROOT / "docs/theory/39-sampling-the-domain-resolution.md").read_text()),
                 ("Mastering the domain means solving draws from D", n15)]:
    print(f"   {t[:60]!r}: present {t in where}")
print("   A2 sources:", sorted(names))
sys.exit(0)
