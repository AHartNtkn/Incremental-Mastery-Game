#!/usr/bin/env python3
"""Reproduce the quotes and small tables of theory review 5 of note 111 (round 3, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-5-check.py [commit]

Reads git objects only (default commit 8b179e36: note 111 round 3 and note 109 in its own commit).
Prints:
  1. note 109 §2 item 5 and note 111's "What runs" beside note 105 §3 item 2's "never chosen" and
     note 111's Why; runs a table where a removing decision may land a dominated option (B1);
  2. note 111's S-out routing paragraph, cases 3, 5 and 6 and note 109's scope; runs §2's cases
     (finite options, no families) on two tables where S is dominated by two classes unseparated
     on an open fact and a third class sits beside them (B2);
  3. a table where every option fails a constraint row (B3);
  4. the editorial items' quotes (E1 to E4).
"""
import json, re, subprocess, sys
from itertools import combinations

C = sys.argv[1] if len(sys.argv) > 1 else "8b179e36"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=300):
    m = re.search(pat, text, re.S)
    if not m:
        print("    NOT FOUND:", pat)
        return
    print("    …" + text[m.start():m.end() + width].replace("\n", " ") + "…")


n111 = show("docs/theory/111-a4-comparison-exits-resolution.md")
n109 = show("docs/theory/109-held-status-quo-resolution.md")
n105 = show("docs/theory/105-usable-answers-resolution.md")
dec = show("docs/decisions.md")
draft = lambda s: json.loads(show(f"docs/ask-drafts/{s}.json"))["steps"]


# --- §2's comparison and cases, for finite option sets with no families -------------------------
def at_reading(x, y):
    """x, y: tuples of coordinate values at one reading. Returns 'ahead', 'behind', 'equal', 'traded'."""
    ge = all(a >= b for a, b in zip(x, y))
    le = all(a <= b for a, b in zip(x, y))
    if ge and le:
        return "equal"
    if ge:
        return "ahead"
    if le:
        return "behind"
    return "traded"


def kind(X, Y):
    """X, Y: dict reading -> tuple. Pair kind of §2's 'Pair kinds'."""
    rs = [at_reading(X[r], Y[r]) for r in X]
    if "traded" in rs:
        return "traded"
    if all(k == "equal" for k in rs):
        return "tie"
    if "ahead" in rs and "behind" in rs:
        return "unseparated"
    return "X dominates" if "ahead" in rs else "Y dominates"


def case(opts, S, excluded, flip="fact"):
    """opts: name -> {reading: tuple}; S: name; excluded: set of names. Returns (case, detail)."""
    live = [o for o in opts if o not in excluded]
    dominated = {o for o in live for p in live if p != o and kind(opts[p], opts[o]) == "X dominates"}
    und = [o for o in live if o not in dominated]
    classes = []
    for o in und:
        for c in classes:
            if kind(opts[o], opts[c[0]]) == "tie":
                c.append(o)
                break
        else:
            classes.append([o])
    s_out = S in excluded or S in dominated
    if S in excluded:
        CS = classes
    elif S in dominated:
        CS = [c for c in classes if kind(opts[c[0]], opts[S]) == "X dominates"]
    else:
        CS = None
    pairs = {(a[0], b[0]): kind(opts[a[0]], opts[b[0]]) for a, b in combinations(classes, 2)}
    info = f"classes={classes} S_out={s_out} C(S)={CS} pairs={pairs}"
    if len(classes) == 1 and len(classes[0]) == 1:
        return 1, info
    if s_out and CS is not None and len(CS) == 1:
        return 2, info
    if any(k == "traded" for k in pairs.values()) or (len(classes) == 1 and len(classes[0]) > 1):
        return 3, info
    two = len(classes) == 2 and list(pairs.values()) == ["unseparated"]
    if two and flip == "input":
        return 4, info
    if two and flip == "fact" and ((not s_out) or sorted(map(tuple, CS)) == sorted(map(tuple, classes))):
        return 5, info
    return 6, info


print("1. B1: what a removing decision may land")
find(n109, r"5\. \*\*When another decision removes S", 700)
find(n111, r"When another decision's landing removes S", 200)
find(n111, r"\*\*\"Never chosen\"\*\*", 300)
find(n105, r"never chosen", 200)
find(dec, r"At a `\*` port the interim runs", 200)
print("   Table: two readings, one coordinate. Held decision H: S dominated by A and B; D dominated by A.")
H = {"S": {"r1": (0,), "r2": (0,)}, "A": {"r1": (3,), "r2": (1,)},
     "B": {"r1": (1,), "r2": (3,)}, "D": {"r1": (2,), "r2": (1,)}}
print("   kinds: A vs D:", kind(H["A"], H["D"]), "; D vs S:", kind(H["D"], H["S"]))
print("   held case:", case(H, "S", set()))
print("   A decision that removes S may, by item 5, put D in its place, stated 'not derived, with its")
print("   cost': A is at least as good as D at every reading and ahead at r1, so every criterion of")
print("   note 105 §3 item 2 rejects D against A.")

print("\n2. B2: S-out routing against the case order")
find(n111, r"\*\*When S is out and nothing is landed\.\*\*", 700)
find(n111, r"3\. \*\*First exit, the objective does not rank\.\*\*", 200)
find(n111, r"5\. \*\*Third exit, built\.\*\*", 250)
find(n111, r"6\. \*\*Held\.\*\*", 250)
find(n109, r"Governs:", 200)
find(n109, r"Note 111 routes those positions", 400)
print("   Table 2a: one coordinate, readings differ in an open fact. A, B dominate S; D does not.")
T2a = {"S": {"r1": (0,), "r2": (0,)}, "A": {"r1": (2,), "r2": (1,)},
       "B": {"r1": (1,), "r2": (2,)}, "D": {"r1": (3,), "r2": (-1,)}}
print("   ", case(T2a, "S", set()))
print("   Table 2b: two coordinates. A, B dominate S, unseparated on the fact; D traded off with each.")
T2b = {"S": {"r1": (0, 0), "r2": (0, 0)}, "A": {"r1": (2, 2), "r2": (1, 1)},
       "B": {"r1": (1, 1), "r2": (2, 2)}, "D": {"r1": (3, -1), "r2": (3, -1)}}
print("   ", case(T2b, "S", set()))
print("   In both, C(S) is two classes separated by an open fact, so the routing paragraph sends the")
print("   position to 'case 5's ask and its follow-ups', which case 5 does not build; note 109's scope")
print("   ('nothing separating the candidates') does not take it.")
print("   In 2b an ask on the fact selects A at r1 and B at r2, each dominating S and traded off with D,")
print("   which is what case 2 lands past when C(S) is one class.")

print("\n3. B3: every option fails a constraint row")
T3 = {"S": {"r1": (0,)}, "A": {"r1": (1,)}, "B": {"r1": (2,)}}
print("   ", case(T3, "S", {"S", "A", "B"}))
find(n111, r"Claude's research note on the decision looks for sources that exclude or separate", 200)
find(n109, r"What can supply the source", 500)

print("\n4. Editorial")
print("  E1:")
find(n111, r"A U that is one tied class is a best member", 120)
find(n111, r"\*\*`lesson-refusal-cap`\*\*", 400)
print("  E2:")
d = draft("regime-l-terminal-value")
for row in d["A2"]["inputs"]:
    if row["kind"] == "constraint":
        print("    constraint row:", row["name"], "|", row["value"][:140])
find(n111, r"O1 is the only option", 120)
print("  E3:")
print(git("show", "-s", "--format=%B", "e2542f43").split("Co-Authored")[0])
print(git("show", "-s", "--format=%B", "8b179e36").split("Co-Authored")[0])
print("  E4:")
find(n111, r"it dominates S, or meets the constraint S fails, and it is the only candidate", 60)
