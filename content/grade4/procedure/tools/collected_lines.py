"""Grade 4's collected forms on number lines and shaded models.

A number line is prepared as [marks, [[mark, label], ...]] (a third entry, the mark a point is at, where it has one),
its marks counted from the left end from 0; a line given by its ends and its number of equal parts is the same, its
ends labelled. A label is an amount (a decimal stays as written). What one gap between marks is worth is the
difference of the first two labels, shared among the gaps between them; the number at a mark is the first label
and that many gaps.
"""
from teacher import Ref, ans, multiply, quotient, divide, divides, of_parts, compare, read_dec, make_wholes, P
from collected import (form, amount, Amt, same_size, as_parts, write_amount, add_amounts, sub_amounts, compare_amounts,
                       times_amount, fsay, items)
from collected_measure import as_amount


def _label(v):
    s = str(v).replace(",", "")
    return s if "." in s else amount(s)


def prep_line(L):
    if "parts" in L:
        out = [L["parts"] + 1, [[0, _label(L["from"])], [L["parts"], _label(L["to"])]]]
    else:
        out = [L["ticks"], sorted([[int(k), _label(v)] for k, v in L["labels"].items()])]
    if "point" in L:
        out.append(L["point"])
    return out


def lines(*keys):
    return lambda g: {k: (prep_line(v) if k in keys else _label(v) if k in ("x", "b") else v) for k, v in g.items()}


class Line:
    """A number line on the page: its first two labels, and what one gap is worth."""

    def __init__(self, t, L):
        self.t, self.L = t, L
        (self.i, self.a), (self.j, self.b) = L[1][0], L[1][1]
        self.a, self.b = as_amount(t, self.a), as_amount(t, self.b)
        n = t.step("line.gaps", [self.i, self.j], f"{self.j.value - self.i.value} gaps from the mark labelled {fsay(self.a)} to the one labelled {fsay(self.b)}")
        diff = self.b if self.a.value == 0 else sub_amounts(t, self.b, self.a)
        self.gap = share(t, diff, n)

    def at(self, k):
        """The number at mark k (a Ref to the mark's index, or a mark counted by a step)."""
        t = self.t
        if k.value == self.i.value:
            return self.a
        if k.value == self.j.value:
            return self.b
        steps = k if self.i.value == 0 else t.step("line.gaps", [self.i, k], f"{k.value - self.i.value} gaps from the first labelled mark")
        far = times_amount(t, steps, self.gap) if steps.value != 1 else self.gap
        far = tidy(t, far)
        return far if self.a.value == 0 else add_amounts(t, [self.a, far])

    def find(self, x):
        """The mark x is at, or the two marks it is between: how many gaps x is past the first label."""
        t = self.t
        x = as_amount(t, x)
        past = x if self.a.value == 0 else sub_amounts(t, x, self.a)
        if isinstance(self.gap.value, int) and isinstance(past.value, int):
            if past.value % self.gap.value:
                q, r = divide(t, past, self.gap, "how far past the first label")
                return q, True
            return quotient(t, past, self.gap, "how far past the first label"), False
        p, g = same_size(t, [Amt.of(past), Amt.of(self.gap)])
        D = p.d or g.d
        pn, gn = as_parts(t, p, D), as_parts(t, g, D)
        if pn.value % gn.value:
            q, r = divide(t, pn, gn, "the parts past the first label")
            return q, True
        return quotient(t, pn, gn, "the parts past the first label"), False


def tidy(t, x):
    """A fraction whose parts make whole numbers, written as wholes."""
    v = x.value
    if isinstance(v, list) and len(v) == 2 and v[0] % v[1] == 0:
        w, _ = make_wholes(t, x[0], x[1])
        return w
    return x


def share(t, diff, n):
    """What each of n equal gaps is worth when together they make `diff`."""
    if isinstance(diff.value, int):
        if diff.value % n.value == 0:
            return quotient(t, diff, n, "the whole stretch")
        return of_parts(t, diff, n, f"{diff.value} cut into {n.value} equal parts: each is {diff.value}/{n.value}")
    a = Amt.of(diff)
    p = as_parts(t, a, a.d)
    if p.value % n.value == 0:
        return of_parts(t, quotient(t, p, n, "the parts"), a.d, f"{p.value}/{a.d.value} in {n.value} equal gaps: each is {p.value // n.value}/{a.d.value}")
    D = multiply(t, a.d, n, "the denominator", "the gaps")
    return of_parts(t, p, D, f"cut each 1/{a.d.value} into {n.value}: {p.value}/{a.d.value} in {n.value} gaps is {p.value}/{D.value} each")


def point(t, L):
    return Line(t, L).at(L[2])


def written(t, x, like):
    """A number at a mark written as the labels are: in decimals where they are."""
    if isinstance(like, str) and isinstance(x.value, list) and len(x.value) == 2 and x.value[1] in (10, 100):
        return t.step("dec.write", [x[0], x[1]], f"{x.value[0]}/{x.value[1]} as a decimal")
    return x


@form("nl_read", "line_value", lines("line"))
def _nl_read(t):
    L = t.g("line")
    return ans(t, [written(t, point(t, L), t.givens["line"][1][1][1])])


@form("nl_locate", "line_mark", lines("line"))
def _nl_locate(t):
    k, between = Line(t, t.g("line")).find(t.g("x"))
    if between:
        return ans(t, [k, t.step("cnt.next", [k], f"so it lies between mark {k.value} and mark {k.value + 1}")], "between these marks")
    return ans(t, [k])


@form("nl_vs_benchmark", "line_vs_b", lines("line"))
def _nl_vs_benchmark(t):
    L, b = t.g("line"), as_amount(t, t.g("b"))
    if "between" not in t.givens:
        return ans(t, [compare_amounts(t, point(t, L), b)])
    ln = Line(t, L)
    lo, hi = ln.at(t.g("between")[0]), ln.at(t.g("between")[1])
    r = compare_amounts(t, b, lo)
    if r.value in ("<", "="):
        return ans(t, [t.step("rel.flip", [r], "the point is past the lower mark, so it is greater")])
    r = compare_amounts(t, b, hi)
    if r.value in (">", "="):
        return ans(t, [t.step("rel.flip", [r], "the point is before the upper mark, so it is less")])
    raise ValueError("the benchmark lies between the marks")


@form("nl_names", "line_names", lines("line"))
def _nl_names(t):
    from collected import scaled
    v = point(t, t.g("line"))
    if isinstance(v.value, int):
        raise ValueError("a whole number at the point")
    return ans(t, [v, scaled(t, v, 1)], "two names for the point")


@form("nl_distance_to", "line_distance", lines("line"))
def _nl_distance_to(t):
    v, b = point(t, t.g("line")), as_amount(t, t.g("b"))
    r = compare_amounts(t, v, b)
    return ans(t, [sub_amounts(t, v, b) if r.value == ">" else sub_amounts(t, b, v)])


@form("nl_jump_size", "line_jump", lines("line"))
def _nl_jump_size(t):
    ln = Line(t, t.g("line"))
    a, b = t.g("jump")[0], t.g("jump")[1]
    r = compare(t, b, a, "which way the jump goes", "where it lands", "where it starts")
    lo, hi = (a, b) if r.value == ">" else (b, a)
    n = t.step("line.gaps", [lo, hi], f"{hi.value - lo.value} gaps")
    size = ln.gap if n.value == 1 else times_amount(t, n, ln.gap)
    return ans(t, [size, r], "how far, and which way")


@form("nl_label_ticks", "line_labels", lines("line"))
def _nl_label_ticks(t):
    L = t.g("line")
    ln = Line(t, L)
    return ans(t, [ln.at(Ref(f"place:{k}", k)) for k in range(L.value[0])], "the number at each mark")


@form("nl_between_marks", "line_between", lines("line"))
def _nl_between_marks(t):
    ln = Line(t, t.g("line"))
    near = t.g("nearer")
    v = ln.at(near)
    # a tenth of a gap, twice, from the nearer mark
    g = ln.gap
    if isinstance(g.value, int):
        tenth = quotient(t, g, Ref("place:10", 10), "one gap")
        step2 = multiply(t, tenth, Ref("place:2", 2), "a tenth of a gap", "two of them")
    else:
        a = Amt.of(g)
        D = multiply(t, a.d, Ref("place:10", 10), "the denominator", "ten")
        step2 = of_parts(t, multiply(t, a.n, Ref("place:2", 2), "the parts", "two"), D)
    up = near.value == t.givens["between"][0]
    x = add_amounts(t, [v, step2]) if up else sub_amounts(t, v, step2)
    return ans(t, [written(t, x, t.givens["line"][1][1][1])])


@form("nl_choose_line", "line_for_unit", lambda g: {**g, "x": amount(g["x"])})
def _nl_choose_line(t):
    d = t.g("x")[1]
    for i in range(len(t.givens["lines"])):
        n = t.g("lines")[i]
        ok = divides(t, d, n, "the denominator")
        if ok.value:
            return ans(t, [n], "this line's parts can each be cut equally into the new parts")
    raise ValueError("no line fits")


# ---------------------------------------------------------------- shaded models
def read_model(t, m):
    """The fraction a shaded model shows: tenths or hundredths read off the grid, other parts counted."""
    if m.value["parts"] in (10, 100):
        return t.step("dec.read_model", [m], f"{m.value['shaded']} of the {m.value['parts']} squares in each whole are shaded")
    d = t.step("cnt.parts", [m], "count the equal parts in one whole")
    n = t.step("cnt.shaded", [m], "count the shaded parts")
    return of_parts(t, n, d)


@form("frac_model_read", "model_value")
def _frac_model_read(t):
    return ans(t, [read_model(t, t.g("model"))])


@form("model_decimal", "model_value")
def _model_decimal(t):
    f = read_model(t, t.g("model"))
    return ans(t, [t.step("dec.write", [f[0], f[1]], f"{f.value[0]}/{f.value[1]} as a decimal")])


@form("frac_model_names", "model_names")
def _frac_model_names(t):
    from collected import scaled
    f = read_model(t, t.g("model"))
    return ans(t, [f, scaled(t, f, 1)], "two fractions the model shows")


def draw(t, n, d):
    if n.value <= d.value:
        return t.step("draw.frac_model", [n, d], f"cut a whole into {d.value} equal parts and shade {n.value}")
    q, r = make_wholes(t, n, d)
    w = q if r.value == 0 else t.step("cnt.next", [q], f"{q.value} wholes and some parts: {q.value + 1} wholes")
    return t.step("draw.frac_model", [n, d, w], f"cut {w.value} wholes into {d.value} equal parts each and shade {n.value}")


@form("frac_model_make", "model_of")
def _frac_model_make(t):
    return ans(t, [draw(t, t.g("n"), t.g("d"))])


@form("dec_model_make", "model_of_dec", lambda g: {"x": str(g["x"])})
def _dec_model_make(t):
    n, d = read_dec(t, t.g("x"))
    if d.value == 10:
        import catalog
        n = catalog.tenths_as_hundredths(t, n, d, Ref("place:100", 100))
        d = Ref("place:100", 100)
    return ans(t, [draw(t, n, d)])


@form("models_sum", "models_total")
def _models_sum(t):
    return ans(t, [add_amounts(t, [read_model(t, m) for m in items(t, "models")])])


@form("equiv_model_among", "models_equal_to", lambda g: {"x": amount(g["x"]), "models": list(g["models"].values()) if isinstance(g["models"], dict) else g["models"]})
def _equiv_model_among(t):
    x = t.g("x")
    keep = []
    for i, m in enumerate(items(t, "models")):
        f = read_model(t, m)
        r = compare_amounts(t, f, x)
        if t.step("test.rel_equal", [r], f"model {i + 1}: {fsay(f)} {r.value} {fsay(x)}").value:
            keep.append(Ref(f"place:{i}", i))
    return ans(t, keep, "the models that show it, counted from the first as 0")


@form("model_equiv_among", "fracs_equal_to_model", lambda g: {"model": g["model"], "xs": [amount(x) for x in g["xs"]]})
def _model_equiv_among(t):
    f = read_model(t, t.g("model"))
    keep = []
    for x in items(t, "xs"):
        r = compare_amounts(t, x, f)
        if t.step("test.rel_equal", [r], f"{fsay(x)} {r.value} {fsay(f)}").value:
            keep.append(x)
    return ans(t, keep, "the fractions equal to the model")


def _groups_prep(g):
    from collected import parse_expr
    return {"k": g["k"], "x": amount(g["x"])} if "k" in g else {"expr": parse_expr(g["expr"])}


@form("times_model_make", "groups_model_of", _groups_prep)
def _times_model_make(t):
    k, x = (t.g("k"), t.g("x")) if "k" in t.givens else (t.g("expr")[1], t.g("expr")[2])
    return ans(t, [t.step("draw.groups", [k, x], f"draw {k.value} equal groups, each {fsay(x)}")])


@form("times_model_read", "groups_model_value", lambda g: {"model": [{"groups": g["model"]["groups"]}, amount(g["model"]["each"])]})
def _times_model_read(t):
    m = t.g("model")
    k = t.step("cnt.groups", [m[0]], "count the equal groups")
    return ans(t, [times_amount(t, k, m[1])])
