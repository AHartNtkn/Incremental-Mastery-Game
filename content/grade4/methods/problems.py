"""Which inputs each of grade 4's tasks takes, and the right answers."""
import random
from fractions import Fraction
from itertools import product
from math import gcd, lcm

from inputs import Free, filled, inputs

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
    "round": lambda a, i: [(a + 5 * 10 ** (i - 1)) // 10 ** i * 10 ** i],
    "area": lambda a, b: [a * b],
    "tomixed": lambda a, b: [a // b, a % b],
    "prime": lambda n: "y" if n > 1 and all(n % k for k in range(2, n)) else "n",
    "perimeter": lambda a, b: [2 * (a + b)],
    "sidefromperimeter": lambda p, a: [p // 2 - a],
    "toimproper": lambda w, a, b: [w * b + a],
    "timesfraction": lambda k, a, b: [k * a // b, k * a % b],
    "smallerparts": lambda a, b, d: [a * d // b],
    "comparefractions": lambda a, b, c, d: cmp(a * d, c * b),
    "addfractions": lambda a, b, c, d: lowest(Fraction(a, b) + Fraction(c, d)),
    "subtractfractions": lambda a, b, c, d: lowest(Fraction(a, b) - Fraction(c, d)),
    "addmixed": lambda w, a, v, c, b: list(divmod((w + v) * b + a + c, b)),
    "subtractmixed": lambda w, a, v, c, b: list(divmod((w - v) * b + a - c, b)),
    "pattern": lambda a, b, c: [comes_next(a, b, c)],
    "protractor": lambda a, b: [abs(a - b)],
    "turnangle": lambda a, b: [360 * a // b],
    "trianglebyangles": lambda *abc: max(map(kind, abc), key="aro".index),
    "trianglebysides": lambda *abc: {1: "equilateral", 2: "isosceles", 3: "scalene"}[len(set(abc))],
}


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


SIGN = {"add": "+", "subtract": "-", "multiply": "*", "divide": "/", "compare": "<>", "fitsin": "/", "sumof": "+", "timesof": "*",
        "worth": "worth", "missing": "gap", "unknown": "find"}
WORDS = {"c": "cup"}                # c is also a side of a triangle


# The right answer of every statement ----------------------------------------------------------------------------

def num(x):
    return Fraction(x) if "." in x else int(x)

def places(x):
    return len(x.partition(".")[2])

def plus(x, y):
    return point(num(x) + num(y), max(places(x), places(y)))

def find(a, s, b, c):
    first = a == "?"
    x, c = int(b if first else a), int(c)
    n = {"+": lambda: c - x, "*": lambda: Fraction(c, x), "-": lambda: c + x if first else x - c, "/": lambda: c * x if first else Fraction(x, c)}[s]()
    assert n == int(n)
    return int(n)

def marked(t):
    a, b = t.split("^")
    return a, b

def pairs(n):
    return ",".join(f"{k}*{n // k}" for k in range(1, n + 1) if n % k == 0 and k * k <= n)

def ends(ticks, counts):
    return [t for t, n in zip(ticks, counts) if n != "0"]

def four(p, t, c):
    """Which four-sided shape it is, from its definition"""
    pairs = (p[0] == p[2] != "-") + (p[1] == p[3] != "-")
    if pairs < 2:
        return ("other", "trapezoid")[pairs]
    return {(1, 1): "square", (0, 1): "rectangle", (1, 0): "rhombus", (0, 0): "parallelogram"}[t[0] == t[1] != "-", c == "x"]

I = lambda f: lambda *a: f(*map(int, a))
TRUE = {
    "+": plus, "-": I(lambda x, y: x - y), "*": I(lambda x, y: x * y), "/": I(lambda x, y: divmod(x, y)),
    "<>": lambda x, y: cmp(num(x), num(y)), "find": find, "gap": lambda a, c: num(c) - num(a),
    "round": lambda t: ANSWERS["round"](int("".join(marked(t))), len(marked(t)[1]))[0],
    "worth": lambda t: int(marked(t)[0][-1]) * 10 ** len(marked(t)[1]),
    "expanded": lambda n: "+".join(str(int(c) * 10 ** (len(n) - 1 - i)) for i, c in enumerate(n) if c != "0"),
    "multiple": I(lambda a, b: "n" if a % b else "y"),
    "factors": I(pairs),
    "unit": lambda u, v: UNITS[u, {"cup": "c"}.get(v, v)], "turn": lambda t: ANGLES[t],
    "gcd": I(gcd), "lcm": I(lcm), "lowest": I(lambda a, b: lowest(Fraction(a, b))),
    "foursides": four,
    "symmetric": lambda *rows: "y" if all(r == r[::-1] for r in rows) else "n", "mirror": lambda *rows: [r[::-1] for r in rows],
    "buildplot": lambda d, t: "".join(str(d.count(x)) for x in t),
    "plotrange": lambda t, c: int(ends(t, c)[-1]) - int(ends(t, c)[0]),
    "plottotal": lambda t, c, b: divmod(sum(int(a) * int(b) for a, b in zip(t, c)), int(b)),
    "fromdecimal": lambda x: (x.replace(".", "").lstrip("0") or "0", 10 ** places(x)),
    "todecimal": I(lambda a, p: point(Fraction(a, p), len(str(p)) - 1)),
    "value": lambda t: eval(t.replace("/", "//")), "repeating": lambda p, k, n: p[(int(n) - 1) % int(k)],
    "trianglebysides": I(ANSWERS["trianglebysides"]), "trianglebyangles": I(ANSWERS["trianglebyangles"]), "anglekind": I(kind),
    "tosmaller": lambda n, u, v: int(n) * TRUE["unit"](u, v), "tolarger": lambda n, u, v: divmod(int(n), TRUE["unit"](u, v)),
    "joinunits": lambda w, a, u, v: int(w) * TRUE["unit"](u, v) + int(a), "missingangle": lambda t, a, b: ANGLES[t] - int(a) - int(b),
}
for name in ("perimeter", "area", "sidefromperimeter", "toimproper", "tomixed", "timesfraction", "smallerparts", "comparefractions",
             "addfractions", "subtractfractions", "addmixed", "subtractmixed", "pattern", "protractor", "turnangle", "prime"):
    TRUE[name] = I(ANSWERS[name])


def right(ask):
    got = TRUE[ask[0]](*ask[1:])
    return tuple(map(str, got)) if isinstance(got, (tuple, list)) else (str(got),)


# Each problem as a statement ---------------------------------------------------------------------------------------------------

def ask_of(task, givens):
    word = SIGN.get(task, task)
    if task in ("worth", "round"):
        n, i = givens
        n = n.rjust(i + 1, "0")
        return word, f"{n[:len(n) - i]}^{n[len(n) - i:]}"
    if task == "symmetric":
        return word, *("".join([*reversed(left), ":", *right_]) for left, right_ in givens)
    if task == "foursides":
        short = {"xx": "X"}
        p, t, c = ("".join(short.get(x, x) for x in g) for g in givens)
        return word, p, t, c[0]
    flat = ["".join(map(str, g)) if isinstance(g, (list, tuple)) else g for g in givens]
    if task in ("unknown", "missing"):
        return word, flat[0], flat[1], flat[2], flat[3]
    return word, *(WORDS.get(x, x) for x in flat)


def digits():
    """The facts, which are known by heart but also worked out"""
    for a in range(10):
        for b in range(10):
            yield "sumof", ("+", str(a), str(b))
            yield "timesof", ("*", str(a), str(b))
            yield "missing", ("gap", str(a), str(a + b))
            for d in range(a + 1, 10):
                yield "fitsin", ("/", str(10 * a + b), str(d))


def facts():
    """The facts to remember: what is given, the answer, and the rule that looks it up. Adding 0 or 1 is counting, times 0 or 1 is
    nothing to know, and 3 + 5 is 5 + 3."""
    def one(fact, given, answer, by):
        return dict(id=f"{fact}:{','.join(map(str, given))}", fact=fact, given=list(given), answer=list(answer), by=by)
    for a in range(2, 10):
        for b in range(a, 10):
            yield one("plus", (a, b), divmod(a + b, 10), "know +")
            yield one("times", (a, b), divmod(a * b, 10), "know *")
    for (u, v), k in UNITS.items():
        yield one("unit", (u, v), ["_"] * (5 - len(str(k))) + [int(c) for c in str(k)], "know unit")
    for t, k in ANGLES.items():
        yield one("turn", (t,), ["_"] * (4 - len(str(k))) + [int(c) for c in str(k)], "know turn")
    for s, k in zip("<=>", "aro"):
        yield one("anglename", (s,), [k], "compare with a right angle")
    for n, name in ((0, "scalene"), (1, "isosceles"), (3, "equilateral")):
        yield one("sidename", (n,), [name], "compare the sides")
    for how, name in (("one pair", "trapezoid"), ("two pairs", "parallelogram"), ("two pairs, equal sides", "rhombus"),
                      ("two pairs, equal sides, right corners", "square"), ("two pairs, right corners", "rectangle")):
        yield one("shapename", (how,), [name], "two pairs of parallel sides")


# Cases that a few random problems can miss: (task, what is given)
RARE = [("compare", ("3.40", "3.4")), ("compare", ("20.70", "20.7")), ("divide", ("950", "210")), ("lowest", ("11", "33")),
        ("lowest", ("26", "39")), ("lowest", ("52", "91")), ("lowest", ("77", "100")), ("addfractions", tuple("3747")),
        ("addfractions", tuple("8977")), ("prime", ("97",)), ("prime", ("49",)),
        ("factors", ("36",)), ("factors", ("81",)), ("factors", ("72",)), ("factors", ("99",)), ("multiple", ("96", "6")), ("multiply", ("103", "20")),
        ("multiply", ("12", "307")), ("addmixed", tuple("23145")), ("addmixed", tuple("21125")), ("subtractmixed", tuple("52145")),
        ("comparefractions", tuple("2334")), ("comparefractions", tuple("3423")), ("comparefractions", tuple("2436")), ("comparefractions", ("7", "12", "5", "8")),
        ("symmetric", ((("o", "x"), ("o", "x")),) * 4)]
KINDS = list(kinds())


def draw(i, many):
    """Problems of kind i, as statements"""
    task, givens, takes = KINDS[i]
    squares = [s for k, g in enumerate(givens) if not isinstance(g, Place) for s in squares_of(f"given{k}", g)]
    d, root = inputs(squares, [t(givens) for t in takes])
    for chosen in [] if root is False else d.sample(root, random.Random(i), many):
        signs = dict(filled(squares, chosen))
        page = type("B", (), {"signs": signs})()
        def text(k):
            out = [str(signs[f, p]) for f, p in sorted(signs, key=lambda s: -s[1]) if f == f"given{k}"]
            return "".join(c for c in out if c != "_")
        shown = [text(k) if isinstance(g, N) else str(g) if type(g) is int else seen(page, f"given{k}", g) for k, g in enumerate(givens)]
        yield ask_of(task, shown if task != "mirror" else [row for row, in shown])
