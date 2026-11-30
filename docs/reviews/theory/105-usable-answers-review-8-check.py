#!/usr/bin/env python3
"""Reproduce the figures of theory review 8 of note 105 (round 4, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-8-check.py [commit]

Reads git objects only (default commit 180242f0, round 4 on main). Prints:
  1. R1's unit count for CLAUDE.md's row "Build a teaching interface or skill module", entry by
     entry, by R1's counting rule (a linked document with no heading named counts its `## `
     sections outside code fences; a code file, a decision entry, a banner the row names count one);
  2. every stored ask draft, the steps it holds, and the notes or decisions that cite it, so the
     drafts cited at an A2 exit that hold only A1 can be read off (M2, R7, §7);
  3. note 46 R3's text, the source R6 case 4 cites for minimax regret, and the scope it states.
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "180242f0"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path):
    return git("show", f"{C}:{path}")


def h2(path):
    n, fence = 0, False
    for line in show(path).splitlines():
        if line.startswith("```"):
            fence = not fence
        elif not fence and line.startswith("## "):
            n += 1
    return n


def ls(prefix):
    return [p for p in git("ls-tree", "-r", "--name-only", C, prefix).split() if p]


def one(prefix):
    return next(p for p in ls(prefix.rsplit("/", 1)[0]) if p.startswith(prefix))


# 1. R1 on the second row
rows = [
    ("note 66 (no heading named)", h2(one("docs/theory/66-"))),
    ("note 56 §4", 1),
    ("interfaces/src/engine/compile.ts (code file)", 1),
    ("note 15 §7.16", 1),
    ("brainstorm 08 §§2-5", 4),
    ("brainstorm 08's banner (the row names it)", 1),
    ("brainstorm 07 (no heading named)", h2(one("docs/brainstorm/07-"))),
    ("note 25 (no heading named)", h2(one("docs/theory/25-"))),
    ("decision 2026-11-24 'Rules for composed skill tests (theory/25)'", 1),
    ("interfaces/README.md (no ## sections)", h2("interfaces/README.md") or 1),
]
print("1. R1, row 'Build a teaching interface or skill module'")
for k, v in rows:
    print(f"   {v:3}  {k}")
print(f"   total {sum(v for _, v in rows)}; with the first row's 11: {sum(v for _, v in rows) + 11}")

# 2. stored drafts
print("\n2. ask drafts at", C)
cites = ls("docs/theory") + ["docs/decisions.md"]
for p in sorted(ls("docs/ask-drafts")):
    if not p.endswith(".json"):
        continue
    slug = p.rsplit("/", 1)[1][:-5]
    steps = list(json.loads(show(p))["steps"])
    by = [c.rsplit("/", 1)[1] for c in cites
          if c.endswith(".md") and "105-usable" not in c and slug in show(c)]
    print(f"   {slug:24} {','.join(steps):12} cited by {by}")
n81 = show(one("docs/theory/81-"))
i = n81.find("carry-learning-cost.json")
print("   note 81 on carry-learning-cost:", " ".join(n81[i:i + 120].split()))

# 3. note 46 R3
n46 = show(one("docs/theory/46-"))
m = re.search(r"- \*\*R3\..*?(?=\n- \*\*R4)", n46, re.S)
print("\n3. note 46 R3:", " ".join(m.group(0).split()))
