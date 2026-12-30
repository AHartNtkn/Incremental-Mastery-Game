"""Problems for grade 4's program, with right answers, and what of it is no skill."""
import random
from fractions import Fraction
from math import gcd

TASKS = {
    "add": "add", "subtract": "subtract", "compare": "compare two numbers", "round": "round to a place",
    "multiply": "multiply", "divide": "divide, with what is left over", "multiple": "is it a multiple?",
    "factors": "find every factor pair", "prime": "is it prime?", "perimeter": "perimeter of a rectangle",
    "area": "area of a rectangle", "todecimal": "tenths or hundredths as a decimal",
    "fromdecimal": "a decimal as tenths or hundredths", "toimproper": "mixed number to fraction",
    "tomixed": "fraction to mixed number", "timesfraction": "a whole number times a fraction",
    "smallerparts": "the same fraction in smaller parts", "comparefractions": "compare two fractions",
    "lowest": "a fraction in lowest terms", "addmixed": "add mixed numbers", "subtractmixed": "subtract mixed numbers",
}
# Facts and rules that are no skills, each with the reason.
PRUNE = {
    "times": "base: the times tables", "same": "handling: copying a cell", "taller": "seen at a glance",
    "short": "seen at a glance", "half": "seen at a glance", "copy": "handling: copying a row",
    "from": "handling: copying part of a row", "below": "handling: leaving cells empty",
}


def board(left, right=0):
    return [("column", (i,)) for i in range(right, left + 1)] + [("left", (left,)), ("right", (right,))]

def row(name, n, left, right):
    t = Fraction(n) * 1000
    assert t.denominator == 1 and t < 10 ** (left + 4), n
    return [((name, i), int(t) // 10 ** (i + 3) % 10) for i in range(right, left + 1)]

def read(b, name, left, right):
    v = sum(Fraction(10) ** i * b.signs[name, i] for i in range(right, left + 1))
    return int(v) if v.denominator == 1 else v

def cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def cases(seed=4, many=150):
    """(task, the givens, the answers, left and right column). A given ("place", i) is a place. An answer is a number, a
    card, or ("ones", n) when only the ones cell counts. For factors it is the list of pairs."""
    r = random.Random(seed)
    def num(d):
        return r.choice([r.randrange(1, 10 ** d), r.randrange(10 ** (d - 1), 10 ** d), r.randrange(1, 10) * 10 ** (d - 1),
                         int("".join(r.choice("0199") for _ in range(d))) or 9])
    for a in range(1, 100):
        yield "factors", [a], [(k, a // k) for k in range(1, a + 1) if a % k == 0 and k * k <= a], 2, 0
        yield "prime", [a], ["yes" if a > 1 and all(a % k for k in range(2, a)) else "no"], 2, 0
    for b in range(2, 10):
        for c in range(2, 10):
            for a in range(1, b):
                if c % b == 0:
                    yield "smallerparts", [a, b, c], [a * c // b], 2, 0
                d = r.randrange(1, c)
                yield "comparefractions", [a, b, d, c], [cmp(a * c, d * b)], 2, 0
    for b in (2, 3, 4, 5, 6, 8, 10, 12, 100):
        for a in range(1, b, 1 if b < 100 else 3):
            yield "lowest", [a, b], [a // gcd(a, b), b // gcd(a, b)], 2, 0
    for n in range(many):
        d = 1 + n % 5
        a, b = num(d), num(r.randint(1, d))
        yield "add", [a, b], [a + b], 5, 0
        a, b = max(a, b), min(a, b)
        yield "subtract", [a, b], [a - b], 5, 0
        c = a if n % 9 == 0 else r.choice([num(d), a + r.randint(1, 9), num(d + 1)])
        yield "compare", [a, c], [cmp(a, c)], 5, 0
        yield "compare", [c, a], [cmp(c, a)], 5, 0
        d = 2 + n % 4
        a, i = num(d), 1 + n // 4 % (d - 1)
        yield "round", [a, ("place", i)], [(a + 5 * 10 ** (i - 1)) // 10 ** i * 10 ** i], 5, 0
        a, b = num(1 + n % 4), num(1 + n % 2) if n % 4 < 2 else num(1)
        yield "multiply", [a, b if n % 20 else 0], [a * b if n % 20 else 0], 5, 0
        a, b = num(1 + n % 4), r.randrange(2, 10)
        yield "divide", [a, b], [a // b, ("ones", a % b)], 4, 0
        yield "multiple", [a, b], ["no" if a % b else "yes"], 4, 0
        a, b = num(1 + n % 3), num(1 + n % 3)
        yield "perimeter", [a, b], [2 * (a + b)], 4, 0
        a, b = num(1 + n % 2), num(1 + n % 2)
        yield "area", [a, b], [a * b], 4, 0
        a, b = Fraction(num(1 + n % 4), 100), Fraction(num(1 + n % 3), 10 ** (1 + n % 2))
        yield "add", [a, b], [a + b], 3, -2
        yield "compare", [a, b], [cmp(a, b)], 2, -2
        a, p = num(1 + n % 3), r.choice([10, 100])
        yield "todecimal", [a, p], [Fraction(a, p)], 3, -2
        a = Fraction(num(1 + n % 3), p)
        if a.denominator > 1:
            q = 10 if (a * 10).denominator == 1 else 100
            yield "fromdecimal", [a], [int(a * q), q], 5, -2
        b = r.randrange(2, 10)
        w, a = r.randrange(1, 13), r.randrange(1, b)
        yield "toimproper", [w, a, b], [w * b + a], 3, 0
        a = a if n % 2 else 0
        yield "tomixed", [w * b + a, b], [w, ("ones", a)], 3, 0
        k, a = r.randrange(1, 13), r.randrange(1, b)
        yield "timesfraction", [k, a, b], [a * k // b, ("ones", a * k % b)], 3, 0
        v, c = r.randrange(1, 13), r.randrange(1, b)
        s = (w + v) * b + a + c
        yield "addmixed", [w, a, v, c, b], [s // b, s % b], 2, 0
        if (w, a) < (v, c):
            w, a, v, c = v, c, w, a
        s = (w - v) * b + a - c
        yield "subtractmixed", [w, a, v, c, b], [s // b, s % b], 2, 0


def problems(**k):
    """(task, the marks and the squares on the board at the start, check(board) -> None or what went wrong)"""
    for task, given, right, hi, lo in cases(**k):
        args, squares = [], []
        for n, g in enumerate(given):
            if isinstance(g, tuple):
                args.append(g[1])
            else:
                args.append(f"given{n}")
                squares += row(args[-1], g, hi, lo)
        answers = [] if task == "factors" else [("answer", 0) if isinstance(a, str) else f"answer{n}" for n, a in enumerate(right)]
        marks = board(hi, lo) + [(task, (*args, *answers))]

        def check(b):
            if task == "factors":
                got = sorted((read(b, x, hi, lo), read(b, y, hi, lo)) for (x, y), _ in b.index.get("entry", ()))
            else:
                got = [b.signs.get(a) if isinstance(w, str) else ("ones", b.signs[a, 0]) if isinstance(w, tuple)
                       else read(b, a, hi, lo) for a, w in zip(answers, right)]
            return None if got == right else (task, given, right, got)
        yield task, marks, squares, check
