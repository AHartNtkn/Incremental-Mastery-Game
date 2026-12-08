"""Grade 4's collected forms on whole numbers: multiplicative comparison, place value, number names, multiples and
factors, counting patterns and repeating patterns."""
import re

import catalog
from teacher import (Ref, ans, chart, multiply, quotient, divide, divides, compare, compare_big, factor_pairs, add_any,
                     add_many, sub_any, round_to, missing_part_of, P, PLACE)
from collected import form, amount, nums, items, add_amounts, sub_amounts, compare_amounts, fsay, parse_expr
from collected_measure import parse_q, value_in, units_in, smallest, is_qty, unit_ref, common_unit


def comparison(t, rule, a, b, why):
    return t.step(rule, [a, b], why)


def unit_for(t, *keys):
    """The unit to work in: the one the problem names, else the smallest the amounts are written in (None when
    they have none)."""
    if t.givens.get("unit"):
        return t.g("unit")
    return common_unit(t, keys) if any(units_in(t.givens[k]) for k in keys) else None


def plain(t, key, unit=None):
    """A given amount, worked into `unit` where it carries one."""
    v = t.givens[key]
    if is_qty(v) or (isinstance(v, list) and v and v[0] in ("+", "−", "×", "÷")):
        return value_in(t, t.g(key), unit or unit_ref(t, units_in(v)[0]))
    return t.g(key)


def q_prep(*keys):
    return lambda g: {k: (parse_q(v) if k in keys and (isinstance(v, str) or isinstance(v, list)) else v) for k, v in g.items()}


# ---------------------------------------------------------------- multiplicative comparison
@form("times_as_many", "times_larger", lambda g: {**q_prep("a")(g), "k": g["k"] if isinstance(g["k"], int) else str(g["k"])})
def _times_as_many(t):
    a, k = plain(t, "a", unit_for(t, "a")), t.g("k")
    if isinstance(k.value, str):
        from collected_measure import as_amount
        from collected import times_amount
        comparison(t, "mcmp.find_larger", a, k, f"{k.value} times as many as {fsay(a)}: multiply")
        return ans(t, [times_amount(t, a, as_amount(t, k))])
    comparison(t, "mcmp.find_larger", a, k, f"{k.value} times as many as {fsay(a)}: multiply")
    if isinstance(a.value, int):
        return ans(t, [multiply(t, k, a, "how many times", "the amount")])
    from collected import times_amount
    return ans(t, [times_amount(t, k, a)])


@form("times_as_many_find_small", "times_smaller", q_prep("b"))
def _times_as_many_find_small(t):
    b, k = plain(t, "b", unit_for(t, "b")), t.g("k")
    comparison(t, "mcmp.find_smaller", b, k, f"{fsay(b)} is {k.value} times as many as the unknown: divide")
    if b.value % k.value:
        q, r = divide(t, b, k)
        from collected import write_amount
        return ans(t, [write_amount(t, q, r, k)])
    return ans(t, [quotient(t, b, k, "the larger amount")])


@form("times_as_many_find_small_array", "times_smaller_array")
def _times_as_many_find_small_array(t):
    b = multiply(t, t.g("rows"), t.g("columns"), "the rows", "the columns")
    comparison(t, "mcmp.find_smaller", b, t.g("k"), f"{b.value} is {t.givens['k']} times as many as the unknown: divide")
    return ans(t, [quotient(t, b, t.g("k"), "the array's count")])


@form("times_as_many_find_k", "times_k", q_prep("a", "b"))
def _times_as_many_find_k(t):
    u = unit_for(t, "a", "b")
    a, b = plain(t, "a", u), plain(t, "b", u)
    comparison(t, "mcmp.find_times", b, a, f"how many times as many {fsay(b)} is as {fsay(a)}: divide")
    if t.givens.get("about"):
        q, r = divide(t, b, a)
        return ans(t, [t.step("rnd.nearest_quotient", [q, r, a], f"{r.value} left over is {'at least' if 2 * r.value >= a.value else 'less than'} half of {a.value}: about {q.value + (2 * r.value >= a.value)}")])
    return ans(t, [quotient(t, b, a, "the larger amount")])


@form("ratio_of", "times_k_ab")
def _ratio_of(t):
    a, b = t.g("a"), t.g("b")
    comparison(t, "mcmp.find_times", a, b, f"how many times {b.value} is {a.value}: divide")
    return ans(t, [quotient(t, a, b, "the larger number")])


# ---------------------------------------------------------------- place value
@form("units_in", "units_in", nums(n=1, u=1))
def _units_in(t):
    n, u = t.g("n"), t.g("u")
    if n.value % u.value:
        q, r = divide(t, n, u)
        return ans(t, [q, r], f"{q.value:,} of them, and {r.value:,} more")
    return ans(t, [quotient(t, n, u, "the number")])


@form("units_value", "units_value", nums(k=1, u=1))
def _units_value(t):
    return ans(t, [multiply(t, t.g("k"), t.g("u"), "the count", "the unit")])


@form("multiples_around", "multiples_around", nums(n=1, u=1))
def _multiples_around(t):
    n, u = t.g("n"), t.g("u")
    q, r = divide(t, n, u)
    lo = multiply(t, q, u, "the whole units", "the unit") if q.value else None
    hi = multiply(t, t.step("cnt.next", [q], f"one more {u.value:,}: {q.value + 1}"), u, "one more unit", "the unit")
    return ans(t, [lo or Ref("place:0", 0), hi], "the multiples just below and just above")


def digit_value(t, n, g, what="the number"):
    return catalog.digit_value(t, n, g, what)


@form("digit_value", "digit_value", nums(n=1))
def _digit_value(t):
    return ans(t, [digit_value(t, t.g("n"), t.g("g"))])


@form("digit_value_ratio", "digit_ratio_g", nums(a=1, b=1))
def _digit_value_ratio(t):
    va = digit_value(t, t.g("a"), t.g("g"), "the first number")
    vb = digit_value(t, t.g("b"), t.g("g"), "the second number")
    return ans(t, [quotient(t, vb, va, "the second value")])


@form("whole_compare", "relation_ab", nums(a=1, b=1))
def _whole_compare(t):
    return ans(t, [compare(t, t.g("a"), t.g("b"), f"compare {t.givens['a']:,} and {t.givens['b']:,}")])


@form("closer_to", "closer_to", nums(n=1, a=1, b=1))
def _closer_to(t):
    n, a, b = t.g("n"), t.g("a"), t.g("b")
    da = sub_any(t, n, a, "the number", "the lower one")
    db = sub_any(t, b, n, "the upper one", "the number")
    r = compare(t, da, db, f"compare the distances {da.value:,} and {db.value:,}")
    if r.value == "=":
        raise ValueError("equally near")
    return ans(t, [a if r.value == "<" else b], "the nearer one")


@form("blocks_value", "blocks_value")
def _blocks_value(t):
    """Big cubes, flats, rods and small cubes, each block ten of the next: each count from its place, added, then
    times what one small cube is worth."""
    bl, cube = t.g("blocks"), t.g("cube")
    n = len(t.givens["blocks"])
    vals = []
    for i in range(n):
        k = n - 1 - i
        if bl.value[i]:
            vals.append(bl[i] if k == 0 else t.step("pv.term", [bl[i], Ref(f"place:{k}", k)], f"{bl.value[i]} blocks of {10 ** k:,} small cubes"))
    m = add_many(t, vals, "the small cubes")
    return ans(t, [m if cube.value == 1 else multiply(t, m, cube, "the small cubes", "what one is worth")])


@form("blocks_for", "blocks_for", nums(n=1))
def _blocks_for(t):
    """The fewest blocks: the small cubes the number makes, then as many big cubes (1,000) as fit, and the hundreds,
    tens and ones of the rest as flats, rods and small cubes."""
    n, cube = t.g("n"), t.g("cube")
    m = n if cube.value == 1 else quotient(t, n, cube, "the number")
    r = t.step("pv.wholes_and_rest", [m, Ref("place:1000", 1000)], f"{m.value:,} small cubes: {m.value // 1000:,} big cubes and {m.value % 1000} more")
    D = chart(t, m, "the small cubes")
    rest = [D[k] if k < len(D) else Ref("place:0", 0) for k in (2, 1, 0)]
    return ans(t, [r[0], *rest], "big cubes, flats, rods, small cubes")


# ---------------------------------------------------------------- number names
@form("number_words", "number_words", nums(n=1))
def _number_words(t):
    n = t.g("n")
    if n.value < 1000:
        return ans(t, [t.step("name.write", [n], f"{n.value} in words")])
    r = t.step("pv.wholes_and_rest", [n, Ref("place:1000", 1000)], f"{n.value:,} is {n.value // 1000} thousand and {n.value % 1000}")
    th = t.step("name.write", [r[0]], f"{n.value // 1000} in words, then “thousand”")
    if not r.value[1]:
        return ans(t, [t.step("name.join", [th], "the thousands' name, then “thousand”; nothing is left over")])
    rest = t.step("name.write", [r[1]], f"{n.value % 1000} in words")
    return ans(t, [t.step("name.join", [th, rest], "the thousands' name, “thousand”, then the rest")])


def words(s):
    return [w for w in re.split(r"[\s,]+", s) if w]


@form("words_number", "from_words_g", lambda g: {"words": words(g["words"])})
def _words_number(t):
    return ans(t, [catalog.from_words(t, t.g("words"))])


# ---------------------------------------------------------------- multiples and factors
@form("divides_test", "divides_test", nums(k=1, n=1))
def _divides_test(t):
    return ans(t, [divides(t, t.g("n"), t.g("k"))])


@form("multiple_of", "multiple_of", nums(k=1, above=1))
def _multiple_of(t):
    k, above = t.g("k"), t.g("above")
    if above.value == 0:
        return ans(t, [multiply(t, k, Ref("place:2", 2), "the number", "two")])
    q, r = divide(t, above, k)
    return ans(t, [multiply(t, t.step("cnt.next", [q], f"{q.value} groups of {k.value} reach {q.value * k.value}; one more group"), k, "the groups", "the number")])


def pairs_of(t, n):
    """n's factor pairs, each the smaller factor and its partner: (smaller factors, pairs as [small, large])."""
    fs, _ = factor_pairs(t, n)
    small = [f for f in fs if f.value * f.value <= n.value]
    big = {n.value // f.value: f for f in fs}
    return small, [[f, big[f.value]] for f in small]


@form("factor_pairs", "factor_pairs_n", nums(n=1))
def _factor_pairs(t):
    _, pairs = pairs_of(t, t.g("n"))
    return ans(t, [x for p in pairs for x in p], "the factor pairs, each smaller factor with its partner")


@form("factor_pair_count", "factor_pair_count", nums(n=1))
def _factor_pair_count(t):
    small, _ = pairs_of(t, t.g("n"))
    return ans(t, [t.step("cnt.listed", small, f"one pair for each smaller factor: {len(small)}")])


@form("factor_of", "factor_of", nums(n=1))
def _factor_of(t):
    fs, _ = factor_pairs(t, t.g("n"), first_only=True)
    if len(fs) == 2:
        return ans(t, [t.step("fac.is_prime", fs, f"the only factors are 1 and {t.givens['n']}: there is none")])
    return ans(t, [fs[1]])


@form("which_divide", "which_divide", nums(n=1))
def _which_divide(t):
    n = t.g("n")
    out, tests = [], []
    for s in items(t, "sizes"):
        tests.append(divides(t, n, s))
        if tests[-1].value:
            out += [s, quotient(t, n, s)]
    return ans(t, out or [t.step("sel.none", tests, "no size divides it")], "each size that divides, and how many")


@form("multiples_upto", "multiples_upto")
def _multiples_upto(t):
    if t.givens.get("k") is None:
        m = t.g("until_multiple_of")
        out = []
        for k in items(t, "ks"):
            x = k
            row = [x]
            while not divides(t, x, m).value:
                x = add_any(t, x, k, "the last multiple", "the number")
                row.append(x)
            out += row
        return ans(t, out, "each number's multiples, until one is a multiple of the last")
    k, n = t.g("k"), t.g("n")
    out, x = [k], k
    while x.value + k.value <= n.value:
        x = add_any(t, x, k, "the last multiple", "the number")
        out.append(x)
    return ans(t, out, "the multiples, skip counting")


# ---------------------------------------------------------------- packages
@form("packages_needed", "packages_needed", lambda g: {"k": g["k"], "n": parse_expr(g["n"]) if isinstance(g["n"], str) else g["n"]})
def _packages_needed(t):
    from collected import evaluate
    q, r = divide(t, evaluate(t, t.g("n")), t.g("k"))
    return ans(t, [t.step("rem.groups_to_hold", [q, r], f"{q.value} full packages{' and ' + str(r.value) + ' more need one more' if r.value else ''}")])


@form("packages_spare", "packages_spare", nums(k=1, n=1))
def _packages_spare(t):
    k, n = t.g("k"), t.g("n")
    q, r = divide(t, n, k)
    m = t.step("rem.groups_to_hold", [q, r], f"{q.value} full packages{' and one more' if r.value else ''}")
    room = multiply(t, m, k, "the packages", "the places in each")
    return ans(t, [sub_any(t, room, n, "the places", "the items")])


# ---------------------------------------------------------------- adding and taking away
@form("sum_many", "sum_xs")
def _sum_many(t):
    return ans(t, [add_many(t, items(t, "xs"), "the numbers")])


@form("take_away", "amount_left", lambda g: {"x": amount(g["x"]), "y": amount(g["y"])})
def _take_away(t):
    return ans(t, [sub_amounts(t, t.g("x"), t.g("y"))])


@form("take_away_many", "amount_left_many", lambda g: {**g, "x": parse_q(g["x"]) if isinstance(g["x"], str) else g["x"], "ys": [parse_q(y) if isinstance(y, str) else y for y in g["ys"]]})
def _take_away_many(t):
    u = t.givens.get("unit")
    us = units_in(t.givens["x"]) + [w for y in t.givens["ys"] for w in units_in(y)]
    u = t.g("unit") if u else (unit_ref(t, smallest(us)) if us else None)
    x = value_in(t, t.g("x"), u) if u else t.g("x")
    ys = [value_in(t, t.g("ys")[i], u) if u else t.g("ys")[i] for i in range(len(t.givens["ys"]))]
    if all(isinstance(v.value, int) for v in [x, *ys]):
        return ans(t, [missing_part_of(t, x, ys, "the amounts taken away")])
    left = x
    for y in ys:
        left = sub_amounts(t, left, y)
    return ans(t, [left])


# ---------------------------------------------------------------- counting patterns
@form("count_by", "count_by")
def _count_by(t):
    x, s = t.g("start"), t.g("step")
    out = []
    for _ in range(t.givens["k"]):
        x = add_any(t, x, s, "the last number", "the step")
        out.append(x)
    return ans(t, out, "the next numbers")


@form("pattern_terms", "pattern_terms")
def _pattern_terms(t):
    x, s = t.g("start"), t.g("step")
    skip = t.givens.get("after") or 0
    out = [] if skip else [x]
    n = 1
    while len(out) < t.givens["k"]:
        x = add_any(t, x, s, "the last term", "the step")
        n += 1
        if n > skip:
            out.append(x)
    return ans(t, out, "the terms")


@form("pattern_term", "pattern_term")
def _pattern_term(t):
    n = t.g("n")
    steps = t.step("cnt.prev", [n], f"the {n.value}th term is {n.value - 1} steps past the first")
    far = multiply(t, steps, t.g("step"), "the steps", "the amount added each step")
    return ans(t, [add_any(t, t.g("start"), far, "the first term", "what the steps add")])


@form("pattern_contains", "pattern_contains")
def _pattern_contains(t):
    v, a, s = t.g("v"), t.g("start"), t.g("step")
    r = compare(t, v, a, "is it past the first term?")
    if r.value == "<":
        return ans(t, [t.step("test.at_least", [r], "is it at least the first term? no: the terms only grow")])
    if r.value == "=":
        return ans(t, [t.step("test.rel_equal", [r], "it is the first term"), Ref("place:1", 1)], "it is the first term")
    past = sub_any(t, v, a, "the value", "the first term")
    ok = divides(t, past, s, "how far past the first term")
    if not ok.value:
        return ans(t, [ok], "it is not a whole number of steps past the first term")
    k = quotient(t, past, s, "how far past the first term")
    return ans(t, [ok, t.step("cnt.next", [k], f"{k.value} steps past the first: term {k.value + 1}")], "it is a term, at this step")


# ---------------------------------------------------------------- repeating patterns
def item_at(t, unit, n):
    L = t.step("cnt.items", [unit], f"the unit has {len(unit.value)} items")
    q, r = divide(t, n, L)
    if r.value == 0:
        return t.step("seq.item_at", [unit, L], f"{n.value} is a whole number of repeats: the last item of the unit")
    return t.step("seq.item_at", [unit, r], f"{r.value} into the next repeat")


@form("repeat_nth", "repeat_nth")
def _repeat_nth(t):
    return ans(t, [item_at(t, t.g("unit"), t.g("n"))])


@form("repeat_positions", "repeat_positions")
def _repeat_positions(t):
    unit, item = t.g("unit"), t.g("item")
    L = t.step("cnt.items", [unit], f"the unit has {len(unit.value)} items")
    base = t.step("seq.places_of", [unit, item], f"where {item.value} is in the unit")
    pos = [base[i] for i in range(len(base.value))]
    out = []
    g = t.givens
    rnd = pos
    while True:
        for p in rnd:
            if g.get("limit") and p.value > g["limit"]:
                return ans(t, out, "the places")
            out.append(p)
            if g.get("k") and len(out) == g["k"]:
                return ans(t, out, "the places")
            if g.get("next") and len([x for x in out if x.value > g["after"]]) == g["next"]:
                return ans(t, [x for x in out if x.value > g["after"]], "the next places")
        rnd = [add_any(t, p, L, "a place", "one repeat") for p in rnd]


@form("repeat_extend", "repeat_extend")
def _repeat_extend(t):
    unit, n = t.g("unit"), t.g("count")
    L = t.step("cnt.items", [unit], f"the unit has {len(unit.value)} items")
    out = []
    for i in range(1, n.value + 1):
        out.append(item_at(t, unit, Ref(f"place:{i}", i)) if i > L.value else unit[i - 1])
    return ans(t, out, "the pattern continued")


@form("repeat_count", "repeat_count")
def _repeat_count(t):
    m = multiply(t, t.g("k"), t.g("repeats"), "the items in the unit", "the repeats")
    return ans(t, [add_any(t, m, t.g("extra"), "the items in the repeats", "the items after")])


# ---------------------------------------------------------------- rounding
@form("round_among", "round_among")
def _round_among(t):
    key = "xs" if "xs" in t.givens else "ns"
    keep = []
    for x in items(t, key):
        r = round_to(t, x, t.g("u"))
        if t.step("test.equal", [r, t.g("t")], f"{x.value:,} rounds to {r.value:,}").value:
            keep.append(x)
    return ans(t, keep, "the numbers that round to the target")
