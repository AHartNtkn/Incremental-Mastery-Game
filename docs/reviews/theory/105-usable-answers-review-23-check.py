#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 23 of note 105 (round 12, reader A).

    python3 -I docs/reviews/theory/105-usable-answers-review-23-check.py [commit]

Reads git objects only (default commit cecd2964, round 12 on main). Prints:
  1. B1: brief 4's several-unknown refusal beside the texts round 12 leaves live (research-asks.md
     A4's third exit, A5's "one unknown per unseparated comparison" and "three unknowns", A6's
     "With several unknowns"), section 7's list that leaves them to note 111, ask.py's A4 and A5
     parsers (any number of unseparated pairs; exactly one unknown per pair), section 4's sentence
     on what a parser should take, and R7's exit list; then the A4 verdict and pair count of each
     stored draft;
  2. B2: brief 5's D4 test beside note 15 section 7.18 rule 11's sourced order and note 111's
     coordinates; the objective rows of each stored draft and its operating-point instances; and a
     two-row table where the sourced order beats S and the Pareto test does not;
  3. every use of "reading" in note 105 at the commit (review 21 B1, review 22 B2);
  4. the editorial items' quotes (E1 to E4) and the handed-on items (H1, H2).
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "cecd2964"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=240, label=""):
    m = re.search(pat, text, re.S)
    if not m:
        print(f"    {label}NOT FOUND:", pat)
        return False
    print(f"    {label}…" + text[m.start():m.end() + width].replace("\n", " ") + "…")
    return True


note, n111 = show(NOTE), show(N111)
asks, askpy = show("docs/research-asks.md"), show("procedure/ask.py")
n15 = show("docs/theory/15-skill-structure-formulation.md")

print("1. B1: brief 4's refusal of several unknowns, and what round 12 leaves live")
find(note, r"A draft with more than one unknown fails", 200)
find(asks, r"\*\*Some options remain unseparated\.\*\*", 30)
find(asks, r"\*\*One unknown per unseparated comparison\.\*\*", 60)
find(asks, r"\*\*One quantity each\.\*\*", 90)
find(asks, r"With several unknowns", 40)
find(note, r"A4's exits, A5's and A6's several-unknown sentences and A6's not-determined row are note 111's", 0)
find(askpy, r"A4: list the unseparated comparisons as option pairs", 0, "ask.py A4: ")
find(askpy, r"exactly one unknown per unseparated comparison of A4", 0, "ask.py A5: ")
find(note, r"The parser should take every form that can be constructed", 200)
find(note, r"\*\*Rule\.\*\* When the construction stops at an exit", 80)
find(note, r"A form refusal", 160)
print("    stored drafts at A4 (verdict, number of unseparated pairs):")
names = [l.split()[-1] for l in git("ls-tree", C, "docs/ask-drafts/").splitlines() if l.endswith(".json")]
for n in sorted(names):
    d = json.loads(show(n))
    s = d.get("steps", {})
    a4 = s.get("A4")
    print(f"      {n.split('/')[-1]:32} last step {max(s) if s else '-':3}",
          f"A4 {a4.get('verdict')}, {len(a4.get('unseparated', []))} pairs" if a4 else "no A4")

print("\n2. B2: brief 5's D4 test against a sourced order among objective rows")
find(note, r"dominated means that", 330)
find(n15, r"11\. \*\*Selecting the build, jointly\.\*\*", 520, "note 15 §7.18 rule 11: ")
find(n111, r"Where an input row sources an order among objective rows", 160, "note 111: ")
find(n111, r"and each instance A3 flags `operating_point`, unless an input row states an aggregate", 40, "note 111: ")
print("    objective rows and operating-point instances of the stored drafts:")
for n in sorted(names):
    d = json.loads(show(n))
    s = d.get("steps", {})
    if "A2" not in s:
        continue
    rows = [(i["name"], i["source"][:60]) for i in s["A2"]["inputs"] if i["kind"] == "objective"]
    ops = sum(1 for i in s.get("A3", {}).get("instances", []) if i.get("operating_point"))
    print(f"      {n.split('/')[-1]:30} {ops} op-point; rows {rows}")
# Two objective rows r1, r2, with a source ordering r1 before r2 (as rule 11 orders its criteria);
# the same values at every value A4 leaves open. S is the not-determined row's option.
S, X = (1, 5), (2, 0)
pareto = all(x >= s for x, s in zip(X, S)) and any(x > s for x, s in zip(X, S))
lex = X > S  # Python compares tuples in order: r1 first, a tie passing to r2
print(f"    S = {S}, X = {X} (rows r1, r2; r1 ordered first by an input row) at every open value:")
print(f"      brief 5's test (every row, no weights): X dominates S = {pareto}")
print(f"      the sourced order: X ahead of S at every open value = {lex}")

print("\n3. 'reading' in note 105 at", C)
for m in re.finditer(r"[^.\n]*\breadings?\b[^.\n]*", note):
    print("    -", m.group(0).strip()[:200])

print("\n4. Editorial and handed-on quotes")
find(note, r"Every round from 3 to 10", 120, "E1: ")
find(note, r"Either finding fails the ask\.", 220, "E2: ")
find(note, r"Mechanically, R3 stops 102", 60, "E3: ")
find(note, r"\| R6 \(note 111\) \|", 200, "E3: ")
find(note, r"It prompts; it cannot see", 60, "E3 (R3's mechanism): ")
find(note, r"how A4 leaves at most two options for one unknown is note 111's", 0, "E4: ")
find(n111, r"R1 to R5, R7 and R8 held from round 2 on", 0, "H1: ")
find(n111, r"Note 105 R8's readers check them once", 120, "H2: ")
print("    round 12's commit message (side items in the same commit):")
print("     ", git("log", "-1", "--format=%B", C).split("Side items")[1].split("\n\n")[0].replace("\n", " ")[:300]
      if "Side items" in git("log", "-1", "--format=%B", C) else "      (none)")
