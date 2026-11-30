#!/usr/bin/env python3
"""Reproduce the quotes and the computations of theory review 31 of note 105 (round 16, reader A).

    python3 -I docs/reviews/theory/105-usable-answers-review-31-check.py [commit]

Reads git objects only (default commit d8e0ff34, round 16 on main). Prints:
  1. the files round 16's commit changed, and a check that the ordered-block test's own clauses
     (the point, the per-context clause, the two branches, "X dominates when") are unchanged
     from round 15 (cd52c0ef), so the commit leaves the test as it was;
  2. each quote round 16 adds, found in its source: rule 11's "Feasibility first", "Then, in
     order" and "largest minimum of e_h over required contexts"; note 46's "gain first, then
     bias"; and "Wald" gone from brief 5;
  3. the class as round 16 states it (never lower when a context rises, higher when every
     context rises, including the value at a single context): on every table of up to three
     ordered rows of one or two contexts (values 0..2; 0..1 with three rows), the test is sound
     (no aggregate choice from least, mean, greatest, each projection ranks S above X where the
     test finds X at least as good) and exact (where it does not, some choice does);
  4. the exactness witness the brief names: on every row with X ahead at some contexts and equal
     at the others, the value at a context where they are equal ties the row;
  5. the tables brief 5 cites against note 111 §2 at its round 3 (e2542f4): review 27's example
     and review 28's table 1, with the greatest and the least value, and note 111's round-3
     clause and its round-4 text (18a3d8d) that the brief says adopts the test.
"""
import itertools, re, subprocess, sys
from fractions import Fraction as F

C = sys.argv[1] if len(sys.argv) > 1 else "d8e0ff34"
PREV = "cd52c0ef"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N15 = "docs/theory/15-skill-structure-formulation.md"
N46 = "docs/theory/46-the-learning-objective.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def norm(t):
    return re.sub(r"\s+", " ", t)


def brief5(c):
    t = show(NOTE, c)
    return norm(t[t.index("5. **Comparisons.**"):t.index("**Why.** Every defect class")])


print("1. Files changed by", C)
print("   ", git("show", "--stat", "--format=", C).strip().replace("\n", "\n    "))
new, old = brief5(C), brief5(PREV)
clauses = [
    "The test is taken at each **point**: each value A4 leaves open for a fact or a measured input, at each operating-point instance (or, where an input row sources an aggregate across instances, at that aggregate).",
    "With no sourced order among rows, another option X dominates it when, at every point, X is at least as good at every context of every objective row, and strictly better somewhere.",
    "X is at least as good on that ordered block at a point when either X is at least as good at every context of every row in the block, or, for some row of the block, X is strictly better at every context of that row and at least as good at every context of every earlier row; rows outside the order stay coordinates of their own,",
    "X dominates when it is at least as good on the block and on every other row at every point, and strictly better somewhere.",
    "in which case the aggregate is its value.",
]
for cl in clauses:
    print(f"    in round 15: {cl in old}; in round 16: {cl in new}: {cl[:70]}…")
print("    round 15 outside rows:", "compared context by context." in old, "; round 16:", "compared as above." in new)

print("\n2. Quotes")
n15 = norm(show(N15))
for q in ["Feasibility first", "Then, in order", "largest minimum of e_h over required contexts"]:
    print(f"    rule 11 holds {q!r}: {q in n15}; brief 5 quotes it: {q in new}")
n46 = norm(show(N46))
print("    note 46 holds 'gain first, then bias':", "gain first, then bias" in n46)
print("    'Wald' in brief 5 at round 16:", "Wald" in new, "; at round 15:", "Wald" in old)

# The test and the class
def ge(a, b):
    return all(x >= y for x, y in zip(a, b))


def gt(a, b):
    return all(x > y for x, y in zip(a, b))


def block_ok(X, S):
    if all(ge(x, s) for x, s in zip(X, S)):
        return True
    for j in range(len(X)):
        if gt(X[j], S[j]) and all(ge(X[i], S[i]) for i in range(j)):
            return True
    return False


def aggs(n):
    fs = [("least", min), ("mean", lambda v: F(sum(v), len(v))), ("greatest", max)]
    fs += [(f"c{k+1}", (lambda k: lambda v: v[k])(k)) for k in range(n)]
    return fs


def lex_S_above(X, S, choice):
    for (_, f), x, s in zip(choice, X, S):
        a, b = f(x), f(s)
        if a != b:
            return b > a
    return False


def tables():
    for k in (1, 2, 3):
        vals = range(3) if k < 3 else range(2)
        for sizes in itertools.product((1, 2), repeat=k):
            rows = [list(itertools.product(vals, repeat=n)) for n in sizes]
            for X in itertools.product(*rows):
                for S in itertools.product(*rows):
                    yield sizes, X, S


print("\n3. Soundness and exactness over the stated class (least, mean, greatest, projections)")
n = unsound = inexact = 0
for sizes, X, S in tables():
    n += 1
    ok = block_ok(X, S)
    any_above = any(lex_S_above(X, S, ch) for ch in itertools.product(*[aggs(m) for m in sizes]))
    if ok and any_above:
        unsound += 1
    if not ok and not any_above:
        inexact += 1
print(f"    tables {n}; test says at least as good but S ranked above: {unsound}; test says not but no aggregate ranks S above: {inexact}")

print("\n4. The witness: X ahead at some contexts, equal at others, value at an equal context ties")
cnt = bad = 0
for m in (2, 3):
    for x in itertools.product(range(4), repeat=m):
        for s in itertools.product(range(4), repeat=m):
            if ge(x, s) and x != s and not gt(x, s):
                cnt += 1
                eq = [i for i in range(m) if x[i] == s[i]]
                if not eq or x[eq[0]] != s[eq[0]]:
                    bad += 1
print(f"    rows {cnt}; without a tie at an equal context: {bad}")

print("\n5. The tables brief 5 cites against note 111 §2 at round 3")
ex = {"review 27's example": (((1, 1), (0,)), ((0, 1), (5,))),
      "review 28's table 1": (((2, 1), (0,)), ((1, 1), (5,)))}
for name, (X, S) in ex.items():
    whole = ge(X[0], S[0]) and X[0] != S[0]
    print(f"    {name}: note 111 r3 (r1 as a whole, X ahead) -> S dominated: {whole}; brief 5 test -> X at least as good: {block_ok(X, S)}")
    for nm, f in [("greatest", max), ("least", min)]:
        r1 = (f(X[0]), f(S[0]))
        print(f"        {nm}: r1 X {r1[0]} S {r1[1]}; S ranked above: {lex_S_above(X, S, [(nm, f), ('r2', max)])}")
r3 = norm(show(N111, "e2542f4"))
m = re.search(r"rows are compared in that order.{0,200}?traded off at that reading", r3)
print("    note 111 round 3:", m.group(0) if m else "NOT FOUND")
r4 = norm(show(N111, C))
print("    note 111 at", C, "names brief 5's test as its own:", "This is note 105 R8 brief 5's test" in r4)
print("    note 111 at", C, "still has 'Feasibility first … then in order':", "Feasibility first … then in order" in r4,
      "; '(least value, mean, greatest)':", "(least value, mean, greatest)" in r4)
