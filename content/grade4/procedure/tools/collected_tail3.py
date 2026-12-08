"""Grade 4's collected forms with one or two problems each: times, patterns, place value and the rest."""
import re

from teacher import (Ref, ans, chart, multiply, quotient, divide, divides, compare, add_any, add_many, sub_any, column_sub,
                     column_add, factor_pairs, read_dec, PLACE)
from collected import (none_kept, form, amount, items, add_amounts, sub_amounts, compare_amounts, times_amount, parse_expr, evaluate,
                       fsay, OPS, dec_rel, dec_counts)
from collected_fracs import equal_test, expr_or_amount
from collected_tail import eq_tree, eq_holds
from collected_whole import item_at
from collected_whole2 import blank_compare
from collected_measure import parse_q, value_in


# ---------------------------------------------------------------- times
def clock_prep(g):
    out = dict(g)
    m = re.fullmatch(r"(\d+:\d+)\s*(a\.m\.|p\.m\.)?", g["t"])
    out["t"], out["period"] = m[1], m[2]
    d = g["d"] if isinstance(g["d"], list) else [g["d"]]
    out["d"] = [[int(re.match(r"\d+", x)[0]), "h" if "h" in x else "min"] for x in d]
    return out


def later(t, h, m, dh, dm):
    if dm is not None:
        m = add_any(t, m, dm, "the minutes", "the minutes added")
        if m.value >= 60:
            m = sub_any(t, m, Ref("place:60", 60), "the minutes", "an hour")
            h = t.step("cnt.next", [h], "one more hour")
    if dh is not None:
        h = add_any(t, h, dh, "the hour", "the hours added")
    return h, m


def earlier(t, h, m, dh, dm):
    if dm is not None:
        if m.value < dm.value:
            m = add_any(t, m, Ref("place:60", 60), "the minutes", "an hour's minutes")
            h = t.step("cnt.prev", [h], "one hour fewer")
        m = sub_any(t, m, dm, "the minutes", "the minutes taken away")
    if dh is not None:
        if h.value <= dh.value:
            h = add_any(t, h, Ref("place:12", 12), "the hour", "twelve hours round the clock")
        h = sub_any(t, h, dh, "the hour", "the hours taken away")
    return h, m


def time_shift(t, back):
    c = t.step("clock.read", [t.g("t")], "read the time")
    dh = dm = None
    for i, (n, u) in enumerate(t.givens["d"]):
        if u == "h":
            dh = t.g("d")[i][0]
        else:
            dm = t.g("d")[i][0]
    h, m = (earlier if back else later)(t, c[0], c[1], dh, dm)
    w = t.step("clock.write", [h, m], "the time")
    return ans(t, [w, t.g("period")] if t.givens["period"] else [w], "the time")


@form("time_before", "time_before", clock_prep)
def _time_before(t):
    return time_shift(t, True)


@form("time_after", "time_after", clock_prep)
def _time_after(t):
    return time_shift(t, False)


@form("clock_read", "clock_read")
def _clock_read(t):
    c = t.g("clock")
    h = t.step("clock.hour_hand", [c["hour_hand_at"]], "the number the hour hand has passed")
    m = multiply(t, c["minute_hand_at"], Ref("place:5", 5), "the number the minute hand points at", "five minutes each")
    return ans(t, [t.step("clock.write", [h, m], "the time"), t.g("period")], "the time, in the morning or afternoon")


@form("scale_read", "scale_read_level", lambda g: {**g, "labels": sorted([[int(k), v] for k, v in g["labels"].items()])})
def _scale_read(t):
    return ans(t, [t.step("scale.read", [t.g("labels"), t.g("marks_every"), t.g("level")], "the label below the level and the marks past it")])


# ---------------------------------------------------------------- amounts
@form("sums_compare", "sums_compare", lambda g: {k: [amount(x) for x in v] for k, v in g.items()})
def _sums_compare(t):
    a, b = add_amounts(t, items(t, "xs")), add_amounts(t, items(t, "ys"))
    rel = compare_amounts(t, a, b)
    lo, hi, name = (a, b, "xs") if rel.value == "<" else (b, a, "ys")
    return ans(t, [t.g(name), sub_amounts(t, hi, lo)], "the list with the smaller total, and by how much")


@form("take_away_model", "take_away_model", lambda g: {"whole": g["whole"], "parts": [amount(x) for x in g["parts"]]})
def _take_away_model(t):
    gone = add_amounts(t, items(t, "parts"))
    left = sub_amounts(t, t.g("whole"), gone)
    return ans(t, [t.step("draw.frac_model", [left[0], left[1]], f"shade {left.value[0]} of {left.value[1]} parts")])


@form("left_after_groups", "left_after_groups", lambda g: {**g, "x": amount(g["x"])})
def _left_after_groups(t):
    used = times_amount(t, t.g("k"), t.g("x"))
    return ans(t, [sub_amounts(t, t.g("start"), used)])


@form("groups_of_groups_total", "groups_of_groups_total", lambda g: {**g, "x": amount(g["x"])})
def _groups_of_groups_total(t):
    n = multiply(t, t.g("a"), t.g("b"), "the groups", "the groups in each")
    return ans(t, [times_amount(t, n, t.g("x"))])


@form("measure_difference", "measure_difference", lambda g: {k: parse_q(v) for k, v in g.items()})
def _measure_difference(t):
    u = t.g("b")[2] if t.givens["a"][2] in ("lb", "kg", "km", "m", "L", "ft", "yd", "h", "min") and t.givens["b"][2] != t.givens["a"][2] else t.g("a")[2]
    a, b = value_in(t, t.g("a"), u), value_in(t, t.g("b"), u)
    return ans(t, [sub_any(t, a, b, "the first amount", "the second")])


@form("measure_between", "measure_between", lambda g: {**{k: parse_q(g[k]) for k in ("a", "b")}, "unit": g["unit"]})
def _measure_between(t):
    a, b = value_in(t, t.g("a"), t.g("unit")), value_in(t, t.g("b"), t.g("unit"))
    rel = compare(t, a, b, f"{a.value:,} against {b.value:,}")
    lo, hi = (a, b) if rel.value == "<" else (b, a)
    x = t.step("cnt.next", [lo], f"one more than {lo.value:,}")
    compare(t, x, hi, f"{x.value:,} is below {hi.value:,}")
    return ans(t, [x])


@form("nearest_among", "nearest_among", lambda g: {"x": parse_expr(g["x"]) if isinstance(g["x"], str) and any(o in g["x"] for o in OPS) else g["x"], "xs": g["xs"]})
def _nearest_among(t):
    xs = items(t, "xs")
    if isinstance(t.givens["x"], str):
        ns, D = dec_counts(t, [t.g("x"), *xs])
        x, ys = ns[0], ns[1:]
    else:
        x, ys = evaluate(t, t.g("x")), xs
    gaps = []
    for y in ys:
        r = compare(t, y, x, f"{y.value:,} against {x.value:,}")
        gaps.append(Ref("place:0", 0) if r.value == "=" else sub_any(t, y, x, "the larger", "the smaller") if r.value == ">" else sub_any(t, x, y, "the larger", "the smaller"))
    best = 0
    seen = []
    for i in range(1, len(gaps)):
        r = compare(t, gaps[i], gaps[best], f"{gaps[i].value:,} against {gaps[best].value:,}")
        seen.append(r)
        if r.value == "<":
            best = i
    return ans(t, [t.step("sel.extreme", [xs[best], *seen], "the one nearest")])


# ---------------------------------------------------------------- whole numbers
@form("count_multiples_upto", "count_multiples_upto")
def _count_multiples_upto(t):
    q, r = divide(t, t.g("n"), t.g("k"), "the limit")
    return ans(t, [q], f"{q.value} multiples")


@form("digit_place_among", "digit_place_among")
def _digit_place_among(t):
    k = PLACE.index(t.givens["place"])
    for n in items(t, "ns"):
        c = chart(t, n, f"{n.value:,}")
        if k < len(c) and t.step("test.equal", [c[k], t.g("g")], f"the {PLACE[k]} digit of {n.value:,} is {c[k].value}").value:
            return ans(t, [n])
    raise ValueError("none")


@form("primes_among", "primes_among")
def _primes_among(t):
    keep = []
    for x in items(t, "xs"):
        fs, _ = factor_pairs(t, x, first_only=True)
        if t.step("fac.is_prime", fs, f"{x.value}: {'prime' if len(fs) == 2 else 'composite'}").value:
            keep.append(x)
    return ans(t, keep or none_kept(), "the primes")


@form("non_multiple_of", "non_multiple_of")
def _non_multiple_of(t):
    n = t.step("cnt.next", [t.g("k")], f"one more than {t.givens['k']}")
    d = divides(t, n, t.g("k"), f"{n.value}")
    if d.value:
        raise ValueError("a multiple")
    return ans(t, [n])


@form("whole_between", "whole_between")
def _whole_between(t):
    n = t.step("cnt.next", [t.g("a")], f"one more than {t.givens['a']:,}")
    compare(t, n, t.g("b"), f"{n.value:,} is below {t.givens['b']:,}")
    return ans(t, [n])


@form("more_by", "more_by")
def _more_by(t):
    return ans(t, [column_add(t, t.g("n"), t.g("d"), "the number", "the amount more", read="the number that is more")])


@form("from_unit_counts", "from_unit_counts", lambda g: {"counts": [[int(u), c] for u, c in g["counts"].items()]})
def _from_unit_counts(t):
    vals = []
    for i in range(len(t.givens["counts"])):
        c = t.g("counts")[i]
        vals.append(c[1] if c.value[0] == 1 else multiply(t, c[1], c[0], "the count", "the unit"))
    return ans(t, [add_many(t, vals, "the values")])


@form("kth_multiple_base", "kth_multiple_base")
def _kth_multiple_base(t):
    return ans(t, [quotient(t, t.g("v"), t.g("k"), "the multiple")])


@form("kth_multiple", "kth_multiple")
def _kth_multiple(t):
    return ans(t, [multiply(t, t.g("k"), t.g("b"), "the count", "the number")])


@form("multiple_index", "multiple_index")
def _multiple_index(t):
    return ans(t, [quotient(t, t.g("v"), t.g("b"), "the multiple")])


@form("missing_divisor", "missing_divisor")
def _missing_divisor(t):
    return ans(t, [quotient(t, t.g("a"), t.g("q"), "the number divided")])


@form("times_as_many_more_than", "times_as_many_more_than")
def _times_as_many_more_than(t):
    m = multiply(t, t.g("k"), t.g("a"), "how many times", "the amount")
    return ans(t, [sub_any(t, m, t.g("a"), "k times as many", "the amount")])


@form("block_values", "block_values")
def _block_values(t):
    v, out = t.g("cube"), []
    for name in ("rod", "flat", "big cube"):
        v = multiply(t, v, Ref("place:10", 10), f"the block before the {name}", "ten of them")
        out.append(v)
    return ans(t, out, "the rod, the flat and the big cube")


@form("sum_then_times", "sum_then_times")
def _sum_then_times(t):
    s = add_any(t, t.g("a"), t.g("b"), "one amount", "the other")
    return ans(t, [multiply(t, t.g("k"), s, "how many times", "the two together")])


@form("weighted_total", "weighted_total", lambda g: {"table": [[int(k), v] for k, v in g["table"].items()]})
def _weighted_total(t):
    vals = []
    for i in range(len(t.givens["table"])):
        r = t.g("table")[i]
        vals.append(r[1] if r.value[0] == 1 else multiply(t, r[0], r[1], "the value", "how many have it"))
    return ans(t, [add_many(t, vals, "the totals")])


@form("equal_parts_with_rest", "equal_parts_with_rest")
def _equal_parts_with_rest(t):
    parts = sub_any(t, t.g("total"), t.g("rest"), "the total", "the rest")
    return ans(t, [quotient(t, parts, t.g("k"), "the equal parts together")])


@form("comparison_to_equation", "comparison_to_equation")
def _comparison_to_equation(t):
    return ans(t, [t.step("eq.write_product", [t.g("k"), t.g("b"), t.g("a")], f"{t.givens['a']} is {t.givens['k']} times as many as {t.givens['b']}")])


@form("clued_number_compare", "clued_number_compare")
def _clued_number_compare(t):
    r = compare(t, t.g("lo"), t.g("m"), f"the least bound, {t.givens['lo']:,}, against {t.givens['m']:,}")
    return ans(t, [r], "every number between the bounds is above the lower bound, so it compares the same way")


@form("lists_of_multiples", "lists_of_multiples")
def _lists_of_multiples(t):
    keep = []
    for i in range(len(t.givens["lists"])):
        L = t.g("lists")[i]
        if all(divides(t, L[j], t.g("k"), f"{L.value[j]}").value for j in range(len(L.value))):
            keep.append(L)
    return ans(t, keep or none_kept(), "the lists of multiples only")


@form("first_differing_place", "first_differing_place")
def _first_differing_place(t):
    a, b = read_dec(t, t.g("a")), read_dec(t, t.g("b"))
    A, B = chart(t, a[0], "the first number's hundredths"), chart(t, b[0], "the second number's hundredths")
    for k in reversed(range(len(A))):
        r = t.step("cmp.digits", [A[k], B[k]], f"place {k}: {A[k].value} and {B[k].value}")
        if r.value != "=":
            return ans(t, [t.step("pv.place_name", [Ref(f"place:{k}", k), a[1]], "the place where they first differ")])
    raise ValueError("equal")


@form("missing_digits_fill", "missing_digits_fill", lambda g: {"statements": [re.split(r"\s*([<>=])\s*", s) for s in g["statements"]], "digits": g["digits"]})
def _missing_digits_fill(t):
    out = []
    for i in range(len(t.givens["statements"])):
        s = t.g("statements")[i]
        cases = blank_compare(t, s[0], s[2])
        out.append(t.step("cmp.pick_case", [cases, s[1]], f"a digit that makes {' '.join(s.value)} true", result=next(d for d, r in cases.value if r == s.value[1])))
    return ans(t, out, "a digit for each statement")


# ---------------------------------------------------------------- equations and comparisons
def letter_in(r):
    """Where an equation shows its letter: the cell holding the unknown."""
    v = r.value
    if isinstance(v, str) and v.isalpha():
        return r
    if isinstance(v, list):
        for i in range(len(v)):
            hit = letter_in(r[i])
            if hit is not None:
                return hit
    return None


@form("equations_for_groups_among", "equations_for_groups_among", lambda g: {**g, "equations": [eq_tree(e) for e in g["equations"]]})
def _equations_for_groups_among(t):
    n = multiply(t, t.g("k"), t.g("x"), "the groups", "the size of each")
    keep = []
    for i in range(len(t.givens["equations"])):
        e = t.step("eq.put_value", [t.g("equations")[i], letter_in(t.g("equations")[i]), n], f"put {n.value} for the total")
        if eq_holds(t, e).value:
            keep.append(t.g("equations")[i])
    return ans(t, keep, "the equations that hold")


@form("comparison_sets_true", "comparison_sets_true", lambda g: {"sets": [[re.split(r"\s*([<>=])\s*", s) for s in st] for st in g["sets"]]})
def _comparison_sets_true(t):
    keep = []
    for i in range(len(t.givens["sets"])):
        st = t.g("sets")[i]
        good = True
        for j in range(len(t.givens["sets"][i])):
            s = st[j]
            rel = dec_rel(t, s[0], s[2])
            if not t.step("test.same", [rel, s[1]], f"{s.value[0]} is {rel.value} {s.value[2]}; the statement says {s.value[1]}").value:
                good = False
                break
        if good:
            keep.append(st)
    return ans(t, keep or none_kept(), "the sets that are all true")


@form("pair_meeting", "pair_meeting", lambda g: {"xs": [amount(x) for x in g["xs"]], "condition": [[k, v[0], amount(v[1])] for k, v in g["condition"].items()][0]})
def _pair_meeting(t):
    xs, c = items(t, "xs"), t.g("condition")
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            a, b = xs[i], xs[j]
            if t.givens["condition"][0] == "sum":
                v = add_amounts(t, [a, b])
            else:
                r = compare_amounts(t, a, b)
                v = sub_amounts(t, a, b) if r.value != "<" else sub_amounts(t, b, a)
            rel = compare_amounts(t, v, c[2])
            if t.step("test.same", [rel, c[1]], f"is it {t.givens['condition'][1]} {fsay(c[2])}?").value:
                return ans(t, [a, b], "the pair")
    raise ValueError("no pair")


# ---------------------------------------------------------------- patterns
def apply_op(t, x, op):
    sign, k = op.value.split()
    k = Ref(f"place:{k}", int(k))
    return {"+": lambda: add_any(t, x, k, "the term", "the amount added"), "−": lambda: sub_any(t, x, k, "the term", "the amount taken away"),
            "×": lambda: multiply(t, x, k, "the term", "the factor"), "÷": lambda: quotient(t, x, k, "the term")}[sign]()


@form("rule_pattern_terms", "rule_pattern_terms")
def _rule_pattern_terms(t):
    ts, rule = items(t, "terms"), t.g("rule")
    n = t.step("cnt.items", [t.g("terms")], f"{len(ts)} terms so far")
    steps = t.step("cnt.prev", [n], f"{n.value - 1} steps made")
    L = t.step("cnt.items", [rule], f"the rule has {len(rule.value)} operations")
    q, r = divide(t, steps, L, "the steps made")
    x, out, i = ts[-1], [], r.value
    for _ in range(t.givens["k"]):
        x = apply_op(t, x, rule[i])
        out.append(x)
        i = (i + 1) % len(rule.value)
    return ans(t, out, "the next terms")


@form("rule_pattern_term", "rule_pattern_term")
def _rule_pattern_term(t):
    x = t.g("start")
    for _ in range(t.givens["n"] - 1):
        x = apply_op(t, x, t.g("rule"))
    return ans(t, [x], f"term {t.givens['n']}")


@form("pattern_rule_from_terms", "pattern_rule_from_terms")
def _pattern_rule_from_terms(t):
    ts = items(t, "terms")
    d1, d2 = sub_any(t, ts[0], ts[1], "the first term", "the second"), sub_any(t, ts[1], ts[2], "the second term", "the third")
    t.step("test.equal", [d1, d2], f"the steps take away {d1.value}, then {d2.value}: not the same amount")
    qs = [quotient(t, a, b, "the term") for a, b in zip(ts, ts[1:])]
    same = t.step("test.equal", [qs[0], qs[1]], f"each term is the one before divided by {qs[0].value}")
    for q in qs[2:]:
        same = t.step("test.equal", [q, qs[0]], f"divided by {qs[0].value} again")
    return ans(t, [t.step("pat.rule_div", [same, qs[0]], f"the rule: divide by {qs[0].value}")])


@form("rule_meeting_condition", "rule_meeting_condition")
def _rule_meeting_condition(t):
    """The first operation adds the step from the first term to the second; the second takes away more than that,
    so each round of two steps ends lower, and the check confirms the later term is below the first."""
    ts = t.g("terms")
    d = sub_any(t, ts[1], ts[0], "the second term", "the first")
    e = multiply(t, d, Ref("place:2", 2), "the step up", "two")
    ops = [t.step("pat.rule_add", [d], f"add {d.value}"), t.step("pat.rule_sub", [e], f"take away {e.value}")]
    x = ts[0]
    for i in range(t.givens["condition"]["term"] - 1):
        x = apply_op(t, x, ops[i % 2])
    ok = compare(t, x, ts[0], f"term {t.givens['condition']['term']}, {x.value}, against the first term, {t.givens['terms'][0]}")
    out = ans(t, ops, "the rule")
    t.steps[-1]["after"] = [ok.ref]
    return out


@form("repeat_pattern_meet", "repeat_pattern_meet")
def _repeat_pattern_meet(t):
    n = t.g("after")
    while True:
        n = t.step("cnt.next", [n], f"the next place: {n.value + 1}")
        a, b = item_at(t, t.g("a"), n), item_at(t, t.g("b"), n)
        if t.step("test.same", [a, b], f"place {n.value}: {a.value} and {b.value}").value:
            return ans(t, [n], "the next place where both have the same item")


# ---------------------------------------------------------------- digit cards
def _cards_prep(g):
    out = {"cards": g["digits"], "target": g["t"], "unit": g["u"], "want": g["which"]}
    if g.get("choose"):
        out["places"] = g["choose"]
    return out


def choose_cards(t):
    """Some of the cards make a number in the range: from the highest place, a card between the least and the greatest
    number's digits there frees both bounds; a card equal to one keeps that bound for the next place."""
    from teacher import column_sub
    from catalog import compose
    half = t.step("pv.half_unit", [t.g("unit")], f"half of {t.givens['unit']:,} is {t.givens['unit'] // 2:,}")
    lo = column_sub(t, t.g("target"), half, "the target", "half the unit", read="the least number that rounds to the target")
    up = add_any(t, t.g("target"), half, "the target", "half the unit")
    hi = t.step("cnt.prev", [up], f"{up.value:,} already rounds up")
    L, H = chart(t, lo, "the least number in the range"), chart(t, hi, "the greatest number in the range")
    cards, used, picked = t.givens["cards"], [], []
    tight_lo = tight_hi = True
    for k in reversed(range(t.givens["places"])):
        a = L[k].value if tight_lo else -1
        b = H[k].value if tight_hi else 10
        free = [c for c in cards if c not in used and a < c < b and (picked or c)]
        c = free[0] if free else next(c for c in (a, b) if c in cards and c not in used and 0 <= c <= 9)
        pool = [t.g("cards")[i] for i, x in enumerate(cards) if x not in used]
        cref = t.step("sel.choose", pool, f"try the {c} in the {PLACE[k]}", result=[c])[0]
        if tight_lo:
            r = t.step("cmp.digits", [cref, L[k]], f"{c} against {L[k].value}, the {PLACE[k]} of {lo.value:,}")
            tight_lo = r.value == "="
        if tight_hi:
            r = t.step("cmp.digits", [cref, H[k]], f"{c} against {H[k].value}, the {PLACE[k]} of {hi.value:,}")
            tight_hi = r.value == "="
        used.append(c)
        picked.append(cref)
    return compose(t, picked, "the number")


def _register_cards():
    import catalog
    from collected import FORMS, Form

    class CardsForm(Form):
        def solve_all(self, g):
            if g.get("places"):
                return catalog._admitted(lambda gg: catalog._run_all(lambda t: ans(t, [choose_cards(t)]), gg))(g)
            return catalog._admitted(catalog.RoundCards.solve_all)(g)
    FORMS["digits_number_rounding"] = CardsForm("digits_number_rounding", "digits_number_rounding", None, _cards_prep)


_register_cards()


# ---------------------------------------------------------------- a puzzle of named amounts
def _puzzle_prep(g):
    unit = g["unit"] if isinstance(g["unit"], str) else g["unit"][-1]
    among = {k: parse_q(v) if isinstance(v, str) else parse_q(v) for k, v in g["among"].items()}
    rels = [re.findall(r"[A-Z]\b|k\d+|max|min|\d+|[=><×]", r) for r in g["relations"]]
    rels = [[int(x) if x.isdigit() else x for x in r] for r in rels]
    return {"names": g["names"], "unit": unit, "among": among, "relations": rels}


def _puzzle_search(g, vals_of):
    """The first placing of the known amounts (and of the greatest and least) on the names under which every
    relation holds: a learner's trial, found here so the trace records the placing that works."""
    import itertools
    from fractions import Fraction
    names, ks = g["names"], list(g["among"])
    forced = {r[0]: r[2] for r in g["relations"] if len(r) == 3 and r[1] == "=" and r[0] in names and isinstance(r[2], str) and r[2].startswith("k")}
    forced.update({r[2]: r[0] for r in g["relations"] if len(r) == 3 and r[1] == "=" and r[2] in names and isinstance(r[0], str) and r[0].startswith("k")})
    free_ks = [k for k in ks if k not in forced.values()]
    ext = [s for s in ("max", "min") if any(s in r for r in g["relations"])]
    for perm in itertools.permutations([n for n in names if n not in forced], len(free_ks)):
        for ex in itertools.product(names, repeat=len(ext)):
            place = list(forced.items()) + list(zip(perm, free_ks)) + list(zip(ex, ext))
            v = _propagate(g, place, vals_of)
            if v is not None:
                return place
    raise ValueError("no placing")


def _propagate(g, place, vals_of):
    from fractions import Fraction
    val = {k: Fraction(vals_of[k]) for k in g["among"]}
    for n, s in place:
        if s in val:
            val[n] = val[s]
    for _ in range(10):
        for r in g["relations"]:
            if len(r) == 5 and r[1] == "=" and r[3] == "×":
                x, k, y = r[0], r[2], r[4]
                x, y = _sym(x, place), _sym(y, place)
                if y in val and x not in val:
                    val[x] = k * val[y]
                elif x in val and y not in val:
                    val[y] = val[x] / k
            elif len(r) == 3 and r[1] == "=":
                a, b = _sym(r[0], place), _sym(r[2], place)
                if a in val and b not in val:
                    val[b] = val[a]
                elif b in val and a not in val:
                    val[a] = val[b]
        for n, s in place:
            if s in val and n not in val:
                val[n] = val[s]
            if n in val and s not in val:
                val[s] = val[n]
    names = g["names"]
    if any(n not in val or val[n] <= 0 or val[n].denominator != 1 for n in names):
        return None
    if any(s not in val or val[n] != val[s] for n, s in place):
        return None
    vs = [val[n] for n in names]
    if len(set(vs)) != len(vs):
        return None
    if "max" in val and val["max"] != max(vs) or "min" in val and val["min"] != min(vs):
        return None
    for k in g["among"]:
        if val[k] not in vs:
            return None
    for r in g["relations"]:
        sides = [val[_sym(x, place)] if isinstance(x, str) and x not in "=><×" else x for x in r]
        if "×" in r:
            if sides[0] != sides[2] * sides[4]:
                return None
        elif ">" in r:
            if not all(sides[i] > sides[i + 2] for i in range(0, len(r) - 2, 2)):
                return None
        elif sides[0] != sides[2]:
            return None
    return val


def _sym(x, place):
    if x in ("max", "min"):
        return x
    return x


@form("clue_puzzle", "clue_puzzle", _puzzle_prep)
def _clue_puzzle(t):
    g = t.givens
    known = {k: value_in(t, t.g("among")[k], t.g("unit")) for k in g["among"]}
    place = _puzzle_search(g, {k: r.value for k, r in known.items()})
    val, why = dict(known), []
    names_ref = [t.g("names")[i] for i in range(len(g["names"]))]
    for n, s in place:
        forced = any(len(r) == 3 and r[1] == "=" and {r[0], r[2]} == {n, s} for r in g["relations"])
        if not forced:
            t.step("sel.choose", names_ref, f"try {s} as {n}", result=[n])
    for n, s in place:
        if s in val:
            val[n] = val[s]
    rels = t.g("relations")
    changed = True
    while changed:
        changed = False
        for i, r in enumerate(g["relations"]):
            if len(r) == 5 and r[1] == "=" and r[3] == "×":
                x, y, k = r[0], r[4], rels[i][2]
                if y in val and x not in val:
                    val[x] = multiply(t, k, val[y], "how many times", f"{y}")
                    changed = True
                elif x in val and y not in val:
                    val[y] = quotient(t, val[x], k, f"{x}")
                    changed = True
            elif len(r) == 3 and r[1] == "=":
                a, b = r[0], r[2]
                if a in val and b not in val:
                    val[b], changed = val[a], True
                elif b in val and a not in val:
                    val[a], changed = val[b], True
            for n, s in place:
                if s in val and n not in val:
                    val[n], changed = val[s], True
                if n in val and s not in val:
                    val[s], changed = val[n], True
    # every relation checked with the amounts found
    checks = []
    for i, r in enumerate(g["relations"]):
        if ">" in r:
            for j in range(0, len(r) - 2, 2):
                checks.append(compare(t, val[r[j]], val[r[j + 2]], f"{r[j]} against {r[j + 2]}").ref)
    out = ans(t, [val[n] for n in g["names"]], "every amount, " + ", ".join(g["names"]) + f", in {g['unit']}")
    t.steps[-1]["after"] = checks
    return out


# ---------------------------------------------------------------- numbers from cards between bounds
def least_from(cards, lo, places):
    """The least number of `places` digits from the cards (each once) that is at least lo, or None."""
    import itertools
    best = None
    for q in itertools.permutations(cards, places):
        if q[0] == 0:
            continue
        n = int("".join(map(str, q)))
        if n >= lo and (best is None or n < best):
            best = n
    return best


@form("make_numbers_between", "make_numbers_between")
def _make_numbers_between(t):
    from catalog import compose
    g = t.givens
    places = len(str(g["lo"]))
    out = []
    lo = t.step("cnt.next", [t.g("lo")], f"the least number above {g['lo']:,}")
    while g["k"] is None or len(out) < g["k"]:
        n = least_from(g["cards"] if "cards" in g else g["digits"], lo.value, places)
        if n is None:
            break
        L = chart(t, lo, f"{lo.value:,}")
        digits = [int(c) for c in str(n)]
        refs = []
        tight = True
        for i, c in enumerate(digits):
            k = places - 1 - i
            pool = [t.g("digits")[j] for j, x in enumerate(g["digits"]) if x not in digits[:i]]
            cref = pool[0] if len(pool) == 1 else t.step("sel.choose", pool, f"the least card that keeps the number at least {lo.value:,}: {c} in the {PLACE[k]}", result=[c])[0]
            if tight:
                r = t.step("cmp.digits", [cref, L[k]], f"{c} against {L[k].value}")
                tight = r.value == "="
            refs.append(cref)
        num = compose(t, refs, "the number")
        if compare(t, num, t.g("hi"), f"{n:,} against {g['hi']:,}").value != "<":
            break
        out.append(num)
        lo = t.step("cnt.next", [num], f"the next number to beat: {n + 1:,}")
    return ans(t, out, "the numbers between the bounds")
