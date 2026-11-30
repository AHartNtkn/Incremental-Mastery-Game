#!/usr/bin/env python3
"""Reproduce the quotes and the computations of theory review 26 of note 105 (round 13, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-26-check.py [commit]

Reads git objects only (default commit f07267c8, round 13 on main). Prints:
  1. B1: brief 5's dominance sentence at round 13 beside round 12's (cecd2964) and note 111 §2's,
     and a one-row, two-value example that the round-13 sentence, read as written, does not find
     dominated while round 12's and note 111's do;
  2. B2: the same sentence's order clause, and a two-row, two-instance example on which comparing
     rows first and comparing instances first give different verdicts;
  3. the stored drafts: their furthest step, operating-point instances and objective rows (live
     instances of B1 and B2);
  4. R4's exit beside ask.py's A5 parser and test, and research-asks.md A5's first bullet;
  5. the editorial items' quotes (E1 to E3) and the handed-on item (H1).
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "f07267c8"
PREV = "cecd2964"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=0, label=""):
    m = re.search(pat, text, re.S)
    if not m:
        print(f"    {label}NOT FOUND:", pat)
        return None
    print(f"    {label}…" + text[m.start():m.end() + width].replace("\n", " ") + "…")
    return m


note, prev, n111 = show(NOTE), show(NOTE, PREV), show(N111)
asks = show("docs/research-asks.md")

print("1. B1: where 'better' is required")
find(note, r"dominated means that another option is at least as good on every coordinate and better on one, "
           r"for every value A4 leaves open for a fact or a measured input", label="round 13: ")
find(prev, r"dominated means that another option is at least as good on every objective row.*?better somewhere",
     label="round 12: ")
find(n111, r"X \*\*dominates\*\* Y: at least as good at every reading, ahead at one", label="note 111 §2: ")
# one objective row, one instance, an open fact with two values v1, v2
S = {"v1": (1,), "v2": (1,)}
X = {"v1": (1,), "v2": (2,)}
geq = lambda a, b: all(x >= y for x, y in zip(a, b))
gt = lambda a, b: geq(a, b) and a != b
per_value = all(gt(X[v], S[v]) for v in S)                             # round 13 as written
global_ = all(geq(X[v], S[v]) for v in S) and any(gt(X[v], S[v]) for v in S)  # round 12, note 111
print(f"    S = {S}, X = {X}: round 13 (better at every value) -> dominated: {per_value}; "
      f"round 12 / note 111 (better at one value) -> dominated: {global_}")

print("\n2. B2: the sourced order and the places it applies at")
find(note, r"where an input row sources an order among rows.*?no other weighting is used", label="brief 5: ")
find(n111, r"Where an input row sources an order among objective rows.*?traded off at that reading\.", label="note 111 §2: ")
find(n111, r"and each instance A3 flags `operating_point`, unless an input row states an aggregate across them",
     label="note 111 §2: ")
# rows r1 before r2 (sourced order); two operating-point instances i1, i2; values[row][instance]
S2 = {"r1": (1, 1), "r2": (5, 5)}
X2 = {"r1": (2, 1), "r2": (0, 0)}
order = ["r1", "r2"]


def lex(a, b):  # +1 a ahead, -1 b ahead, 0 equal, None traded off (on a vector row)
    for r in order:
        if a[r] == b[r]:
            continue
        if geq(a[r], b[r]):
            return 1
        if geq(b[r], a[r]):
            return -1
        return None
    return 0


rows_first = lex(X2, S2)
inst = [lex({r: (X2[r][i],) for r in order}, {r: (S2[r][i],) for r in order}) for i in range(2)]
inst_first = all(v in (0, 1) for v in inst) and 1 in inst
print(f"    S = {S2}, X = {X2} (per instance i1, i2)")
print(f"    rows first (r1 over both instances, a tie passing to r2): X ahead = {rows_first == 1}")
print(f"    instances first (the order at each instance, then Pareto): per instance {inst} -> dominated = {inst_first}")

print("\n3. Stored drafts (live instances)")
for p in sorted(git("ls-tree", "--name-only", C, "docs/ask-drafts/").split()):
    if not p.endswith(".json"):
        continue
    d = json.loads(show(p)); s = d["steps"]
    ops = sum(1 for i in s.get("A3", {}).get("instances", []) if i.get("operating_point"))
    objs = [i["name"] for i in s.get("A2", {}).get("inputs", []) if i.get("kind") == "objective"]
    print(f"    {p.split('/')[-1]:28} furthest {max(s) if s else '-':3} op-instances {ops} objective rows {objs} "
          f"A4 verdict {s.get('A4', {}).get('verdict')}")

print("\n4. R4's exit and the tool as it stands")
find(note, r"The A5 parser refuses a second unknown as A5's exit, saving the draft \(R7\)", width=200, label="R4: ")
find(show("procedure/ask.py"), r"exactly one unknown per unseparated comparison of A4", label="ask.py: ")
find(show("procedure/tests/test_ask.py"), r"def test_one_unknown_per_comparison_and_a_derived_cut", width=120, label="test: ")
print("    commits f07267c8~2..f07267c8 touching ask.py or its tests:",
      git("log", "--oneline", f"{C}~2..{C}", "--", "procedure/ask.py", "procedure/tests/").strip() or "none")
find(asks, r"\*\*One unknown per unseparated comparison\.\*\*", width=80, label="research-asks.md A5: ")
find(note, r"A5's \"three unknowns\" sentence and A6's \"With several unknowns\" sentence struck", label="§7: ")

print("\n5. Editorial and handed on")
find(note, r"Governs: the research-ask construction \(docs/research-asks.md.*?A6's cells", label="E2, 105 status: ")
find(n111, r"Governs: .*?several-unknown sentences\)", label="H1, 111 status: ")
row = [l for l in show("docs/theory/README.md").splitlines() if l.startswith("| [111]")]
print("    H1, 111 index row:", row[0][:260] if row else "NOT FOUND")
b5 = re.search(r"^5\. \*\*Comparisons\.\*\*.*$", note, re.M).group(0)
print("    E3, brief 5 says what runs:", "runs" in b5)
print("    E3, round 13 commit message:", "what runs" in git("log", "-1", "--format=%B", C))
find(n111, r"A5's exit for a draft with several unknowns \(note 105 R4\) is reached only through case 7", label="H1, 111 §3: ")
print("    H1, note 111 names drafts failed at brief 5 as waiting on it:", "failed" in n111 and "brief 5" in n111
      and bool(re.search(r"brief 5[^.]*fail|fail[^.]*brief 5", n111)))
