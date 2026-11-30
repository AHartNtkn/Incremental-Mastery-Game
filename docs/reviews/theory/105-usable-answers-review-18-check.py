#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 18 of note 105 (round 9, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-18-check.py [commit]

Reads git objects only (default commit 744c0b85, round 9 on main). Prints:
  1. R6's several-rows clause beside its definition of "dominates", the round's commit message,
     and the objective rows and A4 evaluations of pick-fixed-ports and pick-star-ports; then runs
     R6's closure on both drafts' stated per-row comparisons, once with the clause as written
     ("dominates ... on every row") and once as Pareto over rows (B1);
  2. R6 case 5 beside section 3 item 2 and W1's rule on which inputs count; and, over every
     three-act table with 2 or 3 readings and values 0 to 3 where X1 and X2 both dominate S and
     are unseparated, how often each of Milnor's four criteria ranks S below each Xi, and how
     often S is among its optima (B2);
  3. R6's "Exclusions first" and its mechanism beside case 4's and case 5's excluded status quo
     (B2);
  4. R6's "Readings" beside A3's operating-point instances and the stored drafts with several
     (B3);
  5. R6's mechanism for an infinite family beside a family whose members are mutually
     unseparated (B4);
  6. the editorial items' quotes (E1 to E6).
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "744c0b85"
NOTE = "docs/theory/105-usable-answers-resolution.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=400):
    m = re.search(pat, text, re.S)
    if not m:
        print("    NOT FOUND:", pat)
        return
    s = max(0, m.start() - 10)
    print("    …" + text[s:m.end() + width].replace("\n", " ") + "…")


note = show(NOTE)
draft = lambda s: json.loads(show(f"docs/ask-drafts/{s}.json"))["steps"]

# ---------------------------------------------------------------- 1
print("1. Several objective rows (B1)")
find(note, r"\*\*Pairs\.\*\*", 640)
print("   Round 9's commit message:")
find(git("log", "-1", "--format=%B", "3c0338f5"), r"several\s+objective rows", 60)
print("   R6 'On the cases' for note 104:")
find(note, r"Note 104's comparisons \(", 520)
for s in ("pick-fixed-ports", "pick-star-ports"):
    d = draft(s)
    rows = [(r["name"], r["kind"]) for r in d["A2"]["inputs"] if r["kind"] == "objective"]
    print(f"   {s}: objective rows {rows}")
    print("     free guarantee:", d["A4"]["free_guarantee"][:200])
    print("     verdict stored:", d["A4"]["verdict"])

# Stated comparisons, encoded per row from the drafts' A4 text:
#  fidelity: every ordered option decodes every stored and sampled step (free guarantee), so the
#            ordered options are equal on that row at every reading;
#  menus:    nested, each narrower option strictly below a wider one at the contexts listed and
#            above it nowhere.
# A context group per adjacent pair is enough to show the classes.
def classes(opts, rows, mode):
    """rows: name -> {option: vector over readings}; mode 'literal' or 'pareto'."""
    def dom_row(a, b, r):
        x, y = rows[r][a], rows[r][b]
        return all(p >= q for p, q in zip(x, y)) and any(p > q for p, q in zip(x, y))
    def geq_row(a, b, r):
        return all(p >= q for p, q in zip(rows[r][a], rows[r][b]))
    def dom(a, b):
        if mode == "literal":
            return all(dom_row(a, b, r) for r in rows)
        return all(geq_row(a, b, r) for r in rows) and any(dom_row(a, b, r) for r in rows)
    undominated = [o for o in opts if not any(dom(p, o) for p in opts if p != o)]
    return undominated


def nested(names):
    n = len(names)
    # option i has information i at contexts where it is the wider of a listed pair
    return {o: [min(i, k + 1) for k in range(n - 1)] for i, o in enumerate(names)}

fixed = ["(H2-1)", "(H2)", "(H3)", "(H-)", "(H)"]
rows_fixed = {"fidelity": {o: [1] * 4 for o in fixed}, "menus": nested(fixed)}
for mode in ("literal", "pareto"):
    u = classes(fixed, rows_fixed, mode)
    exit_ = "second exit, decide " + u[0] if len(u) == 1 else f"{len(u)} undominated classes: case 5, refused"
    print(f"   pick-fixed-ports ordered options, {mode:7s}: undominated {u} -> {exit_}")

star = ["(H)", "(H*r)", "(H*)", "(H_D)"] + [f"(O_{L})" for L in range(1, 9)]
rows_star = {"fidelity": {o: [1] * (len(star) - 1) for o in star}, "menus": nested(star)}
for mode in ("literal", "pareto"):
    u = classes(star, rows_star, mode)
    fam = [o for o in star if o.startswith("(O_")]
    # unbounded: every member of the family dominated by another member (checked on the truncation,
    # all but its last member)
    def dom_any(a, b):
        r = rows_star
        if mode == "literal":
            return all(all(p >= q for p, q in zip(r[k][a], r[k][b])) and any(p > q for p, q in zip(r[k][a], r[k][b])) for k in r)
        return all(all(p >= q for p, q in zip(r[k][a], r[k][b])) for k in r) and any(any(p > q for p, q in zip(r[k][a], r[k][b])) for k in r)
    unb = all(any(dom_any(m2, m1) for m2 in fam if m2 != m1) for m1 in fam[:-1])
    print(f"   pick-star-ports ordered options (O_L truncated at L=8), {mode:7s}: "
          f"{len(u)} undominated; (O_L) unbounded: {unb}")

# ---------------------------------------------------------------- 2
print("\n2. Case 5 keeps a dominated status quo (B2)")
find(note, r"5\. \*\*Refused\.\*\*", 900)
find(note, r"An act that another beats on every reading is never chosen", 10)
wc = show("docs/workflow-correction.md")
find(wc, r"An\s+input the tool's own rules reach", 330)
find(show("docs/reviews/theory/105-usable-answers-review-16.md"), r"Where\s+several\s+do,\s+state\s+what\s+runs", 120)

def crit(table):
    """table: act -> tuple over readings. Returns each criterion's optimum set."""
    acts = list(table)
    k = len(next(iter(table.values())))
    best = [max(table[a][j] for a in acts) for j in range(k)]
    score = {
        "Laplace": {a: sum(table[a]) for a in acts},
        "maximin": {a: min(table[a]) for a in acts},
        "Hurwicz(1/2)": {a: (min(table[a]) + max(table[a])) / 2 for a in acts},
        "minimax regret": {a: -max(best[j] - table[a][j] for j in range(k)) for a in acts},
    }
    return {c: (s, {a for a in acts if s[a] == max(s.values())}) for c, s in score.items()}

def dominates(x, y):
    return all(p >= q for p, q in zip(x, y)) and any(p > q for p, q in zip(x, y))

n = 0
below = {c: 0 for c in ("Laplace", "maximin", "Hurwicz(1/2)", "minimax regret")}
s_opt = dict.fromkeys(below, 0)
s_unique = dict.fromkeys(below, 0)
for k in (2, 3):
    vals = list(itertools.product(range(4), repeat=k))
    for S in vals:
        for X1 in vals:
            if not dominates(X1, S):
                continue
            for X2 in vals:
                if not dominates(X2, S) or dominates(X1, X2) or dominates(X2, X1) or X1 == X2:
                    continue
                n += 1
                for c, (sc, opt) in crit({"S": S, "X1": X1, "X2": X2}).items():
                    if sc["X1"] >= sc["S"] and sc["X2"] >= sc["S"]:
                        below[c] += 1
                    if "S" in opt:
                        s_opt[c] += 1
                        if opt == {"S"}:
                            s_unique[c] += 1
print(f"   tables with X1, X2 both dominating S and mutually unseparated: {n}")
for c in below:
    print(f"     {c:15s}: every Xi ranked >= S in {below[c]}; S among optima {s_opt[c]}; S unique optimum {s_unique[c]}")

# ---------------------------------------------------------------- 3
print("\n3. An excluded status quo (B2)")
find(note, r"\*\*Exclusions first\.\*\*", 200)
find(note, r"4\. \*\*Switch, then restart\.\*\*", 230)
find(note, r"\*\*Mechanism\.\*\* The tool lists every remaining pair", 120)
d = draft("lesson-refusal-cap")
print("   lesson-refusal-cap status quo:", d["A1"]["status_quo"])

# ---------------------------------------------------------------- 4
print("\n4. Several operating-point instances (B3)")
find(note, r"\*\*Readings\.\*\*", 560)
find(show("docs/research-asks.md"), r"They must include the simplest instance", 120)
for s in ("regime-l-terminal-value", "lesson-refusal-cap"):
    for r in draft(s)["A2"]["inputs"]:
        if r["kind"] == "operating point":
            print(f"   {s}: {r['name']}: {r['value'][:200]}")
find(show("docs/reviews/theory/105-usable-answers-review-16.md"), r"A related point to settle", 330)

# ---------------------------------------------------------------- 5
print("\n5. An infinite family that is not unbounded (B4)")
find(note, r"\*\*Families\.\*\*", 120)
find(note, r"\*\*Mechanism\.\*\* The tool lists", 420)
find(show("docs/reviews/theory/105-usable-answers-review-16.md"), r"give a family entry its own kinds", 330)
fam = {f"F_{t}": (t, 10 - t) for t in range(11)}
und = [a for a in fam if not any(dominates(fam[b], fam[a]) for b in fam if b != a)]
print(f"   F_t = (t, 10 - t), t = 0..10: {len(und)} of {len(fam)} members undominated, none tied; "
      "entered as one entry, the family is one class")

# ---------------------------------------------------------------- 6
print("\n6. Editorial")
print("   E1 pick-reading's objective rows and R6's claim:")
for r in draft("pick-reading")["A2"]["inputs"]:
    if r["kind"] == "objective":
        print(f"     {r['name']}: {r['value'][:160]}")
find(note, r"At `\*` ports, \(O_L\) is unbounded", 120)
print("   E2 R8 brief 5 and R6's residual:")
find(note, r"5\. \*\*Comparisons\.\*\*", 300)
find(note, r"\*\*Residual\.\*\* Whether each pair's kind is right", 300)
print("   E3 case 4's 'only option':")
find(note, r"and it is the only option that is", 80)
print("   E4 case 4 with a tied dominating class, beside case 3's parenthesis:")
find(note, r"exactly one undominated class with one member dominates", 20)
find(note, r"a class with tied members is followed by the first exit", 40)
print("   E5 the first exit's gloss:")
find(note, r"so the objective has no attained best", 40)
print("   E6 does case 4 save, and how is its decision recorded? R7 and A4's second exit:")
find(note, r"computes the exit or the refusal, and saves the draft at either", 20)
find(note, r"\*\*Rule\.\*\* When the construction stops at an exit", 200)
find(show("docs/research-asks.md"), r"\*\*The derivation separates the options\.\*\*", 90)
