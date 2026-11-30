#!/usr/bin/env python3
"""Theory review 1 of note 105: reproduce §1's trail counts and the figures the review's findings use.

    python3 -I docs/reviews/theory/105-usable-answers-review-1-check.py [<commit>]

Reads only git objects at <commit> (default df70db8d, the commit note 105 counts on) and at HEAD
for the decisions taken by derivation. Writes nothing.
"""
import json, re, subprocess, sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout


def show(rev, path):
    return git("show", f"{rev}:{path}")


rev = sys.argv[1] if len(sys.argv) > 1 else "df70db8d"

# M2 trail: numbered notes from 68 on that cite A4, and those that mention ask.py
notes = [p.split("/")[-1] for p in git("ls-tree", "--name-only", rev, "docs/theory/").split()]
notes = [n for n in notes if re.match(r"\d+-.*\.md$", n) and int(n.split("-")[0]) >= 68]
cite = [n for n in notes if "A4" in show(rev, f"docs/theory/{n}")]
tool = [n for n in cite if "ask.py" in show(rev, f"docs/theory/{n}")]
print(f"notes >= 68 citing A4: {len(cite)}; of them mentioning ask.py: {[n.split('-')[0] for n in tool]}")

# drafts and the last step each stores
for p in git("ls-tree", "--name-only", rev, "docs/ask-drafts/").split():
    if p.endswith(".json"):
        d = json.loads(show(rev, p))
        st = d["steps"]
        last = list(st)[-1] if st else None
        print(f"  {p}: last step {last}, A4 verdict {st.get('A4', {}).get('verdict')}")
print("pick-reading.json on", rev, ":", bool(show(rev, "docs/ask-drafts/pick-reading.json")))
print("coin-incentive-strength.json in any commit:", bool(git("log", "--all", "--oneline", "--", "docs/ask-drafts/coin-incentive-strength.json").strip()))

# decisions of 2026-11-30: those whose text cites A4, and those taken by derivation
dec = show(rev, "docs/decisions.md")
ents = re.split(r"^(?=## )", dec, flags=re.M)
d30 = [e for e in ents if e.startswith("## 2026-11-30")]
a4 = [e.splitlines()[0] for e in d30 if "A4" in e]
deriv = [e.splitlines()[0] for e in d30 if re.search(r"by derivation|derivation decides", e)]
print("2026-11-30 entries citing A4:", *a4, sep="\n  ")
print("2026-11-30 entries taken by derivation:", *deriv, sep="\n  ")
print("taken by derivation, entry text without 'A4':", *[h for h in deriv if h not in a4], sep="\n  ")
for n in ("94", "96"):
    f = next(x for x in notes if x.startswith(n + "-"))
    t = show(rev, f"docs/theory/{f}")
    print(f"note {n} cites A4 in its text: {'A4' in t}; mentions ask.py: {'ask.py' in t}")

# ask.py: does an A2 exit store the A2 artefact? (an exit that saves calls save_partial before die)
ask = show(rev, "procedure/ask.py")
a2 = ask[ask.index('elif step == "A2"'):ask.index('elif step == "A3"')]
print("ask.py A2 branch saves the draft before its exit:", "save(" in a2)
a4b = ask[ask.index('elif step == "A4"'):ask.index('elif step == "A5"')]
print("ask.py A4 artefact records directions of separated comparisons:", "beats" in a4b or "dominat" in a4b)
