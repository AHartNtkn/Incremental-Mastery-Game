#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 4 of note 111 (round 2, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-4-check.py [commit]

Reads git objects only (default commit 2dde6f69: note 111 round 2 and note 109 as it rescopes).
Prints:
  1. case 1's text, the mechanism's value record and the regime-l rerun, beside the stored objective
     row (gain, then bias relative to g*); runs a two-option table where both options are below g*
     at every reading, so case 1 fires on the bias while the row's order ranks them on gain (B1);
  2. the family records' four answers; runs review 1 B4(a)'s two-ended part from those answers and
     from the members themselves (B2);
  3. note 111's single test routing every S-out stop to note 109, case 5's end state, case 6's
     not-determined row, note 109's scope, §2 item 3 and §3, and CLAUDE.md rule 2's follow-ups (B3);
  4. note 109 §1 and §3 on pick-star-ports beside note 104 §5's interim and §6's hand-on, and the
     renderer's set pick (B4);
  5. the editorial items' quotes (E1 to E4).
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "2dde6f69"
NINF = float("-inf")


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
claude = show("CLAUDE.md")
draft = lambda s: json.loads(show(f"docs/ask-drafts/{s}.json"))["steps"]


def lex_at_least(x, y):
    """One objective row stated as an order (gain, then bias): x at least as good as y."""
    return x >= y  # Python tuples compare lexicographically


def kind(X, Y):
    rs = X.keys()
    xa = [r for r in rs if lex_at_least(X[r], Y[r]) and X[r] != Y[r]]
    ya = [r for r in rs if lex_at_least(Y[r], X[r]) and X[r] != Y[r]]
    if not xa and not ya:
        return "tie"
    if xa and not ya:
        return "X dominates"
    if ya and not xa:
        return "Y dominates"
    return "unseparated"


print("1. Case 1 on a row stated as an order (B1)")
find(n111, r"1\. \*\*First exit, infinite\.\*\*")
find(n111, r"each option's value or finiteness at the operating point", 80)
find(n111, r"`regime-l-terminal-value`\*\*?: its stored A4", 420)
for r in draft("regime-l-terminal-value")["A2"]["inputs"]:
    if r["name"] == "objective":
        print("    stored objective row:", r["value"])
for o, ev in draft("regime-l-terminal-value")["A4"]["evaluations"].items():
    print("    stored", o[:3], "finite:", ev["finite"], "|", ev["value"][-120:])
# Two options, neither gain-optimal at any reading (g* = 20), gains derived apart.
X = {"r1": (19.90, NINF), "r2": (19.95, NINF)}
Y = {"r1": (19.85, NINF), "r2": (19.88, NINF)}
every_inf = all(v[1] == NINF for T in (X, Y) for v in T.values())
print("    toy: X gains 19.90/19.95, Y 19.85/19.88, g* = 20; bias -inf for both at both readings")
print("    case 1 test on the bias (as the regime-l rerun reads 'value'):", every_inf, "-> first exit")
print("    pair kind under the row's order (gain, then bias):", kind(X, Y), "-> one class: case 2 decides X")

print("\n2. Family records against a two-ended unbounded part (B2)")
find(n111, r"For each family and each option outside it, A4 records both directions", 420)
find(n111, r"A member of the part is not dropped", 260)
n = range(1, 200)
P = [(1 - 1 / k, 0.0) for k in n]
Q = [(0.0, 1 - 1 / k) for k in n]
A, B = (1.0, 0.0), (0.0, 1.0)
dom = lambda x, y: all(a >= b for a, b in zip(x, y)) and x != y
fam = P + Q


def record(opt):
    d = [dom(opt, m) for m in fam]
    return "all" if all(d) else "none" if not any(d) else "some"


print("    records: A dominates", record(A), "members; B dominates", record(B), "members")
left = [m for m in fam if not (dom(A, m) or dom(B, m))]
print("    members no option dominates, from the members themselves:", len(left), "-> part dropped whole, A and B left (case 6)")
print("    from the four answers alone ('some', 'some'): the dropped set is not named -> part kept (case 4) or no case")

print("\n3. Where an S-out stop is routed (B3)")
find(n111, r"Whenever a case stops with S out and no setting landed", 380)
find(n111, r"If the project cannot measure it, or a measurement leaves the range across the flip", 200)
find(n111, r"When S is out, the not-determined row lands nothing", 260)
find(n109, r"Governs: what replaces", 120)
find(n109, r"Where S is out and exactly two candidates are unseparated on an open fact", 200)
find(n109, r"3\. \*\*Which candidate is a choice among undominated options that no fact separates\.\*\*", 300)
find(n109, r"It is not an ask\.", 360)
find(n109, r"Where no such source exists, the held state is permanent", 120)
find(claude, r"its outcome table, and send follow-ups", 60)

print("\n4. pick-star-ports: what runs once note 104 lands (B4)")
find(n109, r"- `pick-star-ports`: S is dominated", 200)
find(n109, r"On the stored instance, note 104", 120)
find(n111, r"no undominated option is left and C\(S\) is empty|No undominated option is left", 160)
find(n104, r"\*\*The interim: what the published law runs at `\*` ports meanwhile\.\*\*", 520)
find(n104, r"Its cost is stated\.", 220)
find(n104, r"2\. Publish \(H\) as the `ports` law", 260)
find(n104, r"3\. Make `ItemView\.tsx`'s pick an ordered group", 120)
print("    pick-star-ports A1 decided:", draft("pick-star-ports")["A1"]["decided"][:120])
find(show("interfaces/src/render/ItemView.tsx"), r"\(ordered \? sameSeq : sameSet\)", 40)
find(n111, r"A4 never lands a dominated or excluded S", 160)

print("\n5. Editorial")
find(n111, r"each determined answer lands a candidate at least as good as S on every reading", 120)
find(n111, r"With S out and both classes candidates, every determined answer lands an option better than S", 100)
find(n109, r"in case 6, only its not-determined row", 40)
find(n111, r"the stored derivation's \"every answer would land in a no-decision row\" is A6's exit", 120)
print("    stored regime-l reason:", re.search(r"\*\*What a question could still separate\.\*\*[^\n]*",
      draft("regime-l-terminal-value")["A4"]["derivation"]).group(0))
find(n111, r"U as one tied class is a best member", 200)
find(n111, r"N = k|the finite bounds tie", 120)
print("    lesson-refusal-cap options:", draft("lesson-refusal-cap")["A1"]["options"][2:])
find(n111, r"The tool refuses the stored A4 until that value is measured or argued", 60)
