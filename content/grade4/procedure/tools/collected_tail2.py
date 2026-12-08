"""Grade 4's collected forms with one or two problems each, continued."""
import itertools
import re

from teacher import (Ref, ans, chart, multiply, quotient, divide, divides, compare, add_any, sub_any, column_sub, column_add,
                     factor_pairs)
from collected import form, amount, items, add_amounts, sub_amounts, compare_amounts, times_amount, parse_expr, evaluate, fsay, OPS
from collected_fracs import equal_test
from collected_tail import eq_tree, eq_holds
from collected_whole2 import round_range
from collected_measure import parse_q, value_in


@form("equations_for_steps_among", "equations_for_steps_among", lambda g: {"situation": g["situation"], "sets": [[eq_tree(e) for e in s] for s in g["sets"]]})
def _equations_for_steps_among(t):
    s = t.g("situation")
    total = multiply(t, s["groups"], s["size"], "the groups", "the size of each")
    c = quotient(t, total, s["shared_among"], "the total")
    keep = []
    for i in range(len(t.givens["sets"])):
        st = t.g("sets")[i]
        good = True
        for j in range(len(t.givens["sets"][i])):
            e = st[j]
            if t.givens["situation"]["unknown"] in str(e.value):
                e = t.step("eq.put_value", [e, s["unknown"], c], f"put {c.value} for {t.givens['situation']['unknown']}")
            if not eq_holds(t, e).value:
                good = False
                break
        if good:
            keep.append(st)
    return ans(t, keep or [Ref("place:none", "none")], "the sets that hold")


@form("gain_loss_missing", "gain_loss_missing")
def _gain_loss_missing(t):
    up = column_add(t, t.g("start"), t.g("gain"), "the start", "the amount gained", read="the amount before the loss")
    return ans(t, [column_sub(t, up, t.g("end"), "the amount before the loss", "the end amount", read="the amount lost")])


def clue_tokens(c):
    return [int(x) if x.isdigit() else x for x in re.findall(r"[A-Z]|latest|\d+|[+−|=]", c)]


@form("timeline_from_clues", "timeline_from_clues", lambda g: {"known": g["known"], "clues": [clue_tokens(c) for c in g["clues"]]})
def _timeline_from_clues(t):
    """Each clue "X = Y ± n" worked once Y is known: a number, a year found, or the latest year (once every year that
    can be found without it is found); a clue "|X − Y| = n" is checked at the end."""
    years = {k: t.g("known")[k] for k in t.givens["known"]}
    todo = [i for i, c in enumerate(t.givens["clues"]) if c[0] != "|"]
    while todo:
        ready = [i for i in todo if t.givens["clues"][i][2] != "latest" and (isinstance(t.givens["clues"][i][2], int) or t.givens["clues"][i][2] in years)]
        i = ready[0] if ready else next(i for i in todo if t.givens["clues"][i][2] == "latest")
        tok, c = t.givens["clues"][i], t.g("clues")[i]
        if tok[2] == "latest":
            known = list(years.values())
            best, seen = known[0], []
            for y in known[1:]:
                r = compare(t, y, best, f"{y.value} against {best.value}")
                seen.append(r)
                if r.value == ">":
                    best = y
            base = t.step("sel.extreme", [best, *seen], f"the latest year: {best.value}") if seen else best
        else:
            base = years[tok[2]] if tok[2] in years else c[2]
        years[tok[0]] = (column_sub(t, base, c[4], "the year", "the difference", read=f"{tok[0]}'s year") if tok[3] == "−"
                         else column_add(t, base, c[4], "the year", "the difference", read=f"{tok[0]}'s year"))
        todo.remove(i)
    checks = []
    for i, tok in enumerate(t.givens["clues"]):
        if tok[0] == "|":
            a, b = years[tok[1]], years[tok[3]]
            r = compare(t, a, b, f"{a.value} against {b.value}")
            hi, lo = (a, b) if r.value == ">" else (b, a)
            d = sub_any(t, hi, lo, "the later year", "the earlier")
            checks.append(t.step("test.equal", [d, t.g("clues")[i][-1]], f"{d.value} years apart, as the clue says").ref)
    names = sorted(years)
    out = ans(t, [years[k] for k in names], "the year of each event, " + ", ".join(names))
    t.steps[-1]["after"] = checks
    return out


@form("common_multiple", "common_multiple")
def _common_multiple(t):
    a, b = t.g("a"), t.g("b")
    big, small = (a, b) if a.value > b.value else (b, a)
    m = big
    while not divides(t, m, small, f"{m.value}").value:
        m = add_any(t, m, big, "the last multiple", "the number")
    return ans(t, [m], "the first multiple of both")


@form("collections_total_vs", "collections_total_vs", lambda g: {"xs": [[c, amount(s)] for c, s in g["xs"]], "limit": amount(g["limit"])})
def _collections_total_vs(t):
    vals = [t.g("xs")[i][1] if t.givens["xs"][i][0] == 1 else times_amount(t, t.g("xs")[i][0], t.g("xs")[i][1]) for i in range(len(t.givens["xs"]))]
    rel = compare_amounts(t, add_amounts(t, vals), t.g("limit"))
    return ans(t, [t.step("test.rel_matches", [rel, Ref("place:above", "above")], "more than the limit?")])


@form("part_plus_less", "part_plus_less")
def _part_plus_less(t):
    b = sub_any(t, t.g("a"), t.g("d"), "the first amount", "how much less")
    return ans(t, [add_any(t, t.g("a"), b, "the first amount", "the second")])


@form("subset_sum_between", "subset_sum_between", lambda g: {k: ([parse_q(x) for x in v] if k == "xs" else parse_q(v)) for k, v in g.items()})
def _subset_sum_between(t):
    xs = [value_in(t, t.g("xs")[i], "m") for i in range(len(t.givens["xs"]))]
    lo, hi = value_in(t, t.g("lo"), "m"), value_in(t, t.g("hi"), "m")
    keep = []
    for k in range(1, len(xs) + 1):
        for c in itertools.combinations(range(len(xs)), k):
            s = xs[c[0]] if k == 1 else add_amounts(t, [xs[i] for i in c])
            r1 = compare(t, s, lo, f"{s.value:,} m against {lo.value:,} m")
            if r1.value != ">":
                continue
            r2 = compare(t, s, hi, f"{s.value:,} m against {hi.value:,} m")
            if r2.value == "<":
                keep.append([t.g("xs")[i] for i in c])
    out = []
    for sel in keep:
        out.append(t.step("ans.state", sel, "one selection") if len(sel) > 1 else sel[0])
    return ans(t, out, "the selections")


@form("containers_needed", "containers_needed")
def _containers_needed(t):
    n = multiply(t, t.g("a"), t.g("b"))
    q, r = divide(t, n, t.g("k"))
    return ans(t, [t.step("rem.groups_to_hold", [q, r], f"{q.value} full containers{' and one more for the ' + str(r.value) + ' left' if r.value else ''}")])


@form("measure_with_ruler", "measure_with_ruler", lambda g: {"length": amount(g["length"]), "unit": g["unit"], "marks": amount(g["marks"])})
def _measure_with_ruler(t):
    return ans(t, [t.step("ruler.read", [t.g("length"), t.g("marks")], "the mark at the object's end")])


@form("pattern_next_from_terms", "pattern_next_from_terms")
def _pattern_next_from_terms(t):
    ts = items(t, "terms")
    up = ts[1].value > ts[0].value
    diffs = [sub_any(t, b, a, "the term", "the one before") if up else sub_any(t, a, b, "the term before", "the term") for a, b in zip(ts, ts[1:])]
    for d in diffs[1:]:
        t.step("test.equal", [d, diffs[0]], f"each step {'adds' if up else 'takes away'} {diffs[0].value}")
    return ans(t, [add_any(t, ts[-1], diffs[0], "the last term", "the step") if up else sub_any(t, ts[-1], diffs[0], "the last term", "the step")])


@form("packages_for_rounded", "packages_for_rounded")
def _packages_for_rounded(t):
    lo, hi = round_range(t, t.g("size"), t.g("u"))
    q, r = divide(t, t.g("need"), lo, "the amount needed")
    return ans(t, [t.step("rem.groups_to_hold", [q, r], f"each package holds at least {lo.value}: {q.value} packages{' and one more' if r.value else ''}")])


@form("shape_cut_kind", "shape_cut_kind")
def _shape_cut_kind(t):
    """Each piece named by its sides and corners, the most exact name first: a triangle with a square corner is a
    right triangle."""
    from collected_shapes import is_kind
    ps = t.step("geo.cut", [t.g("shape")], "the pieces the cut makes")
    names, tests = [], []
    for i in range(len(ps.value)):
        for kind in ("right_triangle", "triangle", "square", "rectangle", "quadrilateral"):
            r = is_kind(t, ps[i], kind)
            if r.value:
                names.append(Ref(f"place:{kind}", kind))
                tests.append(r.ref)
                break
    out = ans(t, names, "the kind of each piece")
    t.steps[-1]["after"] = tests
    return out


@form("count_affordable", "count_affordable")
def _count_affordable(t):
    q, r = divide(t, t.g("money"), t.g("price"), "the money")
    return ans(t, [q], f"{q.value} items; {r.value} left over buys no more")


@form("full_groups_of_total", "full_groups_of_total", lambda g: {**g, **({"total": parse_expr(g["total"])} if "total" in g else {})})
def _full_groups_of_total(t):
    n = evaluate(t, t.g("total")) if "total" in t.givens else add_any(t, t.g("xs")[0], t.g("xs")[1], "one amount", "the other")
    q, r = divide(t, n, t.g("size"), "the total")
    return ans(t, [q], f"{q.value} full groups")


@form("odd_factor_count_upto", "odd_factor_count_upto")
def _odd_factor_count_upto(t):
    keep, n = [], Ref("place:1", 1)
    while True:
        fs, _ = factor_pairs(t, n)
        c = t.step("cnt.listed", fs, f"{n.value} has {len(fs)} factors")
        if not t.step("test.even", [chart(t, c, f"{c.value}")[0]], f"{len(fs)} is {'even' if len(fs) % 2 == 0 else 'odd'}").value:
            keep.append(n)
        if n.value == t.givens["n"]:
            break
        n = t.step("cnt.next", [n], f"the next number: {n.value + 1}")
    return ans(t, keep, "the numbers with an odd number of factors")


@form("numbers_meeting_among", "numbers_meeting_among")
def _numbers_meeting_among(t):
    keep = []
    for x in items(t, "xs"):
        ok = True
        if "multiple_of" in t.givens:
            ok = divides(t, x, t.g("multiple_of"), f"{x.value}").value
        if ok and "factor" in t.givens:
            ok = divides(t, x, t.g("factor"), f"{x.value}").value
        if ok and "not_factor_of" in t.givens:
            ok = not divides(t, t.g("not_factor_of"), x, f"{t.givens['not_factor_of']}").value
        if ok:
            keep.append(x)
    return ans(t, keep or [Ref("place:none", "none")], "the numbers meeting every condition")


@form("times_as_many_chain", "times_as_many_chain")
def _times_as_many_chain(t):
    b = multiply(t, t.g("k1"), t.g("a"), "how many times", "the first amount")
    return ans(t, [multiply(t, t.g("k2"), b, "how many times", "the second amount")])


@form("needs_regroup", "needs_regroup")
def _needs_regroup(t):
    A, B = chart(t, t.g("a"), "the first number"), chart(t, t.g("b"), "the number taken away")
    for k in range(len(B)):
        rel = t.step("cmp.digits", [A[k], B[k]], f"place {k}: {A[k].value} against {B[k].value}")
        r = t.step("test.rel_matches", [rel, Ref("place:less", "less")], "too few to take away?")
        if r.value:
            return ans(t, [r])
    return ans(t, [r])


@form("signs_to_make", "signs_to_make", lambda g: {"xs": [amount(x) for x in g["xs"]], "target": amount(g["target"])})
def _signs_to_make(t):
    from fractions import Fraction
    xs = items(t, "xs")
    val = lambda v: Fraction(v) if isinstance(v, int) else Fraction(v[0], v[1]) if len(v) == 2 else v[0] + Fraction(v[1], v[2])
    target = val(t.givens["target"])
    for signs in itertools.product("+−", repeat=len(xs) - 1):
        tot = val(xs[0].value)
        for s, x in zip(signs, xs[1:]):
            tot = tot + val(x.value) if s == "+" else tot - val(x.value)
        if tot == target:
            break
    sg = t.step("sel.signs", xs, "try these signs", result=list(signs))
    e = t.step("eq.with_signs", [*xs, sg], "the numbers with the signs between them")
    ok = equal_test(t, compare_amounts(t, evaluate(t, e), t.g("target")), "the value against the target")
    r = ans(t, [sg])
    t.steps[-1]["after"] = [ok.ref.partition("#")[0]] if t.steps[-1]["rule"] == "ans.state" else []
    return r


@form("off_by", "off_by", lambda g: {"x": amount(g["x"]), "d": amount(g["d"])})
def _off_by(t):
    return ans(t, [sub_amounts(t, t.g("x"), t.g("d")), add_amounts(t, [t.g("x"), t.g("d")])], "less and more")


@form("figure_parts_among", "figure_parts_among")
def _figure_parts_among(t):
    keep = [c for c in items(t, "candidates") if t.step("geo.has_part", [t.g("figure"), c], f"is {' '.join(c.value[1:])} part of the figure?").value]
    return ans(t, keep, "the parts the figure is made of")


@form("budget_left", "budget_left")
def _budget_left(t):
    cost = multiply(t, t.g("count"), t.g("price"))
    rel = compare(t, t.g("budget"), cost, f"{t.givens['budget']:,} against {cost.value:,}")
    if rel.value == "<":
        return ans(t, [t.step("test.rel_matches", [rel, Ref("place:at_least", "at_least")], "the budget is short"), sub_any(t, cost, t.g("budget"), "the cost", "the budget")])
    return ans(t, [t.step("test.rel_matches", [rel, Ref("place:at_least", "at_least")], "the budget covers it"), sub_any(t, t.g("budget"), cost, "the budget", "the cost")])


@form("most_factors_upto", "most_factors_upto")
def _most_factors_upto(t):
    best, keep, n = None, [], Ref("place:1", 1)
    while True:
        fs, _ = factor_pairs(t, n)
        c = t.step("cnt.listed", fs, f"{n.value} has {len(fs)} factors")
        if best is None:
            best, keep = c, [n]
        else:
            r = compare(t, c, best, f"{c.value} factors against {best.value}")
            if r.value == ">":
                best, keep = c, [n]
            elif r.value == "=":
                keep.append(n)
        if n.value == t.givens["n"]:
            break
        n = t.step("cnt.next", [n], f"the next number: {n.value + 1}")
    return ans(t, keep, f"the numbers with {best.value} factors")


@form("comparison_totals_more", "comparison_totals_more")
def _comparison_totals_more(t):
    a, k = items(t, "amounts"), items(t, "times")
    other = [multiply(t, ki, ai, "how many times", "the amount") for ai, ki in zip(a, k)]
    mine = add_any(t, a[0], a[1], "one amount", "the other")
    theirs = add_any(t, other[0], other[1], "one amount", "the other")
    return ans(t, [sub_any(t, theirs, mine, "the other group's total", "the first group's")])
