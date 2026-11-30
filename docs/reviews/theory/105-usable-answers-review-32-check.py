"""Review 32 of note 105 (round 16, reader B): checks. Reads git objects only.

Run from the repo root: python3 docs/reviews/theory/105-usable-answers-review-32-check.py
"""
import itertools, re, subprocess

R16, R15 = "d8e0ff34", "cd52c0ef"
NOTE = "docs/theory/105-usable-answers-resolution.md"


def show(rev, path):
    return subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True,
                          text=True, check=True).stdout


def norm(s):
    return re.sub(r"\s+", " ", s)


# 1. The round's commits touch note 105 only.
def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout
print("1. commits touching note 105 since round 15:",
      git("log", "--format=%h %s", f"{R15}..{R16}", "--", NOTE).strip())
print("1. files in", R16, ":", git("diff", "--name-only", f"{R16}^", R16).split())
print("1. word-level changes outside the status line and brief 5:",
      [l[:40] for l in git("diff", "-U0", f"{R16}^", R16, "--", NOTE).splitlines()
       if l.startswith("+") and not l.startswith("+++")
       and not (l.startswith("+**Status:**") or l.startswith("+5. **Comparisons.**"))])

# 2. Quotes in brief 5 against their sources.
n15 = norm(show(R16, "docs/theory/15-skill-structure-formulation.md"))
for q in ["largest minimum of e_h over required contexts", "Feasibility first", "Then, in order"]:
    print("2. rule 11 contains", repr(q), q in n15)
print("2. old quote 'Feasibility first … then in order' in note 15:",
      "Feasibility first … then in order" in n15)
n111r3 = norm(show("e2542f4", "docs/theory/111-a4-comparison-exits-resolution.md"))
print("2. note 111 round 3 §2 'traded off across its contexts does not pass':",
      "a row on which the two are traded off across its contexts does not pass" in n111r3)
n111 = norm(show(R16, "docs/theory/111-a4-comparison-exits-resolution.md"))
print("2. note 111 at", R16, "states the block test:",
      "strictly better at every context of that row and at least as good at every context of every earlier row" in n111)
print("2. note 111 at", R16, "still quotes 'Feasibility first … then in order':",
      "Feasibility first … then in order" in n111)

# 3. The block test and the class.
def ge(x, s): return all(a >= b for a, b in zip(x, s))
def gt(x, s): return all(a > b for a, b in zip(x, s))

def block_ge(X, S):
    if all(ge(x, s) for x, s in zip(X, S)):
        return True
    for j in range(len(X)):
        if gt(X[j], S[j]) and all(ge(X[i], S[i]) for i in range(j)):
            return True
    return False

def aggs(n):
    out = {"least": min, "mean": lambda v: sum(v) / len(v), "greatest": max}
    for k in range(n):
        out[f"at c{k+1}"] = (lambda k: lambda v: v[k])(k)
    return out

def lex_S_above(X, S, choice):
    for x, s, f in zip(X, S, choice):
        fx, fs = f(x), f(s)
        if fs > fx: return True
        if fx > fs: return False
    return False

def some_agg_puts_S_above(X, S, fams):
    names = [list(aggs(len(r)).items()) for r in X] if fams is None else fams
    for choice in itertools.product(*names):
        if lex_S_above(X, S, [f for _, f in choice]):
            return [n for n, _ in choice]
    return None

tables = {
    "27 example": ([(1, 1), (0,)], [(0, 1), (5,)]),
    "28 table 1": ([(2, 1), (0,)], [(1, 1), (5,)]),
    "28 table 2": ([(2, 1), (0, 1)], [(1, 1), (5, 1)]),
}
for name, (X, S) in tables.items():
    print(f"3. {name}: block test X >= S: {block_ge(X, S)};",
          "aggregate putting S above:", some_agg_puts_S_above(X, S, None))
    eq = [k for k in range(2) if X[0][k] == S[0][k]]
    print(f"   r1 equal at contexts {[k+1 for k in eq]} (the brief's witness ties r1 there)")

# Exhaustive: rows of 1-2 contexts, values 0..2, two rows; three rows of 1-2 contexts, values 0..1.
def rows(n, vals): return list(itertools.product(vals, repeat=n))
bad_sound = bad_exact = total = 0
for nrows, vals in [(2, range(3)), (3, range(2))]:
    for shape in itertools.product([1, 2], repeat=nrows):
        for X in itertools.product(*[rows(c, vals) for c in shape]):
            for S in itertools.product(*[rows(c, vals) for c in shape]):
                total += 1
                t = block_ge(X, S)
                w = some_agg_puts_S_above(X, S, None)
                if t and w: bad_sound += 1
                if not t and not w: bad_exact += 1
print(f"4. {total} tables: test says X>=S but an aggregate puts S above: {bad_sound}; "
      f"test says not, and none does: {bad_exact}")

# 5. A threshold lacks the second property (the brief's reason it is not in the class).
thr = lambda v: int(min(v) >= 1)
print("5. threshold 'every context >= 1' on (2,2) vs (1,1):", thr((2, 2)), thr((1, 1)))
