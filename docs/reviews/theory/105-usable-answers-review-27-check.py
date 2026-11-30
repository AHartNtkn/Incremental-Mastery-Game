#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 27 of note 105 (round 14, reader A).

    python3 -I docs/reviews/theory/105-usable-answers-review-27-check.py [commit]

Reads git objects only (default commit 42d5460a, round 14 on main). Prints:
  1. B1: brief 5's dominance test at round 14 beside round 13's (f07267c8) and note 111's;
     rule 11's "Feasibility first ... Then, in order"; pick-reading's per-context and aggregate
     rows; then a table on which round 14's order, applied at each context, and the order applied
     to a per-context row as a whole (note 111 section 2, review 26 B2's pass text) give opposite
     verdicts;
  2. the answers to reviews 25 and 26 (weak dominance, the scope across instances, R4's exit and
     trigger, A5's first bullet, R7's heading, the governs lines, "what runs");
  3. the editorial items' quotes (E1 to E4);
  4. every stored draft's furthest step, A4 verdict, unseparated pairs and operating-point count;
     the files the round changed.
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "42d5460a"
PREV = "f07267c8"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N15 = "docs/theory/15-skill-structure-formulation.md"
RA = "docs/research-asks.md"
IDX = "docs/theory/README.md"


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


note, prev, n111, n15, ra, idx = (show(NOTE), show(NOTE, PREV), show(N111), show(N15), show(RA),
                                  show(IDX))

print("1. B1: brief 5's dominance test and the scope of a sourced order")
find(note, r"Another option dominates it when", 700, "round 14: ")
find(prev, r"dominated means that another option", 330, "round 13: ")
find(n111, r"\*\*At one reading\*\*", 420, "note 111: ")
find(n111, r"X \*\*dominates\*\* Y", 60, "note 111: ")
find(n15, r"Feasibility first: rules", 260, "note 15 rule 11: ")
d = json.loads(show("docs/ask-drafts/pick-reading.json"))
for row in d["steps"]["A2"]["inputs"]:
    if row["name"] in ("fidelity", "evidence"):
        print(f"    pick-reading row {row['name']} ({row['kind']}): {row['value'][:170]}…")
find(n111, r"\*\*`pick-reading`\*\*", 520, "note 111 on pick-reading: ")


def lex(xs, ys):
    """Sourced order at one point: +1 X ahead, -1 S ahead, 0 equal."""
    for a, b in zip(xs, ys):
        if a != b:
            return 1 if a > b else -1
    return 0


# Rows in a sourced order: r1 stated per context (contexts c1, c2), then r2 an aggregate over
# contexts. One operating-point instance, no open value. X never worse on r1, better at c1.
X = {"r1": {"c1": 1, "c2": 1}, "r2": 0}
S = {"r1": {"c1": 0, "c2": 1}, "r2": 5}
print("    table: X r1 =", X["r1"], "r2 =", X["r2"], "| S r1 =", S["r1"], "r2 =", S["r2"])

# (i) Round 14: the order applied at each point (each context) separately.
per_point = [lex((X["r1"][c], X["r2"]), (S["r1"][c], S["r2"])) for c in ("c1", "c2")]
dom_i = all(v >= 0 for v in per_point) and any(v > 0 for v in per_point)
print(f"    (i) order at each context: verdicts {per_point}; S dominated: {dom_i}")


# (ii) Note 111 section 2: a per-context row compared as a whole, a tie on the row passing on,
# a row traded off across its contexts not passing.
def row_cmp(x, y):
    if isinstance(x, dict):
        ge = all(x[c] >= y[c] for c in x)
        le = all(x[c] <= y[c] for c in x)
        if ge and le:
            return 0
        if ge:
            return 1
        if le:
            return -1
        return None  # traded off across contexts
    return (x > y) - (x < y)


res = None
for r in ("r1", "r2"):
    v = row_cmp(X[r], S[r])
    if v != 0:
        res = v
        break
print(f"    (ii) row as a whole, in order: X against S = {res}; S dominated: {res == 1}")

print("\n2. Answers to reviews 25 and 26")
find(note, r"it is strictly better at one such point", 10, "25 B1/26 B1 weak dominance: ")
find(note, r"the order is applied at each of those points separately", 120, "25 B1/26 B2 scope: ")
find(note, r"When A4's artefact lists more than one unseparated comparison", 470, "25 E3/26 E1: ")
find(note, r"### R7\.[^\n]*", 0, "25 E2: ")
find(note, r"The count of unseparated comparisons is the author's A4 list", 190, "25 E4: ")
find(note, r"Governs: the research-ask construction", 200, "26 E2 status: ")
find(idx, r"\| \[105\]", 330, "26 E2 index: ")
find(n111, r"Governs: ", 250, "25 H1/26 H1 note 111: ")
find(note, r"Meanwhile the status quo runs, dominated", 110, "25 E1/26 E3 brief 5: ")
find(note, r"waits on note 111\. Meanwhile the status quo runs\.", 0, "25 E1 R4: ")
find(n111, r"Note 105 R8 brief 5|note 105 R8 brief 5", 200, "25 H2/26 H1 note 111 section 3: ")

print("\n3. Editorial items")
find(note, r"this replaces A5's first bullet", 330, "E1, R4 mechanism: ")
find(note, r"A5's first bullet \"One unknown per unseparated comparison\" kept", 80, "E1, section 7: ")
find(note, r"A5's for a second unknown \(R4\)", 20, "E2, R7: ")
find(note, r"so the author never writes a second unknown", 0, "E2, R4: ")
find(note, r"replaces \"every objective row\" there", 0, "E3: ")
msg = git("log", "-1", "--format=%B", C)
find(msg, r"The defect commit before this also moved", 120, "E4, side commit message: ")
print("    defect commit's diff touches R4's 'Meanwhile' sentence:",
      "Meanwhile the status quo runs" in git("show", f"{C}~1", "--", NOTE))
find(ra, r"\*\*One unknown per unseparated comparison\.\*\*", 60, "research-asks A5: ")

print("\n4. Stored drafts and the tool")
for path in sorted(p for p in git("ls-tree", "--name-only", C, "docs/ask-drafts/").split() if p.endswith(".json")):
    dd = json.loads(show(path))
    s = dd["steps"]
    a4 = s.get("A4", {})
    ops = sum(1 for i in s.get("A3", {}).get("instances", []) if i.get("operating_point"))
    print(f"    {path.split('/')[-1]:28} steps {','.join(sorted(s)):14} A4 {a4.get('verdict')!s:16} "
          f"unseparated {len(a4.get('unseparated', []) or [])} op-instances {ops}")
changed = git("diff", "--name-only", f"{C}~2", C).split()
print("    files changed in the round:", changed)
