"""Grade 4's collected forms on measurement: amounts in units, converted, compared, added and ordered.

An amount with its unit is written ["qty", amount, unit]. An amount is turned into a smaller unit one pair of units
at a time (productions._UNIT_FACTOR: "q of the larger unit is q groups of the smaller units in one"), and into a
larger unit by dividing by how many of the smaller make one of the larger.
"""
import re

import productions as PR
from teacher import Ref, ans, multiply, quotient, divide, read_dec, of_parts, make_wholes, insert_all, P
from collected import (form, amount, Amt, as_parts, write_amount, add_amounts, compare_amounts, is_expr, greatest,
                       fsay, times_amount)

FACTOR = PR._UNIT_FACTOR


def path(big, small):
    """The pairs of units from `big` down to `small`, each pair one the learner is told outright; None if `small`
    is not reached from `big`."""
    if big == small:
        return []
    for (a, b) in FACTOR:
        if a == big:
            rest = path(b, small)
            if rest is not None:
                return [(a, b)] + rest
    return None


def smallest(units):
    """The unit every other one of `units` is reached from (going down)."""
    for u in units:
        if all(path(v, u) is not None for v in units):
            return u
    raise ValueError(f"no unit of {units} is reached from all the others")


# ---------------------------------------------------------------- reading amounts with units
_NUM = r"\d[\d,]*(?:\.\d+| \d+/\d+|/\d+)?"
_TOK = re.compile(rf"({_NUM})(?: ([A-Za-z]+)\b)?|([+−×÷()])")


def _amount(s):
    """A number as written: a decimal stays as written (it is read as tenths or hundredths), others as amounts."""
    return s.replace(",", "") if "." in s else amount(s)


def parse_q(v):
    """An amount with a unit, an expression of such amounts, or several amounts with units written side by side
    ("10 min 17 s", a sum), as a tree: [op, left, right] with leaves ["qty", amount, unit] or plain amounts."""
    if isinstance(v, int):
        return v
    if isinstance(v, list):
        if v and v[0] in ("+", "−", "×", "÷"):
            parts = [parse_q(x) for x in v[1:]]
            out = parts[0]
            for p in parts[1:]:
                out = [v[0], out, p]
            return out
        parts = [parse_q(x) for x in v]           # several amounts with units side by side: their sum
        out = parts[0]
        for p in parts[1:]:
            out = ["+", out, p]
        return out
    toks = []
    for m in _TOK.finditer(str(v)):
        if m.group(3):
            toks.append(m.group(3))
        else:
            leaf = _amount(m.group(1))
            toks.append(["qty", leaf, m.group(2)] if m.group(2) else leaf)
    # amounts with units side by side are added
    i = 1
    while i < len(toks):
        if isinstance(toks[i - 1], list) and toks[i - 1][:1] == ["qty"] and isinstance(toks[i], list) and toks[i][:1] == ["qty"]:
            toks[i - 1:i + 1] = [["+", toks[i - 1], toks[i]]]
        else:
            i += 1
    pos = 0

    def atom():
        nonlocal pos
        tok = toks[pos]
        pos += 1
        if tok == "(":
            x = expr()
            pos += 1
            return x
        return tok

    def term():
        nonlocal pos
        x = atom()
        while pos < len(toks) and toks[pos] in ("×", "÷"):
            op = toks[pos]
            pos += 1
            x = [op, x, atom()]
        return x

    def expr():
        nonlocal pos
        x = term()
        while pos < len(toks) and toks[pos] in ("+", "−"):
            op = toks[pos]
            pos += 1
            x = [op, x, term()]
        return x
    out = expr()
    assert pos == len(toks), v
    return out


def units_in(tree):
    if isinstance(tree, list) and tree[:1] == ["qty"]:
        return [tree[2]]
    if is_expr(tree):
        return units_in(tree[1]) + units_in(tree[2])
    return []


def is_qty(v):
    return isinstance(v, list) and v[:1] == ["qty"]


# ---------------------------------------------------------------- working with them
def as_amount(t, x):
    """An amount on the page as an amount the methods work on: a decimal read as tenths or hundredths first."""
    if isinstance(x.value, str):
        n, d = read_dec(t, x)
        return of_parts(t, n, d, f"{n.value} {'tenths' if d.value == 10 else 'hundredths'} is {n.value}/{d.value}")
    return x


def scale(t, x, k):
    """x groups of k: a whole number times k; a fraction or mixed number of a large unit is so many parts, each k of the
    small unit, written as wholes where they make them."""
    if isinstance(x.value, int):
        return multiply(t, x, k, "the number of larger units", "the smaller units in one")
    a = Amt.of(x)
    p = multiply(t, as_parts(t, a, a.d), k, "the parts", "the smaller units in one")
    w, n = make_wholes(t, p, a.d)
    return write_amount(t, w, n, a.d)


def hops(t, ra, rb):
    """The told pairs from unit ra down to unit rb, each as the step that gives its factor: the next unit down is the
    one the previous unit is told in (unit.smaller), until rb is reached."""
    hs = path(ra.value, rb.value)
    if hs is None:
        raise ValueError(f"{rb.value} is not a smaller unit than {ra.value}")
    cur, out = ra, []
    for i, (x, y) in enumerate(hs):
        nxt = rb if i == len(hs) - 1 else t.step("unit.smaller", [cur], f"{x} is told in {y}")
        out.append(t.step("unit.factor", [cur, nxt], f"1 {x} is {FACTOR[(x, y)]:,} {y}"))
        cur = nxt
    return hs, out


def factor(t, ra, rb):
    """How many of unit rb make one of unit ra, one told pair at a time, multiplied together."""
    hs, fs = hops(t, ra, rb)
    k = None
    for (x, y), f in zip(hs, fs):
        k = f if k is None else multiply(t, k, f, f"the {x} in one {ra.value}", f"the {y} in one {x}")
    return k


def down(t, x, ru, rto):
    """An amount x of unit ru written in the smaller unit rto: one told pair at a time, each amount of the larger
    unit taken as so many groups of the smaller units in one."""
    x = as_amount(t, x)
    hs = path(ru.value, rto.value)
    if hs is None:
        raise ValueError(f"{rto.value} is not a smaller unit than {ru.value}")
    cur = ru
    for i, (a, b) in enumerate(hs):
        nxt = rto if i == len(hs) - 1 else t.step("unit.smaller", [cur], f"{a} is told in {b}")
        k = t.step("unit.factor", [cur, nxt], f"1 {a} is {FACTOR[(a, b)]:,} {b}")
        x = scale(t, x, k)
        cur = nxt
    return x


def unit_ref(t, u):
    """Where the problem shows the unit u: a given unit, or the unit of a given amount (the first such place)."""
    def walk(r):
        v = r.value
        if isinstance(v, str):
            return r if v == u else None
        if is_qty(v):
            return r[2] if v[2] == u else None
        if isinstance(v, list):
            for i in range(len(v)):
                hit = walk(r[i])
                if hit is not None:
                    return hit
        if isinstance(v, dict):
            for k in v:
                hit = walk(r[k])
                if hit is not None:
                    return hit
        return None
    for k in ("to", "unit"):
        if t.givens.get(k) == u:
            return t.g(k)
    for k in t.givens:
        hit = walk(t.g(k))
        if hit is not None:
            return hit
    raise ValueError(f"the problem does not show the unit {u}")


def value_in(t, r, to):
    """The value of an amount with a unit, or of an expression of them, in the unit `to` (where the problem shows
    that unit)."""
    v = r.value
    if is_qty(v):
        if path(v[2], to.value) is None and path(to.value, v[2]) is not None:
            # into a larger unit: so many of the smaller make one of it
            k = factor(t, to, r[2])
            x = as_amount(t, r[1])
            if isinstance(x.value, int) and x.value % k.value == 0:
                return quotient(t, x, k, f"the {v[2]}")
            if isinstance(x.value, int):
                return of_parts(t, x, k, f"{x.value:,} {v[2]} is {x.value:,}/{k.value:,} of a {to.value}")
            raise ValueError("a fraction into a larger unit")
        return down(t, r[1], r[2], to)
    if is_expr(v):
        a, b = value_in(t, r[1], to), value_in(t, r[2], to)
        return combine_op(t, v[0], a, b)
    return as_amount(t, r)


def combine_op(t, op, a, b):
    """a op b, each already worked to an amount."""
    from collected import sub_amounts
    if op == "+":
        return add_amounts(t, [a, b])
    if op == "−":
        return sub_amounts(t, a, b)
    if op == "×":
        if isinstance(a.value, int) and not isinstance(b.value, int):
            return times_amount(t, a, b)
        if isinstance(b.value, int) and not isinstance(a.value, int):
            return times_amount(t, b, a)
        if not isinstance(a.value, int):
            raise ValueError(f"{a.value} × {b.value}")
        return multiply(t, a, b)
    return quotient(t, a, b)


def qtys(*keys, lists=()):
    def prep(g):
        out = dict(g)
        for k in keys:
            if k in g:
                out[k] = parse_q(g[k])
        for k in lists:
            if k in g:
                out[k] = [parse_q(x) for x in g[k]]
        return out
    return prep


# ---------------------------------------------------------------- the forms
@form("convert", "in_unit", lambda g: {**g, "q": _amount(g["q"]) if isinstance(g["q"], str) else g["q"]})
def _convert(t):
    return ans(t, [down(t, t.g("q"), t.g("unit"), t.g("to"))])


@form("convert_up", "in_unit")
def _convert_up(t):
    k = factor(t, t.g("to"), t.g("unit"))
    q = t.g("q")
    if q.value % k.value == 0:
        return ans(t, [quotient(t, q, k, "the smaller units")])
    return ans(t, [of_parts(t, q, k, f"one {t.givens['unit']} is 1/{k.value:,} of a {t.givens['to']}, so {q.value:,} of them is {q.value:,}/{k.value:,}")])


@form("convert_compound", "in_unit", lambda g: {**g, "q": parse_q(g["q"])})
def _convert_compound(t):
    return ans(t, [value_in(t, t.g("q"), t.g("to"))])


def common_unit(t, keys=(), lists=()):
    us = [u for k in keys for u in units_in(t.givens[k])] + [u for k in lists for x in t.givens[k] for u in units_in(x)]
    return unit_ref(t, smallest(sorted(set(us), key=us.index)))


@form("measure_compare", "measure_relation", qtys("a", "b"))
def _measure_compare(t):
    u = common_unit(t, ("a", "b"))
    return ans(t, [compare_amounts(t, value_in(t, t.g("a"), u), value_in(t, t.g("b"), u))])


@form("measure_times", "measure_ratio", qtys("a", "b"))
def _measure_times(t):
    u = common_unit(t, ("a", "b"))
    a, b = value_in(t, t.g("a"), u), value_in(t, t.g("b"), u)
    return ans(t, [quotient(t, a, b, "the larger amount")])


@form("unit_ratio", "unit_ratio")
def _unit_ratio(t):
    return ans(t, [factor(t, t.g("a"), t.g("b"))])


@form("measure_sum", "measure_total", qtys(lists=("xs",)))
def _measure_sum(t):
    u = t.g("unit")
    return ans(t, [add_amounts(t, [value_in(t, t.g("xs")[i], u) for i in range(len(t.givens["xs"]))])])


def _in_common(t, key):
    u = t.g("unit") if t.givens.get("unit") else common_unit(t, lists=(key,))
    return [value_in(t, t.g(key)[i], u) for i in range(len(t.givens[key]))]


@form("measure_order", "measure_ordered", qtys(lists=("xs",)))
def _measure_order(t):
    vs = _in_common(t, "xs")
    placed = insert_all(t, vs, lambda a, b: compare_amounts(t, a, b), fsay)
    if t.givens["order"] == "descending":
        placed = placed[::-1]
    orig = {v.ref: t.g("xs")[i] for i, v in enumerate(vs)}
    return ans(t, [orig[v.ref] for v in placed], f"the amounts, {t.givens['order']}")


@form("measure_greatest", "measure_greatest", qtys(lists=("xs",)))
def _measure_greatest(t):
    vs = _in_common(t, "xs")
    best = greatest(t, vs, lambda a, b: compare_amounts(t, a, b), fsay)
    r = ans(t, [t.g("xs")[next(i for i, v in enumerate(vs) if v.value == best.value)]], "the greatest amount, as it was given")
    t.steps[-1]["after"] = [best.ref]
    return r


@form("how_many_fit", "fit_count", qtys("A", "s"))
def _how_many_fit(t):
    u = common_unit(t, ("A", "s")) if units_in(t.givens["A"]) + units_in(t.givens["s"]) else None
    a = value_in(t, t.g("A"), u)
    s = value_in(t, t.g("s"), u)
    if a.value % s.value:
        q, r = divide(t, a, s)
        return ans(t, [q, r], f"{q.value:,} pieces, with {r.value:,} left over")
    return ans(t, [quotient(t, a, s, "the whole amount")])
