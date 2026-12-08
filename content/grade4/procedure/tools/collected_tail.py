"""Grade 4's collected forms with one or two problems each: the long tail of whole-number, fraction and pattern forms."""
import re

from teacher import (Ref, ans, chart, multiply, quotient, divide, divides, compare, add_any, add_many, sub_any, column_sub,
                     round_to, factor_pairs, frac_compare, PLACE)
from collected import (none_kept, form, amount, items, add_amounts, compare_amounts, times_amount, parse_expr, evaluate, fsay, OPS)
from collected_fracs import equal_test
from collected_whole import digit_value, words
from collected_whole2 import round_range
import catalog


def eq_tree(s):
    """An equation "a ÷ 2 = f" as [left, right], each an expression tree; a letter stays a letter."""
    left, right = s.split("=")

    def side(x):
        x = x.strip()
        if re.fullmatch(r"[A-Za-z]", x):
            return x
        m = re.fullmatch(r"(\S+)\s*([+−×÷])\s*(\S+)", x)
        if m and (re.fullmatch(r"[A-Za-z]", m[1]) or re.fullmatch(r"[A-Za-z]", m[3])):
            f = lambda y: y if re.fullmatch(r"[A-Za-z]", y) else amount(y)
            return [m[2], f(m[1]), f(m[3])]
        return parse_expr(x) if any(o in x for o in OPS) else amount(x)
    return [side(left), side(right)]


def eq_holds(t, e):
    """Whether an equation with numbers only is true: each side worked out, then compared. A quotient is checked by
    its multiplication: a ÷ b = c holds when b × c = a."""
    L, R = e[0], e[1]
    if isinstance(L.value, list) and L.value[0] == "÷" and isinstance(R.value, int):
        back = multiply(t, R, L[2], "the quotient", "the divisor")
        rel = compare(t, back, L[1], f"{back.value:,} against {L.value[1]:,}")
    elif isinstance(R.value, list) and R.value[0] == "÷" and isinstance(L.value, int):
        back = multiply(t, L, R[2], "the quotient", "the divisor")
        rel = compare(t, back, R[1], f"{back.value:,} against {R.value[1]:,}")
    else:
        a, b = evaluate(t, L), evaluate(t, R)
        rel = compare_amounts(t, a, b)
    return equal_test(t, rel, "the two sides")


@form("missing_subtrahend", "missing_subtrahend")
def _missing_subtrahend(t):
    return ans(t, [column_sub(t, t.g("a"), t.g("d"), "the number", "the difference", read="the number taken away")])


@form("pattern_has_parity", "pattern_has_parity")
def _pattern_has_parity(t):
    def even(r):
        c = chart(t, r, f"{r.value}")
        return t.step("test.even", [c[0]], f"{r.value} ends in {c[0].value}")
    return ans(t, [t.step("pat.has_parity", [even(t.g("start")), even(t.g("step")), t.g("parity")],
                          "adding an even amount keeps the parity; adding an odd one changes it each time")])


def g_values(t, ns):
    return [digit_value(t, n, t.g("g"), f"{n.value:,}") for n in ns]


@form("digit_ratio_pair", "digit_ratio_pair")
def _digit_ratio_pair(t):
    ns = items(t, "ns")
    vs = g_values(t, ns)
    for i in range(len(ns)):
        big = multiply(t, vs[i], t.g("r"), f"the {t.givens['g']}'s value", "the ratio")
        for j in range(len(ns)):
            if j != i and t.step("test.equal", [big, vs[j]], f"{big.value:,} against {vs[j].value:,}").value:
                return ans(t, [ns[j], ns[i]], "the pair")
    raise ValueError("no pair")


@form("digit_ratio_among", "digit_ratio_among")
def _digit_ratio_among(t):
    m = digit_value(t, t.g("m"), t.g("g"), f"{t.givens['m']:,}")
    want = multiply(t, m, t.g("r"), f"the {t.givens['g']}'s value", "the ratio")
    keep = [x for x, v in zip(items(t, "xs"), g_values(t, items(t, "xs")))
            if t.step("test.equal", [v, want], f"{v.value:,} against {want.value:,}").value]
    return ans(t, keep or none_kept(), "the numbers kept")


@form("estimate_product_vs", "estimate_product_vs")
def _estimate_product_vs(t):
    p = multiply(t, t.g("a"), t.g("b"))
    return ans(t, [compare(t, p, t.g("m"), f"{p.value:,} against {t.givens['m']:,}")])


@form("subset_sum", "subset_sum", lambda g: {"sizes": [amount(x) for x in g["sizes"]], "k": g["k"], "t": amount(g["t"])})
def _subset_sum(t):
    import itertools
    from fractions import Fraction
    xs = items(t, "sizes")
    val = lambda v: Fraction(v) if isinstance(v, int) else Fraction(v[0], v[1]) if len(v) == 2 else v[0] + Fraction(v[1], v[2])
    target = val(t.givens["t"])
    ks = [t.givens["k"]] if t.givens["k"] else range(2, len(xs) + 1)
    pick = next(c for k in ks for c in itertools.combinations(range(len(xs)), k) if sum(val(xs[i].value) for i in c) == target)
    ch = t.step("sel.choose", xs, "try these sizes", result=[xs[i].value for i in pick])
    chosen = [ch[i] for i in range(len(pick))]
    s = add_amounts(t, chosen)
    ok = equal_test(t, compare_amounts(t, s, t.g("t")), "the sum against the total")
    r = ans(t, chosen, "these add to the total")
    t.steps[-1]["after"] = [ok.ref.partition("#")[0]]
    return r


@form("equations_for_relation_among", "equations_for_relation_among", lambda g: {"relation": g["relation"], "eqs": [eq_tree(e) for e in g["eqs"]]})
def _equations_for_relation_among(t):
    rel = t.g("relation")
    t.step("mcmp.find_smaller", [rel["a"], rel["k"]], f"{t.givens['relation']['a']} is {t.givens['relation']['k']} times as many as the unknown: divide")
    v = quotient(t, rel["a"], rel["k"], "the larger amount")
    keep = []
    for i in range(len(t.givens["eqs"])):
        e = t.step("eq.put_value", [t.g("eqs")[i], rel["b"], v], f"put {v.value} for {t.givens['relation']['b']}")
        if eq_holds(t, e).value:
            keep.append(t.g("eqs")[i])
    return ans(t, keep, "the equations that hold")


@form("per_each_total", "per_each_total", lambda g: {"n": g["n"], "each": [amount(x) for x in g["each"]]})
def _per_each_total(t):
    one = add_amounts(t, items(t, "each"))
    return ans(t, [times_amount(t, t.g("n"), one) if not isinstance(one.value, int) else multiply(t, t.g("n"), one, "how many", "the amount for each")])


@form("digit_sum_multiple_of_9", "digit_sum_multiple_of_9")
def _digit_sum_multiple_of_9(t):
    c = chart(t, t.g("n"), f"{t.givens['n']}")
    s = add_many(t, list(reversed(c)), "the digits")
    return ans(t, [divides(t, s, Ref("place:9", 9), "the sum of the digits")])


@form("compare_with_conversion", "compare_with_conversion", lambda g: {"x": amount(g["x"]), "y": amount(g["y"]), "b_per_a": g["b_per_a"]})
def _compare_with_conversion(t):
    x = times_amount(t, t.g("b_per_a"), t.g("x"))
    return ans(t, [compare_amounts(t, x, t.g("y"))])


@form("pairs_within", "pairs_within")
def _pairs_within(t):
    ns = items(t, "ns")
    out = []
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            a, b = ns[i], ns[j]
            r = compare(t, a, b, f"{a.value:,} against {b.value:,}")
            if r.value == "=":
                gap = Ref("place:0", 0)
            else:
                hi, lo = (a, b) if r.value == ">" else (b, a)
                gap = column_sub(t, hi, lo, "the larger", "the smaller", read="the distance")
            if compare(t, gap, t.g("d"), f"{gap.value:,} against {t.givens['d']:,}").value == "<":
                out += [a, b]
    return ans(t, out or none_kept(), "the pairs")


@form("round_to_both", "round_to_both")
def _round_to_both(t):
    tg = t.g("targets")
    rs = [round_range(t, tg[i][0], tg[i][1]) for i in range(len(t.givens["targets"]))]
    lo = rs[0][0]
    for r in rs[1:]:
        if compare(t, r[0], lo, f"{r[0].value:,} against {lo.value:,}").value == ">":
            lo = r[0]
    for r in rs:
        compare(t, lo, r[1], f"{lo.value:,} is at most {r[1].value:,}")
    return ans(t, [t.step("sel.extreme", [lo, *[r[1] for r in rs]], f"{lo.value:,} is in both ranges")])


@form("forms_match_among", "forms_match_among", lambda g: {"pairs": [[parse_expr(a), words(b)] for a, b in g["pairs"]]})
def _forms_match_among(t):
    keep = []
    for i in range(len(t.givens["pairs"])):
        p = t.g("pairs")[i]
        a = evaluate(t, p[0])
        b = catalog.from_words(t, p[1])
        if t.step("test.equal", [a, b], f"{a.value:,} against {b.value:,}").value:
            keep.append(p)
    return ans(t, keep or none_kept(), "the pairs naming the same number")


@form("collections_total", "collections_total", lambda g: {"xs": [[c, amount(s)] for c, s in g["xs"]]})
def _collections_total(t):
    vals = []
    for i in range(len(t.givens["xs"])):
        c = t.g("xs")[i]
        vals.append(c[1] if c.value[0] == 1 else times_amount(t, c[0], c[1]))
    return ans(t, [add_amounts(t, vals)])


@form("count_combinations", "count_combinations", lambda g: {"x": amount(g["x"]), "units": [amount(u) for u in g["units"]]})
def _count_combinations(t):
    """An organized list: each count of the largest unit in turn, and for each, how many ways the rest can be made."""
    x, us = t.g("x"), items(t, "units")
    D = x[1]
    sizes = [u[0] if u.value[1] == D.value else t.step("pv.tenths_as_hundredths", [u[0]], f"{u.value[0]} tenths is {u.value[0] * 10} hundredths") for u in us]
    q, r = divide(t, x[0], sizes[0], "the hundredths")
    if len(us) == 2:
        return ans(t, [t.step("cnt.next", [q], f"0 to {q.value} of the largest: {q.value + 1} ways")])
    ways, c = [], Ref("place:0", 0)
    while True:
        rest = x[0] if c.value == 0 else sub_any(t, x[0], multiply(t, c, sizes[0], "the count", "the largest unit's hundredths"), "the hundredths", "those made")
        m, _ = divide(t, rest, sizes[1], "the hundredths left")
        ways.append(t.step("cnt.next", [m], f"0 to {m.value} of the middle unit, the rest in the smallest: {m.value + 1} ways"))
        if c.value == q.value:
            break
        c = t.step("cnt.next", [c], f"the next count of the largest unit: {c.value + 1}")
    return ans(t, [add_many(t, ways, "the ways")])


@form("equation_to_comparison", "equation_to_comparison")
def _equation_to_comparison(t):
    return ans(t, [t.step("mcmp.from_equation", [t.g("eq")], "the product is the first factor times as many as the second")])


@form("factor_count", "factor_count")
def _factor_count(t):
    fs, _ = factor_pairs(t, t.g("n"))
    return ans(t, [t.step("cnt.listed", fs, f"{len(fs)} factors")])


@form("model_comparisons_correct", "model_comparisons_correct", lambda g: {"x": amount(g["x"]), "y": amount(g["y"]), "pairs": g["pairs"]})
def _model_comparisons_correct(t):
    x, y = t.g("x"), t.g("y")
    rel = frac_compare(t, x[0], x[1], y[0], y[1])
    keep = []
    for i in range(len(t.givens["pairs"])):
        p = t.g("pairs")[i]
        ok = True
        for side, want in (("left", x), ("right", y)):
            m = p[side]
            f = [t.step("cnt.shaded", [m], "count the shaded parts"), t.step("cnt.parts", [m], "count the parts")]
            if not (t.step("test.equal", [f[0], want[0]], "the shaded parts against the numerator").value
                    and t.step("test.equal", [f[1], want[1]], "the parts against the denominator").value):
                ok = False
                break
        if not ok:
            continue
        if not t.step("geo.same_whole", [p["left"], p["right"]], "are the wholes the same size?").value:
            continue
        if t.step("test.same", [p["sign"], rel], f"the sign shown against {rel.value}").value:
            keep.append(p)
    return ans(t, keep or none_kept(), "the pairs that are right")


@form("estimate_quotient", "estimate_quotient")
def _estimate_quotient(t):
    a, b = t.g("a"), t.g("b")
    k = len(str(b.value)) - 1
    unit = Ref(f"place:{10 ** k}", 10 ** k)
    rb = round_to(t, b, unit, "the second number")
    ua = t.step("pv.count_units", [round_to(t, a, unit, "the first number"), Ref(f"place:{k}", k)], f"in {10 ** k:,}s")
    ub = t.step("pv.count_units", [rb, Ref(f"place:{k}", k)], f"in {10 ** k:,}s")
    q, r = divide(t, ua, ub, "the first number's units")
    return ans(t, [q], f"about {q.value} times")


@form("patterns_same_rule_among", "patterns_same_rule_among")
def _patterns_same_rule_among(t):
    ts = t.g("terms")
    k = quotient(t, ts[0], ts[1], "the first term")
    k2 = quotient(t, ts[1], ts[2], "the second term")
    t.step("test.equal", [k, k2], f"each term is the one before divided by {k.value}")
    keep = []
    for i in range(len(t.givens["patterns"])):
        p = t.g("patterns")[i]
        good = True
        for j in range(2):
            if not divides(t, p[j], p[j + 1], f"{p.value[j]}").value or \
                    not t.step("test.equal", [quotient(t, p[j], p[j + 1], f"{p.value[j]}"), k], "the same rule?").value:
                good = False
                break
        if good:
            keep.append(p)
    return ans(t, keep or none_kept(), "the patterns with the same rule")


@form("numbers_with_factor_count", "numbers_with_factor_count")
def _numbers_with_factor_count(t):
    keep, n = [], Ref("place:1", 1)
    while True:
        fs, _ = factor_pairs(t, n)
        c = t.step("cnt.listed", fs, f"{n.value} has {len(fs)} factors")
        if t.step("test.equal", [c, t.g("c")], f"{len(fs)} factors: {t.givens['c']}?").value:
            keep.append(n)
        if n.value == t.givens["n"]:
            break
        n = t.step("cnt.next", [n], f"the next number: {n.value + 1}")
    return ans(t, keep, f"the numbers with {t.givens['c']} factors")


@form("pattern_term_parity", "pattern_term_parity")
def _pattern_term_parity(t):
    ts = t.g("terms")
    step = sub_any(t, ts[1], ts[0], "the second term", "the first")
    gaps = t.step("cnt.prev", [t.g("n")], f"term {t.givens['n']} is {t.givens['n'] - 1} steps after the first")
    term = add_any(t, ts[0], multiply(t, gaps, step, "the steps", "the amount each step"), "the first term", "what the steps add")
    c = chart(t, term, f"term {t.givens['n']}")
    return ans(t, [t.step("test.even", [c[0]], f"{term.value} ends in {c[0].value}")])


@form("place_value_ratio", "place_value_ratio")
def _place_value_ratio(t):
    c = chart(t, t.g("n"), f"{t.givens['n']:,}")
    idx = [PLACE.index(p) for p in t.givens["places"]]
    vs = [t.step("pv.term", [c[k], Ref(f"place:{k}", k)], f"the {c[k].value} in the {PLACE[k]} is worth {c[k].value * 10 ** k:,}") if k else c[k] for k in idx]
    return ans(t, [t.step("pv.place_ratio", vs, f"{vs[0].value:,} is {vs[0].value // vs[1].value} times {vs[1].value:,}")])


@form("round_range_preimage", "round_range_preimage")
def _round_range_preimage(t):
    (alo, ahi), (blo, bhi) = round_range(t, t.g("a"), t.g("u")), round_range(t, t.g("b"), t.g("u"))
    gap = column_sub(t, blo, ahi, "the least that rounds to the larger", "the greatest that rounds to the smaller", read="the gap")
    rel = compare(t, gap, t.g("d"), f"the closest two are {gap.value:,} apart; at most {t.givens['d']:,}?")
    ok = t.step("test.at_most", [rel], f"{gap.value:,} against {t.givens['d']:,}: at most?")
    if not ok.value:
        return ans(t, [t.step("sel.none", [ok], "even the closest two are too far apart")], "no two are that close")
    return ans(t, [ahi, blo], "the closest pair")
