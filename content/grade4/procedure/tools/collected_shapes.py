"""Grade 4's collected forms on drawn shapes: kinds, attributes, sides that are parallel or perpendicular, lines
of symmetry, and drawing shapes. What a learner sees in a drawing (an angle against a square corner, sides that
look parallel or equal, a fold that puts a figure on itself) is a step of its own (productions `geo.*`)."""
from teacher import Ref, ans, P
from collected import form, items

ATTR = {"sides": "sides", "right": "right_angles", "acute": "acute_angles", "obtuse": "obtuse_angles",
        "parallel": "parallel_pairs", "equal": None}


def named(g, key="shapes"):
    """Shapes keyed by name, as [[name, shape], ...] (a list keeps them in the order drawn)."""
    v = g[key]
    return [[k, x] for k, x in v.items()] if isinstance(v, dict) else [[i, x] for i, x in enumerate(v)]


def corners_of_kind(t, sh, kind):
    hits = []
    for i in range(len(sh.value["polygon"])):
        k = t.step("ang.kind_seen", [sh, Ref(f"place:{i}", i)], f"corner {i + 1} against a square corner")
        if t.step("test.same", [k, Ref(f"place:{kind}", kind)], f"it is {k.value}").value:
            hits.append(k)
    return t.step("cnt.listed", hits, f"{len(hits)} {kind} corners") if hits else Ref("place:0", 0)


def attribute(t, sh, a):
    """One attribute of a drawn shape, as a learner finds it."""
    if a in ("sides",):
        return t.step("cnt.corners", [sh], "count the sides")
    if a in ("right", "acute", "obtuse"):
        return corners_of_kind(t, sh, a)
    if a == "equal":
        return t.step("geo.equal_sides", [sh], "do all the sides look the same length?")
    if a == "parallel":
        return t.step("geo.parallel_pairs", [sh], "the pairs of sides that look parallel")
    raise KeyError(a)


def is_kind(t, sh, kind):
    """Whether a drawn shape is of a named kind: its defining attributes, in turn, until one fails."""
    vals = []
    for a, pred in P.KIND_DEF[kind]:
        vals.append(attribute(t, sh, a))
        if not pred(vals[-1].value):
            break
    return t.step("geo.is_kind", [Ref(f"place:{kind}", kind), *vals], f"is it a {kind.replace('_', ' ')}?")


def seen_attr(t, sh, a):
    """An attribute count named as the conditions name them."""
    if a == "sides":
        return attribute(t, sh, "sides")
    if a.endswith("_angles"):
        return corners_of_kind(t, sh, a[:-7])
    if a == "parallel_pairs":
        return t.step("geo.parallel_pairs", [sh], "the pairs of sides that look parallel")
    if a == "perpendicular_pairs":
        return t.step("geo.perpendicular_pairs", [sh], "the pairs of sides that meet in a square corner")
    if a == "symmetry_lines":
        L = t.step("geo.symmetry_lines", [sh], "the lines the shape folds onto itself along")
        return L if L.value == "many" else (t.step("cnt.listed", [L[i] for i in range(len(L.value))], f"{len(L.value)} lines") if L.value else Ref("place:0", 0))
    raise KeyError(a)


# ---------------------------------------------------------------- kinds
@form("shape_is", "shape_is")
def _shape_is(t):
    return ans(t, [is_kind(t, t.g("shape"), t.givens["of"])])


@form("shapes_of_kind", "shapes_of_kind", lambda g: {"shapes": named(g), "of": g["of"]})
def _shapes_of_kind(t):
    keep = [s[0] for s in items(t, "shapes") if is_kind(t, s[1], t.givens["of"]).value]
    return ans(t, keep or [Ref("place:none", "none")], "the shapes of that kind")


@form("shapes_with_attributes", "shapes_with_attributes", lambda g: {"shapes": named(g), "of": [[k, v] for k, v in g["of"].items()]})
def _shapes_with_attributes(t):
    keep = []
    for s in items(t, "shapes"):
        ok = True
        for c in items(t, "of"):
            a = c.value[0]
            if a != "symmetry_lines" and "polygon" not in s.value[1]:
                ok = False
                break
            x = seen_attr(t, s[1], a)
            if not t.step("test.meets", [x, c[1]], f"{x.value} {a.replace('_', ' ')}: does it meet the condition?").value:
                ok = False
                break
        if ok:
            keep.append(s[0])
    return ans(t, keep or [Ref("place:none", "none")], "the shapes that meet it")


@form("shape_meeting_angle_counts", "shape_meeting_angle_counts", lambda g: {"shapes": named(g), "counts": [[k, v] for k, v in g.items() if k != "shapes"]})
def _shape_meeting_angle_counts(t):
    keep = []
    for s in items(t, "shapes"):
        if all(t.step("test.meets", [corners_of_kind(t, s[1], c.value[0]), c[1]], f"{c.value[0]} corners").value for c in items(t, "counts")):
            keep.append(s[0])
    return ans(t, keep or [Ref("place:none", "none")], "the shapes with those counts")


@form("has_perpendicular", "has_perpendicular")
def _has_perpendicular(t):
    n = t.step("geo.perpendicular_pairs", [t.g("shape")], "the pairs of sides that meet in a square corner")
    return ans(t, [t.step("test.positive", [n], f"{n.value} such pairs")])


@form("has_parallel", "has_parallel")
def _has_parallel(t):
    n = t.step("geo.parallel_pairs", [t.g("shape")], "the pairs of sides that look parallel")
    return ans(t, [t.step("test.positive", [n], f"{n.value} such pairs")])


@form("count_right_angles", "count_right_angles", lambda g: {"shape": {"polygon": g["shape"]}})
def _count_right_angles(t):
    return ans(t, [corners_of_kind(t, t.g("shape"), "right")])


@form("polygon_angle_classify", "polygon_angle_classify")
def _polygon_angle_classify(t):
    sh = t.g("shape")
    return ans(t, [t.step("ang.kind_seen", [sh, sh["marked"]], "the marked corner against a square corner")])


@form("triangle_kind_by_angles", "triangle_kind_by_angles")
def _triangle_kind_by_angles(t):
    ks = [t.step("ang.kind", [a], f"{a.value}°") for a in items(t, "angles")]
    return ans(t, [t.step("geo.triangle_kind", ks, "a right angle makes it right, an obtuse one obtuse, otherwise acute")])


@form("shape_angle_classify", "shape_angle_classify")
def _shape_angle_classify(t):
    return ans(t, [t.step("geo.angle_of_kind", [t.g("shape")], f"the angles of a {t.givens['shape'].replace('_', ' ')}")])


@form("shape_kind_from_attributes", "shape_kind_from_attributes")
def _shape_kind_from_attributes(t):
    keep = [k for k in items(t, "kinds") if t.step("geo.can_have", [k, t.g("attributes")], f"can a {k.value} have these?").value]
    return ans(t, keep or [Ref("place:none", "none")], "the kinds that can have them")


@form("shape_possible", "shape_possible")
def _shape_possible(t):
    return ans(t, [t.step("geo.can_have", [t.g("shape"), t.g("condition")], f"can a {t.givens['shape']} have this?")])


# ---------------------------------------------------------------- sides and lines
def side(poly, i):
    return [poly[i], poly[(i + 1) % len(poly)]]


def lines_prep(g):
    pts = g["figure"]["points"]
    return {"figure": g["figure"], "lines": [[pts[n[0]], pts[n[1]]] for n in g["lines"]], "names": g["lines"]}


@form("lines_relation", "lines_relation", lines_prep)
def _lines_relation(t):
    L = t.g("lines")
    return ans(t, [t.step("geo.relation", [L[0], L[1]], "how the two sit: parallel, perpendicular or neither")])


@form("sides_parallel", "sides_parallel", lambda g: {"sides": [side(g["shape"]["polygon"], i) for i in g["pair"]], "shape": g["shape"], "pair": g["pair"]})
def _sides_parallel(t):
    S = t.g("sides")
    r = t.step("geo.relation", [S[0], S[1]], "how the two sides sit")
    return ans(t, [t.step("test.same", [r, Ref("place:parallel", "parallel")], f"they are {r.value}")])


@form("side_pair_describe", "side_pair_describe", lambda g: {"shape": g["shape"], "sides": [[g["shape"]["points"][a], g["shape"]["points"][b]] for a, b in
                                                                                          zip(g["shape"]["polygon_names"], g["shape"]["polygon_names"][1:] + g["shape"]["polygon_names"][0])],
                                                                "names": [a + b for a, b in zip(g["shape"]["polygon_names"], g["shape"]["polygon_names"][1:] + g["shape"]["polygon_names"][0])]})
def _side_pair_describe(t):
    S, N = t.g("sides"), t.g("names")
    r = t.step("geo.relation", [S[0], S[2]], "how two opposite sides sit")
    return ans(t, [N[0], N[2], r], "a pair of sides and how they sit")


# ---------------------------------------------------------------- symmetry
@form("symmetry_lines", "symmetry_lines")
def _symmetry_lines(t):
    L = t.step("geo.symmetry_lines", [t.g("figure")], "fold the figure: the lines it folds onto itself along")
    return ans(t, [L] if L.value else [Ref("place:none", "none")], "its lines of symmetry")


@form("symmetry_lines_of_kind", "symmetry_lines_of_kind")
def _symmetry_lines_of_kind(t):
    return ans(t, [t.step("geo.symmetry_of_kind", [t.g("shape")], f"a {t.givens['shape']} folds onto itself along these lines")])


@form("symmetry_line_test", "symmetry_line_test")
def _symmetry_line_test(t):
    return ans(t, [t.step("geo.folds_on", [t.g("figure"), t.g("line")], "fold along the line: does it land on itself?")])


@form("symmetry_lines_among", "symmetry_lines_among", lambda g: {"figures": named(g, "figures")})
def _symmetry_lines_among(t):
    keep = []
    for f in items(t, "figures"):
        fig = f[1]
        if t.step("geo.folds_on", [fig, fig["line"]], f"fold figure {f.value[0]} on its line").value:
            keep.append(f[0])
    return ans(t, keep or [Ref("place:none", "none")], "the figures whose line is a line of symmetry")


@form("complete_symmetric", "complete_symmetric")
def _complete_symmetric(t):
    h = t.g("half")
    m = t.step("draw.reflect", [h["polygon"], h["line"]], "draw each corner's mirror image across the line")
    return ans(t, [h["polygon"], m], "the half and its mirror image")


@form("complete_to_symmetry", "complete_to_symmetry")
def _complete_to_symmetry(t):
    return ans(t, [t.step("draw.complete_symmetry", [t.g("segments"), t.g("k")], f"add to the drawing so it has exactly {t.givens['k']} lines of symmetry")])


# ---------------------------------------------------------------- drawing
@form("draw_shape", "draw_shape")
def _draw_shape(t):
    return ans(t, [t.step("draw.shape_of_kind", [t.g("shape")], f"draw a {t.givens['shape']} on the grid")])


@form("draw_shape_with_attributes", "draw_shape_with_attributes")
def _draw_shape_with_attributes(t):
    return ans(t, [t.step("draw.shape_with", [t.g("shape")], "draw a shape with these attributes on the grid")])


@form("draw_perpendicular", "draw_perpendicular")
def _draw_perpendicular(t):
    return ans(t, [t.step("draw.perpendicular", [t.g("line")], "draw a line through the point at a square corner to the line")])
