"""Grade 4's collected forms on measurement data and line plots, and on what an equation says about times as many."""
from fractions import Fraction

from teacher import Ref, ans, sub_any
from collected import form, amount, items, add_amounts, sub_amounts, compare_amounts, times_amount, greatest, least, fsay
from collected_fracs import equal_test, dec_or_amount


def _val(v):
    if isinstance(v, int):
        return Fraction(v)
    if isinstance(v, str):
        return Fraction(v)
    return Fraction(v[0], v[1]) if len(v) == 2 else v[0] + Fraction(v[1], v[2])


def data_prep(g):
    """Measurements as amounts (a decimal stays as written); a line plot as its marks, [[value, count], ...] in order
    along the line."""
    out = dict(g)
    if "data" in g and isinstance(g["data"], dict):
        out["data"] = sorted([[dec_or_amount(k), c] for k, c in g["data"].items()], key=lambda e: _val(e[0]))
    elif "data" in g:
        out["data"] = [dec_or_amount(x) for x in g["data"]]
    if "plot" in g:
        out["plot"] = sorted([[amount(k), c] for k, c in g["plot"].items()], key=lambda e: _val(e[0]))
    for k in ("v", "r"):
        if k in g:
            out[k] = amount(g[k])
    if "table" in g:
        out["table"] = [[k, amount(v)] for k, v in g["table"].items()]
    return out


def cmp(t):
    return lambda a, b: compare_amounts(t, a, b)


def ends(t):
    """The least and greatest measurement: read off the plot's ends, or found by comparing in turn."""
    if "plot" in t.givens:
        e = t.step("plot.ends", [t.g("plot")], "the marks furthest left and right")
        return e[0], e[1]
    xs = items(t, "data")
    return least(t, xs, cmp(t), fsay), greatest(t, xs, cmp(t), fsay)


def make_plot(t, xs):
    p = None
    for x in xs:
        p = t.step("plot.mark", [x] if p is None else [p, x], f"an X above {fsay(x)}")
    return p


@form("data_range", "data_range", data_prep)
def _data_range(t):
    lo, hi = ends(t)
    return ans(t, [sub_amounts(t, hi, lo)])


@form("data_min_max", "data_min_max", data_prep)
def _data_min_max(t):
    xs = items(t, "data")
    pick = least if t.givens["which"] == "least" else greatest
    return ans(t, [pick(t, xs, cmp(t), fsay)])


@form("line_plot_make", "line_plot_make", data_prep)
def _line_plot_make(t):
    if isinstance(t.givens["data"][0], list) and len(t.givens["data"][0]) == 2 and isinstance(t.givens["data"][0][0], list):
        # a table of how many of each: each row's marks in turn
        p = None
        for i in range(len(t.givens["data"])):
            row = t.g("data")[i]
            for _ in range(row.value[1]):
                p = t.step("plot.mark", [row[0]] if p is None else [p, row[0]], f"an X above {fsay(row[0])}")
        return ans(t, [p])
    return ans(t, [make_plot(t, items(t, "data"))])


@form("data_mode", "data_mode", data_prep)
def _data_mode(t):
    p = make_plot(t, items(t, "data"))
    return ans(t, [t.step("plot.tallest", [p], "the tallest stack of X's")])


def plot_rows(t):
    return [t.g("plot")[i] for i in range(len(t.givens["plot"]))]


def row_total(t, row):
    return row[0] if row.value[1] == 1 else times_amount(t, row[1], row[0])


@form("data_total", "data_total", data_prep)
def _data_total(t):
    return ans(t, [add_amounts(t, [row_total(t, r) for r in plot_rows(t)])])


@form("data_sum_at", "data_sum_at", data_prep)
def _data_sum_at(t):
    v = _val(t.givens["v"])
    row = next(r for r in plot_rows(t) if _val(r.value[0]) == v)
    return ans(t, [row_total(t, row)])


@form("data_count_at", "data_count_at", data_prep)
def _data_count_at(t):
    hits = [x for x in items(t, "data") if equal_test(t, compare_amounts(t, x, t.g("v")), f"{fsay(x)} against {fsay(t.g('v'))}").value]
    return ans(t, [t.step("cnt.listed", hits, f"{len(hits)} of them")] if hits else [Ref("place:0", 0)])


@form("data_sum_greatest", "data_sum_greatest", data_prep)
def _data_sum_greatest(t):
    left, parts = t.g("k"), []
    for row in reversed(plot_rows(t)):
        if row.value[1] >= left.value:
            parts.append(row[0] if left.value == 1 else times_amount(t, left, row[0]))
            break
        parts.append(row_total(t, row))
        left = sub_any(t, left, row[1], "the measurements still to take", "those above this value")
    return ans(t, [add_amounts(t, parts) if len(parts) > 1 else parts[0]])


@form("data_precision", "data_precision", data_prep)
def _data_precision(t):
    return ans(t, [t.step("data.unit", [t.g("data")], "the smallest parts the measurements are written in")])


@form("data_trim_range", "data_trim_range", data_prep)
def _data_trim_range(t):
    xs = items(t, "data")
    hi = greatest(t, xs, cmp(t), fsay)
    lo = sub_amounts(t, hi, t.g("r"))
    out, kept = [], []
    for x in xs:
        rel = compare_amounts(t, x, lo)
        (out if rel.value == "<" else kept).append(x)
    n = t.step("cnt.listed", kept, f"{len(kept)} measurements stay")
    if n.value < t.givens["k"]:
        raise ValueError("too few left")
    return ans(t, out, f"remove the measurements below {fsay(lo)}")


@form("line_plot_missing", "line_plot_missing", data_prep)
def _line_plot_missing(t):
    """Each table entry in turn takes a mark above its value, if one is left; those with none are left out."""
    used = {}
    out = []
    for i in range(len(t.givens["table"])):
        e = t.g("table")[i]
        match = None
        for r in plot_rows(t):
            if equal_test(t, compare_amounts(t, e[1], r[0]), f"{fsay(e[1])} against the marks at {fsay(r[0])}").value:
                match = r
                break
        if match is not None and used.get(match.ref, 0) < match.value[1]:
            used[match.ref] = used.get(match.ref, 0) + 1
            continue
        out.append(e[0])
    return ans(t, out, "the entries with no mark left for them")


@form("equation_shows_times", "equation_shows_times")
def _equation_shows_times(t):
    p = t.step("eq.as_product", [t.g("eq")], "the equation as a product of two factors")
    r = t.step("test.equal", [p[1], t.g("k")], f"is {p.value[0]:,} {t.givens['k']} times {p.value[2]:,}?")
    if r.value:
        return ans(t, [r])
    return ans(t, [t.step("test.equal", [p[2], t.g("k")], f"is {p.value[0]:,} {t.givens['k']} times {p.value[1]:,}?")])
