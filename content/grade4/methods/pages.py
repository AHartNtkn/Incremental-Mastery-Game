"""Every kind of problem in problems.py as a statement of arithmetic.page, solved on a page, and compared with the right answer.

Every way to answer every statement that comes up is tried, and each answer is compared with one found without the program. No rule
depends on anything but true statements on the page, so then no order of moves can lead to a wrong one."""
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "procedure"), str(ROOT / "content/grade4/methods")]
sys.setrecursionlimit(20000)
import page as G  # noqa: E402
import problems as P  # noqa: E402
from inputs import filled, inputs  # noqa: E402

PROGRAM = G.Program((ROOT / "content/grade4/methods/arithmetic.page").read_text())
SIGN = {"add": "+", "subtract": "-", "multiply": "*", "divide": "/", "compare": "<>", "fitsin": "/", "sumof": "+", "timesof": "*",
        "worth": "worth", "missing": "gap", "unknown": "find"}
WORDS = {"c": "cup"}                # c is also a side of a triangle


# The right answer of every statement ----------------------------------------------------------------------------

def num(x):
    return Fraction(x) if "." in x else int(x)

def places(x):
    return len(x.partition(".")[2])

def plus(x, y):
    return P.point(num(x) + num(y), max(places(x), places(y)))

def column(sign):
    def f(a, b, k):
        if a == ".":
            return ".", k
        x, y, k = int(a.replace("_", "0")), int(b.replace("_", "0")), int(k)
        if sign == "-":
            d = x - y - k
            return str(d % 10), str(int(d < 0))
        if a == "_" and (sign == "*" or b == "_"):
            return (str(k) if k else "_"), "0"
        n = x * y + k if sign == "*" else x + y + k
        return str(n % 10), str(n // 10)
    return f

def find(a, s, b, c):
    first = a == "?"
    x, c = int(b if first else a), int(c)
    n = {"+": lambda: c - x, "*": lambda: Fraction(c, x), "-": lambda: c + x if first else x - c, "/": lambda: c * x if first else Fraction(x, c)}[s]()
    assert n == int(n)
    return int(n)

def marked(t):
    a, b = t.split("^")
    return a, b

def factors(n, most):
    return ",".join(f"{k}*{n // k}" for k in range(1, n + 1) if n % k == 0 and k * k <= n and k <= most)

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
    "<>": lambda x, y: P.cmp(num(x), num(y)), "find": find, "gap": lambda a, c: num(c) - num(a), "column+": column("+"), "column-": column("-"), "column*": column("*"),
    "guess": I(lambda n, d: min(9, int(str(n)[:len(str(n)) - len(str(d)) + 1]) // int(str(d)[0]))),
    "most": I(lambda n, d, g: min(g, n // d)),
    "round": lambda t: P.ANSWERS["round"](int("".join(marked(t))), len(marked(t)[1]))[0],
    "worth": lambda t: int(marked(t)[0][-1]) * 10 ** len(marked(t)[1]),
    "expanded": lambda n: "+".join(str(int(c) * 10 ** (len(n) - 1 - i)) for i, c in enumerate(n) if c != "0"),
    "multiple": I(lambda a, b: "n" if a % b else "y"), "digits": I(lambda n: n and (n - 1) % 9 + 1),
    "factors": I(lambda n: factors(n, n)), "upto": I(factors), "common": I(lambda a, b, k: "n" if a % k or b % k else "y"),
    "unit": lambda u, v: P.UNITS[u, {"cup": "c"}.get(v, v)], "turn": lambda t: P.ANGLES[t],
    "gcd": I(gcd), "lcm": I(lcm), "lowest": I(lambda a, b: P.lowest(Fraction(a, b))),
    "foursides": four, "fold": lambda r: "y" if r[:r.index(":")] == r[:r.index(":"):-1] else "n", "flip": lambda r: r[::-1],
    "symmetric": lambda *rows: "y" if all(r == r[::-1] for r in rows) else "n", "mirror": lambda *rows: [r[::-1] for r in rows],
    "buildplot": lambda d, t: "".join(str(d.count(x)) for x in t), "firstmark": lambda t, c: ends(t, c)[0], "lastmark": lambda t, c: ends(t, c)[-1],
    "plotrange": lambda t, c: int(ends(t, c)[-1]) - int(ends(t, c)[0]), "marks": lambda t, c: sum(int(a) * int(b) for a, b in zip(t, c)),
    "plottotal": lambda t, c, b: divmod(sum(int(a) * int(b) for a, b in zip(t, c)), int(b)),
    "fromdecimal": lambda x: (x.replace(".", "").lstrip("0") or "0", 10 ** places(x)),
    "todecimal": I(lambda a, p: P.point(Fraction(a, p), len(str(p)) - 1)),
    "value": lambda t: eval(t.replace("/", "//")), "repeating": lambda p, k, n: p[(int(n) - 1) % int(k)],
    "trianglebysides": I(P.ANSWERS["trianglebysides"]), "trianglebyangles": I(P.ANSWERS["trianglebyangles"]), "anglekind": I(P.kind),
    "tosmaller": lambda n, u, v: int(n) * TRUE["unit"](u, v), "tolarger": lambda n, u, v: divmod(int(n), TRUE["unit"](u, v)),
    "joinunits": lambda w, a, u, v: int(w) * TRUE["unit"](u, v) + int(a), "missingangle": lambda t, a, b: P.ANGLES[t] - int(a) - int(b),
}
for name in ("perimeter", "area", "sidefromperimeter", "toimproper", "tomixed", "timesfraction", "smallerparts", "comparefractions",
             "addfractions", "subtractfractions", "addmixed", "subtractmixed", "pattern", "protractor", "turnangle", "prime"):
    TRUE[name] = I(P.ANSWERS[name])


def right(ask):
    got = TRUE[ask[0]](*ask[1:])
    return tuple(map(str, got)) if isinstance(got, (tuple, list)) else (str(got),)


# The problems ---------------------------------------------------------------------------------------------------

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


def cards():
    """The facts worth a card: what is given, the answer, and the rules that use it. Adding 0 or 1 is counting, times 0 or 1 is
    nothing to know, and 3 + 5 is 5 + 3."""
    def card(fact, given, answer, by, of=None):
        return dict(id=f"{fact}:{','.join(map(str, given))}", fact=of or by, given=list(given), answer=list(answer), by=by)
    for a in range(2, 10):
        for b in range(a, 10):
            yield card("plus", (a, b), divmod(a + b, 10), "know +")
            yield card("times", (a, b), divmod(a * b, 10), "know *")
    for (u, v), k in P.UNITS.items():
        yield card("unit", (u, v), ["_"] * (5 - len(str(k))) + [int(c) for c in str(k)], "know unit")
    for t, k in P.ANGLES.items():
        yield card("turn", (t,), ["_"] * (4 - len(str(k))) + [int(c) for c in str(k)], "know turn")
    for s, k in zip("<=>", "aro"):
        yield card("anglename", (s,), [k], "anglekind.1")
    for n, name in ((0, "scalene"), (1, "isosceles"), (3, "equilateral")):
        yield card("sidename", (n,), [name], "trianglebysides.1")
    for how, name in (("one pair", "trapezoid"), ("two pairs", "parallelogram"), ("two pairs, equal sides", "rhombus"),
                      ("two pairs, equal sides, right corners", "square"), ("two pairs, right corners", "rectangle")):
        yield card("shapename", (how,), [name], "shapetwo.1")


# Cases that a few random problems can miss: (task, what is given)
RARE = [("compare", ("3.40", "3.4")), ("compare", ("20.70", "20.7")), ("divide", ("950", "210")), ("lowest", ("11", "33")),
        ("lowest", ("26", "39")), ("lowest", ("77", "100")), ("prime", ("97",)), ("prime", ("49",)),
        ("factors", ("36",)), ("factors", ("81",)), ("factors", ("72",)), ("factors", ("99",)), ("multiple", ("96", "6")), ("multiply", ("103", "20")),
        ("multiply", ("12", "307")), ("addmixed", tuple("23145")), ("addmixed", tuple("21125")), ("subtractmixed", tuple("52145")),
        ("comparefractions", tuple("2334")), ("comparefractions", tuple("3423")), ("comparefractions", tuple("2436")),
        ("symmetric", ((("o", "x"), ("o", "x")),) * 4)]
KINDS = list(P.kinds())


def draw(i, many):
    """Problems of kind i, as statements"""
    task, givens, takes = KINDS[i]
    squares = [s for k, g in enumerate(givens) if not isinstance(g, P.Place) for s in P.squares_of(f"given{k}", g)]
    d, root = inputs(squares, [t(givens) for t in takes])
    for chosen in [] if root is False else d.sample(root, random.Random(i), many):
        signs = dict(filled(squares, chosen))
        seen = type("B", (), {"signs": signs})()
        def text(k):
            out = [str(signs[f, p]) for f, p in sorted(signs, key=lambda s: -s[1]) if f == f"given{k}"]
            return "".join(c for c in out if c != "_")
        shown = [text(k) if isinstance(g, P.N) else str(g) if type(g) is int else P.seen(seen, f"given{k}", g) for k, g in enumerate(givens)]
        yield ask_of(task, shown if task != "mirror" else [row for row, in shown])


class Uses:
    """What was used to answer some problems, and what for"""
    def __init__(self):
        self.works = set()                  # the steps of one way to answer one statement, with everything it needs
        self.can = defaultdict(set)         # a step -> what the work it is part of can need
        self.next = defaultdict(set)        # a step -> the steps that what it asks for can take

    def add(self, ask, memo, seen):
        """Every statement that can come up, each answered in every way, and what it needs in the shortest"""
        todo = [ask]
        while todo:
            ask = todo.pop()
            if ask in seen:
                continue
            seen.add(ask)
            answers = {w.answer for w in PROGRAM.ways(ask)}
            assert answers == {right(ask)}, f"{ask} = {answers}, not {right(ask)}"
            for w in PROGRAM.ways(ask):
                needs = [n for need in w.needs for n in (need.needs if isinstance(need, G.Block) else [need])]
                todo += needs
                used = set(w.steps).union(*(below(n, memo) for n in needs))
                if not ask[0].startswith("column"):        # a column is never asked for by itself
                    self.works.add(frozenset(used))
                for s in w.steps:
                    self.can[s] |= used
                    self.next[s].update(*(memo["way", n] for n in needs))


def below(ask, memo):
    """The steps of the shortest way to answer a statement"""
    if ("steps", ask) not in memo:
        memo["steps", ask] = frozenset()
        best = None
        for w in PROGRAM.ways(ask):
            needs = [n for need in w.needs for n in (need.needs if isinstance(need, G.Block) else [need])]
            items = {ask: w.answer}
            for need in needs:
                items |= G.work(PROGRAM, need, memo["page"]) or {("none",) * 999: ()}
            if best is None or G.room(items) < best[0]:
                best = G.room(items), set(w.steps).union(*(below(n, memo) for n in needs)), w.steps
        memo["steps", ask], memo["way", ask] = frozenset(best[1]), best[2]
    return memo["steps", ask]


def do(job):
    """(task, how many, the most squares used, problems that don't fit on the page, what used which steps)"""
    task, asks = job if isinstance(job[1], list) else (KINDS[job[0]][0], list(draw(*job)))
    uses, most, big, memo, seen = Uses(), 0, [], defaultdict(dict), set()
    for ask in asks:
        uses.add(ask, memo, seen)
        items = G.work(PROGRAM, ask, memo["page"])
        most = max(most, G.room(items))
        if not G.place(items):
            big.append((ask, G.room(items)))
    return task, len(asks), most, big, uses


def solve_all(many, only=()):
    """`many` of each kind of problem, and at least ten times as many of each task"""
    kinds = Counter(k[0] for k in KINDS)
    jobs = [(t, [a for u, a in digits() if u == t]) for t in ("fitsin", "timesof", "sumof", "missing")]
    jobs += [(i, max(many, -(-10 * many // kinds[k[0]]))) for i, k in enumerate(KINDS)]
    jobs += [(t, [ask_of(t, g)]) for t, g in RARE]
    with Pool() as pool:
        yield from pool.imap_unordered(do, [j for j in jobs if not only or (j[0] if isinstance(j[1], list) else KINDS[j[0]][0]) in only], 2)


def check(many, only=()):
    """(how many problems of each task, the most squares each took, those that don't fit, the steps nothing used)"""
    runs, most, big, used = Counter(), Counter(), [], set()
    for task, n, room, large, uses in solve_all(many, only):
        runs[task] += n
        most[task] = max(most[task], room)
        big += large
        used.update(*uses.works)
    steps = {s for cs in PROGRAM.clauses.values() for c in cs for s in c.steps} | {n for n in PROGRAM.names if n.startswith("know ")}
    return runs, most, big, [] if only else sorted(steps - used)


def scatter(asks, seed, rows=12, columns=30):
    """Write statements, their blocks and their answers in any places where nothing has to change, on a page that is far too small,
    and read the page after every move: nothing on it may be wrong."""
    r, page, reads = random.Random(seed), {}, 0
    items = {}
    for ask in asks:
        items |= G.work(PROGRAM, ask, {})
    def put(cells, at):
        new = {(at[0] + i, at[1] + j): s for (i, j), s in cells.items()}
        if all(0 <= i < rows and 0 <= j < columns and page.get((i, j), s) == s for (i, j), s in new.items()):
            page.update(new)
            return True
    true = {" ".join(s for _, s in sorted(G.cells(i, a).items()) if s != "_") for i, a in items.items() if not isinstance(i, G.Block) and G.size(i)[0]}
    todo = [i for i in items if G.size(i)[0]]
    spots = [(i, j) for i in range(-1, rows) for j in range(columns)]
    placed = []
    for _ in range(400):
        if placed and r.random() < 0.3:
            item, at = r.choice(placed)
            put(G.cells(item, items[item]), at)
        else:
            item = r.choice(todo)
            at = r.choice(spots)
            if put(G.cells(item), at):
                placed.append((item, at))
        for found in G.statements(page):
            reads += 1
            if isinstance(found, tuple):
                sign, x, y, z = found
                assert TRUE[sign](x, y) in (z, int(z) if "." not in z else None), found
            else:
                assert found in true, found
    return reads
