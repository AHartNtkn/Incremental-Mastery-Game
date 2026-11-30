#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 6 of note 111 (round 3, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-6-check.py [commit]

Reads git objects only (default commit 8b179e36: note 111 round 3 at e2542f43 and note 109 after it).
Prints:
  0. the round-3 text each earlier finding (review 3 B1, B2; review 4 B1 to B4) is checked against;
  1. note 109 §2 item 5 beside note 109 §2 item 1, note 111's Why and "What runs"; runs a table
     where S is removed by another decision while two undominated candidates remain, and the
     setting item 5 lets that decision place is dominated by a candidate (B1);
  2. case 6, the S-out routing paragraph and note 109 §3; runs three classes pairwise unseparated
     on one open fact with S excluded, which the routing sends to note 109 (B2);
  3. a table where every option fails a constraint row: no case but case 6 applies, and the S-out
     routing names no route (B3);
  4. the editorial items' quotes (E1 to E5).
The case function implements §2's cases on finite tables with no infinite family.
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "8b179e36"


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
n104 = show("docs/theory/104-ordered-pick-objective-resolution.md")
n46 = show("docs/theory/46-the-learning-objective.md")
draft = lambda s: json.loads(show(f"docs/ask-drafts/{s}.json"))["steps"]


# ---- §2 on finite tables: option -> {reading: tuple of coordinates}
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
    if xa:
        return "X dominates"
    if ya:
        return "Y dominates"
    return "tie"


def cases(opts, S, excluded):
    live = {k: v for k, v in opts.items() if k not in excluded}
    dominated = {y for y in live for x in live if x != y and kind(live[x], live[y]) == "X dominates"}
    und = [k for k in live if k not in dominated]
    classes = []
    for k in und:
        for c in classes:
            if kind(live[c[0]], live[k]) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S in excluded or S in dominated
    if S in excluded:
        cs = classes
    elif S in dominated:
        cs = [c for c in classes if kind(live[c[0]], live[S]) == "X dominates"]
    else:
        cs = []
    pk = [kind(live[a[0]], live[b[0]]) for i, a in enumerate(classes) for b in classes[i + 1:]]
    if len(classes) == 1 and len(classes[0]) == 1:
        case = "1 (decide)"
    elif s_out and len(cs) == 1:
        case = "2 (switch)"
    elif "traded off" in pk or (len(classes) == 1 and len(classes[0]) > 1):
        case = "3 (first exit)"
    elif len(classes) == 2 and pk == ["unseparated"]:
        case = "4 or 5 (by what the flipping readings differ in)"
    else:
        case = "6 (held)"
    return dict(classes=classes, S_out=s_out, C_S=cs, case=case)


print("0. Round-3 text each earlier finding is checked against")
for pat in [r"\*\*Exclusions\.\*\*", r"\*\*`regime-l-terminal-value`\*\*", r"\*\*The candidates\*\* C\(S\)",
            r"\*\*Infinite values\*\*", r'A record that does not state which members \("some"\)',
            r"\*\*When S is out and nothing is landed\.\*\*", r"\*\*What runs\.\*\*"]:
    find(n111, pat, 420)
print("  note 46 §7's struck clause:")
find(n46, r"~~δ = 1/180 stays", 260)
d = draft("regime-l-terminal-value")
print("  regime-l `discount` row:", [i["value"] for i in d["A2"]["inputs"] if i["name"] == "discount"])
print("  regime-l constraint rows (O1 must meet each for case 1):",
      [i["name"] for i in d["A2"]["inputs"] if i["kind"] == "constraint"])

print("\n1. B1: note 109 §2 item 5 lets the removing decision place a dominated setting")
find(n109, r"5\. \*\*When another decision removes S\.\*\*", 520)
find(n109, r"1\. Keeping a dominated S is never better", 260)
find(n111, r"\*\*Dropping a dominated option\*\*", 200)
find(n111, r"\*\*\"Never chosen\"\*\*", 300)
# one reading, two coordinates; S removed by another decision (treated as no longer an option)
T = {"S": {"r": (0, 0)}, "X": {"r": (2, 0)}, "Y": {"r": (0, 2)}, "Z": {"r": (1, 0)}}
print("  before removal, S dominated:", cases(T, "S", set()))
print("  Z against X:", kind(T["X"], T["Z"]), "| Z against Y:", kind(T["Y"], T["Z"]))
print("  item 5 places no bound on what the removing decision lands: Z, dominated by X, is allowed;"
      " every criterion that satisfies strong domination ranks X above Z")
print("  after Z is placed and the held decision restarts with Z as S:",
      cases({k: v for k, v in T.items() if k != "S"}, "Z", set()))

print("\n2. B2: more than two classes with S out go to note 109, whose route says 'not an ask'")
find(n111, r"6\. \*\*Held\.\*\*", 600)
find(n111, r"only candidates that nothing separates", 200)
find(n109, r"It is not an ask\.", 420)
find(n109, r"Where no such source exists, the held state is permanent", 120)
# one coordinate, three readings of one open fact; S excluded
T = {"S": {"r1": (9,), "r2": (9,), "r3": (9,)},
     "A": {"r1": (3,), "r2": (2,), "r3": (1,)},
     "B": {"r1": (1,), "r2": (3,), "r3": (2,)},
     "D": {"r1": (2,), "r2": (1,), "r3": (3,)}}
print("  pairs:", {f"{a}-{b}": kind(T[a], T[b]) for a, b in [("A", "B"), ("A", "D"), ("B", "D")]})
print("  S excluded:", cases(T, "S", {"S"}))
print("  every pair is separated by the open fact (each reading orders them), so the routing's"
      " 'nothing separates' is false here, and note 109 §3 calls it a criterion question")
T2 = {k: v for k, v in T.items()}
print("  same table with S feasible and undominated (S = A's values):",
      cases({**T2, "S": T["A"]}, "S", set()))

print("\n3. B3: every option fails a constraint row")
T = {"S": {"r": (1,)}, "X": {"r": (2,)}, "Y": {"r": (3,)}}
print("  S, X, Y all excluded:", cases(T, "S", {"S", "X", "Y"}))
find(n111, r"Otherwise: more than two", 400)
find(n109, r"traded off, tied with no fact between them", 140)
print("  round 2's note 109 item 3 listed it:")
find(show("docs/theory/109-held-status-quo-resolution.md", "a51411d1"), r"or none at all beside an unbounded part", 40)

print("\n4. Editorial")
print("  E1: pick-star-ports, what runs now")
find(n111, r"S, the set pick, is removed by note 104", 330)
find(n104, r"Until the translate stage carries out §6's fix, \(S\) still runs", 60)
find(n109, r"that clause is what runs at `\*` ports once", 120)
item = show("interfaces/src/render/ItemView.tsx")
find(item, r"const ordered = ", 100)
print("  E2: a tied class whose members a fact separates")
find(n111, r"a determined one that narrows to a tied class", 120)
find(n111, r"they \*\*tie\*\*", 60)
print("  E3: the Why's account of case 6")
find(n111, r"\*\*Case 6\*\* holds what needs", 420)
print("  E4: regime-l's O1 against the other constraint rows")
find(n111, r"O1 is the only option", 80)
print("  E5: note 109's commit body cites note 103 R3 for splitting by note")
print("   ", git("log", "-1", "--format=%b", C).splitlines()[0])
find(show("docs/theory/103-rounds-per-note-resolution.md"), r"\*\*R3 \(measurements M14 and M15\)\.\*\*", 200)
