#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 16 of note 105 (round 8, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-16-check.py [commit]

Reads git objects only (default commit ca73635f, round 8 on main). Prints:
  1. R6 case 4's end state beside §3 item 2 and R6's "Why", and reviews 5 F2 and 6 F1 on keeping
     a dominated status quo (B1);
  2. R6's reading (contexts) beside A4's "objective value" and the objective and operating-point
     rows of every stored draft with an A4: which objectives are stated per context and which
     aggregate over the operating point (B2); and a small table where the per-context class and
     a sourced sum objective disagree;
  3. R6's mechanism for an infinite family beside pick-star-ports's family and the three kinds
     A4's artefact may record (B3), and what the tool computes if (O_L) is entered as one option;
  4. the kind of the input row that holds rule 7(a) in the drafts R6 cites for its exclusion (E1);
  5. the "Why"'s description of reviews 13 and 14's checks beside their own method lines (E2);
  6. note 95 §4's sentence on keeping the draft, beside §7's withdrawal (E5);
  7. a brute-force check that weak dominance on a finite set always leaves an undominated option
     and that ties and dominance compose (what R6's closure needs).
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "ca73635f"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=420):
    m = re.search(pat, text)
    if not m:
        print("    NOT FOUND:", pat)
        return
    s = max(0, m.start() - 20)
    print("    …" + text[s:m.end() + width].replace("\n", " ") + "…")


n105 = show("docs/theory/105-usable-answers-resolution.md")
asks = show("docs/research-asks.md")
rev = lambda n: show(f"docs/reviews/theory/105-usable-answers-review-{n}.md")

print("1. Case 4's end state")
find(n105, r"4\. \*\*Refused\.\*\*", 560)
find(n105, r"An act that another beats on every reading is never chosen", 120)
find(n105, r"\*\*Why\.\*\* Dropping a dominated option needs no convention", 60)
find(rev(5), r"\*\*F2\. R6's fourth and fifth cases", 200)
find(rev(6), r"So\s+Milnor supports the opposite of the fifth case", 260)
find(rev(13), r"\*\*E5\. What the research note on a beaten status quo produces", 330)

print("\n2. Readings across contexts, against A4's objective value")
find(n105, r"- \*\*Readings\.\*\* A reading is one context", 300)
find(n105, r"Reading \"better\" across contexts is what the stored comparisons do", 120)
find(asks, r"\*\*Output: Claude's derivation, one part per option\.\*\*", 260)
for slug in ("pick-set-or-ordered", "pick-fixed-ports", "pick-star-ports", "pick-reading",
             "lesson-refusal-cap", "carrier-per-act", "regime-l-terminal-value"):
    d = json.loads(show(f"docs/ask-drafts/{slug}.json"))["steps"]
    print(f"  {slug}: A4 verdict {d.get('A4', {}).get('verdict')}")
    for r in d["A2"]["inputs"]:
        if r.get("kind") in ("objective", "operating point"):
            print(f"    {r['kind']:15} {r['name']:12} {str(r['value'])[:150]}")
# Two options over three contexts; the objective sums over the operating point.
X, Y = (3, 3, 0), (2, 2, 1)
geq = all(a >= b for a, b in zip(X, Y)); leq = all(a <= b for a, b in zip(X, Y))
kind = "dominates" if geq and X != Y else "dominated" if leq and X != Y else "ties" if X == Y else "unseparated"
print(f"  per-context class of X={X}, Y={Y}: {kind}; summed objective: X {sum(X)}, Y {sum(Y)}"
      " (the sourced aggregate separates; R6 records 'unseparated' and, with the status quo in one"
      " class and two classes, reaches case 3, an ask on a value the inputs already fix)")

print("\n3. Infinite families in the tool")
find(n105, r"- \*\*Families\.\*\*", 160)
find(n105, r"\*\*Mechanism\.\*\* The tool lists every remaining pair", 420)
find(n105, r"1\. \*\*First exit\.\*\*", 300)
d = json.loads(show("docs/ask-drafts/pick-star-ports.json"))["steps"]
for o in d["A1"]["options"]:
    if o.startswith("(O_L)") or o.startswith("(H_D)"):
        print("    option:", o)
print("    (O_L) evaluation:", d["A4"]["evaluations"][[k for k in d["A4"]["evaluations"] if k.startswith("(O_L)")][0]]["value"])
# If (O_L) is one entry that dominates every other remaining option (the only kinds are
# dominates / ties / unseparated), the closure leaves one class with one member: case 2.
opts = ["(H)", "(H*)", "(H_D)", "(O_L)"]
dom = {("(H*)", "(H)"), ("(H_D)", "(H*)"), ("(O_L)", "(H_D)")}
changed = True
while changed:
    changed = False
    for (a, b), (c, e) in itertools.product(list(dom), list(dom)):
        if b == c and (a, e) not in dom:
            dom.add((a, e)); changed = True
undom = [o for o in opts if not any(w != o and l == o for w, l in dom)]
print(f"  with (O_L) as one entry: undominated = {undom} -> case 2 decides '(O_L)', not the first exit")

print("\n4. Where rule 7(a) sits in the drafts R6 cites")
find(n105, r"- \*\*Exclusions first\.\*\*", 260)
for slug in ("pick-fixed-ports", "pick-set-or-ordered"):
    d = json.loads(show(f"docs/ask-drafts/{slug}.json"))["steps"]
    for r in d["A2"]["inputs"]:
        if "7(a)" in str(r["value"]):
            print(f"    {slug}: row '{r['name']}' kind {r['kind']}: {str(r['value'])[:90]}")
    s = [v for k, v in d["A4"]["evaluations"].items() if k.startswith("(S)")][0]["value"]
    print(f"    {slug}: (S) evaluation: {s[:120]}")
find(n105, r"`pick-set-or-ordered` \(S dominated", 80)

print("\n5. How the Why describes reviews 13 and 14's checks")
find(n105, r"reviews 13 and 14 checked", 160)
find(rev(13), r"and checks on 20,000 random tables", 140)
find(rev(14), r"It also checks by brute force, over all payoff tables", 200)

print("\n6. Note 95 §4 and the withdrawal")
find(show("docs/theory/95-puzzle-set-objective-resolution.md"), r"The draft is\s+kept with its A1", 120)
find(n105, r"`puzzle-set-standard` is withdrawn by this note", 520)

print("\n7. Weak dominance on finite sets (R6's closure)")
cases = bad = 0
for n_ctx in (1, 2, 3):
    vecs = list(itertools.product(range(3), repeat=n_ctx))
    for k in (2, 3, 4):
        for opts in itertools.combinations(vecs, k):
            cases += 1
            wd = lambda a, b: all(x >= y for x, y in zip(a, b)) and a != b
            und = [a for a in opts if not any(wd(b, a) for b in opts)]
            if not und:
                bad += 1
print(f"  {cases} finite option sets (1-3 contexts, values 0-2, 2-4 options): {bad} with no undominated option")
