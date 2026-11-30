#!/usr/bin/env python3
"""Reproduce the quotes and the one computation of theory review 24 of note 105 (round 12, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-24-check.py [commit]

Reads git objects only (default commit cecd2964, round 12 on main). Prints:
  1. B1: brief 4 at round 12 beside the several-unknown text that round 12 leaves live
     (research-asks.md A5 and A6, ask.py's A5 parser), note 105's own statement that it does not
     change them, its section 7 item for research-asks.md, CLAUDE.md's "two live versions"
     convention, and whether brief 4 (as brief 5 does) says what happens to a failed draft;
  2. B2: brief 5's D4 test beside note 15 section 7.18 rule 11's sourced order, the objective rows
     of the stored pick drafts that cite it, and a two-row example where the order ranks X above
     S and the test, read as written, finds no D4;
  3. which stored drafts reach A5 (live instances), and the draft stopped at A1's exit;
  4. the editorial items' quotes (E1 to E6) and the handed-on item (H1).
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "cecd2964"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=300, label=""):
    m = re.search(pat, text, re.S)
    if not m:
        print(f"    {label}NOT FOUND:", pat)
        return False
    print(f"    {label}…" + text[m.start():m.end() + width].replace("\n", " ") + "…")
    return True


note, n111 = show(NOTE), show(N111)
asks, askpy, claude = show("docs/research-asks.md"), show("procedure/ask.py"), show("CLAUDE.md")
n15 = show("docs/theory/15-skill-structure-formulation.md")

print("1. B1: brief 4 against the several-unknown text round 12 leaves live")
find(note, r"4\. \*\*Outcomes\.\*\*", 420)
find(note, r"This note does not change A4's exits", 200)
find(asks, r"\*\*One quantity each\.\*\*", 120)
find(asks, r"With several unknowns", 60)
find(askpy, r"exactly one unknown per unseparated comparison", 0)
find(note, r"- `research-asks\.md`: A1, A2", 420)
find(claude, r"When a new rule supersedes old text", 120)
b4 = re.search(r"4\. \*\*Outcomes\.\*\*.*?\n", note).group(0)
b5 = re.search(r"5\. \*\*Comparisons\.\*\*.*?\n", note).group(0)
for k in ("stays in the tree", "waits on note 111", "not sent", "status quo"):
    print(f"    brief 4 says {k!r}: {k in b4}; brief 5: {k in b5}")

print("\n2. B2: brief 5's D4 test against a sourced order among objective rows")
find(note, r"Check that the not-determined row's option", 420)
find(n15, r"11\. \*\*Selecting the build, jointly\.\*\*", 760)
for slug in ("pick-reading", "pick-star-ports", "pick-set-or-ordered", "pick-fixed-ports"):
    d = json.loads(show(f"docs/ask-drafts/{slug}.json"))
    rows = d["steps"].get("A2", {}).get("inputs", [])
    cites = [r["name"] for r in rows if r.get("kind") == "objective" and "rule 11" in r.get("value", "")]
    print(f"    {slug}: objective rows quoting rule 11: {cites}; A4 verdict {d['steps'].get('A4', {}).get('verdict')}")
# Two of rule 11's criteria in its order: largest minimum e (higher better), then smallest maximum
# of visible sentences (lower better). S and X are the not-determined row's option and another.
S, X = {"min_e": 0.40, "sentences": 3}, {"min_e": 0.55, "sentences": 4}
lex = (X["min_e"] > S["min_e"]) or (X["min_e"] == S["min_e"] and X["sentences"] < S["sentences"])
pareto = X["min_e"] >= S["min_e"] and X["sentences"] <= S["sentences"] and X != S
print(f"    S={S}, X={X}: rule 11's order ranks X above S: {lex}; brief 5's test (every row, no weights)"
      f" finds S dominated: {pareto}")

print("\n3. Stored drafts: furthest step (live instances)")
for f in sorted(git("ls-tree", "--name-only", C, "docs/ask-drafts/").split()):
    if f.endswith(".json"):
        d = json.loads(show(f))
        print(f"    {f.split('/')[-1]}: {sorted(d['steps'])}")
find(asks, r"\*\*Exit:\*\* with no pending decision", 60)
find(show("docs/theory/104-ordered-pick-objective-resolution.md"), r"\| Mixed signatures \(§1\)", 120)
find(note, r"### R7\. .*?\*\*Rule\.\*\* When the construction stops at an exit", 120)
print("    'pick-mixed-signatures' in note 105:", "pick-mixed-signatures" in note)
find(note, r"The drafts of note 104's later rounds", 200)

print("\n4. Editorial and handed-on quotes")
find(note, r"Mechanically, R3 stops", 120, "E1 ")
find(note, r"\| R6 \(note 111\) \|", 160, "E1 ")
find(note, r"An act that another beats on every reading", 60, "E2 ")
find(note, r"two readings of the sources give different values", 60, "E2 ")
find(note, r"A draft failed for D4 is not sent", 200, "E3 ")
find(note, r"Every round from 3 to 10", 160, "E5 ")
find(note, r"\*\*Status:\*\*.*?Governs:", 130, "E4 status line ")
idx = show("docs/theory/README.md")
find(idx, r"\| \[105\]\(105-usable-answers-resolution\.md\)", 200, "E4 index row ")
print("    'evaluation of a family' in the index row:",
      "evaluation of a family" in re.search(r"\| \[105\].*", idx).group(0))
find(n111, r"held from round 2 on", 0, "H1 ")
