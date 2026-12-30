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
    "times": "base: the times tables", "plus:ab": "base: adding two digits", "same": "handling: copying a square",
    "filled": "handling: an empty square counts as zero", "either": "seen at a glance", "order": "seen at a glance",
    "half": "seen at a glance", "copy": "handling: copying a line", "rest": "handling: copying a line",
    "begin": "seen at a glance: where a number starts", "climb.1": "seen at a glance: where a number starts",
    "zeros": "handling: writing zeros", "lead": "handling: no zeros in front of a number",
    "front": "handling: copying part of a line", "after": "handling: copying part of a line",
    "lift": "handling: copying part of a line", "end": "seen at a glance: where a number ends",
    "shorter": "handling: crossing out a zero", "next": "base: counting on", "nextprime": "the order of trying, seen at a glance",
    "even": "base: the times tables", "five": "base: the times tables", "three": "base: the times tables",
    "nine": "base: the times tables", "judge": "seen at a glance", "smallprime": "seen at a glance",
    "both.1": "handling: going on to the next step", "cancel.1": "handling: going on to the next step",
    "attempt.1": "handling: going on to the next step", "settle.2": "handling: going on to the next step", "six.2": "handling: going on to the next step",
}
# Rules that are skills although all they lead to is pruned: knowing where to look is the skill.
KEEP = {"test.1", "test.2", "settle.1", "lowest.1"}


def row(name, n):
    """The squares that show n, a whole number or a Fraction with tenths or hundredths. Nothing stands on either side."""
    whole, after = divmod(Fraction(n), 1)
    out = [((name, i), int(d)) for i, d in enumerate(reversed(str(whole)))]
    if isinstance(n, Fraction):
        digits = str(int(after * 100)).zfill(2)
        digits = digits[0] + digits[1].replace("0", "")
        out += [((name, -1), ".")] + [((name, -2 - i), int(d)) for i, d in enumerate(digits)]
        out.append(((name, -2 - len(digits)), "_"))
    return out + [((name, len(str(whole))), "_")]

def shown(n):
    """How many digits row writes after the point."""
    return 1 if (n * 10).denominator == 1 else 2

def last(squares):
    return min((i for (_, i), s in squares if s != "_"), default=0)

def read(b, name):
    """What the line shows, as it is written."""
    line, out, i = b.lines.get(name, {}), "", 0
    while line.get(i, "_") != "_":
        out, i = str(line[i]) + out, i + 1
    i = -1
    while line.get(i, "_") != "_":
        out, i = out + str(line[i]), i - 1
    return out

def cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def cases(seed=4, many=150):
    """(task, the givens, the answers). A given ("place", i) is a place. An answer is a number or what a single square
    holds, and a decimal answer is given as it is written. For factors it is the list of pairs."""
    r = random.Random(seed)
    def num(d):
        return r.choice([r.randrange(1, 10 ** d), r.randrange(10 ** (d - 1), 10 ** d), r.randrange(1, 10) * 10 ** (d - 1),
                         int("".join(r.choice("0199") for _ in range(d))) or 9])
    for a in range(1, 100):
        yield "factors", [a], [(k, a // k) for k in range(1, a + 1) if a % k == 0 and k * k <= a]
        yield "prime", [a], ["y" if a > 1 and all(a % k for k in range(2, a)) else "n"]
    for b in range(2, 10):
        for c in range(2, 10):
            for a in range(1, b):
                yield "smallerparts", [a, b, b * c], [a * c]
                d = r.randrange(1, c)
                yield "comparefractions", [a, b, d, c], [cmp(a * c, d * b)]
    for b in (2, 3, 4, 5, 6, 8, 10, 12, 100):
        for a in range(1, b, 1 if b < 100 else 3):
            yield "lowest", [a, b], [a // gcd(a, b), b // gcd(a, b)]
    for b in (14, 20, 21, 28, 30, 40, 50, 60, 80, 90, 100, 120):
        for a in sorted({*range(10, b, 10), r.randrange(1, b), r.randrange(1, b), *range(7, b if b < 30 else 0, 7)}):
            if gcd(a, b) % 11:
                yield "lowest", [a, b], [a // gcd(a, b), b // gcd(a, b)]
    for n in range(many):
        d = 1 + n % 5
        a, b = num(d), num(r.randint(1, d))
        yield "add", [a, b], [a + b]
        a, b = max(a, b), min(a, b)
        yield "subtract", [a, b], [a - b]
        c = a if n % 9 == 0 else r.choice([num(d), a + r.randint(1, 9), num(d + 1)])
        yield "compare", [a, c], [cmp(a, c)]
        yield "compare", [c, a], [cmp(c, a)]
        d = 2 + n % 4
        a, i = r.randrange(10 ** (d - 1), 10 ** d), 1 + n // 4 % (d - 1)
        yield "round", [a, ("place", i)], [(a + 5 * 10 ** (i - 1)) // 10 ** i * 10 ** i]
        a, b = num(1 + n % 4), num(1 + n % 2) if n % 4 < 2 else num(1)
        yield "multiply", [a, b if n % 20 else 0], [a * b if n % 20 else 0]
        a, b = num(1 + n % 4), r.randrange(2, 10)
        yield "divide", [a, b], [a // b, a % b]
        yield "multiple", [a, b], ["n" if a % b else "y"]
        a, b = num(1 + n % 3), num(1 + n % 3)
        yield "perimeter", [a, b], [2 * (a + b)]
        a, b = num(1 + n % 2), num(1 + n % 2)
        yield "area", [a, b], [a * b]
        a, b = Fraction(num(1 + n % 4), 100), Fraction(num(1 + n % 3), 10 ** (1 + n % 2))
        k = max(shown(a), shown(b))
        yield "add", [a, b], [f"{(a + b) // 1}.{int((a + b) % 1 * 10 ** k):0{k}}"]
        yield "compare", [a, b], [cmp(a, b)]
        a, p = num(1 + n % 3), r.choice([10, 100])
        yield "todecimal", [a, p], [f"{a // p}.{a % p:0{len(str(p)) - 1}}"]
        a = Fraction(num(1 + n % 3), p)
        if a.denominator > 1:
            q = 10 if (a * 10).denominator == 1 else 100
            yield "fromdecimal", [a], [int(a * q), q]
        b = r.randrange(2, 10)
        w, a = r.randrange(1, 13), r.randrange(1, b)
        yield "toimproper", [w, a, b], [w * b + a]
        a = a if n % 2 else 0
        yield "tomixed", [w * b + a, b], [w, a]
        k, a = r.randrange(1, 13), r.randrange(1, b)
        yield "timesfraction", [k, a, b], [a * k // b, a * k % b]
        v, c = r.randrange(1, 13), r.randrange(1, b)
        s = (w + v) * b + a + c
        yield "addmixed", [w, a, v, c, b], [s // b, s % b]
        if (w, a) < (v, c):
            w, a, v, c = v, c, w, a
        s = (w - v) * b + a - c
        yield "subtractmixed", [w, a, v, c, b], [s // b, s % b]


def problems(**k):
    """(task, the marks and the squares on the grid at the start, check(board) -> None or what went wrong)"""
    for task, given, right in cases(**k):
        args, squares = [], []
        for n, g in enumerate(given):
            if isinstance(g, tuple):
                args.append(g[1])
            else:
                args.append(f"given{n}")
                squares += row(args[-1], g)
        single = lambda w: isinstance(w, str) and not w[0].isdigit()
        answers = [] if task == "factors" else [("answer", 0) if single(w) else f"answer{n}" for n, w in enumerate(right)]
        marks = [("right", (last(squares),)), (task, (*args, *answers))]

        def check(b):
            if task == "factors":
                got, want = sorted((int(read(b, x)), int(read(b, y))) for (x, y), _ in b.index.get("entry", ())), right
            else:
                got, want = [b.signs.get(a) if single(w) else read(b, a) for a, w in zip(answers, right)], list(map(str, right))
            return None if got == want else (task, given, want, got)
        yield task, marks, squares, check
