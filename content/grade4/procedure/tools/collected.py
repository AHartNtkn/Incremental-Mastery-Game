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
from fractions import Fraction

import catalog
from catalog import items, frac_rel  # noqa: F401
from teacher import (Trace, ans, column_add, column_sub, multiply, divide, quotient, round_to, expanded, combine,
                     factor_pairs, frac_compare, P)

FORMS = {}


class Form:
    """A collected form: its name, its checker, how its givens are prepared, and its solution."""

    def __init__(self, name, checker, solve, prepare=None):
        self.name, self.checker, self.solve, self.prepare = name, checker, solve, prepare or (lambda g: dict(g))

    def solve_all(self, g):
        return catalog._admitted(lambda gg: catalog._run_all(lambda t: self.solve(t), gg))(g)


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
