#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 25 of note 105 (round 13, reader A).

    python3 -I docs/reviews/theory/105-usable-answers-review-25-check.py [commit]

Reads git objects only (default commit f07267c8, round 13 on main). Prints:
  1. B1: brief 5's dominance test at round 13 beside round 12's (cecd2964) and note 111's pair
     kinds; then two tables on which the two readings of round 13's sentence, and the two scopes
     of its order clause, give different verdicts;
  2. the round's answers to reviews 23 and 24 (R4's exit, R7's list, section 7's banners, the
     "what runs" sentence and where it sits);
  3. the editorial items' quotes (E1 to E4) and the handed-on item (H1);
  4. every stored draft's furthest step, A4 verdict, unseparated pairs and operating-point count;
     and whether ask.py or its tests changed in the round.
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "f07267c8"
PREV = "cecd2964"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
RA = "docs/research-asks.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=200, label=""):
    m = re.search(pat, text, re.S)
    if not m:
        print(f"    {label}NOT FOUND:", pat)
        return False
    print(f"    {label}…" + text[m.start():m.end() + width].replace("\n", " ") + "…")
    return True


note, prev, n111, ra = show(NOTE), show(NOTE, PREV), show(N111), show(RA)

print("1. B1: brief 5's dominance test")
find(note, r"dominated means that another option", 560, "round 13: ")
find(prev, r"dominated means that another option", 330, "round 12: ")
find(n111, r"X \*\*dominates\*\* Y", 60, "note 111: ")
find(n111, r"rows are compared in that order", 170, "note 111: ")


def geq(x, y):
    return all(a >= b for a, b in zip(x, y))


def gt(x, y):
    return geq(x, y) and any(a > b for a, b in zip(x, y))


# (a) One coordinate, two open values v1, v2. X equals S at v1 and is better at v2.
X = {"v1": (5,), "v2": (6,)}
S = {"v1": (5,), "v2": (5,)}
read_i = all(gt(X[v], S[v]) for v in X)                       # better on one, at every value
read_ii = all(geq(X[v], S[v]) for v in X) and any(gt(X[v], S[v]) for v in X)   # better somewhere
print("    (a) open values v1, v2; one coordinate; X =", X, "S =", S)
print(f"        reading (i), 'at least as good and better on one' at every value: dominated = {read_i}")
print(f"        reading (ii), at least as good everywhere, better at one value (round 12, note 111): dominated = {read_ii}")
# Every criterion of note 105 section 3 item 2 ranks X at least as high as S here.
laplace = (sum(X[v][0] for v in X) / 2, sum(S[v][0] for v in S) / 2)
maximin = (min(X[v][0] for v in X), min(S[v][0] for v in S))
print(f"        Laplace X {laplace[0]} vs S {laplace[1]}; maximin X {maximin[0]} vs S {maximin[1]}: S is never strictly preferred")


def lex(x, y):
    """Compare two row vectors lexicographically: 1 if x ahead, -1 if y ahead, 0 if equal."""
    for a, b in zip(x, y):
        if a != b:
            return 1 if a > b else -1
    return 0


# (b) Sourced order gain first, then bias; two operating-point instances i1, i2; no aggregate.
gain = {"X": (2, 1), "S": (1, 1)}
bias = {"X": (0, 0), "S": (0, 5)}
per_coord = [lex((gain["X"][i], bias["X"][i]), (gain["S"][i], bias["S"][i])) for i in range(2)]
coord_first = all(c >= 0 for c in per_coord) and any(c > 0 for c in per_coord)
row_gain = "ahead" if gt(gain["X"], gain["S"]) else ("tie" if gain["X"] == gain["S"] else "other")
row_first = row_gain == "ahead" or (row_gain == "tie" and gt(bias["X"], bias["S"]))
print("    (b) order 'gain first, then bias'; instances i1, i2; gain", gain, "bias", bias)
print(f"        order applied at each instance, then Pareto over instances: per instance {per_coord}, dominated = {coord_first}")
print(f"        order applied to rows, each row Pareto over instances (row first, as note 111's 'a tie on a row' reads): gain row {row_gain}, dominated = {row_first}")

print("\n2. Round 13's answers to reviews 23 and 24")
find(note, r"An ask has \*\*one unknown\*\*", 820, "R4: ")
find(note, r"The A5 parser refuses a second unknown", 260, "R4 mechanism: ")
find(note, r"\*\*Rule\.\*\* When the construction stops at an exit", 150, "R7: ")
find(note, r"### R7\. [^\n]*", 0, "R7 heading: ")
find(note, r"A5's \"three unknowns\" sentence and A6's \"With several unknowns\" sentence struck", 230, "section 7: ")
find(note, r"Either finding fails the ask", 220, "brief 5: ")
print("    'status quo runs' in brief 5:", "status quo runs" in note[note.find("5. **Comparisons.**"):note.find("**Why.** Every defect class")])
find(ra, r"\*\*One unknown per unseparated comparison\.\*\*", 60, "research-asks.md A5 (not in section 7's strike list): ")
find(ra, r"Some options remain unseparated", 20, "research-asks.md A4: ")
print("    commit message of the side commit:")
for line in git("log", "-1", "--format=%B", C).splitlines():
    if "what runs" in line:
        print("     ", line.strip())

print("\n3. Editorial and handed-on quotes")
find(note, r"Meanwhile the status quo runs", 120, "E1/E2: ")
find(ra, r"\*\*Exit:\*\* a cut that cannot be derived", 120, "E3, A5's exit today: ")
find(show("procedure/ask.py"), r"exactly one unknown per unseparated comparison of A4", 40, "E3/E4, ask.py A5: ")
find(show("procedure/ask.py"), r"list the unseparated comparisons as option pairs", 10, "E4, ask.py A4: ")
find(n111, r"Governs: ", 230, "H1, note 111 status: ")
find(n111, r"Note 105 R4 already limits", 160, "H1, note 111 section 3: ")

print("\n4. Stored drafts and the tool")
for path in sorted(p for p in git("ls-tree", "--name-only", C, "docs/ask-drafts/").split() if p.endswith(".json")):
    d = json.loads(show(path))
    s = d["steps"]
    a4 = s.get("A4", {})
    ops = sum(1 for i in s.get("A3", {}).get("instances", []) if i.get("operating_point"))
    print(f"    {path.split('/')[-1]:28} steps {','.join(sorted(s)):14} A4 {a4.get('verdict')!s:16} "
          f"unseparated {len(a4.get('unseparated', []) or [])} op-instances {ops}")
changed = git("diff", "--name-only", f"{C}~2", C).split()
print("    files changed in the round:", changed)
print("    procedure/ask.py or its tests changed:", any(p.startswith("procedure/") for p in changed))
