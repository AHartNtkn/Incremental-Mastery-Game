#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 21 of note 105 (round 11, reader A).

    python3 -I docs/reviews/theory/105-usable-answers-review-21-check.py [commit]

Reads git objects only (default commit 13f32ffe, round 11 on main). Prints:
  1. every sentence of note 105 that uses "reading", beside research-asks.md's A4 (which has
     no such term), and the old definitions that round 11 moved to note 111; then a two-context
     table where two readers of brief 5's D4 test, one by Pareto over contexts and one by the
     row's total, return different verdicts (B1);
  2. the stored drafts and the steps each reached: none reaches A5, so brief 5's D4 test
     applies to none today (B1, no live instance);
  3. the round-3 and round-4 findings on R5 and R7 beside the claim "R1 to R5, R7 and R8 held
     from round 2 on" (E1);
  4. R5 (b)'s A4 sentence beside the status line's list of steps and section 7's list (E2);
  5. brief 5's "what follows a D4 finding is note 111's" beside note 111's text (E3);
  6. section 7's "A4's pairs" (E4);
  7. the texts handed on: note 111's references to R7 and brief 5, note 109's "R6 case 5",
     note 104 section 5's pointer to note 105 (H1 to H3).
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "13f32ffe"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N109 = "docs/theory/109-held-status-quo-resolution.md"
N104 = "docs/theory/104-ordered-pick-objective-resolution.md"
REV = "docs/reviews/theory/105-usable-answers-review-{}.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=300):
    m = re.search(pat, text, re.S)
    if not m:
        print("    NOT FOUND:", pat)
        return
    s = max(0, m.start() - 10)
    print("    …" + text[s:m.end() + width].replace("\n", " ") + "…")


note = show(NOTE)
n111 = show(N111)
n109 = show(N109)
asks = show("docs/research-asks.md")
old = show(NOTE, C + "~1")

print("1. 'reading' in note 105 at", C)
for s in re.findall(r"[^.\n]*\breadings?\b[^.\n]*", note):
    if "pick-reading" in s and "reading" not in s.replace("pick-reading", ""):
        continue
    print("   -", s.strip()[:260])
a4 = asks[asks.index("### A4."):asks.index("### A5.")]
print("   research-asks.md A4 uses 'reading':", "reading" in a4)
print("   round 10's definitions, now only in note 111:")
find(old, r"\*\*Readings\.\*\*", 250)
find(old, r"\*\*Coordinates\.\*\*", 250)
print("   brief 5 at round 10 and at round 11:")
find(old, r"5\. \*\*Comparisons\.\*\*", 420)
find(note, r"5\. \*\*Comparisons\.\*\*", 520)
# Two contexts of a per-context row (note 104's fidelity is per step), one reading.
S, X = (1, 3), (3, 2)
pareto = all(x >= s for x, s in zip(X, S)) and X != S
total = sum(X) > sum(S)
print(f"   S={S}, X={X} on two contexts of one row, one reading:")
print(f"     Pareto over contexts: X dominates S? {pareto}")
print(f"     by the row's total:   X dominates S? {total}")
print("     brief 5 does not say which; the D4 verdict differs.")

print("\n2. stored drafts and the steps they reached")
for p in sorted(git("ls-tree", "--name-only", f"{C}:docs/ask-drafts").split()):
    if not p.endswith(".json"):
        continue
    steps = json.loads(show(f"docs/ask-drafts/{p}"))["steps"]
    print(f"   {p:32s} {sorted(steps)}  A5 reached: {'A5' in steps}")

print("\n3. 'held from round 2 on'")
find(note, r"Every round from 3 to 10", 200)
for n, f in [(5, "F1"), (5, "F3"), (6, "F2"), (6, "F3"), (7, "F2"), (8, "F3")]:
    r = show(REV.format(n))
    m = re.search(rf"\*\*{f}\. (.*?)\*\*", r, re.S)
    print(f"   review {n} {f}:", m.group(1).replace("\n", " ")[:200] if m else "NOT FOUND")

print("\n4. R5 (b)'s A4 sentence and the lists of amended steps")
find(note, r"A family names its parameter and range; A4 evaluates", 60)
find(note, r"Governs: the research-ask construction", 140)
find(note, r"- `research-asks.md`: A1, A2", 330)
find(a4, r"\*\*Output: Claude's derivation, one part per option\.\*\*", 60)

print("\n5. after a D4 finding")
find(note, r"Either finding fails the ask", 60)
find(note, r"until note 111 is adopted", 200)
print("   note 111 mentions brief 5's D4 failure or a draft waiting on it:",
      bool(re.search(r"brief 5.{0,200}(D4|fail)", n111, re.S)))

print("\n6. section 7's 'A4's pairs'")
find(note, r"their author is told which steps change", 60)

print("\n7. texts handed on")
find(n111, r"its draft saved \(R7\)", 40)
find(n111, r"The draft is saved \(R7\)", 40)
find(n111, r"It saves the draft at the first, second, switch and held cases \(R7\)", 10)
find(note, r"\*\*Rule\.\*\* When the construction stops at an exit", 120)
find(n111, r"R8's readers check them \(brief 5\)", 10)
find(n109, r"This is the route R6 case 5 takes first", 10)
find(n109, r"so the ask is built when note 105 is adopted", 80)
find(show(N104), r"which is being amended by note 105", 10)
