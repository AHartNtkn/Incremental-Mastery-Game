"""Review 19 of note 105 (round 10, reader A): reproduces every quote and computation the review cites.

Reads git objects only, at the reviewed commit. Run from the repository root:
    python3 docs/reviews/theory/105-usable-answers-review-19-check.py
"""
import itertools
import json
import subprocess

REV = "eb466178"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N109 = "docs/theory/109-held-status-quo-resolution.md"


def show(path, rev=REV):
    return subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True,
                          check=True).stdout


def norm(s):
    return " ".join(s.split())


TEXTS = {
    "105": norm(show(NOTE)),
    "109": norm(show(N109)),
    "asks": norm(show("docs/research-asks.md")),
    "107": norm(show("docs/theory/107-review-overhead-and-materiality-resolution.md")),
    "r8": norm(show("docs/reviews/theory/105-usable-answers-review-8.md")),
    "r17": norm(show("docs/reviews/theory/105-usable-answers-review-17.md")),
}


def quote(src, label, text):
    ok = norm(text) in TEXTS[src]
    print(f"  [{'ok' if ok else 'MISSING'}] {src} {label}: {text[:100]}{'…' if len(text) > 100 else ''}")
    assert ok, text


print("Item 1. B1: what a reading is, what an unknown is, and what an answer narrows")
for src, label, q in [
    ("105", "R6 readings", "A reading is a value of each input that is still uncertain, within its sourced range (an interval an input row gives, as note 96's range of d)."),
    ("105", "R6 preamble", "An answer to an ask can narrow the first and never the second"),
    ("105", "R6 unseparated", "they are **unseparated**: at every reading one is at least as good as the other, X ahead at one reading and Y at another. An answer that narrows the readings can separate them."),
    ("105", "R3", "Each unknown is a quantity or proposition on A3's domain whose value the input rows fix: anyone who accepts every row gets the same value."),
    ("105", "R3 attempt", "the ask goes only for a comparison A4 cannot separate after a recorded attempt."),
    ("105", "brief 5", "that what separates or trades off each pair is named correctly as an uncertain input or a coordinate"),
    ("105", "mechanism", "its derivation, which names the reading or coordinate that separates or trades off"),
    ("105", "Why", "An answer narrows the readings"),
    ("asks", "A5", "It is the single quantity whose value would separate the options. It is defined on A3's domain from A2's inputs"),
    ("107", "measured not asked", "t_p is this project's own process time, so it is measured (M2), not asked."),
    ("r8", "review 8 F1", "For a pair left unseparated by a fact A4 could not derive, which is the only kind of pair R3 lets an ask be about, A4 has no per-reading values"),
]:
    quote(src, label, q)

print("\n  Round 9's pair kinds ended in a residual class; round 10's do not:")
r9 = norm(show(NOTE, "744c0b85"))
q9 = "they **tie** (equal on every reading), or they are **unseparated**."
assert q9 in r9, q9
print(f"  [ok] round 9 (744c0b85): {q9}")

print("\n  The four kinds need the comparison at each reading. One reading, comparison unknown:")
# At the single reading r0 (every input fixed), the comparison of X and Y is one of four values,
# fixed by the inputs but not derived. Possible worlds w: which value the inputs in fact give.
per_reading = ["X ahead", "Y ahead", "equal", "traded off"]


def kind(comparisons):  # R6's pair kinds over a list of per-reading comparisons
    if "traded off" in comparisons:
        return "traded off"
    if all(c == "equal" for c in comparisons):
        return "tie"
    xa, ya = "X ahead" in comparisons, "Y ahead" in comparisons
    if xa and ya:
        return "unseparated"
    return "X dominates" if xa else "Y dominates"


worlds = ["X ahead", "Y ahead"]  # e.g. 'X's bias is finite' true / false, not derived by A4
print("   world (value the inputs fix) -> R6 kind with one reading:")
for w in worlds:
    print(f"     {w:10s} -> {kind([w])}")
print("   R6 needs one of these from the author; A4 has not derived which world holds,")
print("   and 'unseparated' needs two readings, which one fixed input set does not give.")
assert {kind([w]) for w in worlds} == {"X dominates", "Y dominates"}
assert all(kind([w]) != "unseparated" for w in per_reading)

print("\n  regime-l-terminal-value's stored A4: values turn on a fact A4 left open")
d = json.loads(show("docs/ask-drafts/regime-l-terminal-value.json"))
ev = d["steps"]["A4"]["evaluations"]
for k, v in ev.items():
    s = v["value"]
    assert "nothing shows either planner is" in s
    print(f"   {k[:2]}: ...{s[s.index('Bias'):][:110]}")

print("\nItem 2. B2: an infinite family with one undominated member and an endless chain")
for src, label, q in [
    ("105", "best member", "**best member** m (m at least as good as every member at every reading)"),
    ("105", "unbounded", "**unbounded** (every member dominated by another member)"),
    ("105", "frontier", "**frontier** (anything else: two or more members undominated within the family)"),
    ("105", "mechanism", "counts classes (a frontier as at least two)"),
    ("105", "case 1", "or an unbounded family remains"),
    ("105", "case 3", "Exactly two undominated classes, unseparated, and the status quo is feasible and in one of them."),
]:
    quote(src, label, q)

# Readings r1, r2. Family over t in [0, 1): F_0 = m = (5, 0); F_t = (t, t) for t > 0.
# Exact argument: for 0 < s < t, F_t dominates F_s; m against F_t: m ahead at r1, F_t at r2.
# Grid check of the same, on t = k/1000, k = 1..999.
m = (5.0, 0.0)
chain = [(k / 1000, k / 1000) for k in range(1, 1000)]
fam = [m] + chain


def geq(a, b):
    return all(x >= y for x, y in zip(a, b))


def dom(a, b):
    return geq(a, b) and a != b


undominated = [a for a in fam if not any(dom(b, a) for b in fam)]
# On the grid the last chain member is undominated only because the grid is finite; over [0, 1)
# every F_t has F_t' with t' > t, so only m is undominated.
und_exact = [a for a in undominated if a == m]
print(f"   undominated on the grid: m and the grid's last point {undominated[-1]}; over t in [0,1): m only")
assert m in undominated
best = all(geq(m, b) for b in fam)
every_dominated = not und_exact  # False: m is undominated
print(f"   m is a best member: {best}; every member dominated: {every_dominated};"
      f" undominated members: 1 (not 'two or more')")
assert not best and not every_dominated
print("   m against a chain member: m ahead at r1 (5 > t), the member ahead at r2 (t > 0): unseparated")
# Criteria: Laplace (mean) picks m; maximin has no attained best over the family (sup 1, never reached).
lap = max(fam, key=lambda a: sum(a) / 2)
print(f"   Laplace best: {lap}; maximin over the chain: sup 1 not attained, m's min is 0")
assert lap == m

print("\nItem 3. E1: which A3 instances are operating-point instances in the draft R6 cites")
quote("105", "coordinates", "each operating-point instance A3 names (`regime-l-terminal-value`'s L1, L2 and L3)")
for inst in d["steps"]["A3"]["instances"]:
    print(f"   {inst['name']}: simplest={inst['simplest']}, operating_point={inst['operating_point']}")
quote("asks", "A4 exits", "The objective is infinite, or ties, for every option at the operating point.")

print("\nItem 4. E2: the 'Why' on traded-off pairs")
quote("105", "Why", "a traded-off pair stays traded off at the readings where it is, so no answer decides it")
# Two readings: traded off at r1, X ahead at r2. An answer 'r2 holds' separates the pair.
print("   readings r1: traded off, r2: X ahead ->", kind(["traded off", "X ahead"]),
      "; an answer ruling out r1 leaves", kind(["X ahead"]))

print("\nItem 5. E3: a sourced order with a row stated per context")
quote("105", "order", "rows are compared in that order instead, each tie passing to the next row")

print("\nItem 6. E4: note 109's route when narrowing fails")
for src, label, q in [
    ("109", "positions", "more than two undominated classes, pairwise unseparated;"),
    ("109", "question", "In the last two, the status quo is out and no single option is derived to replace it."),
    ("109", "route", "That is a question about procedure only (CLAUDE.md rule 9), and a well-defined one"),
    ("105", "§3 item 2", "among acts none of which is dominated, no criterion meets all the natural requirements at once (the same paper), so choosing one is a convention, which the project takes only from a source"),
    ("105", "R3 A2 exit", "If no source defines such a term, or two readings of the sources give different values, the term is a pending input: A2's exit, not a question."),
]:
    quote(src, label, q)

print("\nItem 7. Findings of reviews 17 and 18 against round 10")
for src, label, q in [
    ("105", "Pareto", "X is at least as good as Y when it is at least as good on every coordinate."),
    ("105", "traded off kind", "they are **traded off**: traded off at some reading."),
    ("105", "excluded", "is out, with the row named, and is compared with nothing"),
    ("105", "case 4", "The status quo is feasible and dominated, and exactly one undominated class dominates it."),
    ("105", "held", "Until the decision is taken, the status quo keeps running, as for every decision not yet taken, and the research note says so, naming it dominated or naming the constraint row it fails."),
    ("105", "first exit gloss", "it says that no option is best under every criterion"),
    ("105", "pick-reading", "they tie: one class with several tied members, the first exit."),
    ("105", "102", "under R1 and R3, it stops at A2's exit first, because \"act\" has two readings (§6)."),
    ("105", "R7", "or at R6's switch or held case"),
]:
    quote(src, label, q)

# Pareto on pick-fixed-ports: (H) at least as good on every coordinate, ahead on menus.
pf = json.loads(show("docs/ask-drafts/pick-fixed-ports.json"))
fg = pf["steps"]["A4"]["free_guarantee"]
assert "Every ordered option decodes every stored step" in fg
print("   pick-fixed-ports: fidelity equal for every ordered option (free guarantee); menus nested under (H):"
      " (H) dominates each, the second exit")
print("\nAll quotes found.")
