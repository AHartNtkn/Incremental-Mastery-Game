"""Grade 4's collected forms on whole numbers not covered in collected_whole.py: orders, shares, factors among
candidates, rounding ranges, comparison diagrams and checks."""
import catalog
from teacher import (Ref, ans, chart, multiply, quotient, divide, divides, compare, add_any, sub_any, column_sub,
                     round_to, insert_all, factor_pairs, PLACE)
from collected import form, amount, items, add_amounts, sub_amounts, compare_amounts, times_amount, parse_expr, evaluate, fsay
from collected import dec_counts
from collected_whole import digit_value, words


def say(x):
    v = x.value
    return f"{v:,}" if isinstance(v, int) else fsay(x)


# ---------------------------------------------------------------- orders
@form("whole_order", "whole_order")
def _whole_order(t):
    placed = insert_all(t, items(t, "ns"), lambda a, b: compare(t, a, b, f"compare {a.value:,} and {b.value:,}"), say)
    return ans(t, placed[::-1] if t.givens["order"] == "descending" else placed, t.givens["order"])


@form("nth_in_order", "nth_in_order")
def _nth_in_order(t):
    xs = items(t, "xs")
    if isinstance(xs[0].value, str):
        ns, D = dec_counts(t, xs)
        by = {n.ref: x for n, x in zip(ns, xs)}
        placed = insert_all(t, ns, lambda a, b: compare(t, a, b, f"{a.value} against {b.value} hundredths"), lambda a: f"{a.value} hundredths")
        return ans(t, [by[placed[t.givens["k"] - 1].ref]], f"number {t.givens['k']} in the row from the least")
    placed = insert_all(t, xs, lambda a, b: compare(t, a, b, f"compare {a.value:,} and {b.value:,}"), say)
    return ans(t, [placed[t.givens["k"] - 1]], f"number {t.givens['k']} in the row from the least")


@form("words_compare", "words_compare", lambda g: {"words": words(g["words"]), "n": g["n"]})
def _words_compare(t):
    w = catalog.from_words(t, t.g("words"))
    rel = compare(t, w, t.g("n"), f"compare {w.value:,} and {t.givens['n']:,}")
    big = w if rel.value == ">" else t.g("n")
    return ans(t, [t.step("sel.extreme", [big, rel], f"{big.value:,} is the greater")])


@form("digit_value_compare", "digit_value_compare")
def _digit_value_compare(t):
    ns = items(t, "ns") if "ns" in t.givens else [t.g("a"), t.g("b")]
    vals = [digit_value(t, n, t.g("g"), f"{n.value:,}") for n in ns]
    best, seen = 0, []
    for i in range(1, len(vals)):
        rel = compare(t, vals[i], vals[best], f"{vals[i].value:,} against {vals[best].value:,}")
        seen.append(rel)
        if rel.value == ">":
            best = i
    return ans(t, [t.step("sel.extreme", [ns[best], *seen], f"the {t.givens['g']} is worth most in {ns[best].value:,}")])


# ---------------------------------------------------------------- operations in context
@form("share_equally", "share_equally")
def _share_equally(t):
    q, r = divide(t, t.g("t"), t.g("k"), "the total")
    return ans(t, [q, r], f"{q.value:,} in each group, {r.value} left over")


@form("less_by", "less_by")
def _less_by(t):
    return ans(t, [column_sub(t, t.g("n"), t.g("d"), "the number", "the amount less", read="the number that is less")])


@form("start_gain_loss", "start_gain_loss", lambda g: {k: amount(v) for k, v in g.items()})
def _start_gain_loss(t):
    up = add_amounts(t, [t.g("start"), t.g("gain")])
    return ans(t, [sub_amounts(t, up, t.g("loss"))])


@form("missing_factor", "missing_factor")
def _missing_factor(t):
    k = "a" if "a" in t.givens else "b"
    return ans(t, [quotient(t, t.g("p"), t.g(k), "the product")])


@form("part_plus_times", "part_plus_times")
def _part_plus_times(t):
    b = multiply(t, t.g("k"), t.g("a"), "how many times", "the first amount")
    return ans(t, [add_any(t, t.g("a"), b, "the first amount", "the second")])


@form("times_as_many_model", "times_as_many_model")
def _times_as_many_model(t):
    a = t.step("draw.groups", [Ref("place:1", 1), t.g("a")], f"one bar of {t.givens['a']}")
    b = t.step("draw.groups", [t.g("k"), t.g("a")], f"{t.givens['k']} bars of {t.givens['a']}, side by side")
    return ans(t, [a, b], "the two tapes")


@form("times_as_many_test", "times_as_many_test")
def _times_as_many_test(t):
    m = multiply(t, t.g("k"), t.g("a"), "how many times", "the amount")
    return ans(t, [t.step("test.equal", [m, t.g("b")], f"{t.givens['k']} times as many is {m.value}; is it {t.givens['b']}?")])


@form("groups_count", "groups_count", lambda g: {"t": amount(g["t"]), "x": amount(g["x"])})
def _groups_count(t):
    T, x = t.g("t"), t.g("x")
    if isinstance(T.value, int):
        return ans(t, [quotient(t, T, x, "the total")])
    return ans(t, [quotient(t, T[0], x[0], f"both in {T.value[1]}ths: the total's parts")])


@form("collections_compare", "collections_compare", lambda g: {k: [[c, amount(s)] for c, s in g[k]] for k in ("a", "b")})
def _collections_compare(t):
    def total(key):
        vals = []
        for i in range(len(t.givens[key])):
            c = t.g(key)[i]
            vals.append(c[1] if c.value[0] == 1 else times_amount(t, c[0], c[1]))
        return vals[0] if len(vals) == 1 else add_amounts(t, vals)
    return ans(t, [compare_amounts(t, total("a"), total("b"))])


@form("tape_compare_parts", "tape_compare_parts")
def _tape_compare_parts(t):
    m, n = t.g("m"), t.g("n")
    (k, v), = t.givens["given"].items()
    val = t.g("given")[k]
    parts = {"A": m, "B": n}.get(k) or add_any(t, m, n, "A's parts", "B's parts")
    one = quotient(t, val, parts, "the value given")
    out = []
    A = val if k == "A" else multiply(t, m, one, "A's parts", "one part")
    B = val if k == "B" else multiply(t, n, one, "B's parts", "one part")
    if k != "A":
        out.append(A)
    if k != "B":
        out.append(B)
    if k != "A + B":
        out.append(add_any(t, A, B, "A", "B"))
    return ans(t, out, "the other values")


# ---------------------------------------------------------------- multiples and factors
@form("divides_among", "divides_among")
def _divides_among(t):
    keep = [n for n in items(t, "ns") if divides(t, n, t.g("k"), f"{n.value}").value]
    return ans(t, keep or [Ref("place:none", "none")], f"the multiples of {t.givens['k']}")


@form("common_factor_among", "common_factor_among")
def _common_factor_among(t):
    ns = items(t, "ns")
    if t.givens["candidates"] is None:
        fs, _ = factor_pairs(t, ns[0])
        cands = fs
    else:
        cands = items(t, "candidates")
    keep = []
    for c in cands:
        ok = True
        for n in (ns[1:] if t.givens["candidates"] is None else ns):
            if not divides(t, n, c, f"{n.value}").value:
                ok = False
                break
        if ok:
            keep.append(c)
    return ans(t, keep or [Ref("place:none", "none")], "the factors of every number")


# ---------------------------------------------------------------- rounding
def round_range(t, target, unit):
    half = t.step("pv.half_unit", [unit], f"half of {unit.value:,} is {unit.value // 2:,}")
    lo = sub_any(t, target, half, "the target", "half the unit")
    up = add_any(t, target, half, "the target", "half the unit")
    hi = t.step("cnt.prev", [up], f"{up.value:,} already rounds up to the next {unit.value:,}")
    return lo, hi


@form("round_preimage", "round_preimage")
def _round_preimage(t):
    lo, hi = round_range(t, t.g("t"), t.g("u"))
    return ans(t, [lo, hi], f"every whole number from {lo.value:,} to {hi.value:,}")


def last_place_unit(t, v):
    """The place of a rounded number's last digit other than zero, as a unit: 7,500 was rounded to the hundreds."""
    c = chart(t, v, f"{v.value:,}")
    k = next(i for i, d in enumerate(c) if d.value)
    return t.step("pv.unit_of_place", [Ref(f"place:{k}", k)], f"its last digit other than zero is in the {PLACE[k]}: rounded to the nearest {10 ** k:,}")


@form("round_riddle", "round_riddle")
def _round_riddle(t):
    vs = items(t, "values")
    rs = [round_range(t, v, last_place_unit(t, v)) for v in vs]
    lo = rs[0][0]
    for r in rs[1:]:
        if compare(t, r[0], lo, f"{r[0].value:,} against {lo.value:,}").value == ">":
            lo = r[0]
    for r in rs:
        compare(t, lo, r[1], f"{lo.value:,} is at most {r[1].value:,}")
    return ans(t, [t.step("sel.extreme", [lo, *[r[1] for r in rs]], f"{lo.value:,} is in every range")])


@form("estimate_difference_vs", "estimate_difference_vs")
def _estimate_difference_vs(t):
    d = column_sub(t, t.g("a"), t.g("b"), "the first number", "the second", read="the difference")
    return ans(t, [compare(t, d, t.g("m"), f"compare {d.value:,} and {t.givens['m']:,}")])


# ---------------------------------------------------------------- equations and checks
@form("related_mult_fact", "related_mult_fact")
def _related_mult_fact(t):
    return ans(t, [t.step("eq.related_product", [t.g("eq")], "the quotient times the divisor is the number divided")])


@form("answer_check", "answer_check", lambda g: {"expr": parse_expr(g["expr"]), "claim": g["claim"]})
def _answer_check(t):
    e, claim = t.g("expr"), t.g("claim")
    a, b = e[1], e[2]
    ca, cb, cc = chart(t, a, "the first factor"), chart(t, b, "the second factor"), chart(t, claim, "the claimed result")
    last = multiply(t, ca[0], cb[0], "the ones digit", "the other ones digit")
    lo = t.step("pv.ones", [last], f"the product ends in the ones digit of {last.value}") if last.value >= 10 else last
    same = t.step("test.equal", [lo, cc[0]], f"the product must end in {lo.value}; the claim ends in {cc[0].value}")
    if not same.value:
        return ans(t, [same])
    k = len(cb) - 1
    lead = t.step("pv.term", [cb[k], Ref(f"place:{k}", k)], f"{b.value:,} is at least {cb[k].value * 10 ** k:,}")
    least = multiply(t, a, lead, "the first factor", "the second, rounded down")
    rel = compare(t, claim, least, f"the product is at least {least.value:,}; the claim is {claim.value:,}")
    if rel.value == "<":
        return ans(t, [t.step("test.rel_matches", [rel, Ref("place:at_least", "at_least")], "the claim is too small")])
    return ans(t, [t.step("test.equal", [multiply(t, a, b), claim], "work the product and compare")])


# ---------------------------------------------------------------- a blank digit
@form("missing_digit_compare", "missing_digit_compare")
def _missing_digit_compare(t):
    return ans(t, [blank_compare(t, t.g("a"), t.g("b"))])


def blank_compare(t, a, b):
    """Place by place from the highest: equal digits (or the blank against itself) go on to the next place; two
    different digits settle every digit still open; the blank against a digit c settles the digits above and below c,
    and leaves c open, the blank then being c in the places after."""
    A = t.step("pv.split_blank", [a], f"{a.value} in the place-value chart")
    B = t.step("pv.split_blank", [b], f"{b.value} in the place-value chart")
    if len(A.value) != len(B.value):
        raise ValueError("different numbers of places")
    ds = t.step("cmp.blank_values", [A, B], "the digits the blank can be")
    cases, val = [], None
    opts = (["compare the next place", "settled"], "the digits compared so far are equal")
    for k in reversed(range(len(A.value))):
        x, y = A[k], B[k]
        if x.value == "_" and val is not None:
            x = val
        if y.value == "_" and val is not None:
            y = val
        if x.value == "_" and y.value == "_":
            rel = t.step("cmp.same_blank", [x, y], f"the blank in both {PLACE[k]}: equal whatever it is")
        elif "_" in (x.value, y.value):
            side, c = ("a", y) if x.value == "_" else ("b", x)
            case = t.step("cmp.blank_cases", [cases[-1][1] if cases else ds, c, Ref(f"place:{side}", side)],
                          f"the blank against {c.value} in the {PLACE[k]}: above {c.value} settles it one way, below the other")
            cases.append((case, case["open"]))
            val = c
            if not case.value["open"]:
                break
            continue
        else:
            rel = t.step("cmp.digits", [x, y], f"compare the {PLACE[k]}: {x.value} and {y.value}")
        if rel.value != "=":
            t.step("cmp.decide_next_place", [rel], f"the {PLACE[k]} differ, so that settles it", opts)
            return t.step("cmp.cases_join", [ds, *[c for c, _ in cases], rel], "every digit with how the numbers compare")
        if k:
            t.step("cmp.decide_next_place", [rel], f"the {PLACE[k]} are equal: go to the next place", opts)
    return t.step("cmp.cases_join", [ds, *[c for c, _ in cases]], "every digit with how the numbers compare")
