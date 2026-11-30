"""Review 17 of note 105 (round 9, reader A): reproduces every quote and count the review cites.

Reads git objects only, at the reviewed commit. Run from the repository root:
    python3 docs/reviews/theory/105-usable-answers-review-17-check.py
"""
import itertools
import json
import subprocess

REV = "744c0b85"
NOTE = "docs/theory/105-usable-answers-resolution.md"


def show(path, rev=REV):
    return subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True,
                          check=True).stdout


def norm(s):
    return " ".join(s.split())


note = norm(show(NOTE))


def quote(label, text):
    ok = norm(text) in note
    print(f"  [{'ok' if ok else 'MISSING'}] {label}: {text[:110]}{'…' if len(text) > 110 else ''}")
    assert ok, text


print("Item 1. The quotes from round 9 (note 105 at", REV + ")")
for label, q in [
    ("Pairs, several rows", "With several objective rows, one option dominates another only if it does on every row, unless an input row sources an order among them"),
    ("Pairs, dominates", "one **dominates** the other (at least as good on every reading and better on at least one), they **tie** (equal on every reading), or they are **unseparated**"),
    ("Readings, per context", "Where the objective is stated per context (note 104's fidelity, a test per step), each context of the operating point is a separate reading."),
    ("Exclusions first", "An option that fails a sourced constraint (an input row of kind constraint) is dropped before any comparison"),
    ("Mechanism", "The tool lists every remaining pair"),
    ("Case 3", "Exactly two undominated classes, and the status quo is in one of them. Go on to A5 with one unknown for the pair."),
    ("Case 4", "the status quo is not among them (dominated, or excluded by a constraint), and exactly one undominated class with one member dominates the status quo"),
    ("Case 5", "or the status quo is out and no single option dominates it (several do, or it was excluded by a constraint and none dominates it)"),
    ("Case 5 end", "When the status quo is out and several options dominate it, every criterion Milnor compares would leave it"),
    ("Case 5 end", "the research note says that this keeps running an act that is dominated"),
    ("Families", "When the argument shows that every member is dominated by another member, the family is **unbounded**"),
    ("Mechanism, families", "for an infinite family, takes the stated argument as one entry"),
    ("102 on the cases", "the restart has options 1 and 2 with option 2 as the status quo: the third exit, whose not-determined row is option 2, undominated"),
    ("§6 R6 row", "then the ask on 1 against 2 has an undominated not-determined row"),
    ("§6 R3 row", "with R1's clause, \"act\" has two readings: A2's exit"),
    ("M1 after D1", "That is A2's exit, a pending input, not a question."),
    ("Readings, two readings", "Two readings of what a source says are not readings but A2's exit (R3)."),
    ("Why, rounds 2 to 6", "a convention for which of several dominating options to land (rounds 2 to 6 of this note tried four, and each failed review)"),
    ("On the cases, 104", "the narrower readings are dropped where note 104 drops them"),
]:
    quote(label, q)

ra = norm(show("docs/research-asks.md"))
for q in ["The objective is infinite, or ties, for every option at the operating point.",
          "a cut that cannot be derived means the comparison is not defined yet",
          "It is the single quantity whose value would separate the options."]:
    assert norm(q) in ra, q
print("  [ok] research-asks.md: A4's first exit, A5's unknown and A5's exit as quoted")

print("\nItem 2. pick-fixed-ports under round 9's several-rows sentence (B1, live)")
d = json.loads(show("docs/ask-drafts/pick-fixed-ports.json"))["steps"]
rows = [(r["name"], r["kind"]) for r in d["A2"]["inputs"] if r["kind"] == "objective"]
print("  objective rows:", rows)
fg = d["A4"]["free_guarantee"]
print("  free guarantee:", fg[:90], "…")
assert "Every ordered option decodes every stored step" in fg
print("  stored verdict:", d["A4"]["verdict"])
# Per-row relations from the stored evaluations. fidelity: (S) fails rule 7(a), every ordered
# option decodes every step (a tie among them). menus: the nesting the evaluations state.
opts = ["S", "H2-1", "H2", "H3", "H-", "H"]
ordered = opts[1:]
fid = {"S": 0, **{o: 1 for o in ordered}}            # one value: decodes every step or not
menus_better = {("H2", "H2-1"), ("H3", "H2"), ("H-", "H3"), ("H", "H-"),
                ("H", "H2-1"), ("H", "H2"), ("H", "H3")}
# close the menus order under transitivity (nested options, strictly larger somewhere)
changed = True
while changed:
    changed = False
    for (a, b), (c, e) in itertools.product(list(menus_better), repeat=2):
        if b == c and (a, e) not in menus_better:
            menus_better.add((a, e)); changed = True


def row_rel(row, a, b):
    """'dom' if a dominates b on the row, 'tie', 'rev' or None (unknown/unseparated)."""
    if row == "fidelity":
        return "dom" if fid[a] > fid[b] else "tie" if fid[a] == fid[b] else "rev"
    if a == "S" or b == "S":
        return None  # the draft gives no menus comparison with (S)
    return "dom" if (a, b) in menus_better else "rev" if (b, a) in menus_better else "tie"


def dominates_literal(a, b):
    # "dominates another only if it does on every row"
    return all(row_rel(r, a, b) == "dom" for r in ("fidelity", "menus"))


def dominates_pareto(a, b):
    rels = [row_rel(r, a, b) for r in ("fidelity", "menus")]
    if "rev" in rels or None in rels:
        return False
    return "dom" in rels and all(x in ("dom", "tie") for x in rels)


for name, dom in [("literal (on every row)", dominates_literal), ("Pareto (≥ on every row, > on one)", dominates_pareto)]:
    undom = [o for o in ordered if not any(dom(p, o) for p in ordered if p != o)]
    print(f"  {name}: undominated ordered options = {undom}")
print("  Under the literal sentence the five ordered options are pairwise unseparated: five classes,")
print("  the status quo (S) out, so case 5 (refused). Under Pareto (H) alone: the second exit, as stored.")

print("\nItem 3. A pair unseparated only across contexts or rows, with no input range (B2)")
X, Y = (1, 0), (0, 1)  # per-context values at the operating point, every input fixed
print("  X =", X, " Y =", Y, ": one input reading; neither dominates; status quo Y → case 3 builds an ask.")
print("  No value of any input changes either vector, so no answer about the inputs can separate them.")

print("\nItem 4. An excluded status quo under 'Exclusions first' (B3)")
options = {"S": None, "A": (2, 1), "B": (1, 2)}  # S fails a constraint row
remaining = [o for o in options if o != "S"]
pairs = list(itertools.combinations(remaining, 2))
print("  pairs the tool lists:", pairs, "— none holds S, so no option is recorded as dominating S;")
print("  case 4 cannot fire for an excluded S, and two classes {A}, {B} go to case 5.")

print("\nItem 5. An infinite family with undominated members (B4)")
print("  F_t = (t, 1 - t), t in [0, 1]: no member dominates another, so not 'unbounded';")
print("  entered as one entry it is one class, and with the status quo in another class, case 3 fires on 'F'.")
print("\nAll quotes found.")
