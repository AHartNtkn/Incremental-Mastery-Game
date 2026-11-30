#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 2 of note 111 (round 1, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-2-check.py [commit]

Reads git objects only (default commit cecd2964: note 111 at 48b7096a with the small fixes of
cecd2964). Prints:
  1. case 7's text and Why beside case 6, CLAUDE.md rule 2 and review 8 F1; runs note 111's cases on
     a table where the status quo is dominated by two candidates unseparated on one open fact, and
     compares the ask that case 7 refuses with the held state, reading by reading (B1);
  2. the mechanism's records for a family against outside options; computes the case for
     `pick-star-ports` from exactly those records, and again with the missing direction
     (a member of the unbounded part dominating an outside option) added (B2);
  3. case 1's text; a two-reading table where case 1's exit depends on whether "every option's
     value is infinite" must hold at every reading or at some; `regime-l-terminal-value`'s stored
     A4, whose minus infinity holds only where neither planner is gain-optimal (B3);
  4. the closing sentence on "S out and no setting landed", note 109's Governs line, and a table
     where case 1 stops with an excluded status quo (B4);
  5. the editorial items' quotes (E1 to E4), with `interfaces/src/engine/session.ts`'s bound.
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "cecd2964"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N109 = "docs/theory/109-held-status-quo-resolution.md"
INF = float("-inf")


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


n111, n109 = show(N111), show(N109)
draft = lambda s: json.loads(show(f"docs/ask-drafts/{s}.json"))["steps"]


# ---- note 111 §2 on a finite table: options -> {reading: tuple of coordinates} ----------------
def at_least(x, y):
    return all(a >= b for a, b in zip(x, y))


def kind(X, Y):
    """'dom' X dominates Y, 'domd' Y dominates X, 'tie', 'traded', 'unsep' (note 111 'Pair kinds')."""
    rs = X.keys()
    if any(not at_least(X[r], Y[r]) and not at_least(Y[r], X[r]) for r in rs):
        return "traded"
    xa = [r for r in rs if at_least(X[r], Y[r]) and X[r] != Y[r]]
    ya = [r for r in rs if at_least(Y[r], X[r]) and X[r] != Y[r]]
    if not xa and not ya:
        return "tie"
    if xa and not ya:
        return "dom"
    if ya and not xa:
        return "domd"
    return "unsep"


def case(opts, S, excluded=(), unbounded_left=False, infinite_rule=None, dominated_extra=()):
    """The first of note 111's cases 1-7 that applies (families reduced to the flag unbounded_left)."""
    live = {k: v for k, v in opts.items() if k not in excluded}
    if infinite_rule and infinite_rule(live):
        return "1 first exit, infinite"
    dominated = {y for x in live for y in live if x != y and kind(live[x], live[y]) == "dom"}
    dominated |= set(dominated_extra)
    und = [k for k in live if k not in dominated]
    classes = []
    for k in und:
        for c in classes:
            if kind(live[k], live[c[0]]) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S in excluded or S in dominated
    if s_out:
        cands = classes if S in excluded else [c for c in classes if any(kind(live[m], live[S]) == "dom" for m in c)]
    if len(classes) == 1 and len(classes[0]) == 1 and not unbounded_left:
        return f"2 second exit: decide {classes[0][0]}"
    if s_out and len(cands) == 1:
        return f"3 switch: land {cands[0]}"
    pairs = [kind(live[a[0]], live[b[0]]) for a, b in itertools.combinations(classes, 2)]
    if unbounded_left or "traded" in pairs or (len(classes) == 1 and len(classes[0]) > 1):
        return "4 first exit, the objective does not rank"
    if len(classes) == 2 and pairs == ["unsep"] and not s_out:
        return "6 third exit: ask"
    return f"7 held ({len(classes)} classes, S {'out' if s_out else 'in'}, {len(cands) if s_out else '-'} candidates)"


print("== 1. Case 7 refuses an ask whose determined answers each land a candidate (B1)")
find(n111, r"7\. \*\*Held\.\*\*", 520)
find(n111, r"6\. \*\*Third exit, built\.\*\*", 330)
find(n111, r"\*\*An unseparated pair over an open fact\*\*", 260)
find(n111, r"\*\*Case 3\*\* needs no convention", 470)
find(n109, r"3\. Which candidate is a choice", 320)
find(show("CLAUDE.md"), r"\*\*A decision or ambiguity that a well-defined question can clear up", 200)
find(show("docs/reviews/theory/105-usable-answers-review-8.md"), r"or \(ii\) state\s+that a dominated status quo never reaches an ask", 160)
# readings: an open fact P (A4 could not derive it), false at r0 and true at r1; one coordinate
T = {"S": {"r0": (0,), "r1": (0,)}, "X1": {"r0": (2,), "r1": (1,)}, "X2": {"r0": (1,), "r1": (2,)}}
print("    table:", T)
print("    kinds: X1/S", kind(T["X1"], T["S"]), "| X2/S", kind(T["X2"], T["S"]), "| X1/X2", kind(T["X1"], T["X2"]))
print("    note 111 gives case", case(T, "S"))
for r in ("r0", "r1"):
    best = max(("X1", "X2"), key=lambda k: T[k][r])
    print(f"    at {r}: the cell holding {r} selects {best} = {T[best][r]}, S = {T['S'][r]}, held runs S")
print("    not determined: S runs, as in the held state. So the ask's act is at least as good as")
print("    holding at every reading and every answer, and better whenever an answer is determined.")
print("    the same table with the flip over a measured input meets case 5, which has no S condition:")
find(n111, r"5\. \*\*A2's exit, measure\.\*\*", 160)

print("\n== 2. A4 records a family against an outside option in one direction only (B2)")
find(n111, r"For each family and each option outside it", 260)
find(n111, r"### Mechanism", 470)
find(n111, r"\*\*`pick-star-ports`\*\*", 330)
ps = draft("pick-star-ports")
for o in ps["A1"]["options"]:
    print("    option:", o[:90])
print("    (O_L) value:", ps["A4"]["evaluations"][[k for k in ps["A4"]["evaluations"] if k.startswith("(O_L)")][0]]["value"])
print("    (H_D) value:", ps["A4"]["evaluations"][[k for k in ps["A4"]["evaluations"] if k.startswith("(H_D)")][0]]["value"])
# finite options on `menus` at two populated '*' contexts, nested; S below every ordered option on fidelity
fin = {"S": {"r": (0, 0, 0)}, "H": {"r": (1, 1, 1)}, "H*": {"r": (1, 2, 2)}, "H_D": {"r": (1, 3, 3)}}
# (O_L) is the family: U empty, every member an unbounded part; no outside option dominates every member
print("    from the records the mechanism lists (pairs among options; for (O_L): U empty, no option")
print("    dominates every member):", case(fin, "S", unbounded_left=True))
print("    with the missing record, 'a member of the unbounded part dominates (H_D), (H*), (H)':",
      case(fin, "S", unbounded_left=True, dominated_extra=("H_D", "H*", "H")))
print("    note 111's own result for the draft: case 4, C(S) empty")

print("\n== 3. Case 1 does not say at which readings the values must be infinite (B3)")
find(n111, r"1\. \*\*First exit, infinite\.\*\*", 200)
find(n111, r"a \*\*fact the inputs fix that A4's recorded derivation leaves open\*\*", 200)
find(n111, r"\*\*`regime-l-terminal-value`\*\*", 200)
rl = draft("regime-l-terminal-value")
for k, v in rl["A4"]["evaluations"].items():
    print("    ", k[:40], "| finite:", v["finite"], "|", v["value"][-120:])
find(rl["A4"]["derivation"], r"\*\*The bias criterion ties\.\*\*", 520)
find(show("docs/reviews/theory/105-usable-answers-review-19.md"), r"Check the result on\s+`regime-l-terminal-value`", 80)
T3 = {"X": {"r0": (INF,), "r1": (5,)}, "Y": {"r0": (INF,), "r1": (3,)}}
some = lambda live: any(all(v[r][0] == INF for v in live.values()) for r in next(iter(live.values())))
every = lambda live: all(all(v[r][0] == INF for v in live.values()) for r in next(iter(live.values())))
print("    toy: an open fact false at r0 (both minus infinity), true at r1:", T3)
print("    case 1 read 'at some reading':", case(T3, "Y", infinite_rule=some))
print("    case 1 read 'at every reading':", case(T3, "Y", infinite_rule=every))

print("\n== 4. Cases 1 and 5 can stop with S out and nothing landed (B4)")
find(n111, r"Wherever a case ends with S out and no setting landed", 220)
find(n109, r"Governs:", 150)
T4 = {"S": {"r": (INF,)}, "A": {"r": (INF,)}, "B": {"r": (INF,)}}
print("    S excluded by a constraint, A and B infinite:",
      case(T4, "S", excluded=("S",), infinite_rule=every), "; S runs, excluded, no setting landed")

print("\n== 5. Editorial")
print("  E1 lesson-refusal-cap: what runs")
find(n111, r"\*\*`lesson-refusal-cap`\*\*", 380)
find(n109, r"In each, S runs today", 90)
find(show("interfaces/src/engine/session.ts"), r"export const REFUSED_PER_SITE = \d+;", 0)
find(show("docs/decisions.md"), r"## 2026-11-26\. A lesson item allows three tries at each commit site", 700)
print("    stored status quo:", draft("lesson-refusal-cap")["A1"]["status_quo"])
print("  E2 'landed' for a tied class")
find(n111, r"landing is a commit that changes what the landing places hold", 0)
find(n111, r"The class is landed and recorded", 90)
find(n111, r"With tied members, the decision narrows to the class", 170)
print("  E3 'two undominated classes are traded off'")
find(n111, r"4\. \*\*First exit, the objective does not rank\.\*\*", 200)
print("  E4 case 5 when the project cannot measure the input")
find(n111, r"That input is measured where the project can measure it", 80)
