#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 14 of note 105 (round 7, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-14-check.py [commit]

Reads git objects only (default commit c6bfcd3a, round 7 on main). Prints:
  1. R6's definition of "beats", its weak-dominance refusal and its "Why this scope" claim;
  2. the comparisons the stored drafts and sent ask record, which are "at least as good
     everywhere and better somewhere", not "strictly better everywhere": note 102's S,
     pick-fixed-ports (note 104 §4) and pick-star-ports (note 104 §5);
  3. research-asks.md A4's second exit as it stands, which those drafts took;
  4. a brute-force check that, under weak dominance, the dominating act is optimal under each of
     Milnor's four criteria whenever the dominated one is (so dropping it needs no convention);
  5. R5 (b)'s pointer to R6 for families, beside round 6's family sentence and round 7's R6;
  6. the two editorial carry-overs (puzzle-set-standard's references; A5/A6's several-unknowns
     sentences) and the stored drafts' A4 verdicts.
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "c6bfcd3a"
R6_PREV = "849a2b10"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=420):
    m = re.search(pat, text)
    if not m:
        print("    NOT FOUND:", pat)
        return
    s = max(0, m.start() - 40)
    print("    …" + text[s:m.end() + width].replace("\n", " ") + "…")


n105 = show("docs/theory/105-usable-answers-resolution.md")
asks = show("docs/research-asks.md")

print("1. R6 at", C)
find(n105, r"one \*\*beats\*\* the other", 80)
find(n105, r"\*\*Two undominated options where one is at least as good", 300)
find(n105, r"\*\*Why this scope\.\*\*", 520)
find(n105, r"- 102: S is beaten by option 2", 200)

print("\n2. What the stored comparisons record")
n102 = show("docs/theory/102-open-problem-pick-law-objective.md")
find(n102, r"The status quo \(S\) is dominated by option 2", 160)
for slug in ("pick-fixed-ports", "pick-star-ports", "pick-set-or-ordered"):
    d = json.loads(show(f"docs/ask-drafts/{slug}.json"))["steps"]
    a4 = d["A4"]
    print(f"  {slug}: status quo = {d['A1']['status_quo'][:40]}…; verdict = {a4['verdict']}")
    ev = a4["evaluations"]
    for k, v in (ev.items() if isinstance(ev, dict) else enumerate(ev)):
        print(f"    * {str(k)[:28]:28} {v['value'][:230]}")
    print("    derivation:", a4["derivation"][:420].replace("\n", " "))
n104 = show("docs/theory/104-ordered-pick-objective-resolution.md")
find(n104, r"5\. \*\*\(H\) is the maximum\.\*\*", 300)

print("\n3. research-asks.md A4's exits as they stand")
find(asks, r"There are three exits:", 520)

print("\n4. Weak dominance and Milnor's criteria (brute force over small payoff tables)")
vals = range(0, 3)
def crit(rows):
    k = len(rows[0])
    best = [max(r[j] for r in rows) for j in range(k)]
    out = {}
    out["Laplace"] = [sum(r) for r in rows]
    out["Wald"] = [min(r) for r in rows]
    out["Hurwicz(.5)"] = [0.5 * min(r) + 0.5 * max(r) for r in rows]
    out["Savage"] = [-max(best[j] - r[j] for j in range(k)) for r in rows]
    return out
checked = violations = wald_ties = 0
for k in (2, 3):
    states = list(itertools.product(vals, repeat=k))
    for X in states:
        for Y in states:
            if not (all(x >= y for x, y in zip(X, Y)) and any(x > y for x, y in zip(X, Y))):
                continue
            for Z in states:  # a third act, so optimal sets are taken among three
                rows = [X, Y, Z]
                for name, sc in crit(rows).items():
                    checked += 1
                    top = max(sc)
                    if sc[1] == top and sc[0] != top:
                        violations += 1
                    if name == "Wald" and sc[0] == sc[1] == top:
                        wald_ties += 1
print(f"    criterion-tables checked: {checked}; Y optimal while X is not: {violations}; "
      f"Wald optimal sets holding both X and Y: {wald_ties}")

print("\n5. Families")
find(n105, r"- \(b\) For each component", 260)
prev = show("docs/theory/105-usable-answers-resolution.md", R6_PREV)
find(prev, r"A finite family enters as its members", 120)
print("    round 7 R6 mentions 'family':",
      "family" in n105.split("### R6.")[1].split("### R7.")[0])

print("\n6. Carry-overs and stored A4 verdicts")
dec = show("docs/decisions.md")
find(dec, r"docs/ask-drafts/puzzle-set-standard\.json", 0)
find(show("docs/theory/95-puzzle-set-objective-resolution.md"), r"the A2 exit of the ask draft", 80)
find(n105, r"`puzzle-set-standard` is withdrawn by this note", 260)
find(asks, r"\"Exists, is finite and is attained\" is three", 120)
find(asks, r"With several unknowns, the rows follow A5's order", 0)
for f in sorted(git("ls-tree", "--name-only", C, "docs/ask-drafts/").split()):
    if f.endswith(".json"):
        d = json.loads(show(f))["steps"]
        print(f"    {f.split('/')[-1]:32} steps {','.join(d)}; A4 verdict:",
              d.get("A4", {}).get("verdict", "-"))
