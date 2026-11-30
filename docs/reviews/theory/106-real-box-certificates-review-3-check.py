#!/usr/bin/env python3
"""Review 3 of note 106 (round 2, reader A): reproduce the figures the review cites. Writes nothing.
Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-3-check.py"""
import json, pathlib, sys
ROOT = pathlib.Path.cwd()
sys.path.insert(0, str(ROOT / "procedure"))
import ask  # noqa: E402

draft = json.loads((ROOT / "docs/ask-drafts/real-box-certificates.json").read_text())
print("draft keys:", sorted(draft), "| exit recorded:", "exit" in draft)
# Re-parse each stored step under ask.py as it stands (parse refuses by SystemExit, never writes for A1).
d = {"slug": "x", "steps": {}}
for step in ["A1", "A2", "A3", "A4"]:
    try:
        if step == "A4":
            print("A4: not parsed (it would save an exit); A1 must parse first")
            break
        ask.parse(step, draft["steps"][step], d)
        d["steps"][step] = draft["steps"][step]
        print(step, "parses")
    except SystemExit as e:
        print(step, "refused:", e)
        break

# Rows of A2 that ask.py's R2 would ask to quote or to source to code.
for i in draft["steps"]["A2"]["inputs"]:
    needs_quote = i["kind"] in ("objective", "constraint") or (i["kind"] == "model" and not ask.is_code(i["source"]))
    if needs_quote and not i.get("quote"):
        print(f"  R2: {i['name']} ({i['kind']}) has no quote")
    elif not needs_quote and not i.get("quote") and not ask.is_code(i["source"]):
        print(f"  R2: {i['name']} ({i['kind']}) is a summary sourced to {i['source']}, not code")

# The precedent for sampled families: grade 4 certifies its whole declared range by enumeration.
t = json.loads((ROOT / "content/grade4/procedure/translation.json").read_text())
fams = t["families"] if "families" in t else t
rows = [(f, v["support"]["instances"], v["support"].get("bank", {}).get("problems"))
        for f, v in fams.items() if isinstance(v, dict) and v.get("support", {}).get("method") == "enumerated"]
print(f"grade 4: {len(rows)} sampled families certified by enumeration; instances vs bank problems:")
for f, n, b in rows[:6]:
    print(f"  {f}: {n} instances, {b} bank problem(s)")
banked = [r for r in rows if r[2]]
print("  of the", len(banked), "with bank problems (the sampled families), enumerated Θ exceeds the bank in",
      sum(1 for _, n, b in banked if n > b))

# Book I's bank parameters: values written in bank_params.json (chosen inputs), one per family.
bp = json.loads((ROOT / "content/euclid-book1/procedure/tools/bank_params.json").read_text())
print("Book I bank_params entries:", len(bp), "| families:", len({v['family'] for v in bp.values()}))
