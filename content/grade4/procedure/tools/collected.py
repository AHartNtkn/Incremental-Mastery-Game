"""The worked solutions of grade 4's collected problems (P step 2), one form at a time.

    Read by tools/build.py. Reads nothing of the sources: each problem arrives from
    domain/collect/solve_these.json as a blind id, its form's name, and its givens' values (procedure/tasks.md job 2).

Each form registered here says how its collected givens are written as values a solution can work on (`prepare`:
a fraction "3/4" becomes [3, 4], its numerator and denominator), the checker its answer is judged by (a name in
checkers.CHECKERS, which judges the answer independently of the solution) and its solution (`solve`), written by the
taught methods of tools/teacher.py so that every step runs a registered production and is checked as it is written.
A form whose problems give different givens is one family per set of givens (P "Find skills by solving problems":
problems have the same form only when they differ in the values of their givens alone).
"""
import re
from fractions import Fraction

import catalog
from catalog import items, frac_rel  # noqa: F401
from teacher import (Ref, Trace, taught, ans, column_add, column_sub, multiply, divide, quotient, round_to, expanded, combine,
                     factor_pairs, frac_compare, add_many, add_any, sub_any, of_parts, whole_as, to_improper, make_wholes,
                     mix_method, MIX_METHODS, divides, compare, insert_all, read_dec, cmp_like, mixed_answer, unit_counts, parts_name, P)

FORMS = {}


class Form:
    """A collected form: its name, its checker, how its givens are prepared, and its solution."""

    def __init__(self, name, checker, solve, prepare=None):
        self.name, self.checker, self.solve, self.prepare = name, checker, solve, prepare or (lambda g: dict(g))

    def solve_all(self, g):
        return catalog._admitted(lambda gg: catalog._run_all(lambda t: self.solve(t), gg))(g)


def says(prepare=None, **words):
    """A prepare that also lays out the words the problem's statement names and a step works on (a full turn,
    the minute hand): each is a given, since a step works only on what the problem gives or on earlier results
    (P step 2)."""
    return lambda g: {**(prepare(g) if prepare else dict(g)), **words}


def none_kept():
    """No item passed: stating "none" is a step that works on the tests that failed (sel.none), so a form whose
    items can all fail must pass those tests; until one does, such a problem is refused here rather than given a
    step that works on nothing."""
    raise ValueError("no item kept: write the answer 'none' with sel.none on the tests that failed")


def form(name, checker, prepare=None):
    def deco(fn):
        FORMS[name] = Form(name, checker, fn, prepare)
        return fn
    return deco


# ---------------------------------------------------------------- values as written
def num(v):
    """A whole number, written with or without thousands commas."""
    return v if isinstance(v, int) else int(str(v).replace(",", ""))


def frac(v):
    """A fraction "n/d" as [n, d]; a whole number "w" as [w, 1]."""
    s = str(v).strip()
    if "/" in s:
        n, d = s.split("/")
        return [num(n), num(d)]
    return [num(s), 1]


def amount(v):
    """An amount as written: a whole number stays a number, a fraction "n/d" is [n, d], a mixed number "w n/d" is
    [w, n, d]."""
    s = str(v).replace(",", "").strip()
    if " " in s:
        w, f = s.split(" ")
        return [int(w), *frac(f)]
    if "/" in s:
        return frac(s)
    return int(s)


def amounts(*keys, lists=()):
    return lambda g: {k: ([amount(x) for x in v] if k in lists else amount(v) if k in keys else v) for k, v in g.items()}


def nums(**keys):
    return lambda g: {k: (num(v) if k in keys else v) for k, v in g.items()}


def fracs(*keys):
    return lambda g: {k: (frac(v) if k in keys else v) for k, v in g.items()}


# ---------------------------------------------------------------- whole-number operations
@form("sum", "sum", nums(a=1, b=1))
def _sum(t):
    return ans(t, [column_add(t, t.g("a"), t.g("b"), read="the sum")])


@form("difference", "difference", nums(a=1, b=1))
def _difference(t):
    return ans(t, [column_sub(t, t.g("a"), t.g("b"), read="the difference")])


@form("missing_addend", "missing_addend", nums(a=1, s=1))
def _missing_addend(t):
    return ans(t, [column_sub(t, t.g("s"), t.g("a"), "the sum", "the addend given", read="the missing addend")])


@form("product", "product", nums(a=1, b=1))
def _product(t):
    return ans(t, [multiply(t, t.g("a"), t.g("b"))])


@form("quotient", "quotient_ab", nums(a=1, b=1))
def _quotient(t):
    a, b = t.g("a"), t.g("b")
    if a.value % b.value:
        q, r = divide(t, a, b)
        return ans(t, [q, r], f"{a.value:,} ÷ {b.value} is {q.value:,} with {r.value} left over")
    return ans(t, [quotient(t, a, b)])


@form("quotient_remainder", "quotient_remainder", nums(a=1, b=1))
def _quotient_remainder(t):
    q, r = divide(t, t.g("a"), t.g("b"))
    return ans(t, [q, r], f"{t.givens['a']:,} ÷ {t.givens['b']} is {q.value:,} with {r.value} left over")


# ---------------------------------------------------------------- place value
@form("round", "rounded_u", nums(n=1, u=1))
def _round(t):
    return ans(t, [round_to(t, t.g("n"), t.g("u"))])


@form("expanded", "expanded", nums(n=1))
def _expanded(t):
    return ans(t, [v for k, d, v in expanded(t, t.g("n"))], "the expanded form: the sum of these values")


@form("from_expanded", "from_expanded")
def _from_expanded(t):
    return ans(t, [combine(t, items(t, "terms"))])


# ---------------------------------------------------------------- factors
@form("factors", "factors", nums(n=1))
def _factors(t):
    fs, _ = factor_pairs(t, t.g("n"))
    return ans(t, fs, "the factors, smallest to largest")


@form("prime_test", "prime_or_composite", nums(n=1))
def _prime_test(t):
    fs, _ = factor_pairs(t, t.g("n"), first_only=True)
    n = t.givens["n"]
    return ans(t, [t.step("fac.is_prime", fs, f"the only factors are 1 and {n}, so {n} is prime" if len(fs) == 2
                          else f"{n} has a factor other than 1 and itself ({fs[1].value}), so it is composite")])


# ---------------------------------------------------------------- fractions
@form("frac_compare", "frac_xy_relation", fracs("x", "y"))
def _frac_compare(t):
    x, y = t.g("x"), t.g("y")
    return ans(t, [frac_compare(t, x[0], x[1], y[0], y[1])])


def F(v):
    return Fraction(v[0], v[1])


# ---------------------------------------------------------------- adding and subtracting amounts
class Amt:
    """An amount on the page, by its parts: wholes w, parts n of size 1/d (each a Ref or None)."""

    def __init__(self, w=None, n=None, d=None):
        self.w, self.n, self.d = w, n, d

    @staticmethod
    def of(r):
        v = r.value
        if isinstance(v, int):
            return Amt(w=r)
        if len(v) == 2:
            return Amt(n=r[0], d=r[1])
        return Amt(w=r[0], n=r[1], d=r[2])


def same_size(t, xs):
    """Parts of one size before counts are worked (P step 2): tenths with hundredths, each tenth written as ten
    hundredths; otherwise the amounts in the smaller parts' denominator, where the other is a multiple of it,
    each scaled to it. Returns the amounts, all with one denominator."""
    ds = {x.d.value for x in xs if x.d is not None}
    if len(ds) <= 1:
        return xs
    D = max(ds)
    if not all(D % d == 0 for d in ds):
        # neither denominator a multiple of the other: both amounts in the product of the denominators
        assert len(ds) == 2, f"denominators {ds}"
        xd, yd = [next(x.d for x in xs if x.d is not None and x.d.value == d) for d in sorted(ds)]
        P_ = multiply(t, xd, yd, "one denominator", "the other")
        out = []
        for x in xs:
            if x.d is None:
                out.append(x)
                continue
            other = yd if x.d.value == xd.value else xd
            out.append(Amt(x.w, multiply(t, x.n, other, "the numerator", "the other denominator"), P_))
        return out
    big = next(x.d for x in xs if x.d is not None and x.d.value == D)
    out, scale = [], {}
    for x in xs:
        if x.d is None or x.d.value == D:
            out.append(x)
            continue
        if (D, x.d.value) == (100, 10):
            n = t.step("pv.tenths_as_hundredths", [x.n], f"{x.n.value} tenths is {x.n.value * 10} hundredths")
        else:
            if x.d.value not in scale:
                scale[x.d.value] = quotient(t, big, x.d, "the larger denominator")
            n = multiply(t, x.n, scale[x.d.value], "the numerator", "the scale")
        out.append(Amt(x.w, n, big))
    return out


def write_amount(t, w, n, d):
    """An amount found as wholes and parts, written: no parts over is the wholes; no wholes is the fraction."""
    if w is not None and w.value and n.value == 0:
        return w
    f = of_parts(t, n, d, f"{n.value} {'part' if n.value == 1 else 'parts'} of size 1/{d.value} {'is' if n.value == 1 else 'are'} {n.value}/{d.value}")
    if w is None or w.value == 0:
        return f
    return t.step("mix.write", [w, f], f"{w.value} and {n.value}/{d.value}: {w.value} {n.value}/{d.value}")


def as_parts(t, z, d):
    """An amount as a count of parts of size 1/d."""
    if z.w is None:
        return z.n
    if z.n is None:
        return whole_as(t, d) if z.w.value == 1 else multiply(t, z.w, whole_as(t, d), "the wholes", "the parts in one whole")
    return to_improper(t, z.w, z.n, d)


def add_amounts(t, refs):
    """The sum of whole numbers, fractions and mixed numbers, the parts first made one size. With a whole or mixed
    number among fractions, either method: wholes and parts separately, or each turned into parts first."""
    if all(isinstance(r.value, int) for r in refs):
        return add_many(t, list(refs), "the numbers")
    return add_fractions(t, refs)


@taught
def add_fractions(t, refs):
    """The sum of amounts at least one of which has parts: one taught method, whatever the parts' sizes and
    whether wholes come with them, so its steps are its own and not those of the problem that uses it."""
    xs = same_size(t, [Amt.of(r) for r in refs])
    d = next((x.d for x in xs if x.d is not None), None)
    if len([x for x in xs if x.n is not None]) > 1:
        unit_counts(t, [x.n for x in xs if x.n is not None], d)
    if not any(x.w is not None for x in xs):
        return of_parts(t, add_many(t, [x.n for x in xs], "the parts"), d)
    m = mix_method(t, [r for x in xs for r in (x.w, x.n) if r is not None] + [d])
    if m == MIX_METHODS[0]:
        n = add_many(t, [x.n for x in xs if x.n is not None], "the parts")
        w = add_many(t, [x.w for x in xs if x.w is not None], "the wholes")
        q, r = make_wholes(t, n, d)
        if q is not None:
            w, n = add_any(t, w, q, "the wholes", "the wholes the parts make"), r
        return write_amount(t, w, n, d)
    w, n = make_wholes(t, add_many(t, [as_parts(t, x, d) for x in xs], "the parts"), d)
    return write_amount(t, w, n, d)


def sub_amounts(t, a, b):
    """a − b for whole numbers, fractions and mixed numbers, the parts first made one size. With a whole or mixed
    number, either method: wholes and parts separately (trading a whole for parts when there are too few), or each
    turned into parts first."""
    if isinstance(a.value, int) and isinstance(b.value, int):
        return sub_any(t, a, b, "the first number", "the number taken away")
    return sub_fractions(t, a, b)


@taught
def sub_fractions(t, a, b):
    """a − b where at least one has parts: one taught method (see add_fractions)."""
    x, y = same_size(t, [Amt.of(a), Amt.of(b)])
    d = x.d or y.d
    if x.w is None and y.w is None:
        unit_counts(t, [x.n, y.n], d)
        return of_parts(t, sub_any(t, x.n, y.n, "the parts", "the parts taken away"), d)
    m = mix_method(t, [r for z in (x, y) for r in (z.w, z.n) if r is not None] + [d])
    if m == MIX_METHODS[1]:
        n = sub_any(t, as_parts(t, x, d), as_parts(t, y, d), "the first number's parts", "the parts taken away")
        w, n = make_wholes(t, n, d)
        return write_amount(t, w, n, d)
    # parts making a whole or more are wholes and parts first
    if x.w is None and x.n.value >= d.value:
        q, r = make_wholes(t, x.n, d)
        x = Amt(q, r, d)
    if y.w is None and y.n.value >= d.value:
        q, r = make_wholes(t, y.n, d)
        y = Amt(q, r, d)
    if y.n is None or y.n.value == 0:
        # a whole number taken away: only the wholes change
        w = sub_any(t, x.w, y.w, "the wholes", "the wholes taken away")
        return write_amount(t, w, x.n, d) if x.n is not None and x.n.value else w
    w1, n1 = x.w, x.n
    opts = (["trade a whole", "subtract as is"], "the first number's parts are fewer than the second's")
    if n1 is None or n1.value < y.n.value:
        if n1 is not None:
            t.step("mix.decide_no_trade", [n1, y.n], f"{n1.value} parts are fewer than {y.n.value}: trade one whole for parts", opts)
        w1 = t.step("cnt.prev", [w1], f"one whole fewer: {w1.value} − 1")
        one = whole_as(t, d)
        n1 = one if n1 is None else add_any(t, n1, one, "the parts", "one whole's parts")
    else:
        t.step("mix.decide_no_trade", [n1, y.n], f"{n1.value} parts are enough to take {y.n.value} away", opts)
    n = sub_any(t, n1, y.n, "the parts", "the parts taken away")
    w = w1 if y.w is None or y.w.value == 0 else sub_any(t, w1, y.w, "the wholes", "the wholes taken away")
    return write_amount(t, w, n, d)


def times_amount(t, k, x):
    """k × x: a whole number times a whole number, a fraction (k × n parts of the same size) or a mixed number
    (turned into parts first)."""
    if isinstance(x.value, int):
        return multiply(t, k, x, "the number of groups", "the amount in each")
    return times_fraction(t, k, x)


@taught
def times_fraction(t, k, x):
    """k × x for a fraction or mixed number: k × its parts, which keep their size (see add_fractions)."""
    a = Amt.of(x)
    p = multiply(t, k, as_parts(t, a, a.d), "the number of groups", "the parts in each")
    return of_parts(t, p, a.d, f"{p.value} parts of size 1/{a.d.value} is {p.value}/{a.d.value}")


# ---------------------------------------------------------------- expressions
OPS = {"+", "−", "×", "÷"}


def parse_expr(s):
    """An expression as written ("12 × 31", "2/12 + 7/12", "2,364 ÷ (3 × 2)") as a tree: [op, left, right], with
    numbers as amounts. × and ÷ bind before + and −; equal ones go left to right."""
    toks = re.findall(r"\d[\d,]*(?: \d+/\d+|/\d+)?|[+−×÷()]|-", str(s))
    toks = ["−" if x == "-" else x for x in toks]
    pos = 0

    def atom():
        nonlocal pos
        tok = toks[pos]
        pos += 1
        if tok == "(":
            v = expr()
            pos += 1
            return v
        return amount(tok)

    def term():
        nonlocal pos
        v = atom()
        while pos < len(toks) and toks[pos] in ("×", "÷"):
            op = toks[pos]
            pos += 1
            v = [op, v, atom()]
        return v

    def expr():
        nonlocal pos
        v = term()
        while pos < len(toks) and toks[pos] in ("+", "−"):
            op = toks[pos]
            pos += 1
            v = [op, v, term()]
        return v
    out = expr()
    assert pos == len(toks), s
    return out


def is_expr(v):
    return isinstance(v, list) and v and v[0] in OPS


def evaluate(t, r):
    """The value of an expression on the page, each operation worked by its method, innermost first."""
    if not is_expr(r.value):
        return r
    op, a, b = r.value[0], evaluate(t, r[1]), evaluate(t, r[2])
    if op == "+":
        return add_amounts(t, [a, b])
    if op == "−":
        return sub_amounts(t, a, b)
    if op == "×":
        if isinstance(a.value, int) and not isinstance(b.value, int):
            return times_amount(t, a, b)
        if isinstance(b.value, int) and not isinstance(a.value, int):
            return times_amount(t, b, a)
        return multiply(t, a, b)
    if isinstance(a.value, int) and isinstance(b.value, int):
        if a.value % b.value:
            raise ValueError("a quotient with a remainder inside an expression")
        return quotient(t, a, b)
    raise ValueError(f"÷ of {a.value} by {b.value}")


def exprs(*keys):
    """Givens that are amounts or expressions: an expression is kept as its tree, an amount as an amount."""
    def prep(g):
        out = dict(g)
        for k in keys:
            if k not in g:
                continue
            v = g[k]
            out[k] = parse_expr(v) if isinstance(v, str) and any(o in v for o in OPS) else amount(v)
        return out
    return prep


@form("frac_sum", "amount_sum", amounts(lists=("xs",)))
def _frac_sum(t):
    return ans(t, [add_amounts(t, items(t, "xs"))])


@form("frac_difference", "amount_difference", exprs("x", "y"))
def _frac_difference(t):
    return ans(t, [sub_amounts(t, evaluate(t, t.g("x")), evaluate(t, t.g("y")))])


@form("compare_difference", "amount_a_minus_b", exprs("a", "b"))
def _compare_difference(t):
    return ans(t, [sub_amounts(t, evaluate(t, t.g("a")), evaluate(t, t.g("b")))])


@form("frac_missing_addend", "missing_addend_amount", exprs("a", "b", "s"))
def _frac_missing_addend(t):
    k = "a" if "a" in t.givens else "b"
    return ans(t, [sub_amounts(t, evaluate(t, t.g("s")), evaluate(t, t.g(k)))])


@form("missing_part", "missing_part_amount", amounts("whole", "part"))
def _missing_part(t):
    return ans(t, [sub_amounts(t, t.g("whole"), t.g("part"))])


@form("change_end", "change_end", amounts("start", "change"))
def _change_end(t):
    return ans(t, [add_amounts(t, [t.g("start"), t.g("change")])])


@form("change_start", "change_start", amounts("end", "change"))
def _change_start(t):
    return ans(t, [sub_amounts(t, t.g("end"), t.g("change"))])


# ---------------------------------------------------------------- a whole number times an amount
@form("whole_times_frac", "k_times_x", amounts("x"))
def _whole_times_frac(t):
    return ans(t, [times_amount(t, t.g("k"), t.g("x"))])


def quantity(v):
    """An amount with its unit ("2 L", "1 g") as [amount, unit]; an amount alone as it is."""
    s = str(v).strip()
    m = re.match(r"^(\d[\d,]*(?: \d+/\d+|/\d+)?) ([A-Za-z]+)$", s)
    return [amount(m.group(1)), m.group(2)] if m else amount(s)


@form("groups_total", "k_times_x", lambda g: {**g, "x": quantity(g["x"])})
def _groups_total(t):
    x = t.g("x")
    if isinstance(x.value, list) and isinstance(x.value[-1], str):
        return ans(t, [times_amount(t, t.g("k"), x[0])])
    return ans(t, [times_amount(t, t.g("k"), x)])


# ---------------------------------------------------------------- equal fractions
def as_fraction(t, r):
    """A fraction as it stands, or a mixed number turned into parts: (numerator, denominator) Refs."""
    a = Amt.of(r)
    return (a.n, a.d) if a.w is None else (to_improper(t, a.w, a.n, a.d), a.d)


@form("equiv_test", "equal_test_xy", amounts("x", "y"))
def _equiv_test(t):
    (xn, xd), (yn, yd) = as_fraction(t, t.g("x")), as_fraction(t, t.g("y"))
    rel = frac_compare(t, xn, xd, yn, yd)
    return ans(t, [t.step("test.rel_equal", [rel], "equal only if the relation is =" + (": it is" if rel.value == "=" else f": it is {rel.value}"))])


@form("equiv_with_denominator", "equiv_with_denominator", amounts("x"))
def _equiv_with_denominator(t):
    a, D = Amt.of(t.g("x")), t.g("d")
    n, d = a.n, a.d
    none = lambda ok, why: ans(t, [t.step("frac.none_with_denominator", [ok], why)])
    if D.value % d.value == 0:
        k = quotient(t, D, d, "the new denominator")
        f = of_parts(t, multiply(t, n, k, "the numerator", "the scale"), D)
    elif d.value % D.value == 0:
        k = quotient(t, d, D, "the denominator")
        ok = divides(t, n, k, "the numerator")
        if not ok.value:
            return none(ok, f"{n.value} parts cannot be put in groups of {k.value}: no fraction in {parts_name(D.value)} equals it")
        f = of_parts(t, quotient(t, n, k, "the numerator"), D)
    else:
        ok = divides(t, D, d, "the new denominator")
        return none(ok, f"{parts_name(D.value)} cannot be grouped into {parts_name(d.value)}: no fraction in {parts_name(D.value)} equals it")
    if a.w is None:
        return ans(t, [f])
    return ans(t, [t.step("mix.write", [a.w, f], f"the wholes stay: {a.w.value} {f.value[0]}/{f.value[1]}")])


@form("equiv_with_numerator", "equiv_with_numerator", fracs("x"))
def _equiv_with_numerator(t):
    x, N = t.g("x"), t.g("n")
    k = quotient(t, N, x[0], "the new numerator")
    return ans(t, [of_parts(t, N, multiply(t, x[1], k, "the denominator", "the scale"))])


@form("equiv_scale", "equiv_scale", fracs("x"))
def _equiv_scale(t):
    x, k = t.g("x"), t.g("k")
    n = multiply(t, x[0], k, "the numerator", "the scale")
    return ans(t, [of_parts(t, n, multiply(t, x[1], k, "the denominator", "the scale"))])


@form("equiv_reduce", "equiv_reduce", fracs("x"))
def _equiv_reduce(t):
    x, k = t.g("x"), t.g("k")
    n = quotient(t, x[0], k, "the numerator")
    return ans(t, [of_parts(t, n, quotient(t, x[1], k, "the denominator"))])


def scaled(t, x, i):
    k = t.step("frac.pick_scale", [x[1], Ref(f"place:{i}", i)], f"pick a scale: {i + 1}")
    n = multiply(t, x[0], k, "the numerator", "the scale")
    return of_parts(t, n, multiply(t, x[1], k, "the denominator", "the scale"))


@form("equiv_any", "equiv_other", fracs("x"))
def _equiv_any(t):
    return ans(t, [scaled(t, t.g("x"), 1)])


@form("equiv_many", "equiv_k_others", fracs("x"))
def _equiv_many(t):
    return ans(t, [scaled(t, t.g("x"), i) for i in range(1, t.givens["k"] + 1)], "the equal fractions")


@form("count_unit_in", "count_unit_in", amounts("x", "u"))
def _count_unit_in(t):
    x, u = t.g("x"), t.g("u")
    if isinstance(x.value, int):
        return ans(t, [as_parts(t, Amt.of(x), u[1])])
    if len(x.value) == 3:
        return ans(t, [as_parts(t, Amt.of(x), u[1])])
    if x.value[1] == 1:
        return ans(t, [whole_as(t, u[1]) if x.value[0] == 1 else multiply(t, x[0], whole_as(t, u[1]), "the wholes", "the parts in one whole")])
    if x.value[1] != u.value[1]:
        k = quotient(t, u[1], x[1], "the smaller parts' denominator")
        return ans(t, [multiply(t, x[0], k, "the parts", "the smaller parts in each")])
    return ans(t, [t.step("copy", [x[0]], f"{x.value[0]}/{x.value[1]} is {x.value[0]} parts of size 1/{x.value[1]}")])


@form("as_whole_times_unit", "whole_times_unit", fracs("x"))
def _as_whole_times_unit(t):
    x = t.g("x")
    return ans(t, [t.step("frac.as_unit_times", [x[0], x[1]], f"{x.value[0]}/{x.value[1]} is {x.value[0]} parts of size 1/{x.value[1]}: {x.value[0]} × 1/{x.value[1]}")])


# ---------------------------------------------------------------- comparing
def same_size_pair(t, x, y):
    """Two amounts with fractions, in one size of part: as same_size, and where neither denominator is a multiple
    of the other, both in the product of the denominators."""
    if x.d is not None and y.d is not None and x.d.value != y.d.value and x.d.value % y.d.value and y.d.value % x.d.value:
        D = multiply(t, x.d, y.d, "one denominator", "the other")
        nx = multiply(t, x.n, y.d, "the numerator", "the other denominator")
        ny = multiply(t, y.n, x.d, "the numerator", "the other denominator")
        return Amt(x.w, nx, D), Amt(y.w, ny, D)
    return tuple(same_size(t, [x, y]))


def compare_amounts(t, a, b):
    """The relation between two amounts (whole numbers, fractions, mixed numbers): whole numbers by their places;
    a fraction against a fraction by the fraction methods; a whole or mixed number turned into parts of the
    other's size first."""
    x, y = Amt.of(a), Amt.of(b)
    if x.d is None and y.d is None:
        return compare(t, x.w, y.w, f"compare {x.w.value:,} and {y.w.value:,}")
    if x.w is None and y.w is None:
        return frac_compare(t, x.n, x.d, y.n, y.d)
    d = x.d or y.d
    xn = as_parts(t, x, x.d or d)
    yn = as_parts(t, y, y.d or d)
    return frac_compare(t, xn, x.d or d, yn, y.d or d)


def rel_answer(t, rel):
    return ans(t, [rel])


@form("expr_compare", "expr_equal_test", exprs("left", "right"))
def _expr_compare(t):
    rel = compare_amounts(t, evaluate(t, t.g("left")), evaluate(t, t.g("right")))
    return ans(t, [t.step("test.rel_equal", [rel], "equal only if the relation is =" + (": it is" if rel.value == "=" else f": it is {rel.value}"))])


@form("expr_greater", "expr_relation_lr", exprs("left", "right"))
def _expr_greater(t):
    return ans(t, [compare_amounts(t, evaluate(t, t.g("left")), evaluate(t, t.g("right")))])


@form("frac_expr_greater", "expr_relation_ab", exprs("a", "b"))
def _frac_expr_greater(t):
    return ans(t, [compare_amounts(t, evaluate(t, t.g("a")), evaluate(t, t.g("b")))])


@form("expr_value", "expr_value", exprs("expr"))
def _expr_value(t):
    e = t.g("expr")
    if is_expr(e.value) and e.value[0] == "÷":
        a, b = evaluate(t, e[1]), evaluate(t, e[2])
        if isinstance(a.value, int) and isinstance(b.value, int) and a.value % b.value:
            q, r = divide(t, a, b)
            return ans(t, [q, r], f"{a.value:,} ÷ {b.value} is {q.value:,} with {r.value} left over")
        return ans(t, [quotient(t, a, b)])
    return ans(t, [evaluate(t, e)])


@form("frac_vs_benchmark", "x_vs_b", exprs("x", "b"))
def _frac_vs_benchmark(t):
    return ans(t, [compare_amounts(t, evaluate(t, t.g("x")), t.g("b"))])


def greatest(t, xs, cmp, say):
    """The greatest of several: keep the first, compare each next with the one kept, keep the greater."""
    best, seen = xs[0], []
    for x in xs[1:]:
        rel = cmp(x, best)
        seen.append(rel)
        if rel.value == ">":
            best = x
    return t.step("sel.extreme", [best, *seen], f"the one kept after every comparison, {say(best)}, is the greatest")


def least(t, xs, cmp, say):
    best, seen = xs[0], []
    for x in xs[1:]:
        rel = cmp(x, best)
        seen.append(rel)
        if rel.value == "<":
            best = x
    return t.step("sel.extreme", [best, *seen], f"the one kept after every comparison, {say(best)}, is the least")


def fsay(r):
    v = r.value
    return f"{v[0]}/{v[1]}" if isinstance(v, list) and len(v) == 2 else str(v)


@form("frac_greatest", "frac_greatest", amounts(lists=("xs",)))
def _frac_greatest(t):
    return ans(t, [greatest(t, items(t, "xs"), lambda a, b: compare_amounts(t, a, b), fsay)])


@form("frac_order", "frac_ascending_xs", amounts(lists=("xs",)))
def _frac_order(t):
    placed = insert_all(t, items(t, "xs"), lambda a, b: compare_amounts(t, a, b), fsay)
    return ans(t, placed, "least to greatest")


def _range_prep(g):
    """The fractions and the bound, and the word for the range the problem asks about (below, above, at least, at
    most), which the problem states."""
    out = amounts("below", "above", "at_least", "at_most", lists=("xs", "between"))(g)
    word = next(k for k in ("below", "above", "at_least", "at_most", "between") if k in g)
    return {**out, "range": word} if word != "between" else out


@form("frac_among_range", "frac_in_range", _range_prep)
def _frac_among_range(t):
    word = next(k for k in ("below", "above", "at_least", "at_most", "between") if k in t.givens)
    keep = []
    for x in items(t, "xs"):
        if word == "between":
            lo, hi = t.g("between")[0], t.g("between")[1]
            r1 = compare_amounts(t, x, lo)
            if r1.value != ">":
                continue
            r2 = compare_amounts(t, x, hi)
            if r2.value == "<":
                keep.append(x)
            continue
        rel = compare_amounts(t, x, t.g(word))
        ok = t.step("test.rel_matches", [rel, t.g("range")], f"{fsay(x)} is {rel.value} the bound: {word.replace('_', ' ')}?")
        if ok.value:
            keep.append(x)
    return ans(t, keep or none_kept(), "the fractions in the range")


@form("frac_meeting_clues", "frac_meeting_clues", lambda g: {"xs": [amount(x) for x in g["xs"]], "clues": [[w, amount(v)] for w, v in g["clues"]]})
def _frac_meeting_clues(t):
    for x in items(t, "xs"):
        good = True
        for i in range(len(t.givens["clues"])):
            c = t.g("clues")[i]
            rel = compare_amounts(t, x, c[1])
            ok = t.step("test.rel_matches", [rel, c[0]], f"{fsay(x)} {rel.value} {fsay(c[1])}: does it meet the clue?")
            if not ok.value:
                good = False
                break
        if good:
            return ans(t, [x], "it meets every clue")
    raise ValueError("no fraction meets every clue")


# ---------------------------------------------------------------- decimals
def dec_count(t, x, hund=None):
    """A decimal as a count of tenths or hundredths (dec.read); a fraction in tenths or hundredths as it stands."""
    if isinstance(x.value, list):
        return x[0], x[1]
    return read_dec(t, x)


def dec_pair(t, a, b):
    """Two decimals (or fractions in tenths or hundredths) as counts of one size of part."""
    an, ad = dec_count(t, a)
    bn, bd = dec_count(t, b)
    opts = (["already the same", "scale one fraction", "use the product of the denominators"],
            "whether the denominators are equal, one is a multiple of the other, or neither")
    if ad.value == bd.value:
        t.step("frac.decide_same", [ad, bd], f"both are counted in {parts_name(ad.value)}: compare the counts", opts)
        return an, bn, ad
    t.step("frac.decide_same", [ad, bd], "one is in tenths and one in hundredths: write the tenths as hundredths", opts)
    if ad.value == 10:
        return catalog.tenths_as_hundredths(t, an, ad, bd), bn, bd
    return an, catalog.tenths_as_hundredths(t, bn, bd, ad), ad


@taught
def dec_rel(t, a, b):
    """How two decimals (or fractions in tenths or hundredths) compare: one taught method."""
    an, bn, D = dec_pair(t, a, b)
    return cmp_like(t, an, D, bn, D, f"same-size parts, so compare how many: {an.value} and {bn.value}")


def dval(v):
    """A decimal or fraction as written, for the givens: a fraction "n/d" is [n, d], a decimal stays as written."""
    return frac(v) if "/" in str(v) else str(v)


@form("dec_compare", "dec_xy_relation")
def _dec_compare(t):
    return ans(t, [dec_rel(t, t.g("x"), t.g("y"))])


@form("dec_equal_test", "dec_equal_test", lambda g: {k: dval(v) for k, v in g.items()})
def _dec_equal_test(t):
    rel = dec_rel(t, t.g("x"), t.g("y"))
    return ans(t, [t.step("test.rel_equal", [rel], "equal only if the relation is =" + (": it is" if rel.value == "=" else f": it is {rel.value}"))])


def dec_counts(t, xs):
    """Several decimals as counts of one size of part: hundredths if any has hundredths."""
    cs = [read_dec(t, x) for x in xs]
    hund = next((d for n, d in cs if d.value == 100), None)
    out = []
    for n, d in cs:
        out.append(catalog.tenths_as_hundredths(t, n, d, hund) if hund is not None and d.value == 10 else n)
    return out, hund or cs[0][1]


@form("greatest_least", "dec_extreme")
def _greatest_least(t):
    xs = items(t, "xs")
    ns, D = dec_counts(t, xs)
    by = {n.ref: x for n, x in zip(ns, xs)}
    pick = greatest if t.givens["which"] == "greatest" else least
    r = pick(t, ns, lambda a, b: compare(t, a, b, f"{a.value} against {b.value} {parts_name(D.value)}"), lambda a: f"{a.value} {parts_name(D.value)}")
    return ans(t, [by[t.steps[-1]["inputs"][0]]], f"that is {by[t.steps[-1]['inputs'][0]].value}")


@form("dec_order", "dec_ordered")
def _dec_order(t):
    xs = items(t, "xs")
    ns, D = dec_counts(t, xs)
    by = {n.ref: x for n, x in zip(ns, xs)}
    placed = insert_all(t, ns, lambda a, b: compare(t, a, b, f"{a.value} against {b.value} {parts_name(D.value)}"),
                        lambda a: f"{a.value} {parts_name(D.value)}")
    word = t.givens.get("order") or t.givens.get("direction")
    out = [by[p.ref] for p in placed]
    if "greatest first" in word or word.startswith("greatest"):
        out = out[::-1]
    return ans(t, out, word)


# the forms of each topic, registered into FORMS
import collected_measure  # noqa: E402,F401
import collected_lines  # noqa: E402,F401
import collected_whole  # noqa: E402,F401
import collected_angles  # noqa: E402,F401
import collected_shapes  # noqa: E402,F401
import collected_area  # noqa: E402,F401
import collected_fracs  # noqa: E402,F401
import collected_whole2  # noqa: E402,F401
import collected_data  # noqa: E402,F401
import collected_tail  # noqa: E402,F401
import collected_tail2  # noqa: E402,F401
import collected_tail3  # noqa: E402,F401
