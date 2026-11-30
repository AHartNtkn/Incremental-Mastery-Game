#!/usr/bin/env python3
"""Theory review 9 of note 105: reproduce the quotes and the worked examples this review uses.

    python3 -I docs/reviews/theory/105-usable-answers-review-9-check.py [<commit>]

Reads only git objects at <commit> (default 304809e1, the reviewed commit). Writes nothing.
The worked examples (items 2, 3 and 5) are toy decision tables, not project data.
"""
import re, subprocess, sys
from itertools import combinations, product

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
rev = sys.argv[1] if len(sys.argv) > 1 else "304809e1"
show = lambda p: git("show", f"{rev}:{p}")
ls = lambda d: git("ls-tree", "-r", "--name-only", rev, d).split()
note = lambda pat: show(next(p for p in ls("docs/theory/") if re.search(pat, p)))
norm = lambda t: re.sub(r"\s+", " ", t)
has = lambda text, s: s in norm(text)

n105 = note(r"/105-usable")
r6 = n105.split("### R6.")[1].split("### R7.")[0]
dec = show("docs/decisions.md")
asks = show("docs/research-asks.md")

# 1. R6 names "a minimax", not which; the project's two applications use two different ones
print("1. R6 quotes note 46 R3's 'a minimax over a declared range':", has(r6, "or a minimax over a declared range"))
print("   R6 names regret only for note 68:", has(r6, "whose value is minimax regret in bias"),
      "| R6 rule text says which minimax a new quantity takes:", has(r6, "minimax relative regret") or has(r6, "the minimax is"))
print("   note 46 R3 says 'minimax' with no object:", has(note(r"/46-"), "or a minimax over a declared range (the question standard, Q6)"))
print("   quitting decision: 'minimax relative regret':", has(dec, "use the finite retention payoff and minimax relative regret"))
print("   three-tries decision: 'minimax regret in bias':", has(dec, "separates the options under minimax regret in bias"))

# 2. Three minimax forms choose differently on one table (maximise; columns = two points of a declared range)
def maximin(T): return max(T, key=lambda o: min(T[o]))
def regret(T):
    best = [max(T[o][j] for o in T) for j in range(len(next(iter(T.values()))))]
    return {o: max(b - v for b, v in zip(best, T[o])) for o in T}
def relregret(T):
    best = [max(T[o][j] for o in T) for j in range(len(next(iter(T.values()))))]
    return {o: max((b - v) / b for b, v in zip(best, T[o])) for o in T}
argmin = lambda d: min(d, key=d.get)
T = {"X": (10, 2), "Y": (7, 3)}
print("2. table", T, "-> maximin", maximin(T), "| minimax regret", argmin(regret(T)), regret(T),
      "| minimax relative regret", argmin(relregret(T)), {k: round(v, 3) for k, v in relregret(T).items()})

# 3. Regret depends on the option set: adding an undominated Z flips X against Y
T3 = dict(T, Z=(0, 8))
dominated = lambda T, o: any(all(a > b for a, b in zip(T[p], T[o])) for p in T if p != o)
print("3. with Z", T3, "Z undominated:", not dominated(T3, "Z"), "-> regrets", regret(T3),
      "| X against Y:", "X" if regret(T3)["X"] < regret(T3)["Y"] else "Y", "(was X without Z)")

# 4. R6's third exit: "each cell selects a class"; A6: rows "follow A5's order"; no rule for a combination
print("4. R6: 'each cell selects a class':", has(r6, "each cell selects a class"),
      "| R6 or A6 says the act on a combination of answers:", has(r6, "combination") or has(asks, "combination of"))
print("   A6: 'With several unknowns, the rows follow A5's order.':", has(asks, "With several unknowns, the rows follow A5's order."))

# 5. Three undominated classes S (status quo), 1, 2; one unknown per pair; cells per pair: first wins, second wins, nd
classes, sq = ["S", "1", "2"], "S"
pairs = list(combinations(classes, 2))
bad = []
for ans in product(["first", "second", "nd"], repeat=len(pairs)):
    beaten = {(y if a == "first" else x) for (x, y), a in zip(pairs, ans) if a != "nd"}
    nd_pairs = [p for p, a in zip(pairs, ans) if a == "nd"]
    if sq in beaten and nd_pairs:   # a not-determined cell maps to S (S undominated in A4), yet an answer beats S
        bad.append(dict(zip(pairs, ans)))
print(f"5. {len(pairs)} unknowns, {3 ** len(pairs)} answer combinations; {len(bad)} have a not-determined cell mapping to S",
      "while another answer beats S, e.g.", bad[0])

# 6. A4's first exit and Q15 are at the operating point; R6's exits do not say where
print("6. A4 first exit 'at the operating point':", has(asks, "The objective is infinite, or ties, for every option at the operating point."),
      "| Q15 'a tie or infinity there stops the ask':", has(asks, "a tie or infinity there stops the ask"))
print("   R6 mentions the operating point:", "operating point" in r6, "| R6 tie = 'equal on every reading':", has(r6, "they **tie** (equal on every reading)"))
print("   §7 rewrites A4's exits 'as R6 states them':", has(n105, "with A4's three exits rewritten as R6 states them"))

# 7. Side items
sec7 = n105.split("## 7. Migration")[1].split("## 8.")[0]
print("7. puzzle-set-standard owner:", re.search(r"`puzzle-set-standard` \(note 95, owner: ([^)]*)\)", sec7).group(1))
print("   R7: removed only 'by a note that withdraws it':", has(n105, "or by a note that withdraws it and says why"),
      "| §7: 'withdrawn in the same commit with that reason (R7)':", has(sec7, "withdrawn in the same commit with that reason (R7)"))
print("   R6 refuses send 'until the research note it names exists':", has(r6, "refuses `send` until the research note it names exists"))
