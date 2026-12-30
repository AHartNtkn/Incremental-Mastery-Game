"""Problems for grade 4's program, with right answers, and what of it is no skill."""
import random
from fractions import Fraction
from math import gcd, lcm

TASKS = {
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
    "times": "base: the times tables", "plus:ab": "base: adding two digits", "same": "handling: copying a square",
    "filled": "handling: an empty square counts as zero", "either": "seen at a glance", "order": "seen at a glance",
    "half": "seen at a glance", "copy": "handling: copying a line", "rest": "handling: copying a line",
    "begin": "seen at a glance: where a number starts", "climb.1": "seen at a glance: where a number starts",
    "zeros": "handling: writing zeros", "lead": "handling: no zeros in front of a number",
    "before": "handling: copying part of a line", "after": "handling: copying part of a line",
    "lift": "handling: copying part of a line", "end": "seen at a glance: where a number ends",
    "shorter": "handling: crossing out a zero", "next": "base: counting on", "nextprime": "the order of trying, seen at a glance",
    "even": "base: the times tables", "five": "base: the times tables", "three": "base: the times tables",
    "nine": "base: the times tables", "judge": "seen at a glance", "smallprime": "seen at a glance",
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
    "shape": "what the name means: all that is left of foursides", "tens": "seen at a glance: what the number is", "outward": "seen at a glance: where a number starts",
    "sides": "seen at a glance", "widest": "seen at a glance", "alike": "seen at a glance", "match": "seen at a glance",
    "leftmost": "seen at a glance: the first mark", "rightmost": "seen at a glance: the last mark",
    "down": "seen at a glance: the last mark", "turn": "base: the right angle, the straight angle and the full turn",
}
# Tasks that leave marks and no answer line.
SETS = {"factors", "expanded", "mirror"}
# Rules that are skills although all they lead to is pruned: knowing where to look is the skill.
KEEP = {"test.1", "test.2", "settle.1", "lowest.1", "multiply.3", "cut.1", "fold.1", "howmany.1", "repeating.1"}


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
            yield "lowest", [a, b], [a // gcd(a, b), b // gcd(a, b)]
    for p in (11, 13, 17, 19, 23):
        for a, b in ((1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5), (11, 12), (11, 13), (13, 17)):
            yield "lowest", [a * p, b * p], [a, b]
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
        if n % 20 == 0:
            yield "multiply", [0, a], [0]
            a, b = num(2 + n // 20 % 2), 100 * r.randrange(1, 10) + r.randrange(1, 10)
            yield "multiply", [a, b], [a * b]
        a, b = num(1 + n % 4), r.randrange(2, 10)
        yield "divide", [a, b], [a // b, a % b]
        c, d = num(3 + n % 2), r.choice([4, 9])
        yield "multiple", [c, d], ["n" if c % d else "y"]
        c, d = num(2 + n % 3), num(2 + n % 5 // 4)
        yield "divide", [c, d], [c // d, c % d]
        c, i = num(2 + n % 4), n // 4 % (2 + n % 4)
        i = min(i, len(str(c)) - 1)
        yield "worth", [c, ("place", i)], [c // 10 ** i % 10 * 10 ** i]
        c, d = (r.randrange(1, 13) * k for k in [r.randrange(1, 10)] * 2) if n % 2 else (num(2), num(2))
        yield "gcd", [c, d], [gcd(c, d)]
        yield "lcm", [c, d], [lcm(c, d)]
        d, f = r.choice([(b, b), (r.randrange(2, 13), r.randrange(2, 13)), (b, b * r.randrange(2, 5))])
        c, e = r.randrange(1, d + 1), r.randrange(1, f + 1)
        x, y = Fraction(c, d), Fraction(e, f)
        yield "addfractions", [c, d, e, f], [(x + y).numerator, (x + y).denominator]
        if x < y:
            x, y, c, d, e, f = y, x, e, f, c, d
        yield "subtractfractions", [c, d, e, f], [(x - y).numerator, (x - y).denominator]
        for depth in (1, 2, 2):
            yield "value", [("line", t := expression(r, depth)[0])], [expression_value(t)]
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


def more_cases(seed=4, many=120):
    """The cases about measuring, patterns, shapes and data. A given ("sign", s) is one square, ("line", t) is a
    line of signs from left to right, ("signs", t) is one that starts at place 1, and ("row", left, right) is a row of a picture."""
    r = random.Random(seed)
    num = lambda d: r.randrange(10 ** (d - 1), 10 ** d)
    sign = lambda s: ("sign", s)
    units = {("km", "m"): 1000, ("m", "cm"): 100, ("m", "mm"): 1000, ("cm", "mm"): 10, ("kg", "g"): 1000, ("L", "mL"): 1000,
             ("ft", "in"): 12, ("yd", "ft"): 3, ("yd", "in"): 36, ("lb", "oz"): 16, ("T", "lb"): 2000, ("gal", "qt"): 4,
             ("qt", "pt"): 2, ("pt", "c"): 2, ("h", "min"): 60, ("min", "s"): 60, ("day", "h"): 24, ("week", "day"): 7,
             ("year", "month"): 12}
    for (u, v), k in units.items():
        for d in (1, 1, 1, 2, 2, 2):
            w, a = num(d), r.randrange(1, k)
            yield "tosmaller", [w, sign(u), sign(v)], [w * k]
            yield "joinunits", [w, a, sign(u), sign(v)], [w * k + a]
            n = w * k + r.choice([0, a])
            yield "tolarger", [n, sign(u), sign(v)], [n // k, n % k]
        yield "tolarger", [a, sign(u), sign(v)], [0, a]
    for n in range(many):
        a, b = num(1 + n % 2), num(1 + n // 2 % 2)
        yield "sidefromperimeter", [2 * (a + b), a], [b]
        x = int("".join(r.choice("0123456789") for _ in range(2 + n % 4))) + 10 ** (1 + n % 4)
        yield "expanded", [x], sorted(int(c) * 10 ** i for i, c in enumerate(reversed(str(x))) if c != "0")
        k, s = num(1 + n // 3 % 2), num(1 + n // 6 % 3)
        if n % 3 == 0:
            yield "pattern", [s, s + k, s + 2 * k], [s + 3 * k]
        elif n % 3 == 1:
            yield "pattern", [s + 3 * k, s + 2 * k, s + k], [s]
        else:
            m, s = r.randrange(2, 7), r.randrange(1, 10)
            yield "pattern", [s, s * m, s * m * m], [s * m ** 3]
        k, i = r.randrange(2, 7), num(1 + n % 3)
        shown = "".join(r.choice("abcox") for _ in range(k))
        yield "repeating", [("signs", shown), k, i], [shown[(i - 1) % k]]
        a, b = num(1 + n % 3), num(1 + n % 2)
        for op, x, y, z in (("+", a, b, a + b), ("-", a + b, b, a), ("*", a, b, a * b), ("/", a * b, b, a)):
            left = r.random() < .5
            yield "unknown", [("line", "?") if left else x, sign(op), y if left else ("line", "?"), z], [x if left else y]
        a, b = (5 * r.randrange(0, 37) if n % 2 else r.randrange(0, 181) for _ in "ab")
        yield "protractor", [a, b], [abs(a - b)]
        t, w = r.choice([("right", 90), ("straight", 180), ("full", 360)])
        a = r.randrange(5, w - 10)
        b = r.randrange(1, w - a)
        yield "missingangle", [sign(t), a, b], [w - a - b]
        b = r.choice([k for k in range(2, 37) if 360 % k == 0])
        a = r.randrange(1, b)
        yield "turnangle", [a, b], [360 // b * a]
        kind = lambda a: "a" if a < 90 else "r" if a == 90 else "o"
        a = r.choice([90, r.randrange(1, 90), r.randrange(91, 180), r.randrange(80, 101)])
        yield "anglekind", [a], [kind(a)]
        a = r.choice([90, r.randrange(20, 90), r.randrange(91, 150)])
        b = r.randrange(5, 180 - a - 4)
        t = [a, b, 180 - a - b]
        r.shuffle(t)
        yield "trianglebyangles", t, [max(map(kind, t), key="aro".index)]
        a = num(1 + n % 2) + 1
        t = r.choice([[a] * 3, [a, a, r.randrange(1, 2 * a)], sorted({a + 1, a + 2, a + 3})])
        r.shuffle(t)
        yield "trianglebysides", t, [{1: "equilateral", 2: "isosceles", 3: "scalene"}[len(set(t))]]
        w = 2 + n % 3
        rows = [[r.choice("ox") for _ in range(w)] for _ in range(4)]
        yield "mirror", [("row", None, h) for h in rows], rows
        whole = [([*h], [*h]) for h in rows]
        if n % 2:
            left = r.choice(whole)[0]
            i = r.randrange(w)
            left[i] = "o" if left[i] == "x" else "x"
        yield "symmetric", [("row", *h) for h in whole], ["n" if n % 2 else "y"]
        b = r.choice([2, 4, 8])
        data = [r.randrange(1, b + 1) for _ in range(4 + n % 6)]
        stacks = [data.count(k) for k in range(1, b + 1)]
        ticks = ("line", "".join(map(str, range(1, b + 1))))
        yield "buildplot", [("line", "".join(map(str, data))), ticks], ["".join(map(str, stacks))[::-1]]
        counts = ("line", "".join(map(str, stacks)))
        yield "plotrange", [ticks, counts], [max(data) - min(data)]
        yield "plottotal", [ticks, counts, b], [sum(data) // b, sum(data) % b]
    # The marks on a four-sided shape: which sides are parallel, which are equally long, and which corners are right
    for name, sides, ticks, corner in (
            ("square", ["x", "xx", "x", "xx"], ["x"] * 4, "x"), ("rhombus", ["x", "xx", "x", "xx"], ["x"] * 4, "-"),
            ("rectangle", ["x", "xx", "x", "xx"], ["x", "xx", "x", "xx"], "x"),
            ("parallelogram", ["x", "xx", "x", "xx"], ["x", "xx", "x", "xx"], "-"),
            ("trapezoid", ["x", "-", "x", "-"], ["-"] * 4, "-"), ("trapezoid", ["x", "-", "x", "-"], ["-", "x", "-", "x"], "-"),
            ("other", ["-"] * 4, ["-"] * 4, "-"), ("other", ["-"] * 4, ["x", "x", "xx", "xx"], "-"),
            ("other", ["-"] * 4, ["-"] * 4, "x")):
        for k in range(4):
            turned = lambda m: m[k:] + m[:k]
            corners = [corner] * 4 if name != "other" else turned([corner, "-", "-", "-"])
            yield "foursides", [("line", turned(sides)), ("line", turned(ticks)), ("line", corners)], [name]


def expression(r, depth):
    """(its signs, its value, how tightly its last step binds)"""
    while True:
        if depth == 0:
            n = r.choice([r.randrange(1, 10), r.randrange(2, 10), r.randrange(10, 100)])
            return str(n), n, 3
        (s, a, p), (t, b, q) = expression(r, depth - 1), expression(r, r.randrange(depth))
        if r.random() < .5:
            s, a, p, t, b, q = t, b, q, s, a, p
        op, level = r.choice([("+", 1), ("-", 1), ("*", 2), ("/", 2)])
        if op == "-" and a < b or op == "/" and (b == 0 or a % b) or op == "*" and a * b > 9999:
            continue
        out = (s if p >= level else f"({s})") + op + (t if q > level else f"({t})")
        if len(out) <= 11:
            return out, {"+": a + b, "-": a - b, "*": a * b, "/": a // b if b else 0}[op], level

def expression_value(t):
    return int(eval(t.replace("/", "//")))


def problems(**k):
    """(task, the marks and the squares on the grid at the start, check(board) -> None or what went wrong)"""
    for task, given, right in (*cases(**k), *more_cases(**k)):
        args, squares = [], []
        for n, g in enumerate(given):
            if isinstance(g, tuple) and g[0] == "place":
                args.append(g[1])
            elif isinstance(g, tuple) and g[0] == "sign":
                args.append((f"given{n}", 0))
                squares += [(args[-1], g[1]), ((f"given{n}", 1), "_")]
            elif isinstance(g, tuple) and g[0] == "signs":
                args.append(f"given{n}")
                squares += [((args[-1], i), c) for i, c in enumerate([*g[1], "_"], 1)]
            elif isinstance(g, tuple) and g[0] == "row":
                args.append(f"given{n}")
                squares += [((args[-1], i), c) for i, c in enumerate([*g[2], "_"])]
                squares += [((args[-1], -1 - i), c) for i, c in enumerate([*g[1], "_"])] if g[1] else []
            elif isinstance(g, tuple):
                args.append(f"given{n}")
                signs = [int(c) if c.isdigit() else c for c in g[1]]
                squares += [((args[-1], i), c) for i, c in enumerate(["_", *signs, "_"], -1)]
            else:
                args.append(f"given{n}")
                squares += row(args[-1], g)
        single = lambda w: isinstance(w, str) and not w[0].isdigit()
        answers = [] if task in SETS else [("answer", 0) if single(w) else f"answer{n}" for n, w in enumerate(right)]
        marks = [("right", (last(squares) if task in ("add", "compare") else 0,)), (task, (*args, *answers))]

        def check(b):
            if task == "factors":
                got, want = sorted((int(read(b, x)), int(read(b, y))) for (x, y), _ in b.index.get("entry", ())), right
            elif task == "expanded":
                got, want = sorted(int(read(b, z)) for (_, z), _ in b.index.get("entry", ())), right
            elif task == "mirror":
                got = [[b.lines[a][-1 - i] for i in range(len(right[0]))] for a in args]
                want = right
            else:
                got, want = [b.signs.get(a) if single(w) else read(b, a) for a, w in zip(answers, right)], list(map(str, right))
            return None if got == want else (task, given, want, got)
        yield task, marks, squares, check
