#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 8 of note 111 (round 4, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-8-check.py [commit]

Reads git objects only (default commit 18a3d8d9: note 111 and note 109 at the end of round 4).
Prints:
  0. reviews 5 and 6's tables (B1 to B3) run under round 4's cases 1 to 7;
  1. note 109 §2 item 5's two branches beside note 109 §2 item 2 and note 111's "Exclusions" (B1);
  2. two tables where S is dominated, C(S) is two classes unseparated on an open fact, and a third
     class is traded off with a candidate at some readings only: case 6 fires and the routing
     sends the position to note 109, whose premises are false there; the restart at each answer
     is computed (B2);
  3. the editorial items' quotes (E1 to E5).
The case function implements round 4's §2 cases on finite tables with no infinite family.
"""
import re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "18a3d8d9"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=260):
    m = re.search(pat, text, re.S)
    if not m:
        print("    NOT FOUND:", pat)
        return
    print("    …" + text[m.start():m.end() + width].replace("\n", " ") + "…")


n111 = show("docs/theory/111-a4-comparison-exits-resolution.md")
n109 = show("docs/theory/109-held-status-quo-resolution.md")


def at_least(x, y):
    return all(a >= b for a, b in zip(x, y))


def kind(X, Y):
    xa = ya = trade = False
    for r in X:
        ge, le = at_least(X[r], Y[r]), at_least(Y[r], X[r])
        if ge and not le:
            xa = True
        elif le and not ge:
            ya = True
        elif not ge and not le:
            trade = True
    if trade:
        return "traded off"
    if xa and ya:
        return "unseparated"
    return "X dominates" if xa else "Y dominates" if ya else "tie"


def traded_every_reading(X, Y):
    return all(not at_least(X[r], Y[r]) and not at_least(Y[r], X[r]) for r in X)


def cases(opts, S, excluded=()):
    """Round 4's cases 1-7 (no families; 'fact' readings, so case 4 never fires)."""
    live = {k: v for k, v in opts.items() if k not in excluded}
    if not live:
        return dict(case="1 (no feasible option)")
    dominated = {y for y in live for x in live if x != y and kind(live[x], live[y]) == "X dominates"}
    classes = []
    for k in [k for k in live if k not in dominated]:
        for c in classes:
            if kind(live[c[0]], live[k]) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S in excluded or S in dominated
    cs = classes if S in excluded else [c for c in classes if S in dominated and kind(live[c[0]], live[S]) == "X dominates"]
    pk = [kind(live[a[0]], live[b[0]]) for i, a in enumerate(classes) for b in classes[i + 1:]]
    others = [c for c in classes if c not in cs]
    if len(classes) == 1 and len(classes[0]) == 1:
        case = "2 (second exit)"
    elif s_out and len(cs) == 1:
        case = "3 (switch)"
    elif (len(classes) == 2 and pk == ["unseparated"] and not s_out) or (
            s_out and len(cs) == 2 and kind(live[cs[0][0]], live[cs[1][0]]) == "unseparated"
            and all(traded_every_reading(live[o[0]], live[c[0]]) for o in others for c in cs)):
        case = "5 (third exit, ask)"
    elif "traded off" in pk or (len(classes) == 1 and len(classes[0]) > 1):
        case = "6 (first exit)" + (" -> note 109 (S out)" if s_out else "")
    else:
        case = "7 (held)"
    return dict(classes=classes, S_out=s_out, C_S=cs, case=case)


def at(T, r):
    return {k: {r: v[r]} for k, v in T.items()}


print("0. Reviews 5 and 6's tables under round 4")
T = {"S": {"r1": (0,), "r2": (0,)}, "A": {"r1": (2,), "r2": (1,)}, "B": {"r1": (1,), "r2": (2,)}, "D": {"r1": (3,), "r2": (-1,)}}
print("  r5 2a (three classes pairwise unseparated, S dominated):", cases(T, "S")["case"])
T = {"S": {"r1": (0, 0), "r2": (0, 0)}, "A": {"r1": (2, 2), "r2": (1, 1)}, "B": {"r1": (1, 1), "r2": (2, 2)},
     "D": {"r1": (3, -1), "r2": (3, -1)}}
print("  r5 2b (D traded off with A and B at every reading):", cases(T, "S")["case"])
T = {"S": {"r": (0, 0)}, "X": {"r": (2, 0)}, "Y": {"r": (0, 2)}}
print("  r6 B1 before removal:", cases(T, "S")["case"])
print("  r6 B3 / r5 B3 (all excluded):", cases(T, "S", {"S", "X", "Y"})["case"])
T = {"S": {"r1": (9,), "r2": (9,), "r3": (9,)}, "A": {"r1": (3,), "r2": (2,), "r3": (1,)},
     "B": {"r1": (1,), "r2": (3,), "r3": (2,)}, "D": {"r1": (2,), "r2": (1,), "r3": (3,)}}
print("  r6 B2 (three classes, S excluded):", cases(T, "S", {"S"})["case"])

print("\n1. B1: note 109 §2 item 5 binds domination, not exclusion")
find(n109, r"5\. \*\*When another decision removes S\.\*\*", 1500)
find(n109, r"2\. Keeping an excluded S breaks", 80)
find(n111, r"\*\*Exclusions\.\*\*", 160)
find(n111, r"1\. \*\*No feasible option\.\*\*", 120)

print("\n2. B2: a non-candidate class traded off at some readings sends case 5's position to case 6")
find(n111, r"5\. \*\*Third exit, built\.\*\*", 420)
find(n111, r"6\. \*\*First exit, the objective does not rank\.\*\*", 200)
find(n111, r"7\. \*\*Held\.\*\* Otherwise", 260)
find(n111, r"Only the positions where the objective does not choose", 200)
find(n109, r"3\. \*\*Which candidate is a choice among undominated options that no fact separates\.\*\*", 60)
find(n109, r"It is not an ask\.", 120)
find(n111, r"\*\*A traded-off pair takes the first exit\*\*", 160)
for name, D in [("2a: D behind both at r1, traded off with both at r2", {"r1": (0.5, 0.5), "r2": (3, -1)}),
                ("2b: D ahead of both at r1, traded off with both at r2", {"r1": (3, 3), "r2": (3, -1)})]:
    T = {"S": {"r1": (0, 0), "r2": (0, 0)}, "A": {"r1": (2, 2), "r2": (1, 1)},
         "B": {"r1": (1, 1), "r2": (2, 2)}, "D": D}
    print(f"  {name}")
    print("    pairs:", {f"{a}-{b}": kind(T[a], T[b]) for a, b in [("A", "B"), ("A", "D"), ("B", "D"), ("D", "S")]})
    print("    round 4:", cases(T, "S"))
    for r in ("r1", "r2"):
        print(f"    restart after a correct answer '{r}':", cases(at(T, r), "S")["case"],
              cases(at(T, r), "S")["C_S"])

print("\n3. Editorial")
print("  E1: case 5 and the Why with S excluded")
find(n111, r"Each determined answer lands", 120)
find(n111, r"\*\*Cases 4 and 5 with S out\*\*", 200)
print("   round 3's text:")
find(show("docs/theory/111-a4-comparison-exits-resolution.md", "e7c4eec~1"), r"Each determined answer lands", 90)
print("  E2: lesson-refusal-cap against Families")
find(n111, r"A U that is one tied class", 90)
find(n111, r"the finite bounds \(an infinite family", 90)
print("  E3: item 5's place and scope")
find(n111, r"\*\*What runs\.\*\*", 500)
find(n109, r"\*\*Status:\*\*", 330)
find(n109, r"note 111 case 3 needs S dominated", 10)
find(n111, r"3\. \*\*Switch\.\*\* S is out", 10)
print("  E4: case 4's first branch against case 5's")
find(n111, r"either exactly two undominated classes are unseparated", 10)
find(n111, r"either exactly two undominated classes remain with", 10)
print("  E5: exclusions of a family's members")
find(n111, r"\*\*Exclusions\.\*\*", 160)
find(n111, r"A4's artefact lists: the exclusions", 120)
