"""Note 106 round 10: run ask.py's A2 tests on the stored draft past its exit.

Run from the repository root: python3 docs/theory/106-measurements/a2_past_exit.py [draft slug]
ask.py takes the A2 exit (a row whose source does not resolve) before it tests quotes (R2), the
sources of summary rows (R2) and the disposal of governing units (R1). This gives the pending rows a
stand-in source in memory, replaces ask.py's save and stage, and prints every message those tests
give. It writes nothing. It is the check reviews 17 and 18 ran as their item 6 and item 2.
"""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path.cwd()
slug = sys.argv[1] if len(sys.argv) > 1 else "real-box-certificates-10"
D = json.loads((ROOT / "docs/ask-drafts" / f"{slug}.json").read_text())
spec = importlib.util.spec_from_file_location("ask", ROOT / "procedure/ask.py")
ask = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ask)
ask.save = lambda *a, **k: None
ask.stage = lambda *a, **k: None
msgs = []
ask.need = lambda c, m: c or msgs.append(m)
d = {"slug": "rerun", "steps": {}}
ask.parse("A1", json.loads(json.dumps(D["steps"]["A1"])), d)
d["steps"]["A1"] = D["steps"]["A1"]
print("A1:", "; ".join(msgs) or "nothing")
msgs.clear()
a2 = json.loads(json.dumps(D["steps"]["A2"]))
pending = [i["name"] for i in a2["inputs"] if not ask.resolves(i["source"])]
for i in a2["inputs"]:
    if i["name"] in pending:
        i.update(kind="parameter", value="stand-in", source="procedure/ask.py")
        i.pop("quote", None)
try:
    ask.parse("A2", a2, d)
except SystemExit as e:
    msgs.append("exit: " + str(e))
print(f"A2, past the exit on {pending}:", "nothing" if not msgs else "")
for m in msgs:
    print("  -", m)
print("rows:", len(a2["inputs"]), "| draft exit:", D.get("exit", {}).get("reason", "none")[:80], D.get("exit", {}).get("date"))
