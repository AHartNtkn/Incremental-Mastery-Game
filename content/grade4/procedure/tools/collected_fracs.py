"""Worked solutions of grade 4's collected fraction and decimal forms not covered in collected.py."""
from catalog import items
from teacher import (Ref, ans, multiply, quotient, add_many, add_any, sub_any, compare, factor_pairs, frac_compare,
                     of_parts, to_improper, make_wholes, mixed_answer, read_dec, insert_all, common_scale, divides)
from collected import (form, amount, amounts, frac, fracs, Amt, as_parts, same_size, add_amounts, sub_amounts, times_amount,
                       parse_expr, evaluate, compare_amounts, least, fsay, OPS)


def one(t):
    return Ref("place:1", 1)


def expr_or_amount(v):
    return parse_expr(v) if isinstance(v, str) and any(o in v for o in OPS) else amount(v)


def is_dec(v):
    return isinstance(v, str) and "/" not in v and not any(o in v for o in OPS)


def dec_or_amount(v):
    """A decimal stays as written; anything else is an amount."""
    return v if isinstance(v, str) and "." in v else amount(v)


def equal_test(t, rel, say):
    return t.step("test.rel_equal", [rel], f"{say}: equal only if the relation is =" + (": it is" if rel.value == "=" else f": it is {rel.value}"))


# ---------------------------------------------------------------- writing a fraction another way
@form("frac_as_sum", "frac_as_sum", fracs("x"))
def _frac_as_sum(t):
    x = t.g("x")
    n, d = x[0], x[1]
    u = of_parts(t, one(t), d, f"one part of size 1/{d.value}")
    if t.givens["k"] is None:
        return ans(t, [u] * n.value, f"{n.value}/{d.value} is {n.value} parts of size 1/{d.value}: add them one by one")
    k = t.g("k")
    k1 = t.step("cnt.prev", [k], f"all but one addend are one part each: {k.value} − 1")
    rest = sub_any(t, n, k1, "the parts", "the parts already used")
    last = of_parts(t, rest, d, f"the last addend holds the other {rest.value} parts: {rest.value}/{d.value}")
    return ans(t, [u] * k1.value + [last], "the addends")


@form("to_decimal", "to_decimal", fracs("x"))
def _to_decimal(t):
    x = t.g("x")
    return ans(t, [t.step("dec.write", [x[0], x[1]], f"{x.value[0]} {'tenths' if x.value[1] == 10 else 'hundredths'} as a decimal")])


@form("decimal_to_fraction", "decimal_to_fraction")
def _decimal_to_fraction(t):
    n, d = read_dec(t, t.g("x"))
    return ans(t, [of_parts(t, n, d)])


@form("to_mixed", "to_mixed", fracs("x"))
def _to_mixed(t):
    x = t.g("x")
    w, n = make_wholes(t, x[0], x[1])
    return mixed_answer(t, w, n, x[1])


@form("dec_words", "dec_words")
def _dec_words(t):
    n, d = read_dec(t, t.g("x"))
    w = t.step("name.write", [n], f"{n.value} in words")
    return ans(t, [t.step("name.parts", [w, d], f"followed by the size of the parts: {'tenths' if d.value == 10 else 'hundredths'}")])


@form("frac_as_whole_times", "frac_as_whole_times", fracs("x"))
def _frac_as_whole_times(t):
    x = t.g("x")
    fs, _ = factor_pairs(t, x[0])
    want = t.givens["ways"] or 1
    out = []
    for a in fs:
        if len(out) // 2 == want:
            break
        m = quotient(t, x[0], a, "the numerator")
        if m.value < 2:
            continue
        out += [a, of_parts(t, m, x[1], f"{x.value[0]} parts are {a.value} groups of {m.value} parts: {a.value} × {m.value}/{x.value[1]}")]
    return ans(t, out, "each whole number with its fraction")


@form("times_missing_frac", "times_missing_frac", fracs("p"))
def _times_missing_frac(t):
    p = t.g("p")
    q = quotient(t, p[0], t.g("k"), "the parts")
    return ans(t, [of_parts(t, q, p[1], f"each of the {t.givens['k']} equal groups holds {q.value} parts of size 1/{p.value[1]}")])


@form("times_missing_whole", "times_missing_whole", lambda g: {"x": amount(g["x"]), "p": expr_or_amount(g["p"])})
def _times_missing_whole(t):
    x, p = t.g("x"), evaluate(t, t.g("p"))
    return ans(t, [quotient(t, p[0], x[0], "the parts in the product")])


@form("whole_whole_frac", "whole_whole_frac", fracs("x"))
def _whole_whole_frac(t):
    ab = multiply(t, t.g("a"), t.g("b"))
    return ans(t, [times_amount(t, ab, t.g("x"))])


@form("common_denominator_pair", "common_denominator_pair", fracs("x", "y"))
def _common_denominator_pair(t):
    x, y = t.g("x"), t.g("y")
    n1, n2, D = common_scale(t, x[0], x[1], y[0], y[1])
    return ans(t, [of_parts(t, n1, D), of_parts(t, n2, D)], "the two fractions over one denominator")


@form("equiv_pairs", "equiv_pairs")
def _equiv_pairs(t):
    d1, d2 = t.g("d1"), t.g("d2")
    k = quotient(t, d2, d1, "the larger denominator")
    out, n = [], one(t)
    for i in range(t.givens["k"]):
        if i:
            n = t.step("cnt.next", [n], f"the next numerator: {n.value + 1}")
        out += [of_parts(t, n, d1), of_parts(t, multiply(t, n, k, "the numerator", "the scale"), d2)]
    return ans(t, out, "each pair: a fraction and its equal in the other denominator")


@form("frac_meeting_conditions", "frac_meeting_conditions", lambda g: {**g, "equal_to": frac(g["equal_to"])})
def _frac_meeting_conditions(t):
    pr, e = t.g("numerator_pair"), t.g("equal_to")
    n = multiply(t, pr[0], pr[1], "one factor", "its partner")
    k = quotient(t, n, e[0], "the numerator")
    return ans(t, [of_parts(t, n, multiply(t, e[1], k, "the denominator", "the scale"))])


# ---------------------------------------------------------------- finding a fraction in a range
@form("frac_between", "frac_between", fracs("x", "y"))
def _frac_between(t):
    x, y = t.g("x"), t.g("y")
    n1, n2, D = common_scale(t, x[0], x[1], y[0], y[1])
    rel = compare(t, n1, n2, f"{n1.value} against {n2.value} parts")
    lo, hi = (n1, n2) if rel.value == "<" else (n2, n1)
    if hi.value - lo.value < 2:
        two = Ref("place:2", 2)
        lo, hi, D = (multiply(t, lo, two, "the numerator", "two"), multiply(t, hi, two, "the numerator", "two"),
                     multiply(t, D, two, "the denominator", "two"))
    m = t.step("cnt.next", [lo], f"one part more than {lo.value}/{D.value} is still below {hi.value}/{D.value}")
    return ans(t, [of_parts(t, m, D)])


@form("frac_less_than", "frac_less_than", fracs("b"))
def _frac_less_than(t):
    b = t.g("b")
    d = t.step("cnt.next", [b[1]], f"parts of size 1/{b.value[1] + 1} are smaller than parts of size 1/{b.value[1]}")
    return ans(t, [of_parts(t, b[0], d, f"{b.value[0]} of the smaller parts: less than {b.value[0]}/{b.value[1]}")])


@form("model_decimal_less", "model_decimal_less", lambda g: {"model": {"parts": g["model"]["grid"], "shaded": g["model"]["shaded"]}})
def _model_decimal_less(t):
    r = t.step("dec.read_model", [t.g("model")], "the shaded parts and the parts of the whole")
    n = t.step("cnt.prev", [r[0]], f"one part fewer than {r.value[0]}")
    return ans(t, [t.step("dec.write", [n, r[1]], f"{n.value} hundredths as a decimal")])


@form("comparison_missing_numerator", "comparison_missing_numerator", fracs("x"))
def _comparison_missing_numerator(t):
    x, d = t.g("x"), t.g("d")
    k = quotient(t, x[1], d, "the denominator")
    m = quotient(t, x[0], k, "the numerator")
    # m/d is the fraction x in the other denominator: the numerators below (or above) m make it true
    out, n = [], Ref("place:0", 0)
    while n.value < m.value:
        out.append(n)
        n = t.step("cnt.next", [n], f"the next whole number: {n.value + 1}")
    rel = compare(t, n, m, f"{n.value} reaches {m.value}: {n.value}/{d.value} is no longer less")
    return ans(t, out, f"the numerators below {m.value}")


# ---------------------------------------------------------------- equal amounts
@form("equiv_among", "equiv_among", lambda g: {"x": frac(g["x"]), "ys": [frac(y) for y in g.get("ys", g.get("xs"))]})
def _equiv_among(t):
    x = t.g("x")
    keep = []
    for y in items(t, "ys"):
        rel = frac_compare(t, x[0], x[1], y[0], y[1])
        if equal_test(t, rel, f"{fsay(x)} against {fsay(y)}").value:
            keep.append(y)
    return ans(t, keep or [Ref("place:none", "none")], "the equal fractions")


@form("equiv_pair_among", "equiv_pair_among", lambda g: {"xs": [frac(x) for x in g["xs"]]})
def _equiv_pair_among(t):
    xs = items(t, "xs")
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            a, b = xs[i], xs[j]
            rel = frac_compare(t, a[0], a[1], b[0], b[1])
            if equal_test(t, rel, f"{fsay(a)} against {fsay(b)}").value:
                return ans(t, [a, b], "the equal pair")
    raise ValueError("no two equal")


def dec_same(t, a, b):
    """Whether two decimals (or whole numbers) are equal: each written with the same number of places, then read."""
    k = max(len(a.value.partition(".")[2]), len(b.value.partition(".")[2]))
    K = Ref(f"place:{k}", k)
    pa = a if len(a.value.partition(".")[2]) == k else t.step("dec.pad", [a, K], f"{a.value} with {k} places")
    pb = b if len(b.value.partition(".")[2]) == k else t.step("dec.pad", [b, K], f"{b.value} with {k} places")
    return t.step("test.same", [pa, pb], f"{pa.value} and {pb.value}: the same digits in the same places?")


def amount_of(t, r):
    """A decimal read as a fraction in tenths or hundredths; an amount as it stands."""
    if isinstance(r.value, str):
        n, d = read_dec(t, r)
        return of_parts(t, n, d)
    return r


@form("dec_equal_among", "dec_equal_among", lambda g: {"x": dec_or_amount(g["x"]), "xs": [dec_or_amount(v) if "." in str(v) or "/" in str(v) else str(v) for v in g["xs"]]})
def _dec_equal_among(t):
    x = t.g("x")
    keep = []
    xs = items(t, "xs")
    as_dec = all(isinstance(y.value, str) for y in xs)
    if as_dec and not isinstance(x.value, str):
        x = t.step("dec.write", [x[0], x[1]], f"{fsay(x)} as a decimal")
    for y in xs:
        if as_dec:
            same = dec_same(t, x, y)
        else:
            same = equal_test(t, compare_amounts(t, amount_of(t, x), amount_of(t, y)), f"{fsay(x)} against {fsay(y)}")
        if same.value:
            keep.append(y)
    return ans(t, keep or [Ref("place:none", "none")], "the equal numbers")


@form("model_decimal_among", "model_decimal_among", lambda g: {"model": {"parts": g["model"]["grid"], "shaded": g["model"]["shaded"]}, "xs": g["xs"]})
def _model_decimal_among(t):
    r = t.step("dec.read_model", [t.g("model")], "the shaded parts and the parts of the whole")
    x = t.step("dec.write", [r[0], r[1]], f"{r.value[0]} hundredths as a decimal")
    keep = [y for y in items(t, "xs") if dec_same(t, x, y).value]
    return ans(t, keep, "the decimals equal to the shaded part")


def among_exprs(t, equal):
    x = evaluate(t, t.g("x"))
    keep = []
    for i in range(len(t.givens["exprs"])):
        e = t.g("exprs")[i]
        rel = compare_amounts(t, evaluate(t, e), x)
        if equal_test(t, rel, "the expression against the number").value == equal:
            keep.append(e)
    return ans(t, keep or [Ref("place:none", "none")], "the expressions kept")


EXPRS = lambda g: {"x": expr_or_amount(g["x"]), "exprs": [expr_or_amount(e) for e in g["exprs"]]}


@form("expr_among_equal", "expr_among_equal", EXPRS)
def _expr_among_equal(t):
    return among_exprs(t, True)


@form("expr_among_unequal", "expr_among_unequal", EXPRS)
def _expr_among_unequal(t):
    return among_exprs(t, False)


@form("same_fraction_different_wholes", "same_fraction_different_wholes", fracs("x"))
def _same_fraction_different_wholes(t):
    w = t.g("wholes")
    return ans(t, [t.step("frac.same_amount_of", [t.g("x"), w[0], w[1]], "the same fraction of different-size wholes is a different amount")])


# ---------------------------------------------------------------- sums and orders
@form("sum_vs", "sum_vs", lambda g: {"xs": [expr_or_amount(x) if isinstance(x, str) else x for x in g["xs"]], "limit": dec_or_amount(g["limit"])})
def _sum_vs(t):
    vals = [evaluate(t, x) for x in items(t, "xs")]
    s = add_amounts(t, vals)
    return ans(t, [compare_amounts(t, s, amount_of(t, t.g("limit")))])


@form("mixed_order", "mixed_order", lambda g: {"xs": [dec_or_amount(x) for x in g["xs"]], "order": g["order"]})
def _mixed_order(t):
    xs = items(t, "xs")
    vals = [amount_of(t, x) for x in xs]
    by = {v.ref: x for v, x in zip(vals, xs)}
    placed = insert_all(t, vals, lambda a, b: compare_amounts(t, a, b), fsay)
    out = [by[p.ref] for p in placed]
    if t.givens["order"] == "descending":
        out = out[::-1]
    return ans(t, out, t.givens["order"])


@form("models_as_hundredths_sum", "models_as_hundredths_sum")
def _models_as_hundredths_sum(t):
    h = t.step("pv.tenths_as_hundredths", [t.g("tenths")], f"{t.givens['tenths']} tenths is {t.givens['tenths'] * 10} hundredths")
    s = add_any(t, h, t.g("hundredths"), "the tenths model's hundredths", "the hundredths model's")
    return ans(t, [of_parts(t, s, Ref("place:100", 100))])


@form("missing_tenths_numerator", "missing_tenths_numerator")
def _missing_tenths_numerator(t):
    h = sub_any(t, t.g("s"), t.g("a"), "the sum's hundredths", "the hundredths given")
    return ans(t, [t.step("pv.hundredths_as_tenths", [h], f"{h.value} hundredths is {h.value // 10} tenths")])


@form("frac_sum_model", "frac_sum_model", lambda g: {"xs": [frac(x) for x in g["xs"]]})
def _frac_sum_model(t):
    s = add_amounts(t, items(t, "xs"))
    return ans(t, [t.step("draw.frac_model", [s[0], s[1]], f"shade {s.value[0]} of {s.value[1]} parts")])


# ---------------------------------------------------------------- making an amount from units
@form("make_with_units", "make_with_units", lambda g: {"x": amount(g["x"]), "units": [amount(u) for u in g["units"]], "all_used": g.get("all_used", False)})
def _make_with_units(t):
    x, us = t.g("x"), items(t, "units")
    counts = [Ref("place:0", 0)] * len(us)
    if t.givens["all_used"]:
        counts = [one(t)] * len(us)
        s = us[0]
        for u in us[1:]:
            s = add_amounts(t, [s, u])
        x = sub_amounts(t, t.g("x"), s)
        for i, u in enumerate(us):
            xa, ua = same_size(t, [Amt.of(x), Amt.of(u)])
            ok = divides(t, xa.n, ua.n, "the parts left")
            if ok.value:
                more = quotient(t, xa.n, ua.n, "the parts left")
                counts[i] = add_any(t, counts[i], more, "the one already used", "the more needed")
                return ans(t, counts, "how many of each unit")
        raise ValueError("no unit fills the rest")
    small = least(t, us, lambda a, b: compare_amounts(t, a, b), fsay)
    i = next(i for i, u in enumerate(us) if u.value == small.value)
    xa, ua = same_size(t, [Amt.of(x), Amt.of(small)])
    parts = as_parts(t, xa, xa.d or ua.d)
    counts[i] = parts if ua.n.value == 1 else quotient(t, parts, ua.n, "the parts")
    return ans(t, counts, "how many of each unit")
