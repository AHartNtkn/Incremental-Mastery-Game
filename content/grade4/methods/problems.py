"""Which inputs each of grade 4's tasks takes, the right answers, and what of the program is no skill."""
import random
from fractions import Fraction
from itertools import product
from math import gcd, lcm

from chr.cover import Free, inputs

TASKS = {
    "sumof": "add two digits", "missing": "what must be added to reach a number?", "timesof": "multiply two digits",
    "fitsin": "how many times does it fit?",
    "add": "add", "subtract": "subtract", "compare": "compare two numbers", "round": "round to a place",
    "multiply": "multiply", "divide": "divide, with what is left over", "multiple": "is it a multiple?",
    "factors": "find every factor pair", "prime": "is it prime?", "perimeter": "perimeter of a rectangle",
    "area": "area of a rectangle", "todecimal": "tenths or hundredths as a decimal",
    "fromdecimal": "a decimal as tenths or hundredths", "toimproper": "mixed number to fraction",
    "tomixed": "fraction to mixed number", "timesfraction": "a whole number times a fraction",
    "smallerparts": "the same fraction in smaller parts", "comparefractions": "compare two fractions",
    "worth": "what a digit is worth", "value": "the value of an expression", "gcd": "greatest common divisor",
    "lcm": "least common multiple", "addfractions": "add fractions", "subtractfractions": "subtract fractions",
    "lowest": "a fraction in lowest terms", "addmixed": "add mixed numbers", "subtractmixed": "subtract mixed numbers",
    "sidefromperimeter": "a side of a rectangle from its perimeter",
    "expanded": "write a number as the sum of its parts", "pattern": "what comes next in a number pattern",
    "repeating": "which sign comes at a place in a repeating pattern", "unknown": "find the missing number in an equation", "tosmaller": "change to a smaller unit",
    "tolarger": "change to a larger unit", "joinunits": "two units into the smaller one",
    "protractor": "the size of an angle on a protractor", "missingangle": "the missing part of an angle",
    "turnangle": "a part of a full turn in degrees", "anglekind": "acute, right or obtuse",
    "trianglebysides": "name a triangle by its sides", "trianglebyangles": "name a triangle by its angles",
    "foursides": "name a four-sided shape", "symmetric": "is the fold a line of symmetry?",
    "mirror": "finish a symmetric picture", "buildplot": "make a line plot",
    "plotrange": "largest minus smallest on a line plot", "plottotal": "the total of a line plot",
}
# Facts and rules that are no skills, each with the reason.
PRUNE = {
    "twice": "seen at a glance: 2, 4, 6 and 8 as two equal parts", "same": "handling: copying a square",
    "filled": "handling: an empty square counts as zero", "either": "seen at a glance", "order": "assumed: which of two digits is larger",
    "half": "seen at a glance", "copy": "handling: copying a line", "rest": "handling: copying a line",
    "begin": "seen at a glance: where a number starts", "climb.1": "seen at a glance: where a number starts",
    "zeros": "handling: writing zeros", "lead": "handling: no zeros in front of a number",
    "before": "handling: copying part of a line", "after": "handling: copying part of a line",
    "lift": "handling: copying part of a line", "end": "seen at a glance: where a number ends",
    "shorter": "handling: crossing out a zero", "next": "assumed: counting", "nextprime": "the order of trying, seen at a glance",
    "even": "seen at a glance: multiples up to 9", "five": "seen at a glance: multiples up to 9", "three": "seen at a glance: multiples up to 9",
    "nine": "seen at a glance: multiples up to 9", "judge": "seen at a glance", "smallprime": "seen at a glance",
    "kind": "seen at a glance", "scan": "seen at a glance: where the numbers and signs are",
    "number": "seen at a glance: where the numbers and signs are", "pick": "handling: copying part of a line",
    "single": "handling: going on to the next step", "product.3": "handling: going on to the next step",
    "term": "handling: going on to the next step", "reach": "seen at a glance: where a number starts",
    "front": "seen at a glance: where a number starts", "push": "handling: copying a line",
    "pull": "handling: bringing down a digit", "euclid": "handling: going on to the next step",
    "both.1": "handling: going on to the next step", "cancel.1": "handling: going on to the next step",
    "pair.4": "handling: going on to the next step", "attempt.1": "handling: going on to the next step", "settle.2": "handling: going on to the next step", "six.2": "handling: going on to the next step",
    "divide.3": "seen at a glance: what the number is", "seek": "handling: going on to the next step",
    "spot": "seen at a glance: counting to a place", "between": "handling: going on to the next step", "tally.1": "handling: going on to the next step",
    "tally.3": "handling: going on to the next step", "apart.1": "handling: going on to the next step",
    "every": "seen at a glance", "onemore": "handling: going on to the next step",
    "folded.1": "handling: going on to the next step",
    "features": "seen at a glance", "tens": "seen at a glance: what the number is", "outward": "seen at a glance: where a number starts",
    "equals": "seen at a glance", "widest": "seen at a glance", "alike": "seen at a glance", "match": "seen at a glance",
    "leftmost": "seen at a glance: the first mark", "rightmost": "seen at a glance: the last mark",
    "down": "seen at a glance: the last mark", "larger": "seen at a glance", "room.2": "seen at a glance",
}
# Tasks that leave marks and no answer line.
SETS = {"factors", "expanded", "mirror"}
# Rules that are skills although all they lead to is pruned: knowing where to look is the skill.
KEEP = {"onto.3", "test.1", "test.2", "settle.1", "lowest.1", "multiply.3", "cut.1", "fold.1", "howmany.1", "repeating.1"}

# Facts the program looks up and can also work out: the task that does. Whatever uses the fact builds on that task's skills.
WORKED = {"plus:ab": "sumof", "plus:ad": "missing", "times:ab": "timesof", "fits:abc": "fitsin"}
# A fact that can't be worked out is a card, unless it is left out here. A fact that can be is a card only if it is let in here:
# the sums and products a person knows at once. Adding 0 or 1 is counting, times 0 or 1 is nothing to know, and 3 + 5 is 5 + 3.
CARDS = {"plus:ab": lambda a, b, *_: 2 <= a <= b, "times:ab": lambda x, y, *_: 2 <= x <= y, "shapename:a": lambda f, r: r != "other"}


# What a task is given. An int or a Fraction is that number, as it is written. The others:

class N:
    """Any number with so many digits, and so many after the point. `ones` are the digits it may end in."""
    def __init__(self, whole, after=0, ones=tuple(range(10))):
        self.whole, self.after, self.ones = whole, after, ones

class Place(int):
    """The number of a place."""

class Sign(str):
    """One square."""

class Line(tuple):
    """Signs from left to right, from place 0 on."""

class Signs(tuple):
    """Signs from left to right, from place 1 on."""

class Row(tuple):
    """A row of a picture: the signs from the fold to the left, or None, and from the fold to the right."""


def squares_of(name, g):
    """The squares that show a given. Nothing stands on either side."""
    if isinstance(g, N):
        top = g.whole - 1
        out = [((name, i), Free(tuple(x for x in (g.ones if i == 0 else range(10)) if x or i < top or top == 0))) for i in range(g.whole)]
        if g.after:
            out += [((name, -1), "."), *(((name, -2 - i), Free(tuple(range(10)))) for i in range(g.after)), ((name, -2 - g.after), "_")]
        return out + [((name, g.whole), "_")]
    if isinstance(g, Sign):
        return [((name, 0), str(g)), ((name, 1), "_")]
    if isinstance(g, Line):
        return [((name, i), c) for i, c in enumerate(["_", *g, "_"], -1)]
    if isinstance(g, Signs):
        return [((name, i), c) for i, c in enumerate([*g, "_"], 1)]
    if isinstance(g, Row):
        left, right = g
        return [((name, i), c) for i, c in enumerate([*right, "_"])] + ([((name, -1 - i), c) for i, c in enumerate([*left, "_"])] if left else [])
    return [((name, i), int(d)) for i, d in enumerate(reversed(str(g)))] + [((name, len(str(g))), "_")]


def read(b, name):
    """What the line shows, as it is written."""
    line, out, i = b.lines.get(name, {}), "", 0
    while line.get(i, "_") != "_":
        out, i = str(line[i]) + out, i + 1
    i = -1
    while line.get(i, "_") != "_":
        out, i = out + str(line[i]), i - 1
    return out

def seen(b, name, g):
    """The given as a value."""
    if isinstance(g, (Place, Sign)):
        return g
    if isinstance(g, (Line, Signs)):
        first = isinstance(g, Signs)
        return [b.signs[name, i + first] for i in range(len(g))]
    if isinstance(g, Row):
        return [[b.signs[name, side(i)] for i in range(len(g[1]))] for side in ((lambda i: -1 - i, lambda i: i) if g[0] else (lambda i: i,))]
    text = read(b, name)
    return Fraction(text) if "." in text else int(text)


# Conditions on the givens, by their number: total({0: 1, 2: -1}, ">=") says that the first is at least the third. where(f, 0, 1)
# says that f holds for the first two, and is for small numbers.

def weights(k, n, by=1):
    return {(f"given{k}", i): by * 10 ** i for i in range(n.whole)}

def total(by, how, more=0):
    def take(givens):
        out, base = {}, more
        for k, w in by.items():
            if isinstance(givens[k], N):
                out |= weights(k, givens[k], w)
            else:
                base += w * givens[k]
        return out, base, how
    return take

def where(f, *ks):
    def take(givens):
        args = [weights(k, givens[k]) if isinstance(givens[k], N) else givens[k] for k in ks]
        return lambda d: d.apply(f, f, [d.value(a) if isinstance(a, dict) else a for a in args])
    return take

def least(n, *ks):
    return [total({k: 1}, ">=", -n) for k in ks]

def W(a, b):
    return [N(k) for k in range(a, b + 1)]

def goes(x, y):
    return y > 0 and x % y == 0


# The right answers, found without the program

def cmp(a, b):
    return "<" if a < b else ">" if a > b else "="

def point(x, k):
    """x with k digits after the point"""
    return f"{int(x)}.{int(x % 1 * 10 ** k):0{k}}" if k else str(x)

def lowest(x):
    return [x.numerator, x.denominator]

def kind(a):
    return "a" if a < 90 else "r" if a == 90 else "o"

def missing(a, s, b, c):
    first = a == ["?"]
    return {"+": lambda k: c - k, "*": lambda k: c // k, "-": lambda k: c + k if first else k - c,
            "/": lambda k: c * k if first else k // c}[s](b if first else a)

def comes_next(a, b, c):
    return c + b - a if c - b == b - a else c * b // a

UNITS = {("km", "m"): 1000, ("m", "cm"): 100, ("m", "mm"): 1000, ("cm", "mm"): 10, ("kg", "g"): 1000, ("L", "mL"): 1000,
         ("ft", "in"): 12, ("yd", "ft"): 3, ("yd", "in"): 36, ("lb", "oz"): 16, ("T", "lb"): 2000, ("gal", "qt"): 4,
         ("qt", "pt"): 2, ("pt", "c"): 2, ("h", "min"): 60, ("min", "s"): 60, ("day", "h"): 24, ("week", "day"): 7,
         ("year", "month"): 12}
ANGLES = {"right": 90, "straight": 180, "full": 360}
SHAPES = [("square", ["x", "xx", "x", "xx"], "xxxx", "xxxx"), ("rhombus", ["x", "xx", "x", "xx"], "xxxx", "----"),
          ("rectangle", ["x", "xx", "x", "xx"], ["x", "xx", "x", "xx"], "xxxx"), ("parallelogram", ["x", "xx", "x", "xx"], ["x", "xx", "x", "xx"], "----"),
          ("trapezoid", "x-x-", "----", "----"), ("trapezoid", "x-x-", "-x-x", "----"), ("other", "----", "----", "----"),
          ("other", "----", ["x", "x", "xx", "xx"], "----"), ("other", "----", "----", "x---")]

ANSWERS = {
    "subtract": lambda a, b: [a - b], "compare": lambda a, b: cmp(a, b),
    "round": lambda a, i: [(a + 5 * 10 ** (i - 1)) // 10 ** i * 10 ** i],
    "multiply": lambda a, b: [a * b], "area": lambda a, b: [a * b], "divide": lambda a, b: [a // b, a % b],
    "tomixed": lambda a, b: [a // b, a % b], "multiple": lambda a, b: "n" if a % b else "y",
    "factors": lambda n: [(k, n // k) for k in range(1, n + 1) if n % k == 0 and k * k <= n],
    "prime": lambda n: "y" if n > 1 and all(n % k for k in range(2, n)) else "n",
    "perimeter": lambda a, b: [2 * (a + b)], "sidefromperimeter": lambda p, a: [p // 2 - a],
    "todecimal": lambda a, p: [point(Fraction(a, p), len(str(p)) - 1)],
    "toimproper": lambda w, a, b: [w * b + a], "timesfraction": lambda k, a, b: [k * a // b, k * a % b],
    "smallerparts": lambda a, b, d: [a * d // b], "comparefractions": lambda a, b, c, d: cmp(a * d, c * b),
    "lowest": lambda a, b: lowest(Fraction(a, b)), "gcd": lambda a, b: [gcd(a, b)], "lcm": lambda a, b: [lcm(a, b)],
    "addfractions": lambda a, b, c, d: lowest(Fraction(a, b) + Fraction(c, d)),
    "subtractfractions": lambda a, b, c, d: lowest(Fraction(a, b) - Fraction(c, d)),
    "addmixed": lambda w, a, v, c, b: list(divmod((w + v) * b + a + c, b)),
    "subtractmixed": lambda w, a, v, c, b: list(divmod((w - v) * b + a - c, b)),
    "worth": lambda a, i: [a // 10 ** i % 10 * 10 ** i],
    "expanded": lambda a: sorted(int(c) * 10 ** i for i, c in enumerate(reversed(str(a))) if c != "0"),
    "value": lambda t: [int(eval("".join(map(str, t)).replace("/", "//")))],
    "pattern": lambda a, b, c: [comes_next(a, b, c)], "repeating": lambda p, k, n: p[(n - 1) % k],
    "unknown": lambda a, s, b, c: [missing(a, s, b, c)],
    "tosmaller": lambda n, u, v: [n * UNITS[u, v]], "tolarger": lambda n, u, v: list(divmod(n, UNITS[u, v])),
    "joinunits": lambda w, a, u, v: [w * UNITS[u, v] + a], "protractor": lambda a, b: [abs(a - b)],
    "missingangle": lambda t, a, b: [ANGLES[t] - a - b], "turnangle": lambda a, b: [360 * a // b], "anglekind": kind,
    "trianglebyangles": lambda *abc: max(map(kind, abc), key="aro".index),
    "trianglebysides": lambda *abc: {1: "equilateral", 2: "isosceles", 3: "scalene"}[len(set(abc))],
    "foursides": lambda p, t, c: next(n for n, *marks in SHAPES for k in range(4)
                                      if [[*m[k:], *m[:k]] for m in marks] == [p, t, c]),
    "symmetric": lambda *rows: "y" if all(left == right for left, right in rows) else "n",
    "mirror": lambda *rows: [right for right, in rows], "buildplot": lambda data, ticks: ["".join(str(data.count(t)) for t in reversed(ticks))],
    "plotrange": lambda ticks, c: [max(t for t, n in zip(ticks, c) if n) - min(t for t, n in zip(ticks, c) if n)],
    "plottotal": lambda ticks, c, b: list(divmod(sum(t * n for t, n in zip(ticks, c)), b)),
}
# The answers of "add" and "fromdecimal" depend on how the decimals are written: see start.
ONE = {"compare", "multiple", "prime", "comparefractions", "repeating", "anglekind", "trianglebyangles", "trianglebysides",
       "foursides", "symmetric"}                                    # the answer is one square
TWO = {"divide", "tomixed", "fromdecimal", "timesfraction", "lowest", "addfractions", "subtractfractions", "addmixed", "subtractmixed",
       "tolarger", "plottotal"}                                     # the answer is two numbers


# The inputs

def expressions(most):
    """The ways to put `most` numbers together, as a string with # for each number, with no bracket that isn't needed."""
    def trees(n):
        if n == 1:
            yield "#", 3
        for k in range(1, n):
            for (s, p), (t, q) in product(list(trees(k)), list(trees(n - k))):
                for op, level in (("+", 1), ("-", 1), ("*", 2), ("/", 2)):
                    yield (s if p >= level else f"({s})") + op + (t if q > level else f"({t})"), level
    return [s for s, _ in trees(most)]

def sensible(text):
    """Does every step of the expression give a whole number?"""
    class Whole(int):
        def __add__(a, b): return Whole(int(a) + int(b))
        def __mul__(a, b): return Whole(int(a) * int(b))
        def __sub__(a, b):
            if a < b:
                raise ArithmeticError
            return Whole(int(a) - int(b))
        def __truediv__(a, b):
            if not goes(int(a), int(b)):
                raise ArithmeticError
            return Whole(int(a) // int(b))
    parts = text.split("#")
    code = compile("".join(p + (f"x[{k}]" if k < len(parts) - 1 else "") for k, p in enumerate(parts)), text, "eval")
    def ok(*xs):
        try:
            eval(code, {"x": [Whole(x) for x in xs]})
        except ArithmeticError:
            return False
        return True
    return ok

def expression_starts():
    for text, digits in [*((t, d) for t in expressions(2) for d in product((1, 2), repeat=2)),
                         *((t, d) for t in expressions(3) for d in ((1, 1, 1), (2, 1, 1)))]:
        squares, numbers, digits = [], [], list(digits)
        for c in text:
            if c != "#":
                squares.append(c)
                continue
            n = digits.pop(0)
            numbers.append({("given0", len(squares) + i): 10 ** (n - 1 - i) for i in range(n)})
            squares += [Free(tuple(range(1, 10)))] + [Free(tuple(range(10)))] * (n - 1)
        ok = sensible(text)
        yield Line(squares), lambda d, ok=ok, numbers=numbers, text=text: d.apply(text, ok, [d.value(n) for n in numbers])


def kinds():
    """(task, the kinds of givens, the conditions)"""
    r = random.Random(4)
    decimals = [N(a, b) for a in (1, 2) for b in (1, 2)]
    def every(task, *gs, takes=()):
        for g in product(*gs):
            yield task, g, takes
    yield from every("add", W(1, 5), W(1, 5))
    yield from every("add", decimals, decimals)
    yield from every("subtract", W(1, 5), W(1, 5), takes=[total({0: 1, 1: -1}, ">=")])
    yield from every("compare", W(1, 5), W(1, 5))
    yield from every("compare", decimals, decimals)
    for k in range(2, 6):
        for i in range(k):
            yield "worth", (N(k), Place(i)), []
            if i:
                yield "round", (N(k), Place(i)), []
        yield "expanded", (N(k),), []
    yield from every("multiply", W(1, 4), W(1, 1))
    yield from every("multiply", W(1, 3), W(2, 2))
    yield from every("multiply", W(2, 2), W(3, 3))
    yield from every("area", W(1, 2), W(1, 2))
    yield from every("divide", W(1, 4), W(1, 1), takes=least(1, 1))
    yield from every("divide", W(2, 4), W(2, 2))
    yield from every("divide", W(3, 4), W(3, 3))
    yield from every("divide", W(1, 5), (10, 100, 1000))
    yield from every("tomixed", W(1, 2), W(1, 1), takes=least(2, 1))
    yield from every("multiple", W(1, 4), W(1, 1), takes=least(2, 1))
    yield from every("factors", W(1, 2), takes=least(1, 0))
    yield from every("prime", W(1, 2), takes=least(1, 0))
    yield from every("perimeter", W(1, 3), W(1, 3), takes=least(1, 0, 1))
    yield from every("sidefromperimeter", [N(k, ones=(0, 2, 4, 6, 8)) for k in (1, 2, 3)], W(1, 3), takes=[*least(1, 1), total({0: 1, 1: -2}, ">")])
    yield from every("todecimal", W(1, 3), (10, 100))
    yield from every("fromdecimal", decimals)
    proper = [*least(1, 0, 1), total({1: 1, 2: -1}, "<")]
    yield from every("toimproper", W(1, 2), W(1, 1), W(1, 1), takes=proper)
    yield from every("timesfraction", W(1, 2), W(1, 1), W(1, 1), takes=proper)
    yield from every("smallerparts", W(1, 1), W(1, 1), W(1, 2), takes=[*least(1, 0, 2), total({0: 1, 1: -1}, "<"), where(goes, 2, 1)])
    yield from every("comparefractions", *[W(1, 1)] * 4, takes=least(1, 0, 1, 2, 3))
    yield from every("lowest", W(1, 2), W(1, 2), takes=[*least(1, 0), total({0: 1, 1: -1}, "<")])
    yield from every("lowest", W(1, 2), (100,))
    yield from every("gcd", W(1, 2), W(1, 2), takes=least(1, 0, 1))
    yield from every("lcm", W(1, 2), W(1, 2), takes=least(1, 0, 1))
    parts = [*least(1, 0, 2), total({0: 1, 1: -1}, "<="), total({2: 1, 3: -1}, "<=")]
    not_less = where(lambda a, b, c, d: a * d >= c * b, 0, 1, 2, 3)
    for task, more in (("addfractions", []), ("subtractfractions", [not_less])):
        yield task, (N(1), N(1), N(1), N(1)), parts + more
        for b, d in ((10, 10), (12, 12), (100, 100), (2, 10), (10, 5), (4, 12), (12, 3), (8, 12), (10, 12)):
            yield from every(task, W(1, len(str(b - 1))), [b], W(1, len(str(d - 1))), [d], takes=[*parts, *more])
        yield from every(task, W(1, 1), (10, 100), W(1, 1), [100], takes=[*parts, *more])
        for a, b, c in ((3, 10, 27), (7, 10, 5), (45, 100, 30), (88, 100, 63), (63, 100, 33)):
            yield task, (a, b, c, 100), []
    mixed = [*least(1, 0, 1, 2, 3), total({1: 1, 4: -1}, "<"), total({3: 1, 4: -1}, "<")]
    yield from every("addmixed", W(1, 2), W(1, 1), W(1, 1), W(1, 1), W(1, 1), takes=mixed)
    yield from every("subtractmixed", W(1, 2), W(1, 1), W(1, 1), W(1, 1), W(1, 1),
                     takes=[*mixed, where(lambda w, a, v, c: (w, a) >= (v, c), 0, 1, 2, 3)])
    for line, ok in expression_starts():
        yield "value", (line,), [lambda givens, ok=ok: ok]
    yield from every("pattern", W(1, 3), W(1, 3), W(1, 3), takes=[*least(1, 0), total({0: 1, 1: -2, 2: 1}, "=="), total({0: 1, 1: -1}, "<")])
    yield from every("pattern", W(1, 3), W(1, 3), W(1, 3), takes=[total({0: 1, 1: -2, 2: 1}, "=="), total({0: 1, 1: -1}, ">"), total({2: 2, 1: -1}, ">=")])
    for s, m in product(range(1, 10), range(2, 7)):
        yield "pattern", (s, s * m, s * m * m), []
    for k in range(2, 7):
        yield from every("repeating", [Signs([Free(tuple("abcox"))] * k)], [k], W(1, 3), takes=least(1, 2))
    what = Line("?")
    yield from every("unknown", [what], [Sign("+")], W(1, 2), W(1, 3), takes=[total({3: 1, 2: -1}, ">=")])
    yield from every("unknown", W(1, 2), [Sign("+")], [what], W(1, 3), takes=[total({3: 1, 0: -1}, ">=")])
    yield from every("unknown", [what], [Sign("-")], W(1, 2), W(1, 3))
    yield from every("unknown", W(1, 3), [Sign("-")], [what], W(1, 2), takes=[total({0: 1, 3: -1}, ">=")])
    yield from every("unknown", [what], [Sign("*")], W(1, 1), W(1, 3), takes=[where(goes, 3, 2)])
    yield from every("unknown", W(1, 1), [Sign("*")], [what], W(1, 3), takes=[where(goes, 3, 0)])
    yield from every("unknown", [what], [Sign("/")], W(1, 1), W(1, 2), takes=least(1, 2))
    yield from every("unknown", W(1, 3), [Sign("/")], [what], W(1, 1), takes=[where(goes, 0, 3), *least(1, 0)])
    for (u, v), k in UNITS.items():
        u, v, size = Sign(u), Sign(v), len(str(k))
        yield from every("tosmaller", W(1, 2), [u], [v], takes=least(1, 0))
        yield from every("tolarger", W(1, max(2, min(size, 4))), [u], [v], takes=least(1, 0))
        if k == 12:
            yield from every("tolarger", W(3, 3), [u], [v])
        yield from every("joinunits", W(1, 2), W(1, len(str(k - 1))), [u], [v], takes=[*least(1, 0, 1), total({1: 1}, "<", -k)])
    yield from every("protractor", W(1, 3), W(1, 3), takes=[total({0: 1}, "<=", -180), total({1: 1}, "<=", -180)])
    for t, w in ANGLES.items():
        yield from every("missingangle", [Sign(t)], W(1, 3), W(1, 3), takes=[*least(1, 1, 2), total({1: 1, 2: 1}, "<", -w)])
    for b in range(2, 37):
        if 360 % b == 0:
            yield from every("turnangle", W(1, len(str(b - 1))), [b], takes=[*least(1, 0), total({0: 1}, "<", -b)])
    yield from every("anglekind", W(1, 3), takes=[*least(1, 0), total({0: 1}, "<", -180)])
    yield from every("trianglebyangles", *[W(1, 3)] * 3, takes=[*least(1, 0, 1, 2), total({0: 1, 1: 1, 2: 1}, "==", -180)])
    yield from every("trianglebysides", *[W(1, 2)] * 3, takes=[total({a: 1, b: 1, c: -1}, ">") for a, b, c in ((0, 1, 2), (1, 2, 0), (0, 2, 1))])
    for _, *marks in SHAPES:
        for k in range(4):
            yield "foursides", tuple(Line([*m[k:], *m[:k]]) for m in marks), []
    for w in (2, 3, 4):
        half = [Free(("o", "x"))] * w
        yield "mirror", (Row((None, half)),) * 4, []
        if w < 4:
            yield "symmetric", (Row((half, half)),) * 4, []
    for b in (2, 4, 8):
        ticks = Line(range(1, b + 1))
        for n in range(2, {2: 6, 4: 4, 8: 3}[b]):
            yield "buildplot", (Line([Free(tuple(ticks))] * n), ticks), []
        for _ in range(40):          # longer ones have too many ways through, so these are examples
            data = [r.choice(ticks) for _ in range(r.randrange(5, 10))]
            counts = Line(data.count(t) for t in ticks)
            yield "buildplot", (Line(data), ticks), []
            yield "plottotal", (ticks, counts, b), []
        some = [lambda givens: ({("given1", i): 1 for i in range(len(givens[1]))}, 0, ">")]
        yield "plotrange", (ticks, Line([Free(tuple(range(10)))] * b)), some
        if b < 8:
            yield "plottotal", (ticks, Line([Free(tuple(range(4)))] * b), b), some


def digits(task, args, right, takes=()):
    """A start for a task on single digits, some of them given. right(*given) -> the others."""
    marks = [(task, tuple((a, 0) for a in args))]
    n = right.__code__.co_argcount
    def check(b):
        given, got = ([b.signs[a, 0] for a in part] for part in (args[:n], args[n:]))
        want = list(right(*given))
        return None if got == want else (task, given, want, got)
    return task, marks, [((a, 0), Free(tuple(range(10)))) for a in args[:n]], list(takes), check


def starts():
    """The marks and squares each kind of input starts with, the conditions on it, and check(board) -> None or what went wrong."""
    yield digits("sumof", "abto", lambda a, b: divmod(a + b, 10))
    yield digits("missing", "wxdt", lambda w, x: ((x - w) % 10, int(w > x)))
    yield digits("timesof", "xyto", lambda x, y: divmod(x * y, 10))
    yield digits("fitsin", "rxdq", lambda r, x, d: [(10 * r + x) // d], [({("r", 0): 1, ("d", 0): -1}, 0, "<")])
    for task, givens, takes in kinds():
        one = start(task, givens, [t(givens) for t in takes])
        if inputs(*one[2:4])[1] is not False:          # with some numbers of digits, no input fits
            yield one


def start(task, givens, takes):
    names, squares = [], []
    for k, g in enumerate(givens):
        names.append(int(g) if isinstance(g, Place) else (f"given{k}", 0) if isinstance(g, Sign) else f"given{k}")
        squares += [] if isinstance(g, Place) else squares_of(f"given{k}", g)
    many = 0 if task in SETS else 2 if task in TWO else 1
    outs = [("answer", 0)] if task in ONE else [f"answer{k}" for k in range(many)]
    right = min((-1 - g.after for g in givens if isinstance(g, N) and g.after), default=0)

    def check(b):
        values = [seen(b, f"given{k}", g) for k, g in enumerate(givens)]
        if task == "fromdecimal":
            want = [int(values[0] * 10 ** givens[0].after), 10 ** givens[0].after]
        elif task == "add":
            want = [point(sum(values), max(g.after for g in givens))]
        else:
            want = ANSWERS[task](*values)
        if task in ONE:
            got = b.signs.get(outs[0])
        elif task == "factors":
            got = sorted((int(read(b, x)), int(read(b, y))) for (x, y), _ in b.index.get("entry", ()))
        elif task == "expanded":
            got = sorted(int(read(b, z)) for (_, z), _ in b.index.get("entry", ()))
        elif task == "mirror":
            got = [[b.signs[a, -1 - i] for i in range(len(right_side))] for a, right_side in zip(names, want)]
        else:
            got, want = [read(b, a) for a in outs], [str(w) for w in want]
        return None if got == want else (task, values, want, got)
    return task, [("right", (right,)), (task, (*names, *outs))], squares, takes, check
