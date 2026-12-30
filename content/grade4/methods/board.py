"""Grade 4's domain: a counting board.

The board has rows and columns. Column 0 is the ones, 1 the tens, -1 the tenths. A number is a row, with 0 to 9
counters in each of its columns. While a number is being worked on, a cell can hold up to 19 counters and never
more, so each cell has 20 states. A sign card (<, =, > or yes, no) can lie in a row of its own.

Everything the player does is one of the MOVES below, each a single drag. Everything a method may look at is a
LOOK: how many counters a cell holds, whether anything lies to the left or right of it, which of two cells holds
more, and which card lies in a row.
"""
import random
from fractions import Fraction
from math import gcd

LEFT, RIGHT = 7, -3          # the last columns on either side
FULL = 19                    # the most counters a cell holds


class Board:
    def __init__(self):
        self.rows, self.shelf = {}, []

    def row(self, x):
        return self.rows.setdefault(x, {})

    def get(self, x, i):
        return self.row(x).get(i, 0)

    def set(self, x, i, v):
        if isinstance(v, int):
            assert 0 <= v <= FULL, f"{v} counters in one cell"
            assert v == 0 or RIGHT <= i <= LEFT, f"column {i} is off the board"
        r = self.row(x)
        if v == 0:
            r.pop(i, None)
        else:
            r[i] = v

    def picture(self, x):
        return tuple(sorted(self.row(x).items()))

    # looks -----------------------------------------------------------------
    def look(self, what, x, i=None):
        r = self.row(x)
        if what == "cell":
            return r.get(i, 0)
        return sum(1 for k in r if what == "row" or (k > i if what == "left" else k < i))


# moves ----------------------------------------------------------------------
def push(b, x, y, i):
    b.set(y, i, b.get(y, i) + b.get(x, i)); b.set(x, i, 0)

def trade(b, x, i):
    assert b.get(x, i) >= 10
    b.set(x, i, b.get(x, i) - 10); b.set(x, i + 1, b.get(x, i + 1) + 1)

def split(b, x, i):
    assert b.get(x, i) >= 1
    b.set(x, i, b.get(x, i) - 1); b.set(x, i - 1, b.get(x, i - 1) + 10)

def cancel(b, x, y, i):
    m = min(b.get(x, i), b.get(y, i))
    b.set(x, i, b.get(x, i) - m); b.set(y, i, b.get(y, i) - m)

def one(b, x, i):
    b.set(x, i, b.get(x, i) + 1)

def clear(b, x, i):
    b.set(x, i, 0)

def left(b, x):
    b.rows[x] = {i + 1: v for i, v in b.row(x).items()}
    assert all(i <= LEFT for i in b.rows[x])

def right(b, x):
    b.rows[x] = {i - 1: v for i, v in b.row(x).items()}
    assert all(i >= RIGHT for i in b.rows[x])

def double(b, x, y):
    assert not b.row(y)
    b.rows[y] = dict(b.row(x))

def product(b, x, i, y, j, z):
    t = b.get(x, i) * b.get(y, j)
    b.set(z, i + 1, b.get(z, i + 1) + t // 10); b.set(z, i, b.get(z, i) + t % 10)

def quotient(b, x, i, y, q):
    a, d = 10 * b.get(x, i + 1) + b.get(x, i), b.get(y, 0)
    assert d and a < 10 * d
    b.set(q, i, a // d)

def card(b, r, s):
    b.rows[r] = {0: s}

def keep(b, x, y):
    b.shelf.append((read(b, x), read(b, y)))


# name -> (what it does, the move, a skill of its own, or why not)
MOVES = {
    "push": ("slide a cell's counters into another row", push, None),
    "trade": ("trade ten counters for one in the next column", trade, None),
    "split": ("trade one counter for ten in the column to its right", split, None),
    "cancel": ("take equal counters off two rows", cancel, None),
    "left": ("slide a row one column left: ten times as much", left, None),
    "right": ("slide a row one column right: a tenth as much", right, None),
    "quotient": ("how many times a digit fits into tens and ones", quotient, None),
    "product": ("lay out the product of two digits", product, "base: the times tables"),
    "one": ("add one counter", one, "handling"),
    "clear": ("sweep a cell empty", clear, "handling"),
    "double": ("copy a row", double, "handling"),
    "card": ("lay a sign card", card, "handling"),
    "keep": ("put a pair on the shelf", keep, "handling"),
}


# numbers on the board -------------------------------------------------------
def put(n):
    """The cells of a whole number or a decimal with at most three places."""
    t = int(Fraction(n) * 1000)
    assert t == Fraction(n) * 1000
    return {k - 3: int(d) for k, d in enumerate(reversed(str(t))) if d != "0"}

def read(b, x):
    r = b.row(x)
    if any(isinstance(v, str) for v in r.values()):
        return r[0]
    assert all(v < 10 for v in r.values()), f"row {x} is not tidy: {r}"
    v = sum(Fraction(10) ** i * n for i, n in r.items())
    return int(v) if v.denominator == 1 else v


# problems, with right answers -----------------------------------------------
def cmp(a, b):
    return "<" if a < b else ">" if a > b else "="

def lowest(a, b):
    return [a // gcd(a, b), b // gcd(a, b)]

def problems(seed=4, many=150):
    """(task, the given numbers, what must be in which argument at the end, what must be on the shelf)"""
    r = random.Random(seed)
    def num(d):
        return r.choice([r.randrange(1, 10 ** d), r.randrange(10 ** (d - 1), 10 ** d), r.randrange(1, 10) * 10 ** (d - 1),
                         int("".join(r.choice("0199") for _ in range(d))) or 9])
    def bottom():
        return r.randrange(2, 10)
    for a in range(1, 100):
        yield "factor_pairs", [a], {}, [(k, a // k) for k in range(1, a + 1) if a % k == 0 and k * k <= a]
        yield "prime", [a, None], {1: "yes" if a > 1 and all(a % k for k in range(2, a)) else "no"}, []
    for b in range(2, 10):
        for c in range(2, 10):
            for a in range(1, b):
                if c % b == 0:
                    yield "same_amount", [a, b, c, None], {3: a * c // b}, []
                yield "compare_fractions", [a, b, r.randrange(1, c), c, None], None, []
    for b in (2, 3, 4, 5, 6, 8, 10, 12, 100):
        for a in range(1, b, 1 if b < 100 else 3):
            yield "lowest_terms", [a, b, None, None], dict(zip((2, 3), lowest(a, b))), []
    for n in range(many):
        d = 1 + n % 5
        a, b = num(d), num(r.randint(1, d))
        yield "add", [a, b], {0: a + b}, []
        a, b = max(a, b), min(a, b)
        yield "subtract", [a, b], {0: a - b}, []
        c = a if n % 9 == 0 else r.choice([num(d), a + r.randint(1, 9), num(d + 1)])
        yield "compare", [a, c, None], {2: cmp(a, c)}, []
        yield "compare", [c, a, None], {2: cmp(c, a)}, []
        a, i = num(2 + n % 4), 1 + n % (1 + n % 4) if n % 4 else 1
        yield "round_to", [a, ("column", i)], {0: (a + 5 * 10 ** (i - 1)) // 10 ** i * 10 ** i}, []
        a, b = num(1 + n % 4), num(1 + n % 2) if n % 4 < 2 else num(1)
        yield "multiply", [a, b, None], {2: a * b}, []
        a, b = num(1 + n % 4), bottom()
        yield "divide", [a, b, None], {0: a % b, 2: a // b}, []
        yield "is_multiple", [a, b, None], {2: "no" if a % b else "yes"}, []
        a, b = num(1 + n % 3), num(1 + n % 3)
        yield "perimeter", [a, b, None], {2: 2 * (a + b)}, []
        a, b = num(1 + n % 2), num(1 + n % 2)
        yield "area", [a, b, None], {2: a * b}, []
        a, b = Fraction(num(1 + n % 4), 100), Fraction(num(1 + n % 3), 10 ** (1 + n % 2))
        yield "add_decimals", [a, b], {0: a + b}, []
        yield "compare", [a, b, None], {2: cmp(a, b)}, []
        a, p = num(1 + n % 3), r.choice([10, 100])
        yield "to_decimal", [a, p], {0: Fraction(a, p)}, []
        a = Fraction(num(1 + n % 3), p)
        if a.denominator > 1:
            q = 10 if (a * 10).denominator == 1 else 100
            yield "to_fraction", [a, None], {0: int(a * q), 1: q}, []
        b = bottom()
        w, a = r.randrange(1, 13), r.randrange(1, b)
        yield "to_improper", [w, a, b, None], {3: w * b + a}, []
        yield "to_mixed", [w * b + a - n % 2 * a, b, None], {0: a - n % 2 * a, 2: w}, []
        k = r.randrange(1, 13)
        yield "times_fraction", [a, b, k, None, None], {3: a * k // b, 4: a * k % b}, []
        v, c = r.randrange(1, 13), r.randrange(1, b)
        s = (w + v) * b + a + c
        yield "add_mixed", [w, a, v, c, b], {0: s // b, 1: s % b}, []
        if (w, a) < (v, c):
            w, a, v, c = v, c, w, a
        s = (w - v) * b + a - c
        yield "subtract_mixed", [w, a, v, c, b], {0: s // b, 1: s % b}, []

def expected(task, given, want):
    if task == "compare_fractions":
        a, b, c, d, _ = given
        return {4: cmp(a * d, c * b)}
    return want
