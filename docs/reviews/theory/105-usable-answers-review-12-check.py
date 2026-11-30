#!/usr/bin/env python3
"""Reproduce the quotes of theory review 12 of note 105 (round 6, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-12-check.py [commit]

Reads git objects only (default commit f5f4eb55, round 6 on main). Prints:
  1. R6's third exit (the not-determined row naming note N) beside research-asks.md A2's exit,
     the property Q19, and ask.py's A2 refusal of a source still in flight;
  2. R6's aggregated-range bullet and its note 68 case, beside note 46 R3, note 68 §4 item 1,
     the three-tries decision's Why, and the stored draft lesson-refusal-cap's encoding-class row;
  3. R6's fourth case (more than two undominated classes) beside A1's status-quo refusal and
     A6's refusal of a cell outside its compared options;
  4. what ask.py send does to the draft, and the Governs lines that name puzzle-set-standard;
  5. every stored draft's A4 verdict (none has more than two undominated classes).
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "f5f4eb55"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path):
    return git("show", f"{C}:{path}")


def grep(text, pat, after=0):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if re.search(pat, l):
            print("   ", "\n    ".join(lines[i:i + after + 1]))


n105 = show("docs/theory/105-usable-answers-resolution.md")
asks = show("docs/research-asks.md")
askpy = show("procedure/ask.py")
dec = show("docs/decisions.md")

print("1. Note N row against A2's exit and Q19")
grep(n105, r"^3\. \*\*Third exit", 4)
grep(asks, r"^\*\*Exit:\*\* a row with no source is itself", 6)
grep(asks, r"Nothing conditional on a note in flight")
grep(askpy, r"rest on a theory note still in flight", 1)

print("\n2. The minimax form and note 68")
grep(n105, r"names in its row the form of the minimax")
grep(n105, r"^- Note 68 §5:")
grep(show("docs/theory/46-the-learning-objective.md"), r"R3\. Nothing is fitted", 3)
grep(show("docs/theory/68-lesson-refusal-bound-resolution.md"), r"Maximin and minimax regret then tie", 1)
grep(dec, r"^## 2026-11-26\. A lesson item allows three tries", 4)
d = json.loads(show("docs/ask-drafts/lesson-refusal-cap.json"))
for i in d["steps"]["A2"]["inputs"]:
    if i["name"] == "encoding class":
        print("    lesson-refusal-cap A2 row:", i["value"], "| source:", i["source"])
print("    §7 names lesson-refusal-cap:", "lesson-refusal-cap" in n105.split("## 7.")[1])

print("\n3. More than two undominated classes")
grep(n105, r"^4\. \*\*More than two undominated", 0)
grep(askpy, r'status_quo"\) in a\["options"\]')
grep(askpy, r"each side of \{u\['id'\]\}'s cut selects one of its compared options")

print("\n4. send and the withdrawn draft")
grep(askpy, r"draft_path\(slug\)\.unlink\(\)")
grep(n105, r"the parser refuses a number that is not a note")
grep(dec, r"^\*\*Governs:\*\*.*puzzle-set-standard")
grep(show("docs/theory/95-puzzle-set-objective-resolution.md"), r"puzzle-set-standard\.json")

print("\n5. Stored drafts' A4")
for p in sorted(git("ls-tree", "--name-only", f"{C}:docs/ask-drafts").split()):
    if p.endswith(".json"):
        s = json.loads(show(f"docs/ask-drafts/{p}"))["steps"]
        a4 = s.get("A4")
        print(f"    {p}: steps {list(s)}; A4 verdict {a4.get('verdict') if a4 else '-'}; options {len(s['A1']['options'])}")
