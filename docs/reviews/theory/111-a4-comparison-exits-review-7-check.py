#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 7 of note 111 (round 4, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-7-check.py [commit]

Reads git objects only (default commit 18a3d8d9: note 111 round 4 and note 109 after it).
Prints:
  0. the round-4 text each finding of reviews 5 and 6 is checked against, and reruns their
     tables (r5 2a, 2b; r6 B1, B2, B3) under round 4's cases 1 to 7;
  1. note 109 §2 item 5 and §2 item 2; a table with an unbounded part and an excluded option, where
     item 5's text lets the removing decision place the excluded option (B1);
  2. case 5, case 6, the S-out routing paragraph and note 109's scope; tables T1 and T2, where
     case 6 fires with S out on a traded-off pair outside C(S) while C(S) is two classes
     unseparated on an open fact (B2);
  3. the editorial items' quotes (E1 to E3).
The case function implements §2's cases 1 to 7 on finite tables with no infinite family; an
unbounded part is entered by hand where a table needs one (it is not computed).
"""
import re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "18a3d8d9"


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


# ---- §2 on finite tables: option -> {reading: tuple of coordinates}
def ge(x, y):
    return all(a >= b for a, b in zip(x, y))


def at(X, Y, r):
    a, b = ge(X[r], Y[r]), ge(Y[r], X[r])
    return "equal" if a and b else "X ahead" if a else "Y ahead" if b else "traded off"


def kind(X, Y):
    s = {at(X, Y, r) for r in X}
    if "traded off" in s:
        return "traded off"
    if "X ahead" in s and "Y ahead" in s:
        return "unseparated"
    return "X dominates" if "X ahead" in s else "Y dominates" if "Y ahead" in s else "tie"


def analyse(opts, S, excluded, fact=True):
    live = {k: v for k, v in opts.items() if k not in excluded}
    dom = {y for y in live for x in live if x != y and kind(live[x], live[y]) == "X dominates"}
    und = [k for k in live if k not in dom]
    classes = []
    for k in und:
        for c in classes:
            if kind(live[c[0]], live[k]) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S in excluded or S in dom
    if S in excluded:
        cs = classes
    elif S in dom:
        cs = [c for c in classes if kind(live[c[0]], live[S]) == "X dominates"]
    else:
        cs = None
    return live, classes, s_out, cs


def case(opts, S, excluded, fact=True):
    live, classes, s_out, cs = analyse(opts, S, excluded)
    K = lambda a, b: kind(live[a[0]], live[b[0]])
    if len(live) == 0:
        return 1, classes, cs
    if len(classes) == 1 and len(classes[0]) == 1:
        return 2, classes, cs
    if s_out and len(cs) == 1:
        return 3, classes, cs
    two = len(classes) == 2 and K(*classes) == "unseparated"
    outside_ok = s_out and len(cs) == 2 and K(*cs) == "unseparated" and all(
        all(at(live[o[0]], live[c[0]], r) == "traded off" for r in live[o[0]] for c in cs)
        for o in classes if o not in cs)
    if not fact and (two or outside_ok):
        return 4, classes, cs
    s_in = not s_out and any(S in c for c in classes)
    if fact and ((two and s_in) or outside_ok):
        return 5, classes, cs
    if any(K(a, b) == "traded off" for i, a in enumerate(classes) for b in classes[i + 1:]) or (
            len(classes) == 1 and len(classes[0]) > 1):
        return 6, classes, cs
    return 7, classes, cs


def run(name, opts, S, excluded=(), fact=True):
    c, classes, cs = case(opts, S, set(excluded), fact)
    print(f"    {name}: classes {classes}, C(S) {cs}, case {c}")
    return c


def safe_ask(opts, S, cs):
    """At each reading, the class the cut selects there (the one of C(S) ahead), and whether any
    other undominated option is ahead of it at that reading (case 5's Why's test)."""
    out = []
    for r in opts[S]:
        a, b = cs[0][0], cs[1][0]
        sel = a if at(opts[a], opts[b], r) == "X ahead" else b
        beaten = [o for o in opts if o not in (S, sel) and at(opts[o], opts[sel], r) == "X ahead"]
        out.append((r, sel, beaten))
    return out


print("0. Reviews 5 and 6 under round 4")
find(n111, r"1\. \*\*No feasible option\.\*\*", 200)
find(n111, r"5\. \*\*Third exit, built\.\*\*", 420)
find(n111, r"7\. \*\*Held\.\*\*", 260)
r = ("r1", "r2")
run("r5 2a (one coordinate)", {"S": {"r1": (0,), "r2": (0,)}, "A": {"r1": (2,), "r2": (1,)},
                              "B": {"r1": (1,), "r2": (2,)}, "D": {"r1": (3,), "r2": (-1,)}}, "S")
run("r5 2b", {"S": {"r1": (0, 0), "r2": (0, 0)}, "A": {"r1": (2, 2), "r2": (1, 1)},
              "B": {"r1": (1, 1), "r2": (2, 2)}, "D": {"r1": (3, -1), "r2": (3, -1)}}, "S")
run("r6 B1 before removal", {"S": {"r": (0, 0)}, "X": {"r": (2, 0)}, "Y": {"r": (0, 2)}}, "S")
run("r6 B1 after placing X (item 5 now)", {"X": {"r": (2, 0)}, "Y": {"r": (0, 2)}}, "X")
run("r6 B2 (S excluded, three classes)", {"S": {"a": (0,), "b": (0,), "c": (0,)},
    "A": {"a": (3,), "b": (2,), "c": (1,)}, "B": {"a": (1,), "b": (3,), "c": (2,)},
    "D": {"a": (2,), "b": (1,), "c": (3,)}}, "S", excluded={"S"})
run("r6 B3 (all excluded)", {"S": {"r": (0,)}, "X": {"r": (1,)}, "Y": {"r": (2,)}}, "S",
    excluded={"S", "X", "Y"})

print("\n1. Note 109 §2 item 5 and an excluded placement (B1)")
find(n109, r"5\. \*\*When another decision removes S\.\*\*", 1400)
find(n109, r"2\. Keeping an excluded S", 80)
find(n111, r"\*\*Exclusions\.\*\*", 160)
print("    T3: options S (dominated), X (fails a constraint row), and an unbounded part (P_L),\n"
      "    each member below the next, every member feasible and dominating S. No option is\n"
      "    undominated; X is compared with nothing, so no option dominates X. Another decision\n"
      "    removes S. Item 5's first sentence bars only dominated settings, its second applies\n"
      "    only where undominated options exist, and its exception ('every placement is\n"
      "    dominated') is read as covering every placement: X may be placed, breaking a sourced\n"
      "    row that every P_L meets.")

print("\n2. Case 6 with S out on a traded-off pair outside C(S) (B2)")
find(n111, r"6\. \*\*First exit, the objective does not rank\.\*\*", 200)
find(n111, r"\*\*When S is out and nothing is landed\.\*\*", 760)
find(n109, r"Only the positions where the objective", 300)
find(n109, r"3\. \*\*Which candidate is a choice", 120)
find(n111, r"so the ask is at least as good as holding", 60)
T1 = {"S": {"r1": (0, 0), "r2": (0, 0)}, "A": {"r1": (3, 3), "r2": (1, 1)},
      "B": {"r1": (1, 1), "r2": (3, 3)}, "D": {"r1": (2, 2), "r2": (4, -1)}}
c = run("T1", T1, "S")
_, _, _, cs = analyse(T1, "S", set())
for rr, sel, beaten in safe_ask(T1, "S", cs):
    print(f"      answer {rr}: selects {sel}, which dominates S; options ahead of it there: {beaten or 'none'}")
for o in ("A", "B"):
    print(f"      D against {o} by reading:", {rr: at(T1['D'], T1[o], rr) for rr in r})
T2 = {"S": {"r1": (0, 0), "r2": (0, 0)}, "A": {"r1": (3, 3), "r2": (1, 1)},
      "B": {"r1": (1, 1), "r2": (3, 3)}, "D": {"r1": (4, 4), "r2": (-1, -1)},
      "E": {"r1": (5, 0), "r2": (-1, -1)}}
run("T2", T2, "S")
_, _, _, cs = analyse(T2, "S", set())
print("      kinds: A-B", kind(T2["A"], T2["B"]), "| D-A", kind(T2["D"], T2["A"]),
      "| D-E", kind(T2["D"], T2["E"]), "| D-S", kind(T2["D"], T2["S"]))
for rr, sel, beaten in safe_ask(T2, "S", cs):
    print(f"      answer {rr}: selects {sel}; options ahead of it there: {beaten or 'none'}")

print("\n3. Editorial")
find(n111, r"- \*\*Coordinates\*\*", 520)
find(n111, r"- \*\*At one point\.\*\* A point is", 120)
find(n111, r"- \*\*Pair kinds\*\* over the readings", 140)
find(n111, r"4\. \*\*A2's exit, measure\.\*\*", 200)
find(n111, r"S, the set pick, is removed", 160)
find(n111, r"landing is a commit", 60)
