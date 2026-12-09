"""Grade 4's collected forms on area and perimeter: rectangles, squares, polygons with side lengths, area models,
and shapes whose unlabelled sides follow from stated facts (a line of symmetry, parallel sides, congruent parts)."""
import catalog
from teacher import Ref, ans, multiply, quotient, divide, add_any, add_many, sub_any, combine, compare, P
from collected import (none_kept, form, says, amount, items, add_amounts, sub_amounts, compare_amounts, times_amount, write_amount, fsay,
                       parse_expr, evaluate, Amt)
from collected_measure import parse_q, value_in, unit_ref

PERIM = catalog.PERIM


def area(t, l, w, what="the rectangle"):
    """A rectangle's area: its length times its width."""
    f = t.step("geo.area_factors", [l, w], f"the area of {what} is its length times its width")
    return multiply(t, f[0], f[1], "the length", "the width")


def perimeter(t, l, w, what="the rectangle"):
    """A rectangle's perimeter: its four sides are two lengths and two widths; by one of the taught methods."""
    m = t.pick(f"perimeter/{l.ref}", PERIM, "the perimeter")
    sides = t.step("geo.rect_sides_from", [l, w], f"{what} has two sides of {fsay(l)} and two of {fsay(w)}")
    t.step(catalog.PERIM_METH[m], [sides], m, (PERIM, "each works: the four sides are two lengths and two widths"), result=m)
    xs = [sides[k] for k in range(4)]
    if all(isinstance(x.value, int) for x in xs):
        return catalog.perim_by(t, xs, m)
    if m == PERIM[0]:
        return add_amounts(t, xs)
    if m == PERIM[2]:
        return add_amounts(t, [add_amounts(t, [xs[0], xs[0]]), add_amounts(t, [xs[1], xs[1]])])
    half = add_amounts(t, [xs[0], xs[1]])
    return add_amounts(t, [half, half])


def half_of(t, x, what):
    """x ÷ 2, as a whole number or a mixed number."""
    two = Ref("place:2", 2)
    if isinstance(x.value, int):
        if x.value % 2 == 0:
            return quotient(t, x, two, what)
        q, r = divide(t, x, two, what)
        return write_amount(t, q, r, two)
    a = Amt.of(x)
    from collected import as_parts, of_parts
    n = as_parts(t, a, a.d)
    if n.value % 2 == 0:
        return of_parts(t, quotient(t, n, two, "the parts"), a.d)
    return of_parts(t, n, multiply(t, a.d, two, "the denominator", "two"), f"half of {n.value}/{a.d.value} is {n.value}/{2 * a.d.value}")


# ---------------------------------------------------------------- rectangles and squares
@form("rect_area_lw", "rect_area_lw", lambda g: {k: parse_q(v) if isinstance(v, str) else v for k, v in g.items()})
def _rect_area_lw(t):
    from collected_measure import units_in, common_unit
    if units_in(t.givens["l"]) + units_in(t.givens["w"]):
        u = common_unit(t, ("l", "w"))
        return ans(t, [area(t, value_in(t, t.g("l"), u), value_in(t, t.g("w"), u))])
    return ans(t, [area(t, t.g("l"), t.g("w"))])


@form("rect_area", "rect_area_rc")
def _rect_area(t):
    return ans(t, [multiply(t, t.g("r"), t.g("c"), "the rows", "the squares in each row")])


@form("square_area", "square_area")
def _square_area(t):
    return ans(t, [multiply(t, t.g("s"), t.g("s"), "the side", "the side")])


@form("rect_perimeter", "rect_perimeter")
def _rect_perimeter(t):
    return ans(t, [perimeter(t, t.g("l"), t.g("w"))])


@form("perimeters_compare", "perimeters_compare")
def _perimeters_compare(t):
    a = perimeter(t, t.g("r1")[0], t.g("r1")[1], "the first rectangle")
    b = perimeter(t, t.g("r2")[0], t.g("r2")[1], "the second rectangle")
    return ans(t, [compare(t, a, b, "compare the perimeters")])


@form("rect_side_from_area", "rect_side_from_area")
def _rect_side_from_area(t):
    A = t.g("area" if "area" in t.givens else "A")
    return ans(t, [quotient(t, A, t.g("side"), "the area")])


@form("square_side_from_perimeter", "square_side_from_perimeter", says(shape="square"))
def _square_side_from_perimeter(t):
    P_ = t.g("P" if "P" in t.givens else "p")
    four = t.step("geo.side_count", [t.g("shape")], "a square has 4 equal sides")
    if P_.value % 4:
        q, r = divide(t, P_, four, "the perimeter")
        return ans(t, [write_amount(t, q, r, four)])
    return ans(t, [quotient(t, P_, four, "the perimeter")])


@form("rect_side_from_perimeter", "rect_side_from_perimeter", lambda g: {"P": parse_q(g["P"]) if isinstance(g["P"], str) else g["P"], "l": parse_q(g["l"]) if isinstance(g["l"], str) else g["l"]})
def _rect_side_from_perimeter(t):
    P_, l = t.g("P"), t.g("l")
    if isinstance(P_.value, list) and P_.value[:1] == ["qty"]:
        P_, l = P_[1], l[1]
    two_l = add_amounts(t, [l, l])
    rest = sub_amounts(t, P_, two_l)
    return ans(t, [half_of(t, rest, "the two widths")])


@form("rect_sides_for_perimeter", "rect_sides_for_perimeter")
def _rect_sides_for_perimeter(t):
    half = half_of(t, t.g("P"), "the perimeter")
    if not t.givens["whole"]:
        return ans(t, [half], "any length and width that add to this")
    out = []
    w = Ref("place:1", 1)
    while w.value * 2 <= half.value:
        out += [sub_any(t, half, w, "a length and a width", "the width"), w]
        w = t.step("cnt.next", [w], f"the next width: {w.value + 1}")
    return ans(t, out, "each length with its width")


@form("rect_same_perimeter_less_area", "rect_same_perimeter_less_area")
def _rect_same_perimeter_less_area(t):
    r1, r2 = t.g("r1"), t.g("r2")
    half = add_any(t, r1[0], r1[1], "the length", "the width")
    target = area(t, r2[0], r2[1])
    w = Ref("place:1", 1)
    while True:
        l = sub_any(t, half, w, "a length and a width", "the width")
        a = area(t, l, w)
        if compare(t, a, target, "is its area less?").value == "<":
            return ans(t, [l, w], "a length and width with that perimeter and less area")
        w = t.step("cnt.next", [w], f"try a width of {w.value + 1}")


@form("rect_from_area_and_difference", "rect_from_area_and_difference")
def _rect_from_area_and_difference(t):
    A, d = t.g("A"), t.g("d")
    w = Ref("place:10", 10)
    while True:
        l = add_any(t, w, d, "the width", "how much longer")
        a = area(t, l, w)
        r = compare(t, a, A, "against the area")
        if r.value == "=":
            return ans(t, [l, w, perimeter(t, l, w)], "the length, the width and the perimeter")
        nxt = w.value + 10 if r.value == "<" and (w.value + 10) * (w.value + 10 + d.value) <= A.value else w.value + 1
        if r.value == ">":
            raise ValueError("overshot")
        w = t.step("cnt.next", [w], f"too small: try {w.value + 1}") if nxt == w.value + 1 else multiply(t, Ref(f"place:{nxt // 10}", nxt // 10), Ref("place:10", 10), "tens", "ten")


@form("rects_same_area_other_perimeter_among", "rects_same_area_other_perimeter", lambda g: {"r": g["r"], "rects": [[k, v] for k, v in g["rects"].items()]})
def _rects_same_area_other_perimeter_among(t):
    r = t.g("r")
    A = area(t, r[0], r[1])
    P0 = perimeter(t, r[0], r[1])
    keep = []
    for x in items(t, "rects"):
        a = area(t, x[1][0], x[1][1])
        if t.step("test.equal", [a, A], f"rectangle {x.value[0]}: area {a.value}").value:
            p = perimeter(t, x[1][0], x[1][1], f"rectangle {x.value[0]}")
            if not t.step("test.equal", [p, P0], f"perimeter {p.value}").value:
                keep.append(x[0])
    return ans(t, keep or none_kept(), "the rectangles with that area and another perimeter")


@form("rect_from_product", "rect_from_product")
def _rect_from_product(t):
    return ans(t, [t.step("draw.rect", [t.g("a"), t.g("b")], f"a rectangle {t.givens['a']} squares by {t.givens['b']}")])


@form("perimeter_of_kind", "perimeter_of_kind")
def _perimeter_of_kind(t):
    S = t.step("geo.equal_sides_of", [t.g("shape"), t.g("side")], f"a {t.givens['shape']} has four sides of {t.givens['side']}")
    return ans(t, [add_many(t, [S[k] for k in range(4)], "the four sides")])


# ---------------------------------------------------------------- polygons with their sides
@form("polygon_perimeter_sides", "polygon_perimeter_sides", lambda g: {"sides": [amount(x) for x in g["sides"]], "unit": g["unit"]})
def _polygon_perimeter_sides(t):
    return ans(t, [add_amounts(t, items(t, "sides"))])


def sides_in(t, unit):
    return [value_in(t, t.g("sides")[i], unit) for i in range(len(t.givens["sides"]))]


@form("polygon_perimeter", "polygon_perimeter_units", lambda g: {"sides": [parse_q(x) for x in g["sides"]], "unit": g["unit"]})
def _polygon_perimeter(t):
    return ans(t, [add_amounts(t, sides_in(t, t.g("unit")))])


@form("rectilinear_area", "rectilinear_area", lambda g: {"sides": [parse_q(x) for x in g["sides"]], "unit": g["unit"]})
def _rectilinear_area(t):
    s = sides_in(t, unit_ref(t, t.givens["unit"].rstrip("²")))
    # cut along the inner corner into two rectangles: the first side by the second, the fifth by the fourth
    a = multiply(t, s[0], s[1], "the first rectangle's length", "its width")
    b = multiply(t, s[4], s[3], "the second rectangle's length", "its width")
    return ans(t, [add_any(t, a, b, "the first rectangle", "the second")])


# ---------------------------------------------------------------- area models
def model_side(t, side):
    """A side of an area model: one number, or split into parts (their sum is the side)."""
    if isinstance(side.value, int):
        return side, [side]
    parts = [side[i] for i in range(len(side.value))]
    return combine(t, parts), parts


@form("area_model_read", "area_model_read")
def _area_model_read(t):
    a, ap = model_side(t, t.g("side"))
    b, bp = model_side(t, t.g("parts"))
    partial = [multiply(t, x, y, "one side's part", "the other's") for x in ap for y in bp]
    return ans(t, [a, b, add_many(t, partial, "the parts' areas")], "the product it shows, and its value")


@form("area_model_parts", "area_model_parts", lambda g: {**g, "n": parse_expr(g["n"]) if isinstance(g["n"], str) else g["n"]})
def _area_model_parts(t):
    """The missing side parts (the number's expanded form, or a part's area divided by the side) and the missing
    areas (side part times side part); the product is the parts' areas added."""
    from teacher import expanded
    side, parts, areas = t.g("side"), t.g("parts"), t.g("areas")
    sp = [side] if isinstance(side.value, int) else [side[i] for i in range(len(side.value))]
    terms = None
    P_ = []
    for j, v in enumerate(parts.value):
        if v is not None:
            P_.append(parts[j])
            continue
        known_area = next((areas[j] if len(sp) == 1 else areas[i][j] for i in range(len(sp))
                           if (areas.value[j] if len(sp) == 1 else areas.value[i][j]) is not None), None)
        if known_area is not None:
            P_.append(quotient(t, known_area, sp[0] if len(sp) == 1 else sp[next(i for i in range(len(sp)) if areas.value[i][j] is not None)], "the part's area"))
        else:
            if terms is None:
                terms = sorted((v for k, d, v in expanded(t, t.g("n"))), key=lambda r: -r.value)
            P_.append(terms[j])
    A = []
    for i, s_ in enumerate(sp):
        for j, p_ in enumerate(P_):
            v = areas.value[j] if len(sp) == 1 else areas.value[i][j]
            A.append((areas[j] if len(sp) == 1 else areas[i][j]) if v is not None else multiply(t, s_, p_, "the side part", "the other side part"))
    return ans(t, [*P_, *A, add_many(t, A, "the parts' areas")], "the parts, the areas and the product")


@form("area_from_attributes", "area_from_attributes", lambda g: {"shape": g["shape"], "figure": sides_prep(g["figure"]), "unit": g["unit"]})
def _area_from_attributes(t):
    lab = t.givens["figure"]["side_labels"]
    have = [i for i, v in enumerate(lab) if v is not None]
    n = len(lab)
    tests = []
    for a in range(len(have)):
        for b in range(a + 1, len(have)):
            adj = t.step("geo.adjacent", [Ref(f"place:{have[a]}", have[a]), Ref(f"place:{have[b]}", have[b]), Ref(f"place:{n}", n)], f"do sides {have[a] + 1} and {have[b] + 1} meet at a corner?")
            tests.append(adj)
            if adj.value:
                L = t.g("figure")["side_labels"]
                return ans(t, [area(t, L[have[a]], L[have[b]])])
    return ans(t, [t.step("ans.cannot", tests, "no two labelled sides meet at a corner: the length and the width are not both known")])


@form("symmetric_outline_enough", "symmetric_outline_enough", lambda g: {"half": sides_prep(g["half"]), "unit": g["unit"], "have": parse_q(g["have"])})
def _symmetric_outline_enough(t):
    h = t.g("half")
    L = h["side_labels"]
    half = add_amounts(t, [L[i] for i in range(len(h.value["side_labels"])) if h.value["side_labels"][i] is not None])
    whole = add_amounts(t, [half, half])
    r = compare_amounts(t, t.g("have")[1], whole)
    return ans(t, [t.step("test.at_least", [r], f"{fsay(t.g('have')[1])} against {fsay(whole)} needed")])


@form("perimeter_expr_match", "perimeter_expr_match", lambda g: {"shapes": [[k, sides_prep(v)] for k, v in g["shapes"].items()], "exprs": g["exprs"]})
def _perimeter_expr_match(t):
    out = []
    shapes = items(t, "shapes")
    lens = {}
    for s in shapes:
        got, _, _ = side_lengths(t, s[1])
        lens[s.value[0]] = got
    for e in items(t, "exprs"):
        for s in shapes:
            got = lens[s.value[0]]
            if any(x is None for x in got):
                continue
            if t.step("geo.lengths_match", [e, *got], f"does {e.value} name shape {s.value[0]}'s sides?").value:
                out += [e, s[0]]
                break
    return ans(t, out, "each expression with its shape")


# ---------------------------------------------------------------- shapes with labelled sides and stated facts
def sides_prep(f):
    """A drawn shape with its labels as one list, side by side (None: unlabelled; "?": the side asked for)."""
    import productions as PR
    S = PR._all_sides(f)
    labels = [None] * len(S)
    if "polygons" in f:
        polys = f["polygons"]
        for k, ls in f.get("labels", {}).items():
            off = sum(len(p) for p in polys[:int(k)])
            for i, v in ls.items():
                labels[off + int(i)] = amount(v) if v != "?" else "?"
    for key in ("labels", "half_labels"):
        if "polygons" not in f:
            for i, v in f.get(key, {}).items():
                labels[int(i)] = amount(v) if v != "?" else "?"
    out = {k: v for k, v in f.items() if k not in ("labels", "half_labels")}
    out["side_labels"] = labels
    if "polygons" in f:
        out["pieces"] = [{"polygon": poly} for poly in f["polygons"]]
    if "line" in f:
        out["lines"] = [f["line"]]
    return out


def is_kind_poly(t, sh, k):
    from collected_shapes import is_kind
    return is_kind(t, sh["pieces"][k], "rectangle").value


def side_lengths(t, sh):
    """Each side's length: its label, or a labelled side's that a stated fact makes equal to it. Returns the
    lengths (None where nothing settles one), the facts' pairs, and the steps and givens that state them."""
    f = sh.value
    pairs, srcs = [], []

    def found(r):
        srcs.append(r)
        return r.value
    for i in range(len(f.get("lines", []))):
        pairs += found(t.step("geo.mirror_sides", [sh, sh["lines"][i]], "fold on the line of symmetry: the sides that land on each other are equal"))
    if f.get("symmetry_lines") and not f.get("lines"):
        L = t.step("geo.stated_symmetry", [sh, sh["symmetry_lines"]], f"where its {f['symmetry_lines']} line{'s' if f['symmetry_lines'] > 1 else ''} of symmetry lie")
        for i in range(len(L.value)):
            pairs += found(t.step("geo.mirror_sides", [sh, L[i]], "the sides that land on each other are equal"))
    if f.get("parallel_pairs") == 2 and len(f.get("polygon", [])) == 4:
        pairs += found(t.step("geo.opposite_equal", [sh], "two pairs of parallel sides: opposite sides are equal"))
    if f.get("equal"):
        pairs += found(sh["equal"])
    if "congruent" in f:
        pairs += found(t.step("geo.congruent_sides", [sh], "the congruent shapes' matching sides are equal"))
    for k, poly in enumerate(f.get("polygons", [])):
        # a piece that is a rectangle (four square corners) has its opposite sides equal
        if len(poly) == 4 and is_kind_poly(t, sh, k):
            pairs += found(t.step("geo.opposite_equal", [sh, Ref(f"place:{k}", k)], f"piece {k + 1} is a rectangle: its opposite sides are equal"))
    n = len(f["side_labels"])
    got = [sh["side_labels"][i] if f["side_labels"][i] not in (None, "?") else None for i in range(n)]
    changed = True
    while changed:
        changed = False
        for i, j in pairs:
            for a, b in ((i, j), (j, i)):
                if got[a] is not None and got[b] is None:
                    got[b] = t.step("copy", [got[a]], f"side {b + 1} equals side {a + 1}: {fsay(got[a])}")
                    changed = True
    return got, pairs, srcs


@form("perimeter_from_attributes", "perimeter_from_attributes", lambda g: {"shape": sides_prep(g["shape"]), **({"unit": g["unit"]} if "unit" in g else {})})
def _perimeter_from_attributes(t):
    sh = t.g("shape")
    got, _, srcs = side_lengths(t, sh)
    use = t.step("geo.outline", [sh], "the sides on the outside").value if "polygons" in sh.value else range(len(got))
    gap = next((i for i in use if got[i] is None), None)
    if gap is not None:
        return ans(t, [t.step("geo.length_unknown", [sh["side_labels"], Ref(f"place:{gap}", gap), *srcs],
                              f"side {gap + 1} has no length, and no side it equals has one: the perimeter cannot be found")])
    return ans(t, [add_amounts(t, [got[i] for i in use])])


@form("side_from_perimeter_attributes", "side_from_perimeter_attributes", lambda g: {"P": g["P"], "shape": sides_prep(g["shape"])})
def _side_from_perimeter_attributes(t):
    sh = t.g("shape")
    got, pairs, _ = side_lengths(t, sh)
    unknown = [i for i, x in enumerate(got) if x is None]
    known = [x for x in got if x is not None]
    rest = sub_amounts(t, t.g("P"), add_amounts(t, known)) if known else t.g("P")
    k = len(unknown)
    each = rest if k == 1 else None
    if k > 1:
        kk = Ref(f"place:{k}", k)
        each = quotient(t, rest, kk, "the unknown sides together") if isinstance(rest.value, int) and rest.value % k == 0 else None
        if each is None:
            q, r = divide(t, rest, kk, "the unknown sides together")
            each = write_amount(t, q, r, kk)
    asked = [i for i, v in enumerate(sh.value["side_labels"]) if v == "?"]
    return ans(t, [got[i] if got[i] is not None else each for i in asked], "the sides asked for")
