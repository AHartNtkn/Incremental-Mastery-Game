"""The problem writer's host problems: the taught methods run on problems the writer makes up here.

A where-step (choosing which values an operation takes) is posed on the page of a problem that the taught
methods (tools/teacher.py) work, at the point where the method makes that choice. This file is where the
writer makes those problems. Each kind is one taught method, or a short story the writer tells in their
own words, worked by the taught methods. Nothing here comes from the sampled problems or the skill side's
families (procedure/tasks.md row 6 reads only the step library and the taught methods). The numbers are
drawn over the ranges a grade 4 player works with: whole numbers to 1,000,000, one-digit divisors,
the denominators 2, 3, 4, 5, 6, 8, 10 and 12.

    KINDS[name] = (draw, solve): draw(R) gives a host's givens (None to skip a draw), solve(t) works it on a
    teacher.Trace and states the answer.
    run_all(solve, givens) runs every taught method a host admits: [(method, Trace)].
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import teacher as T                      # noqa: E402
from teacher import Trace, ans, Ref      # noqa: E402

DENS = [2, 3, 4, 5, 6, 8, 10, 12]


def run_all(solve, givens):
    """Every taught method the host admits: each choice between methods (`Trace.pick`) taken each way."""
    out, todo, seen = [], [{}], set()
    while todo:
        forced = todo.pop()
        t = Trace(dict(givens))
        t.forced = dict(forced)
        solve(t)
        name = "; ".join(f"{o}" for k, o, *_ in t.taken) or "taught"
        if name in seen:
            continue
        seen.add(name)
        out.append((name, t))
        for k, o, opts, _ in t.taken:
            if k not in forced:
                todo += [{**forced, k: x} for x in opts if x != o]
    return out


def num(R, lo=2, hi=6):
    k = R.randint(lo, hi)
    return R.randint(10 ** (k - 1), 10 ** k - 1)


def clause(text, *asks):
    """A sentence of a story and the relations it states (productions.py's story parts)."""
    return {"text": text, "asks": list(asks)}


def ask(sit, q, **kw):
    return {"situation": sit, "q": list(q), **kw}


# ---- one taught method on numbers the writer chooses
def _sum(R):
    return dict(a=num(R, 2, 6), b=num(R, 2, 6))


def _difference(R):
    a = num(R, 2, 6)
    return dict(a=a, b=R.randint(1, a))


def _many(R):
    return dict(nums=[num(R, 1, 4) for _ in range(R.randint(3, 4))])


def _less_many(R):
    w = num(R, 3, 5)
    k = R.randint(2, 3)
    return dict(w=w, parts=[R.randint(1, w // (k + 1)) for _ in range(k)])


def _product(R):
    return R.choice([dict(a=num(R, 2, 4), b=R.randint(2, 9)), dict(a=R.randint(10, 99), b=R.randint(10, 99)),
                     dict(a=R.randint(1, 9), b=R.randint(1, 9)), dict(a=R.randint(1, 9) * 10 ** R.randint(1, 3), b=R.randint(2, 9))])


def _quotient(R):
    return dict(a=R.randint(10, 9999), b=R.randint(2, 9))


def _exact(R):
    b = R.randint(2, 9)
    return dict(a=b * R.randint(2, 999), b=b)


def _divides(R):
    return dict(n=R.randint(2, 999), k=R.choice([2, 3, 4, 5, 6, 7, 8, 9, 10]))


def _frac_pair(R):
    d1, d2 = R.choice(DENS), R.choice(DENS)
    return dict(a_n=R.randint(1, d1 - 1), a_d=d1, c_n=R.randint(1, d2 - 1), c_d=d2)


def _mixed_pair(R, sub=False):
    d = R.choice(DENS)
    w1, n1, w2, n2 = R.randint(1, 9), R.randint(0, d - 1), R.randint(0, 8), R.randint(0, d - 1)
    if sub:     # nothing is taken from nothing: the number taken away has wholes and parts
        w2, n2 = max(w2, 1), max(n2, 1)
        if (w1, n1) <= (w2, n2):
            w1, n1, w2, n2 = w2 + 1, n2, w1, n1
    return dict(w1=w1, n1=n1, w2=w2, n2=n2, d=d)


def _g(t, *names):
    return [t.g(n) for n in names]


def _parts(t, name):
    return [Ref(f"given:{name}#{i}", v) for i, v in enumerate(t.givens[name])]


def _say(x):
    return f"{x.value:,}"


KINDS = {
    "sum": (_sum, lambda t: ans(t, [T.add_any(t, *_g(t, "a", "b"))])),
    "difference": (_difference, lambda t: ans(t, [T.sub_any(t, *_g(t, "a", "b"))])),
    "sum of several": (_many, lambda t: ans(t, [T.add_many(t, _parts(t, "nums"))])),
    "take away several": (_less_many, lambda t: ans(t, [T.sub_many(t, t.g("w"), _parts(t, "parts"))])),
    "whole less known parts": (_less_many, lambda t: ans(t, [T.missing_part_of(t, t.g("w"), _parts(t, "parts"))])),
    "product": (_product, lambda t: ans(t, [T.multiply(t, *_g(t, "a", "b"))])),
    "quotient and remainder": (_quotient, lambda t: ans(t, list(T.divide(t, *_g(t, "a", "b"))))),
    "exact quotient": (_exact, lambda t: ans(t, [T.quotient(t, *_g(t, "a", "b"))])),
    "does it divide": (_divides, lambda t: ans(t, [T.divides(t, *_g(t, "n", "k"))])),
    "factor pairs": (lambda R: dict(n=R.randint(2, 100)), lambda t: ans(t, T.factor_pairs(t, t.g("n"))[0])),
    "compare": (lambda R: dict(a=num(R, 1, 6), b=num(R, 1, 6)), lambda t: ans(t, [T.compare(t, *_g(t, "a", "b"), "compare them")])),
    "order by lining up": (lambda R: dict(xs=R.sample(range(10, 999999), R.randint(3, 4))), lambda t: ans(t, T.line_up(t, _parts(t, "xs")))),
    "order by placing": (lambda R: dict(xs=R.sample(range(10, 9999), R.randint(3, 4))),
                         lambda t: ans(t, T.insert_all(t, _parts(t, "xs"), lambda x, y: T.compare(t, x, y, f"compare {_say(x)} with {_say(y)}"), _say))),
    "round": (lambda R: (lambda n: dict(n=n, unit=R.choice([u for u in (10, 100, 1000, 10000) if u * 10 <= n])))(num(R, 3, 6)), lambda t: ans(t, [T.round_to(t, *_g(t, "n", "unit"))])),
    "expanded form": (lambda R: dict(n=num(R, 2, 6)), lambda t: ans(t, [v for k, d, v in T.expanded(t, t.g("n"))], "the expanded form")),
    "compare fractions": (_frac_pair, lambda t: ans(t, [T.frac_compare(t, *_g(t, "a_n", "a_d", "c_n", "c_d"))])),
    "to an improper fraction": (lambda R: (lambda d: dict(w=R.randint(1, 9), n=R.randint(1, d - 1), d=d))(R.choice(DENS)),
                                lambda t: ans(t, [T.to_improper(t, *_g(t, "w", "n", "d"))])),
    "to wholes and parts": (lambda R: (lambda d: dict(n=R.randint(d + 1, 9 * d), d=d))(R.choice([2, 3, 4, 5, 6, 8])),
                            lambda t: T.mixed_answer(t, *T.make_wholes(t, *_g(t, "n", "d")), t.g("d"))),
    "add mixed numbers": (_mixed_pair, lambda t: T.mixed_answer(t, *T.mixed_add(t, *_g(t, "w1", "n1", "w2", "n2", "d")), t.g("d"))),
    "subtract mixed numbers": (lambda R: _mixed_pair(R, True), lambda t: T.mixed_answer(t, *T.mixed_sub(t, *_g(t, "w1", "n1", "w2", "n2", "d")), t.g("d"))),
    "compare mixed numbers": (lambda R: (lambda d: dict(x=[R.randint(0, 9), R.randint(1, d - 1), d], y=[R.randint(0, 9), R.randint(1, d - 1), d]))(R.choice(DENS)),
                              lambda t: ans(t, [T.compare_mixed(t, _parts(t, "x"), _parts(t, "y"))])),
}


# ---- stories, told by the writer: a clause that states a relation, among clauses that do not
def _groups(R):
    a, b = R.randint(2, 12), R.randint(2, 12)
    return a, b


STORY = {
    # situation: (draw the quantities, the clause that states them, the operation that finds the unknown)
    "equal_groups_total": (_groups, lambda a, b: f"There are {a} boxes with {b} crayons in each. How many crayons are there?", "mul"),
    "times_as_many": (_groups, lambda a, b: f"A tree is {a} times as tall as a {b} foot fence. How tall is the tree?", "mul"),
    "area": (_groups, lambda a, b: f"A rug is {a} feet long and {b} feet wide. What is its area in square feet?", "mul"),
    "join": (lambda R: (num(R, 1, 4), num(R, 1, 4)), lambda a, b: f"A shop sold {a:,} cups in the morning and {b:,} in the afternoon. How many cups did it sell?", "add"),
    "take_away": (lambda R: (lambda w: (w, R.randint(1, w - 1)))(num(R, 2, 4)), lambda w, k: f"A tank held {w:,} liters and {k:,} liters were drained. How many liters are left?", "sub"),
    "missing_part": (lambda R: (lambda w: (w, R.randint(1, w - 1)))(num(R, 2, 4)), lambda w, k: f"Of {w:,} seats, {k:,} are taken. How many are free?", "sub"),
    "share_equally": (lambda R: (lambda b: (b * R.randint(2, 99), b))(R.randint(2, 9)), lambda a, b: f"{a:,} marbles are shared equally by {b} friends. How many does each friend get?", "div"),
    "how_many_groups": (lambda R: (lambda b: (b * R.randint(2, 99), b))(R.randint(2, 9)), lambda a, b: f"{a:,} eggs are packed {b} to a carton. How many cartons are filled?", "div"),
    "area_side": (lambda R: (lambda l, w: (l * w, l))(R.randint(2, 9), R.randint(2, 9)), lambda a, l: f"A patio covers {a} square meters and is {l} meters long. How wide is it?", "div"),
    "square_side": (lambda R: (4 * R.randint(2, 25), 4), lambda p, k: f"A square frame is {p} inches around. How long is each side?", "div"),
    "square_perimeter": (lambda R: (4, R.randint(2, 25)), lambda k, s: f"Each side of a square tile is {s} cm. How far is it around the tile?", "mul"),
    "square_area": (lambda R: (lambda s: (s * s,))(R.randint(1, 10)), lambda a: f"A square table top covers {a} square feet. How long is each side?", "sqrt"),
    "add_to_make": (lambda R: (lambda w: (w, R.randint(1, w - 1)))(num(R, 2, 4)), lambda w, k: f"Lee has {k:,} stamps. How many more does Lee need to have {w:,}?", "sub"),
}

FILLER = ["The sun was out all day.", "Everyone had a good time.", "It was a Tuesday.", "The bell rang at noon.",
          "Nobody was late.", "The room was painted blue."]


def _story(sit):
    draw_q, text, op = STORY[sit]

    def draw(R):
        q = draw_q(R)
        main = clause(text(*q), ask(sit, q))
        others = R.sample(FILLER, R.randint(1, 2))
        at = R.randint(0, len(others))
        story = [clause(x) for x in others[:at]] + [main] + [clause(x) for x in others[at:]]
        return dict(story=story, **{f"q{i}": v for i, v in enumerate(q)})

    def solve(t):
        k = next(i for i, c in enumerate(t.givens["story"]) if c["asks"])
        o, xs = T.setup(t, Ref(f"given:story#{k}", t.givens["story"][k]))
        if op == "sqrt":
            return ans(t, [t.step("mul.square_fact", [xs[0]], f"which number times itself makes {xs[0].value}?")])
        if op == "sum4":
            return ans(t, [T.add_many(t, xs, "the sides")])
        f = {"add": T.add_any, "sub": T.sub_any, "mul": T.multiply, "div": T.quotient}[op]
        return ans(t, [f(t, *xs)])
    return draw, solve




# ---- a step taken where the problem's own question says which values it takes. The question is a given
# like the numbers, so the values a step takes are a choice among what the page shows.
def _with(question, **g):
    return dict(question=question, **g)


def _mul_test(R):
    a, b = R.randint(2, 99), R.randint(2, 9)
    c = a * b + R.choice([0, 0, 1, 10, -10])
    return _with(f"Is {a} × {b} equal to {c}?", a=a, b=b, c=c)


def _statement(R):
    a, b = num(R, 1, 5), num(R, 1, 5)
    op = R.choice(["<", ">", "="])
    return _with(f"Is it true that {a:,} {op} {b:,}?", a=a, op=op, b=b)


def _rem_zero(R):
    b = R.randint(2, 9)
    a = b * R.randint(2, 300) + R.choice([0, 0, R.randint(1, b - 1)])
    return _with(f"Does {b} divide {a:,} with nothing left over?", a=a, b=b)


def _two_multiples(R):
    k1, k2 = R.sample([2, 3, 4, 5, 6, 7, 8, 9], 2)
    n = R.choice([k1 * k2 * R.randint(1, 9), k1 * R.randint(2, 40), R.randint(10, 300)])
    return _with(f"Is {n} a multiple of {k1} and of {k2}?", n=n, k1=k1, k2=k2)


def _both(t):
    d1, d2 = T.divides(t, t.g("n"), t.g("k1")), T.divides(t, t.g("n"), t.g("k2"))
    return ans(t, [t.step("logic.and", [d1, d2], f"a multiple of both only if it is a multiple of each")])


def _but_not(t):
    d1, d2 = T.divides(t, t.g("n"), t.g("k1")), T.divides(t, t.g("n"), t.g("k2"))
    return ans(t, [t.step("logic.and_not", [d1, d2], f"a multiple of the first and not of the second")])


def _prime(t):
    fs, _ = T.factor_pairs(t, t.g("n"))
    return ans(t, [t.step("fac.is_prime", fs, "prime when the only factors are 1 and the number")])


def _between(R):
    lo = num(R, 1, 4)
    return _with(f"Name a whole number greater than {lo:,} and less than {lo + R.randint(3, 50):,}.", lo=lo, hi=lo + R.randint(3, 50))


def _between_solve(t):
    lo, hi = t.g("lo"), t.g("hi")
    m = T.range_method(t, [lo, hi])
    if m == T.RANGE_METHODS[0]:
        return ans(t, [t.step("cnt.next", [lo], f"one past {lo.value:,}")])
    pick = lo.value + (hi.value - lo.value) // 2
    return ans(t, [T.choose_checked(t, [lo, hi], pick, None,
                                    lambda n: [T.compare(t, n, lo, f"{pick:,} against {lo.value:,}"), T.compare(t, n, hi, f"{pick:,} against {hi.value:,}")])])


def _dec(R, places=None):
    places = places or R.choice([1, 2])
    n = R.randint(1, 10 ** places * 9 - 1)
    return T.P._dec_w(n, 10 ** places) if places == 2 else f"{n // 10}.{n % 10}"


def _dec_compare(t):
    (n1, u1), (n2, u2) = T.read_dec(t, t.g("x")), T.read_dec(t, t.g("y"))
    if u1.value != u2.value:
        if u1.value == 10:
            n1 = t.step("dec.in_units", [t.g("x"), u2], f"{t.givens['x']} in hundredths")
        else:
            n2 = t.step("dec.in_units", [t.g("y"), u1], f"{t.givens['y']} in hundredths")
    return ans(t, [T.compare(t, n1, n2, f"compare the counts, {n1.value} and {n2.value}")])


def _name(R):
    n = R.randint(1001, 999999)
    th, rest = n // 1000, n % 1000
    w = T.P._words999(th) + " thousand" + (", " + T.P._words999(rest) if rest else "")
    return _with("Write the number in digits.", words=w)


def _name_solve(t):
    p = t.step("name.periods", [t.g("words")], "split the name at the word thousand")
    th = t.step("name.read", [p[0]], f"read {p.value[0]}")
    k = t.step("name.thousand", [th], f"{th.value} thousand")
    if not p.value[1]:
        return ans(t, [k])
    rest = t.step("name.read", [p[1]], f"read {p.value[1]}")
    return ans(t, [T.add_any(t, k, rest, "the thousands", "the rest")])


def _place_of(R):
    n = num(R, 3, 6)
    ds = [int(c) for c in str(n)]
    once = [d for i, d in enumerate(ds) if ds.count(d) == 1 and i < len(ds) - 1]
    return _with(f"What is the value of the digit {once[0]} in {n:,}?", n=n, d=once[0]) if once else None


def _place_of_solve(t):
    c = T.chart(t, t.g("n"))
    split = Ref(t.wholes[t.g("n").ref].ref, t.wholes[t.g("n").ref].value)
    k = t.step("pv.place_of", [split, t.g("d")], f"the {t.givens['d']} is in the {T.PLACE[split.value.index(t.givens['d'])]}")
    return ans(t, [t.step("pv.term", [t.g("d"), k], f"{t.givens['d']} in that place")])


def _groups_numbers(R):
    a, b = R.randint(2, 9), R.randint(2, 9)
    return R.choice([_with(f"{a} rows of {b} chairs: how many chairs?", sit="equal_groups_total", a=a, b=b),
                     _with(f"{a * b} chairs in {a} equal rows: how many in each row?", sit="share_equally", a=a * b, b=a),
                     _with(f"{a * b} chairs, {b} to a row: how many rows?", sit="how_many_groups", a=a * b, b=b)])


def _groups_numbers_solve(t):
    sit = t.givens["sit"]
    o, xs = T.read_rel(t, sit, [t.g("a"), t.g("b")], "read the two numbers as equal groups")
    return ans(t, [(T.multiply if sit == "equal_groups_total" else T.quotient)(t, *xs)])


def _rect(R):
    l, w = R.randint(2, 30), R.randint(2, 30)
    return _with(f"A rectangle is {l} m by {w} m. How far is it around?", l=l, w=w)


def _rect_solve(t):
    s = t.step("geo.rect_sides", [t.g("l"), t.g("w")], "two sides of each")
    return ans(t, [T.add_many(t, [Ref(f"{s.ref}#{i}", v) for i, v in enumerate(s.value)], "the sides")])


def _same_count(R):
    n, p1, p2 = R.randint(2, 9), R.randint(2, 12), R.randint(2, 12)
    story = [clause(f"Sam buys {n} packs of {p1} pens.", ask("equal_groups_total", [n, p1])),
             clause(f"Sam also buys {n} packs of {p2} pencils.", ask("equal_groups_total", [n, p2])),
             clause("How many pens and pencils does Sam buy in all?", ask("join", [n * p1, n * p2]))]
    return dict(story=story, n=n, p1=p1, p2=p2)


def _same_count_solve(t):
    c = [Ref(f"given:story#{i}", v) for i, v in enumerate(t.givens["story"])]
    g = t.givens
    r = t.step("rel.same_count", c, "the same number of packs of each", result=[g["n"], g["p1"], g["p2"]])
    s = T.add_any(t, Ref(f"{r.ref}#1", r.value[1]), Ref(f"{r.ref}#2", r.value[2]), "the pens in a pack", "the pencils in a pack")
    return ans(t, [T.multiply(t, Ref(f"{r.ref}#0", r.value[0]), s, "the packs", "the things in a pack")])


def _leftover(R):
    b = R.randint(2, 9)
    a = b * R.randint(2, 99) + R.randint(1, b - 1)
    kind = R.choice(["must_fit", "drop"])
    text = (f"{a} people need seats at tables of {b}. How many tables are needed?" if kind == "must_fit"
            else f"{a} apples are packed in bags of {b}. How many bags can be filled?")
    return dict(story=[clause(text, ask("how_many_groups", [a, b], leftover=kind))], a=a, b=b)


def _leftover_solve(t):
    part = Ref("given:story#0", t.givens["story"][0])
    o, xs = T.setup(t, part)
    q, r = T.divide(t, *xs)
    kind = t.givens["story"][0]["asks"][0]["leftover"]
    opts = (["one more for what is left", "drop what is left"], "everything has to fit")
    pick = "one more for what is left" if kind == "must_fit" else "drop what is left"
    t.step("rem.decide_drop", [part, r], f"{r.value} left over: {pick}", opts)
    if kind == "must_fit":
        q = t.step("cnt.next", [q], "one more for what is left")
    return ans(t, [q])


def _closest(R):
    n = num(R, 2, 4)
    cands = R.sample(range(max(1, n - 60), n + 60), 4)
    return _with(f"Which of the numbers is closest to {n:,}?", n=n, cands=cands)


def _closest_solve(t):
    n = t.g("n")
    opts = (["take the number from it", "take it from the number"], "the candidate is greater than the number")
    kopts = (["take the new one", "keep the one you have"], "the new distance is smaller")
    best = bd = None
    for c in _parts(t, "cands"):
        rel = T.compare(t, c, n, f"{c.value:,} against {n.value:,}")
        t.step("dist.decide_from_candidate", [rel], f"{c.value:,} is {'above' if rel.value == '>' else 'not above'} {n.value:,}", opts)
        d = T.sub_any(t, c, n) if rel.value == ">" else T.sub_any(t, n, c)
        if best is None:
            best, bd = c, d
            continue
        r2 = T.compare(t, d, bd, f"{d.value} against {bd.value}")
        t.step("cmp.decide_keep", [r2], f"{d.value} {'is smaller' if r2.value == '<' else 'is not smaller'}", kopts)
        if r2.value == "<":
            best, bd = c, d
    return ans(t, [best])


def _ef(R):
    a, b = R.randint(2, 12), R.randint(2, 12)
    return dict(a=a, b=b, letter=R.choice("nxyk"), story=[clause(f"There are {a} vans with {b} people in each. Write an equation for the number of people, using a letter.",
                                                                 ask("equal_groups_total", [a, b]))])


def _ef_solve(t):
    o, xs = T.setup(t, Ref("given:story#0", t.givens["story"][0]))
    return ans(t, [t.step("eq.write_total", [*xs, t.g("letter")], "the equation", result=f"{xs[0].value} × {xs[1].value} = {t.givens['letter']}")])


def _eq_q(R):
    k, e = R.randint(2, 12), R.randint(2, 12)
    return dict(a=k * e, b=k, letter=R.choice("nxyk"), story=[clause(f"{k * e} cards are dealt equally to {k} players. Write an equation for the cards each player gets, using a letter.",
                                                                     ask("share_equally", [k * e, k]))])


def _eq_q_solve(t):
    o, xs = T.setup(t, Ref("given:story#0", t.givens["story"][0]))
    L = t.givens["letter"]
    return ans(t, [t.step("eq.write_quotient", [*xs, t.g("letter")], "the equation", result=f"{xs[0].value} ÷ {xs[1].value} = {L}")])


def _eq_d(R):
    w = num(R, 2, 3)
    k = R.randint(1, w - 1)
    return dict(a=w, b=k, letter=R.choice("nxyk"), story=[clause(f"A book has {w} pages and Ana has read {k}. Write an equation for the pages left, using a letter.",
                                                                 ask("missing_part", [w, k]))])


def _eq_d_solve(t):
    o, xs = T.setup(t, Ref("given:story#0", t.givens["story"][0]))
    L = t.givens["letter"]
    return ans(t, [t.step("eq.write_difference", [*xs, t.g("letter")], "the equation", result=f"{xs[0].value} − {xs[1].value} = {L}")])


def _eq_p(R):
    a, b = R.randint(2, 12), R.randint(2, 12)
    return _with(f"Find {a} × {b} and write the multiplication equation.", a=a, b=b)


def _eq_p_solve(t):
    p = T.multiply(t, t.g("a"), t.g("b"))
    return ans(t, [t.step("eq.write_product", [t.g("a"), t.g("b"), p], "the equation with the product")])


def _eq_fs(R):
    d = R.choice(DENS)
    a = R.randint(1, d - 1)
    return _with(f"Add {a}/{d} and the other fraction, and write the equation.", a=a, b=R.randint(1, d - 1), d=d)


def _eq_fs_solve(t):
    s = T.add_any(t, t.g("a"), t.g("b"), "the first parts", "the second parts")
    return ans(t, [t.step("eq.write_frac_sum", [t.g("a"), t.g("b"), s, t.g("d")], "the equation")])


UNITS = [("L", "mL"), ("kg", "g"), ("km", "m"), ("m", "cm"), ("cm", "mm"), ("h", "min"), ("min", "s"), ("yd", "ft"), ("ft", "in")]


def _convert(R):
    f, to = R.choice(UNITS)
    q = R.randint(2, 99)
    return _with(f"How many {to} are in {q} {f}?", q=q, **{"from": f, "to": to})


def _convert_solve(t):
    k = t.step("unit.factor", [t.g("from"), t.g("to")], f"1 {t.givens['from']} is so many {t.givens['to']}")
    return ans(t, [T.multiply(t, t.g("q"), k, "the amount", "the units in one")])


def _dec_order(R):
    xs = set()
    while len(xs) < R.randint(3, 4):
        xs.add(_dec(R, 2))
    return dict(xs=sorted(xs, key=lambda _: R.random()))


def _dec_order_solve(t):
    counts = {}

    def count(x):
        if x.ref not in counts:
            counts[x.ref] = T.read_dec(t, x)[0]
        return counts[x.ref]
    out = T.insert_all(t, _parts(t, "xs"), lambda x, y: T.compare(t, count(x), count(y), f"{x.value} against {y.value}, in hundredths"), lambda x: x.value)
    return ans(t, out)


def _same_size(R):
    d1, d2 = R.choice(DENS), R.choice(DENS)
    return _with(f"Are parts of size 1/{d1} and 1/{d2} the same size?", a_d=d1, c_d=d2, a_n=R.randint(1, d1 - 1), c_n=R.randint(1, d2 - 1))


def _same_size_solve(t):
    opts = (["already the same", "scale one fraction", "use the product of the denominators"], "whether the denominators are equal, one is a multiple of the other, or neither")
    a, c = t.givens["a_d"], t.givens["c_d"]
    r = "already the same" if a == c else "scale one fraction" if (a % c == 0 or c % a == 0) else "use the product of the denominators"
    return ans(t, [t.step("frac.decide_same", [t.g("a_d"), t.g("c_d")], r, opts)])


def _like(R):
    d = R.choice(DENS)
    return _with(f"Compare {R.randint(1, d - 1)}/{d} with another fraction in the same parts.", n1=R.randint(1, d - 1), n2=R.randint(1, d - 1), d=d, e=R.choice(DENS))


KINDS.update({
    "is the product right": (_mul_test, lambda t: ans(t, [t.step("test.equal", [T.multiply(t, t.g("a"), t.g("b")), t.g("c")], "the product against the number given")])),
    "is the statement true": (_statement, lambda t: ans(t, [t.step("test.relation", [T.compare(t, t.g("a"), t.g("b"), "compare them"), t.g("op")], "the comparison against the statement")])),
    "anything left over": (_rem_zero, lambda t: (lambda q, r: ans(t, [t.step("test.zero", [r], f"{r.value} left over")]))(*T.divide(t, t.g("a"), t.g("b")))),
    "does it divide (question)": (lambda R: (lambda n, k: _with(f"Is {n} a multiple of {k}?", n=n, k=k))(R.randint(2, 99), R.randint(2, 9)), lambda t: ans(t, [T.divides(t, t.g("n"), t.g("k"))])),
    "multiple of both": (_two_multiples, _both),
    "multiple of one and not the other": (_two_multiples, _but_not),
    "is it prime": (lambda R: _with("Is the number prime?", n=R.randint(2, 100)), _prime),
    "one factor pair": (lambda R: (lambda n: _with(f"Name a factor pair of {n}.", n=n))(R.randint(2, 100)), lambda t: ans(t, [t.step("fac.one", [t.g("n")], "1 and the number")])),
    "a times-table factor pair": (lambda R: (lambda a, b: _with(f"Name a factor pair of {a * b} from the times tables.", n=a * b))(R.randint(2, 10), R.randint(2, 10)),
                                  lambda t: ans(t, [t.step("fac.recall_pair", [t.g("n")], "a times fact", result=T.P.PRODUCTIONS["fac.recall_pair"]["pick"]([t.givens["n"]]))])),
    "the next number": (lambda R: (lambda n: _with(f"What number comes just after {n:,}?", n=n, m=n + R.randint(2, 9)))(num(R, 1, 5)), lambda t: ans(t, [t.step("cnt.next", [t.g("n")], "one more")])),
    "the number before": (lambda R: (lambda n: _with(f"What number comes just before {n:,}?", n=n, m=n - R.randint(2, 9)))(num(R, 2, 5)), lambda t: ans(t, [t.step("cnt.prev", [t.g("n")], "one less")])),
    "how many in the list": (lambda R: _with("How many fruits are listed?", fruits=R.sample(["apple", "pear", "plum", "fig", "lime", "kiwi", "date", "peach"], R.randint(2, 8)), others=R.sample(["oak", "elm", "ash"], 2)),
                             lambda t: ans(t, [t.step("cnt.items", [t.g("fruits")], "count them")])),
    "a number between": (_between, _between_solve),
    "a decimal as hundredths": (lambda R: _with("How many hundredths is the decimal?", x=_dec(R, 2)), lambda t: ans(t, list(T.read_dec(t, t.g("x"))))),
    "tenths in hundredths": (lambda R: _with("Write the decimal as hundredths.", x=_dec(R, 1), u=100), lambda t: ans(t, [t.step("dec.in_units", [t.g("x"), t.g("u")], "in hundredths")])),
    "a count as a decimal": (lambda R: (lambda d: _with(f"Write the count of {'tenths' if d == 10 else 'hundredths'} as a decimal.", n=R.randint(1, 9 * d), d=d))(R.choice([10, 100])),
                             lambda t: ans(t, [t.step("dec.write", [t.g("n"), t.g("d")], "as a decimal")])),
    "compare decimals": (lambda R: _with("Which is greater?", x=_dec(R), y=_dec(R)), _dec_compare),
    "tenths as hundredths": (lambda R: _with("How many hundredths make these tenths?", n=R.randint(1, 99)), lambda t: ans(t, [t.step("pv.tenths_as_hundredths", [t.g("n")], "ten hundredths each")])),
    "hundredths as tenths": (lambda R: _with("How many tenths make these hundredths?", n=10 * R.randint(1, 99)), lambda t: ans(t, [t.step("pv.hundredths_as_tenths", [t.g("n")], "ten hundredths make a tenth")])),
    "a number from its name": (_name, _name_solve),
    "the value of a digit": (_place_of, _place_of_solve),
    "the chart of one number": (lambda R: _with("Write the first number in the chart.", a=num(R, 2, 6), b=num(R, 2, 6)), lambda t: ans(t, [Ref(t.wholes[t.g("a").ref].ref, t.wholes[t.g("a").ref].value)] if T.chart(t, t.g("a")) else [])),
    "half a unit": (lambda R: _with("What is half of the unit?", unit=R.choice([10, 100, 1000, 10000]), n=num(R, 3, 5)), lambda t: ans(t, [t.step("pv.half_unit", [t.g("unit")], "half of it")])),
    "equal groups from numbers": (_groups_numbers, _groups_numbers_solve),
    "around a rectangle": (_rect, _rect_solve),
    "the same count of two kinds": (_same_count, _same_count_solve),
    "what is left over, as the story says": (_leftover, _leftover_solve),
    "the closest number": (_closest, _closest_solve),
    "an equation for a total": (_ef, _ef_solve),
    "an equation for a share": (_eq_q, _eq_q_solve),
    "an equation for what is left": (_eq_d, _eq_d_solve),
    "an equation with its product": (_eq_p, _eq_p_solve),
    "an equation for a sum of fractions": (_eq_fs, _eq_fs_solve),
    "convert units": (_convert, _convert_solve),
    "order decimals by placing": (_dec_order, _dec_order_solve),
    "are the parts the same size": (_same_size, _same_size_solve),
    "a whole in parts": (lambda R: _with("How many parts make a whole?", d=R.choice(DENS), n=R.randint(1, 9)), lambda t: ans(t, [t.step("frac.whole_as", [t.g("d")], "a whole is d/d")])),
    "do the parts make a whole": (lambda R: (lambda d: _with("Do the parts make a whole?", n=R.randint(1, 2 * d), d=d))(R.choice(DENS)),
                                  lambda t: ans(t, [t.step("mix.decide_keep", [t.g("n"), t.g("d")], "against a whole", (["make a whole", "keep the fraction"], "the parts make at least one whole"))])),
    "compare like fractions": (_like, lambda t: ans(t, [T.cmp_like(t, t.g("n1"), t.g("d"), t.g("n2"), t.g("d"), "the same parts")])),
    "compare two digits": (lambda R: _with("Which digit is greater?", a=R.randint(0, 9), b=R.randint(0, 9), c=R.randint(0, 9)), lambda t: ans(t, [T.compare(t, t.g("a"), t.g("b"), "compare the digits")])),
    "add small numbers": (lambda R: dict(nums=[R.randint(1, 9) for _ in range(R.randint(3, 4))]), lambda t: ans(t, [T.add_many(t, _parts(t, "nums"))])),
    "take small numbers away": (lambda R: (lambda w: dict(w=w, parts=[R.randint(1, 4) for _ in range(R.randint(2, 3))]))(R.randint(13, 18)),
                                lambda t: ans(t, [T.sub_many(t, t.g("w"), _parts(t, "parts"))])),
})
STORY["perimeter"] = (lambda R: (lambda l, w: (l, w, l, w))(R.randint(2, 30), R.randint(2, 30)),
                      lambda l, w, l2, w2: f"A garden is {l} meters long and {w} meters wide, with a fence all the way around. How long is the fence?", "sum4")


for _sit in STORY:
    KINDS[f"story: {_sit.replace('_', ' ')}"] = _story(_sit)


# ---- pictures, figures, units and number cards
def _cards_fill(cards, bound, high):
    """The number the taught fill makes, or None when it gets stuck (a card that matched the bound's digit
    leaves no card for a later place) or would start with 0: the writer draws only problems the fill solves."""
    B = [int(d) for d in str(bound)]
    if len(B) > len(cards):
        out = sorted(cards, reverse=True)
    else:
        left, out, binds = list(cards), [], True
        for b in B:
            pool = sorted(left, reverse=high)
            fits = [c for c in pool if not binds or (c <= b if high else c >= b)]
            if not fits:
                return None
            c = fits[0]
            binds = binds and c == b
            out.append(c)
            left.remove(c)
    return None if out[0] == 0 else out


def _cards_draw(R, high=True):
    k = R.randint(3, 5)
    while True:
        cards = R.sample(range(10), k)
        if high and R.random() < 0.25:   # the bound has more places than the cards fill: it limits nothing
            bound = R.randint(10 ** k, 10 ** (k + 1) - 1)
        else:
            bound = R.randint(10 ** (k - 1), 10 ** k - 1)
        if _cards_fill(cards, bound, high):
            break
    word = "greatest" if high else "least"
    side = "at most" if high else "at least"
    return _with(f"Use every card once to make the {word} number that is {side} {bound:,}.", cards=cards, bound=bound, high=high)


def _cards_solve(t):
    """Fill the places from the highest: the largest (smallest) card not yet tried, checked against the bound's
    digit in that place while the bound still limits the number; once a card is below (above) the bound's digit,
    or the bound has more places than the cards, the rest go in order."""
    high = t.givens["high"]
    left = _parts(t, "cards")
    B = T.chart(t, t.g("bound"))
    nB = T.count_places(t, t.g("bound"), "the bound")
    nC = t.step("cnt.items", [t.g("cards")], "count the cards")
    rel = T.compare(t, nC, nB, "the cards against the places of the bound")
    free = t.step("card.decide_places_free", [rel], "the cards fill fewer places than the bound has" if rel.value == "<" else "as many places as the bound",
                  (["no longer binds", "still binds"], "the cards fill fewer places than the bound"))
    binds = free.value == "still binds"
    made, last = [], free
    for k in range(len(left) - 1, -1, -1):
        tried = []
        while True:
            pool = [c for c in left if c not in tried]
            if not pool:
                raise ValueError("no card fits")
            if len(pool) == 1:
                c = pool[0]
            else:
                c = t.step("card.largest_left" if high else "card.smallest_left", pool, "the largest card not yet tried" if high else "the smallest card not yet tried")
                c = next(x for x in pool if x.value == c.value)
            if not binds:
                break
            r = T.compare(t, c, B[k], f"{c.value} against the bound's {T.PLACE[k]} digit {B[k].value}")
            fit = t.step("card.decide_fits_high" if high else "card.decide_fits_low", [r], "against the bound's digit",
                         (["it fits", "too big"] if high else ["it fits", "too small"], "the card is past the bound's digit"))
            if fit.value == "it fits":
                b = t.step("card.decide_binds", [r], "the same digit: the bound still limits the next place" if r.value == "=" else "below the bound's digit: the rest are free",
                           (["still binds", "no longer binds"], "the card is the bound's digit"))
                last = fit
                if b.value == "no longer binds":
                    binds, last = False, b
                break
            tried.append(c)
        # the last card left is the only one that can go in the ones: no rival, no step
        made.append(t.step("card.put", [c, *left, last], f"put the {c.value} in the {T.PLACE[k]}") if len(left) > 1 else c)
        left = [x for x in left if x is not c]
    return ans(t, made)


def _scale(R):
    k = R.randint(2, 10)
    return _with("What number does the arrow point to?", scale={"intervals": k, "level": R.randint(1, k)}, label=k * R.choice([1, 2, 5, 10, 25, 50, 100]))


def _scale_solve(t):
    k = t.step("cnt.intervals", [t.g("scale")], "count the equal steps")
    each = T.quotient(t, t.g("label"), k, "the label")
    j = t.step("cnt.level", [t.g("scale")], "count the steps to the arrow")
    return ans(t, [T.multiply(t, j, each, "the steps", "each step's worth")])


def _shape_draw(R):
    d = R.choice([2, 3, 4, 5, 6, 8, 10, 12])
    return _with("What fraction of the shape is shaded?", shape={"parts": d, "shaded": R.randint(1, d)})


def _shape_solve(t):
    n = t.step("cnt.shaded", [t.g("shape")], "count the shaded parts")
    d = t.step("cnt.parts", [t.g("shape")], "count the equal parts")
    return ans(t, [T.of_parts(t, n, d)])


def _arrays(R):
    n = R.randint(6, 60)
    return dict(n=n, story=[clause(f"{n} chairs are set out in equal rows with none left over. How many chairs could be in each row?", ask("arrays", [n]))])


KINDS.update({
    "greatest from cards": (lambda R: _cards_draw(R, True), _cards_solve),
    "least from cards": (lambda R: _cards_draw(R, False), _cards_solve),
    "read a scale": (_scale, _scale_solve),
    "shaded parts": (_shape_draw, _shape_solve),
    "a decimal model": (lambda R: (lambda d: _with("What decimal does the model show?", model={"parts": d, "shaded": R.randint(1, d)}))(R.choice([10, 100])),
                        lambda t: ans(t, [t.step("dec.read_model", [t.g("model")], "the shaded parts of the grid")])),
    "a full turn": (lambda R: _with("How many degrees are in a full turn?", figure="circle"), lambda t: ans(t, [t.step("ang.full_turn", [t.g("figure")], "a full turn is 360°")])),
    "a straight angle": (lambda R: dict(story=[clause("Two rays from one point make a straight angle. How many degrees is it?", {"situation": "straight", "q": [], "named": "straight"})], k=R.randint(1, 9)),
                         lambda t: ans(t, [t.step("ang.straight", [Ref("given:story#0", t.givens["story"][0])], "a straight angle is 180°")])),
    "read a protractor": (lambda R: (lambda a: _with("What does the angle measure?", base=R.choice(["right", "left"]), protractor={"inner": a, "outer": 180 - a}))(R.randint(5, 175)),
                          lambda t: ans(t, [t.step("ang.read", [t.g("protractor"), t.step("ang.decide_inner", [t.g("base")], f"the angle opens from the {t.givens['base']}", (["inner scale", "outer scale"], "the angle opens from the right"))], "read the scale")])),
    "is it a straight angle": (lambda R: (lambda a: _with("Do the rays make a straight angle?", figure={"rays": [a, (a + R.choice([180, 180, 90, 120])) % 360]}))(R.randint(0, 359)),
                               lambda t: ans(t, [t.step("ang.is_straight", [t.g("figure")], "opposite directions")])),
    "name a figure": (lambda R: _with("What is the figure called?", figure=R.choice([{"rays": 0, "endpoints": 1}, {"rays": 0, "endpoints": 0}, {"rays": 0, "endpoints": 2}, {"rays": 1, "endpoints": 1}, {"rays": 2, "common_endpoint": True}])),
                      lambda t: ans(t, [t.step("geo.name_figure", [t.g("figure")], "what it is drawn with")])),
    "is it a square": (lambda R: (lambda s: _with("A rectangle has these sides. What shape is it?", l=s, w=s))(R.randint(1, 30)),
                       lambda t: ans(t, [t.step("geo.is_square", [t.g("l"), t.g("w")], "equal length and width")])),
    "how many sides": (lambda R: _with("How many sides does the shape have?", shape=R.choice(["triangle", "square", "rectangle"])),
                       lambda t: ans(t, [t.step("geo.side_count", [t.g("shape")], "count the sides")])),
    "parts that make a whole": (lambda R: (lambda d: _with(f"What whole number is {d}/{d}?", n=d, d=d))(R.choice(DENS)),
                                lambda t: ans(t, [t.step("frac.as_whole", [t.g("n"), t.g("d")], "all the parts: one whole")])),
    "units in a larger unit": (lambda R: (lambda a, b: _with(f"How many {10 ** b:,}s are in {10 ** a:,}?", a=10 ** a, b=10 ** b))(*sorted(R.sample(range(1, 7), 2), reverse=True)),
                               lambda t: ans(t, [t.step("pv.units_in", [t.g("a"), t.g("b")], "the places between them")])),
    "divide by ten": (lambda R: _with("Divide by 10.", n=10 * R.randint(1, 99999), ten=10), lambda t: ans(t, [t.step("pv.div10", [t.g("n"), t.g("ten")], "each digit one place down")])),
    "compare units": (lambda R: (lambda a, b: _with(f"Which is longer, 1 {a} or 1 {b}?", a=a, b=b))(*R.sample(["mm", "cm", "m", "km"], 2)),
                      lambda t: ans(t, [t.step("unit.compare", [t.g("a"), t.g("b")], "the sizes of the units")])),
    "the unit of a perimeter": (lambda R: (lambda u, l, w: dict(story=[dict(clause(f"A field is {l} {u} long and {w} {u} wide. In what unit is its perimeter?", ask("perimeter", [l, w, l, w])), unit=u)], l=l, w=w))(R.choice(["cm", "m", "in", "ft", "yd"]), R.randint(2, 30), R.randint(2, 30)),
                                lambda t: ans(t, [t.step("unit.perimeter", [Ref("given:story#0", t.givens["story"][0])], "the unit of the sides")])),
    "the unit of an area": (lambda R: (lambda u, l, w: dict(story=[dict(clause(f"A field is {l} {u} long and {w} {u} wide. In what unit is its area?", ask("area", [l, w])), unit=u)], l=l, w=w))(R.choice(["cm", "m", "in", "ft", "yd"]), R.randint(2, 12), R.randint(2, 12)),
                            lambda t: ans(t, [t.step("unit.area", [Ref("given:story#0", t.givens["story"][0])], "square units of the sides")])),
    "rows of an array": (_arrays, lambda t: ans(t, T.factor_pairs(t, t.step("rel.arrays", [Ref("given:story#0", t.givens["story"][0])], "rows times the number in each makes the whole", result=t.givens["n"]))[0])),
    "try a side": (lambda R: (lambda a, b: _with(f"Find a rectangle with whole-number sides and area {a * b}.", A=a * b))(R.randint(2, 9), R.randint(2, 9)),
                   lambda t: (lambda s: ans(t, [s, T.quotient(t, t.g("A"), s)]))(t.step("fac.pick_side", [t.g("A")], "try a side", result=next(k for k in range(2, 10) if t.givens["A"] % k == 0)))),
})
STORY["equation_addend"] = (lambda R: (lambda s: (s, R.randint(1, s - 1)))(num(R, 2, 4)), lambda s, a: f"Find the missing number: {a:,} + ? = {s:,}.", "sub")
KINDS["story: equation addend"] = _story("equation_addend")
