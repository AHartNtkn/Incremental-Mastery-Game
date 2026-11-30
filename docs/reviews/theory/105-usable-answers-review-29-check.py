#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 29 of note 105 (round 15, reader A).

    python3 -I docs/reviews/theory/105-usable-answers-review-29-check.py [commit]

Reads git objects only (default commit cd52c0ef, round 15 on main). Prints:
  1. brief 5's dominance test at round 15 beside round 14's (42d5460a) and note 111 section 2;
  2. the claim "no aggregate of a row's contexts can contradict" the ordered-block test, checked
     by exhaustive search over small integer tables: soundness (the test never holds where some
     aggregate in the class ranks S strictly above X), exactness (where it fails, some aggregate
     in the class does rank S above), and how far each holds for the three named aggregates alone;
  3. the brief's witness sentence ("ahead at some contexts and equal at others ... tied under the
     least value"), with a counterexample;
  4. reviews 27 and 28's tables under round 15's test, with what min, mean and max give;
  5. the whole dominance test (several points, rows outside the order) against weak dominance
     under every aggregate assignment, by random search;
  6. the side commit's quotes (R4, R7, section 7) and the files each commit changed.
"""
import itertools, random, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "cd52c0ef"
DEFECT, PREV = "2e83eae0", "42d5460a"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=200, label=""):
    m = re.search(pat, text, re.S)
    if not m:
        print(f"    {label}NOT FOUND:", pat)
        return
    print(f"    {label}…" + text[m.start():m.end() + width].replace("\n", " ") + "…")


note, prev, n111 = show(NOTE), show(NOTE, PREV), show(N111)

print("1. Brief 5's test")
find(note, r"The test is taken at each \*\*point\*\*", 2350, "round 15: ")
find(prev, r"Another option dominates it when", 520, "round 14: ")
find(n111, r"\*\*At one reading\*\*", 420, "note 111 §2: ")

# ---- the ordered-block test of round 15, at one point --------------------------------------
# a table at one point: a list of rows of the ordered block, each a tuple over its contexts
# (a row with a sourced aggregate is a 1-tuple).


def ge_all(x, s):
    return all(a >= b for a, b in zip(x, s))


def gt_all(x, s):
    return all(a > b for a, b in zip(x, s))


def block_ge(X, S):
    """Round 15: X is at least as good on the ordered block."""
    if all(ge_all(x, s) for x, s in zip(X, S)):
        return True
    for j in range(len(X)):
        if gt_all(X[j], S[j]) and all(ge_all(X[i], S[i]) for i in range(j)):
            return True
    return False


def aggregates(n, named_only=False):
    """Aggregates over n contexts that never fall when a context rises and rise when every
    context rises: min, mean, max; and, in the full class, min over each nonempty subset of
    contexts (which includes each projection)."""
    fs = [("min", min), ("mean", lambda v: sum(v) / len(v)), ("max", max)]
    if not named_only:
        for k in range(1, n + 1):
            for sub in itertools.combinations(range(n), k):
                fs.append((f"min{sub}", lambda v, sub=sub: min(v[i] for i in sub)))
    return fs


def lex_cmp(a, b):
    return (a > b) - (a < b)


def contradiction(X, S, named_only=False):
    """An assignment of one aggregate per row under which S is lexicographically above X."""
    per_row = [aggregates(len(x), named_only) for x in X]
    for choice in itertools.product(*per_row):
        ax = tuple(f(x) for (_, f), x in zip(choice, X))
        sx = tuple(f(s) for (_, f), s in zip(choice, S))
        if lex_cmp(sx, ax) > 0:
            return [n for n, _ in choice]
    return None


def tables(rows_shapes, vals):
    for shape in rows_shapes:
        cells = sum(shape)
        for xs in itertools.product(vals, repeat=cells):
            for ss in itertools.product(vals, repeat=cells):
                X, S, k = [], [], 0
                for n in shape:
                    X.append(tuple(xs[k:k + n])); S.append(tuple(ss[k:k + n])); k += n
                yield X, S


print("\n2. 'No aggregate of a row's contexts can contradict' the ordered-block test")
shapes = [(2,), (2, 1), (1, 2), (2, 2), (3, 1), (1, 1, 2)]
n = sound_bad = exact_bad = named_gap = 0
gap_ex = None
for X, S in tables(shapes, (0, 1, 2)):
    n += 1
    t = block_ge(X, S)
    full = contradiction(X, S)
    if t and full:
        sound_bad += 1
    if not t and not full:
        exact_bad += 1
    if not t and not contradiction(X, S, named_only=True):
        named_gap += 1
        if gap_ex is None or (len(X) == 2 and len(X[0]) == 2 and len(X[1]) == 1):
            gap_ex = gap_ex or (X, S)
print(f"    tables searched (values 0-2, block shapes {shapes}): {n}")
print(f"    test holds but some aggregate ranks S above X (unsound): {sound_bad}")
print(f"    test fails and no aggregate of the class ranks S above X (not exact): {exact_bad}")
print(f"    test fails and none of min, mean, max ranks S above X: {named_gap}")
ex = ([(3, 2), (0,)], [(1, 2), (5,)])
print(f"    example: X = {ex[0]}, S = {ex[1]}, order r1 then r2: test = {block_ge(*ex)};"
      f" named aggregates contradict 'X ahead'? {contradiction(*ex, named_only=True)};"
      f" full class: {contradiction(*ex)}")
print("    (so the test is exact only because the class admits aggregates that weight some contexts"
      " and not others, such as the value at one context; with min, mean and max alone it is"
      " sound but stricter than needed)")

print("\n3. The brief's witness sentence")
find(note, r"a row on which X is ahead at some contexts and equal at others", 170, "round 15: ")
cnt = wrong = 0
for x in itertools.product(range(4), repeat=2):
    for s in itertools.product(range(4), repeat=2):
        if ge_all(x, s) and x != s and not gt_all(x, s):
            cnt += 1
            if min(x) != min(s):
                wrong += 1
print(f"    rows over two contexts (values 0-3) with X ahead at some and equal at others: {cnt};"
      f" not tied under the least value: {wrong}")
print("    e.g. X = (3, 2), S = (1, 2): least values 2 and 1, X ahead; the mean 2.5 and 1.5, X ahead;"
      " the value at the equal context ties (2, 2)")

print("\n4. Reviews 27 and 28's tables under round 15")
named = dict((k, f) for k, f in aggregates(2, True))
for lab, X, S in [("review 27 table 1", [(1, 1), (0,)], [(0, 1), (5,)]),
                  ("review 28 table 1", [(2, 1), (0,)], [(1, 1), (5,)]),
                  ("review 28 table 2", [(2, 1), (0, 1)], [(1, 1), (5, 1)])]:
    rank = {}
    for k, f in named.items():
        ax = tuple(f(v) for v in X); sx = tuple(f(v) for v in S)
        rank[k] = {1: "X above", -1: "S above", 0: "tie"}[lex_cmp(ax, sx)]
    print(f"    {lab}: X {X}, S {S}: test says S "
          f"{'dominated' if block_ge(X, S) and X != S else 'not dominated'}; {rank}")

print("\n5. The whole test (points, rows outside the order) against weak dominance")
random.seed(29)


def dominates(Xp, Sp):
    """Round 15: each of Xp, Sp is a list over points of (block rows, other rows)."""
    if not all(block_ge(xb, sb) and all(ge_all(x, s) for x, s in zip(xo, so))
               for (xb, xo), (sb, so) in zip(Xp, Sp)):
        return False
    return Xp != Sp  # strictly better somewhere, given at least as good everywhere


def never_below_and_once_above(Xp, Sp):
    """Under every aggregate assignment (fixed across points), X is at least as good at each
    point (block lexicographic, other rows Pareto); under some assignment, strictly at one."""
    xb0, xo0 = Xp[0]
    rows = [len(r) for r in xb0] + [len(r) for r in xo0]
    once = False
    for choice in itertools.product(*[aggregates(k) for k in rows]):
        fb, fo = choice[:len(xb0)], choice[len(xb0):]
        for (xb, xo), (sb, so) in zip(Xp, Sp):
            ax = tuple(f(v) for (_, f), v in zip(fb, xb)); sx = tuple(f(v) for (_, f), v in zip(fb, sb))
            c = lex_cmp(ax, sx)
            oth = [lex_cmp(f(x), f(s)) for (_, f), x, s in zip(fo, xo, so)]
            if c < 0 or any(o < 0 for o in oth):
                return False
            if c > 0 or any(o > 0 for o in oth):
                once = True
    return once


bad = tried = doms = 0
for _ in range(6000):
    pts = random.choice([1, 2])
    def rnd():
        return [([tuple(random.randint(0, 2) for _ in range(2)), (random.randint(0, 2),)],
                 [tuple(random.randint(0, 2) for _ in range(2))]) for _ in range(pts)]
    Xp, Sp = rnd(), rnd()
    if random.random() < 0.6:  # bias towards near-dominance
        Xp = [([tuple(max(a, b) for a, b in zip(xr, sr)) for xr, sr in zip(xb, sb)],
               [tuple(max(a, b) for a, b in zip(xr, sr)) for xr, sr in zip(xo, so)])
              for (xb, xo), (sb, so) in zip(Xp, Sp)]
        if random.random() < 0.5:
            Xp[0][0][1] = (Xp[0][0][1][0] - 1,)
    tried += 1
    d = dominates(Xp, Sp)
    doms += d
    if d and not never_below_and_once_above(Xp, Sp):
        bad += 1
print(f"    random tables: {tried}; found dominated by the test: {doms};"
      f" dominated but some aggregate puts S above X somewhere, or none puts X above: {bad}")

print("\n6. The side commit and the files each commit changed")
find(note, r"so the author never writes a second unknown", 330, "R4: ")
find(note, r"A5's, for more than one unseparated comparison", 10, "R7: ")
find(note, r"and its row \"49 Q2\(b\)", 200, "§7: ")
for c in (DEFECT, C):
    print(f"    {c}: {git('show', '--name-only', '--format=', c).split()}")
d = git("show", DEFECT, "--", NOTE)
print("    defect commit adds 'rows outside the order':", "rows outside the order stay" in d)
