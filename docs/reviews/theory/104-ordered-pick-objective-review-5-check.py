"""Theory review 5 of note 104 (round 3, reader A): the reviewer's own checks of the drafts.

Run from the root of a scratch tree of b5c1445e (it rewrites docs/ask-drafts/ there):
    python3 docs/reviews/theory/104-ordered-pick-objective-review-5-check.py

1. Replays every committed draft of note 104 through procedure/ask.py: `new`, then `set` of each
   stored step in order, and compares the result with the committed draft byte for byte; prints the
   tool's last message for each (A4's exit, or nothing for the A1-only size-bound draft).
2. Runs §5's restart to its A2 refusal: pick-star-ports' A2 inputs plus a `size-bound` row with no
   source, as the note says the tool was given, and prints the refusal.
3. Prints the texts that findings F1 and F2 quote: the size-bound draft's status quo, and the (H)
   option of pick-fixed-ports' A1.
"""
import json, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path.cwd()
D = ROOT / "docs" / "ask-drafts"
SLUGS = ["pick-set-or-ordered", "pick-fixed-ports", "pick-star-ports", "pick-star-size-bound", "pick-reading"]
tmp = pathlib.Path(tempfile.mkdtemp())


def ask(*a):
    r = subprocess.run([sys.executable, "procedure/ask.py", *a], cwd=ROOT, capture_output=True, text=True)
    return (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]


orig = {s: (D / f"{s}.json").read_bytes() for s in SLUGS}
for s in SLUGS:
    steps = json.loads(orig[s])["steps"]
    (D / f"{s}.json").unlink()
    ask("new", s)
    last = ""
    for st in ["A1", "A2", "A3", "A4"]:
        if st in steps:
            f = tmp / f"{s}-{st}.json"
            f.write_text(json.dumps(steps[st]))
            last = ask("set", s, st, str(f))[0]
    same = (D / f"{s}.json").read_bytes() == orig[s]
    print(f"1. {s}: replay identical={same}; last message: {last if last.startswith('ask:') else '(stored)'}")

a2 = json.loads(orig["pick-star-ports"])["steps"]["A2"]
a2["inputs"].append({"name": "size-bound", "kind": "parameter", "value": "none sourced", "source": ""})
f = tmp / "size-bound-A2.json"
f.write_text(json.dumps(a2))
print("2.", ask("set", "pick-star-size-bound", "A2", str(f))[0])
print("   draft unchanged by the refusal:", (D / "pick-star-size-bound.json").read_bytes() == orig["pick-star-size-bound"])

print("3. size-bound status quo:", json.loads(orig["pick-star-size-bound"])["steps"]["A1"]["status_quo"])
print("   pick-fixed-ports (H) option:", [o for o in json.loads(orig["pick-fixed-ports"])["steps"]["A1"]["options"] if o.startswith("(H) ")][0])
