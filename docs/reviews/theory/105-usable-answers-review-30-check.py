#!/usr/bin/env python3
"""Reproduce the quotes and the computations of theory review 30 of note 105 (round 15, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-30-check.py [commit]

Reads git objects only (default commit cd52c0ef, round 15 on main). Prints:
  1. brief 5's dominance text at round 15 and the files each round-15 commit changed;
  2. round 15's ordered-block test, written out as a function, run on the tables of reviews 26
     B2, 27 B1 and 28 B1 (tables 1 and 2);
  3. the soundness search: on every table with up to three ordered rows of one or two contexts
     and values 0..2 (0..1 with three rows), wherever the test finds X at least as good on the block, no choice of an
     aggregate per row from the stated class (least, mean, greatest, each projection, weighted
     means) ranks S strictly above X in the order; and the exactness search: wherever the test
     does not, projections and the least value give an aggregate choice ranking S above X;
  4. the class: with the three named aggregates only, the test is sound but leaves pairs
     undecided that none of the three contradicts (first example printed); with an aggregate
     that is monotone but does not rise when every context rises (a threshold), the test's
     second branch is contradicted (example printed);
  5. the editorial items' quotes and note 111 §2's clause (handed on).
"""
import itertools, re, subprocess, sys
from fractions import Fraction as F

C = sys.argv[1] if len(sys.argv) > 1 else "cd52c0ef"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N15 = "docs/theory/15-skill-structure-formulation.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, label=""):
    m = re.search(pat, text, re.S)
    print(f"    {label}" + ("NOT FOUND: " + pat if not m else "…" + re.sub(r"\s+", " ", m.group(0)) + "…"))
    return m


note, n111, n15 = show(NOTE), show(N111), show(N15)

print("1. Brief 5's test at round 15, and the commits")
find(note, r"The test is taken at each \*\*point\*\*.*?decides the block by itself\.", "brief 5: ")
for c in ("2e83eae0", "cd52c0ef"):
    print(f"    {c}: " + git("show", "--stat", "--format=%s", c).strip().replace("\n", " | "))

# ---------------------------------------------------------------------------------------------
# 2. The ordered-block test of round 15, at one point. A table is a list of rows in the sourced
#    order; each row is (x_values, s_values) over its contexts (a row with a sourced aggregate
#    has one context).


def ge_all(x, s):
    return all(a >= b for a, b in zip(x, s))


def gt_all(x, s):
    return all(a > b for a, b in zip(x, s))


def block_ge(rows):
    """Round 15: X at least as good on the ordered block at a point."""
    if all(ge_all(x, s) for x, s in rows):
        return True
    for j, (x, s) in enumerate(rows):
        if gt_all(x, s) and all(ge_all(xx, ss) for xx, ss in rows[:j]):
            return True
    return False


def lex(rows, aggs):
    """Compare aggregated rows in order: +1 X ahead, -1 S ahead, 0 equal."""
    for (x, s), f in zip(rows, aggs):
        a, b = f(x), f(s)
        if a != b:
            return 1 if a > b else -1
    return 0


least = lambda v: min(v)
mean = lambda v: F(sum(v), len(v))
great = lambda v: max(v)


def proj(i):
    return lambda v: v[i % len(v)]


def wmean(w):
    return lambda v: sum(F(a) * wi for a, wi in zip(v, w)) / sum(w[: len(v)]) if len(v) == len(w) else F(sum(v), len(v))


CLASS = [least, mean, great, proj(0), proj(1), wmean((1, 3)), wmean((3, 1))]
THREE = [least, mean, great]

print("\n2. The tables of reviews 26, 27 and 28 under round 15 (one point; order r1 then r2)")
tables = {
    "26 B2 (instances as points; per point r1, r2 aggregates)": None,
    "27 B1: X r1=(1,1) r2=0; S r1=(0,1) r2=5": [((1, 1), (0, 1)), ((0,), (5,))],
    "28 table 1: X r1=(2,1) r2=0; S r1=(1,1) r2=5": [((2, 1), (1, 1)), ((0,), (5,))],
    "28 table 2: X r1=(2,1) r2=(0,1); S r1=(1,1) r2=(5,1)": [((2, 1), (1, 1)), ((0, 1), (5, 1))],
    "27 B1 with rule 11's feasibility sourced (all contexts met): r1 X=1, S=0": [((1,), (0,)), ((0,), (5,))],
}
# 26 B2: two instances (points), r1 = (2,1) against (1,1), r2 = (0,0) against (5,5)
p1 = [((2,), (1,)), ((0,), (5,))]
p2 = [((1,), (1,)), ((0,), (5,))]
print(f"    26 B2: point 1 block_ge={block_ge(p1)}, point 2 block_ge={block_ge(p2)} -> "
      f"{'dominated' if block_ge(p1) and block_ge(p2) else 'not dominated'}")
for name, rows in tables.items():
    if rows is None:
        continue
    verdicts = {f: lex(rows, [f] * len(rows)) for f in (least, mean, great)}
    print(f"    {name}: round 15 {'X >= block (S dominated)' if block_ge(rows) else 'not dominated'}; "
          f"lex under least/mean/greatest = {[verdicts[least], verdicts[mean], verdicts[great]]}")

# ---------------------------------------------------------------------------------------------
print("\n3. Soundness and exactness of the block test (one point)")
vals = range(3)


def vectors(n, v):
    return list(itertools.product(v, repeat=n))


def tables_gen(max_rows=3):
    for k in range(1, max_rows + 1):
        v = vals if k < 3 else range(2)  # three rows: values 0..1, to keep the search short
        for shape in itertools.product((1, 2), repeat=k):
            per_row = [[(x, s) for x in vectors(n, v) for s in vectors(n, v)] for n in shape]
            for rows in itertools.product(*per_row):
                yield list(rows)


n = unsound = inexact = 0
cons3 = None
for rows in tables_gen():
    n += 1
    t = block_ge(rows)
    outs = {lex(rows, list(ch)) for ch in itertools.product(CLASS, repeat=len(rows))}
    if t and -1 in outs:
        unsound += 1
    if not t and -1 not in outs:
        inexact += 1
    if not t and cons3 is None:
        o3 = {lex(rows, list(ch)) for ch in itertools.product(THREE, repeat=len(rows))}
        if -1 not in o3:
            cons3 = rows
print(f"    tables: {n}; test says X >= block but some class aggregate ranks S above: {unsound}; "
      f"test says not, yet no class aggregate ranks S above: {inexact}")

print("\n4. The class")
print(f"    least/mean/greatest only (per row): first table the test leaves undecided that none of "
      f"the three contradicts: {cons3}")
if cons3:
    print("      (a projection onto the context where S is ahead ranks S above: "
          f"{[lex(cons3, list(ch)) for ch in itertools.product([proj(0), proj(1)], repeat=len(cons3))]})")
thr = lambda v: 1 if min(v) >= 1 else 0  # monotone, does not rise when every context rises
rows = [((2, 2), (1, 1)), ((0,), (5,))]
print(f"    threshold 'every context >= 1' on r1: rows {rows}: round 15 block_ge={block_ge(rows)}, "
      f"lex with threshold on r1 = {lex(rows, [thr, least])} (S ahead)")
print(f"    the same table with r1's least value: {lex(rows, [least, least])} (X ahead)")

# ---------------------------------------------------------------------------------------------
print("\n5. Editorial quotes and the handed-on clause")
find(note, r"rule 11's \"Feasibility first … then in order\"", "E1 note: ")
find(n15, r"Feasibility first: rules\s+1–10.{0,300}?Then, in order:", "E1 source: ")
find(note, r"in which case the aggregate is its value", "E2 aggregate clause: ")
find(note, r"rows outside the order stay coordinates of their own, compared context by context", "E2 rows outside: ")
find(note, r"among those that never fall when a context rises and rise when every context rises \(the least value, which is Wald's maximin", "E3 class: ")
find(n111, r"Contexts and instances are where the game runs, not states it is uncertain between", "E3 note 111: ")
find(n111, r"rows are compared in that order, a tie on a row passing to the next; a row on which the two are traded off across its contexts does not pass", "H note 111 §2: ")
find(note, r"Round 15 \(method \(a\)", "status: ")
