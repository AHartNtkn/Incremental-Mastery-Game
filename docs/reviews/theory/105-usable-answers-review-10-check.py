#!/usr/bin/env python3
"""Reproduce the figures and quotes of theory review 10 of note 105 (round 5, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-10-check.py [commit]

Reads git objects only (default commit 304809e1, round 5 on main). Prints:
  1. R6's learner-quantity bullet and note 46 R3, the text it defers to;
  2. the criteria the project has used for a note-46-R3 range: note 68 §4 item 1 (maximin and
     minimax regret), decision 2026-11-26 on three tries (minimax regret), decision 2026-11-25 on
     quitting (minimax relative regret);
  3. a toy run of note 68 §5's declared range (one commit site, cost c = 1 per commit, cost
     L = 10 of a failed lesson, L > c as §5 states; cumulative chance q_k of encoding by try k with
     q2 > q1, q3 >= q2, nothing after try 3), comparing maximin and minimax regret over bounds t;
  4. A6, A8 and A9's text on what a not-determined row does and on the frozen ask, beside R6's
     "no act chosen" row;
  5. every stored ask draft with the steps it holds, and the decision that took
     puzzle-set-standard's A1 decision.
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "304809e1"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path):
    return git("show", f"{C}:{path}")


def grab(text, start, end):
    i = text.find(start)
    j = text.find(end, i + len(start)) if i >= 0 else -1
    return text[i:j if j >= 0 else None].strip() if i >= 0 else f"NOT FOUND: {start!r}"


n105 = show("docs/theory/105-usable-answers-resolution.md")
n46 = show("docs/theory/46-the-learning-objective.md")
n68 = show("docs/theory/68-lesson-refusal-bound-resolution.md")
dec = show("docs/decisions.md")
ra = show("docs/research-asks.md")

print("1. R6's learner bullet, and note 46 R3")
print("  ", grab(n105, "- Where the objective depends on a quantity describing learners", "\n- A finite"))
print("  ", grab(n46, "- **R3. Nothing is fitted to learners.**", "\n- **R4"))

print("\n2. Criteria used for a note-46-R3 range")
print("   note 68 §4:", grab(n68, "Maximin and minimax regret", "\n"))
three = grab(dec, "## 2026-11-26. A lesson item allows three tries", "**Governs:**")
print("   three tries:", [s for s in re.split(r"(?<=\.)\s", three) if "regret" in s])
quit_ = grab(dec, "## 2026-11-25: Course guarantees at and below the hold budget", "**Governs:**")
print("   quitting:", [ln.strip()[:140] for ln in quit_.splitlines() if "regret" in ln])

print("\n3. Toy run of note 68 §5's range (an illustration; the model is stated in the docstring)")
c, L = 1.0, 10.0
grid = [i / 20 for i in range(21)]
laws = [q for q in itertools.product(grid, repeat=3) if q[1] > q[0] and q[2] >= q[1]]


def bias(t, q):
    qq = list(q) + [q[2]] * 10
    return -c * (1 + sum(1 - qq[k] for k in range(t - 1))) - L * (1 - qq[t - 1])


T = [1, 2, 3, 4, 5]
mm = {t: round(min(bias(t, q) for q in laws), 3) for t in T}
mr = {t: round(max(max(bias(s, q) for s in T) - bias(t, q) for q in laws), 3) for t in T}
print("   worst-case bias (maximin picks the largest):", mm, "->", max(mm, key=mm.get))
print("   largest regret (minimax regret picks the least):", mr, "->", min(mr, key=mr.get))

print("\n4. What a not-determined row does, and the frozen ask")
print("   R6:", grab(n105, "   - if the status quo is dominated", "\n\n"))
print("   A6:", grab(ra, "Each cell maps to the option", "\n\n").replace("\n", " "))
print("   A8:", grab(ra, "After that, only the status banner", "\n\n").replace("\n", " "))
print("   A9:", grab(ra, "When the answer arrives", "nothing is invented.").replace("\n", " "))

print("\n5. Stored drafts and puzzle-set-standard's decision")
for p in git("ls-tree", "-r", "--name-only", C, "docs/ask-drafts/").split():
    if p.endswith(".json"):
        print("  ", p.split("/")[-1], list(json.loads(show(p))["steps"]))
ps = grab(dec, "## 2026-11-30. A course's puzzles are a maximal feasible set (note 95)", "\n\n## ")
print("   ", [ln[:160] for ln in ps.splitlines() if "No research ask" in ln or ln.startswith("**Governs")])
print("   §7:", grab(n105, "  - `puzzle-set-standard`", "\n"))
print("   R7:", grab(n105, "A draft is removed only by", "\n").split(". A decision")[0])
