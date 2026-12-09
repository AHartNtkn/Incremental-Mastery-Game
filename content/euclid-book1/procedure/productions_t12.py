# Primitive steps added for the Book I solving job, tag t12 (exec'd in productions.py's namespace).
#
# def.polar: the definition of the polar of a point with respect to a circle. Poles and polars are not Euclid's;
# the item's statement names the polar, so the notion enters by its definition (DOMAIN.md, "The trace test") and
# every property the solution needs is proved from Book I. The definition used is the one by inverse points (as
# def.coaxal reads inverse points): the polar of a point K, with respect to a circle with centre O, is the
# straight line drawn at right angles to OK through the point Q of OK, on the same side of O as K, for which the
# rectangle contained by OK, OQ equals the square on the radius.
#
# rec.line_circle: whether a given straight line, drawn as far as need be, cuts a drawn circle or falls wholly
# without it. Where a straight line not yet drawn far enough falls against a circle is not shown by the figure
# until it is drawn, as with rec.meets, so it is a reading of its own; it reads the gap between the line's
# distance from the centre and the radius, which the margin keeps from the boundary (the line touching).
#
# post.1.two_lines: two straight lines cannot enclose a space (the uniqueness Postulate 1 assumes), where both
# straight lines are proved ones sharing two points; post.1.on_line is the same principle where one of the two is a
# straight line the trace knows (given or constructed), and a proved straight line is known only to the step that
# cites it (note 61 F2), so two proved ones need this step.


def _def_polar(v):
    """The polar of K with respect to the circle (centre O, drawn through A). Inputs: the circle, O, A, K, Q, N,
    the fact that the rectangle contained by OK, OQ equals the square on OA, and the fact that the angle OQN
    (or KQN) is a right angle. Q is read on the straight line OK, on the ray from O through K. Result:
    ["polar", the circle, "K", "QN"]: the straight line QN is the polar of K."""
    o, c, p, k, q, n, f1, f2 = v
    cn = _circle_of(o, c, p)
    O, A, K, Q, N = c["pt"], p["pt"], k["pt"], q["pt"], n["pt"]
    assert len({O, K, Q, N}) == 4, "the points are not four"
    f1, f2 = one_fact(f1), one_fact(f2)
    assert f1 is not None and f1 == eq([rect(O, K, O, Q)], [sq(O, A)]), \
        "not the rectangle contained by OK, OQ equal to the square on the radius"
    assert f2 is not None and f2 in (eq([ang(O, Q, N)], ["R"]), eq([ang(K, Q, N)], ["R"])), \
        "not the angle at Q between QN and OK a right angle"
    assert collinear(xy(c), xy(k), xy(q), ask=2) and on_ray(xy(q), xy(c), xy(k)), \
        "Q is not on the ray from the centre through K"
    return ["polar", cn, K, Q + N]


reg("def.polar", "infer", arity=8, run=_held("def.polar", _def_polar))
PRODUCTIONS["def.polar"].update(ports=[[OB + ":circle"] + _P5 + ["fact:=:Sr", "fact:=:a"]],
                                concludes=frozenset({"polar"}))


def _line_circle(v):
    """Whether the straight line BD, drawn as far as need be, cuts the circle (centre O, drawn through A) or
    falls wholly without it. Inputs: the circle, O, A, B, D; result "cuts" or "without". The boundary between
    the two is the line touching the circle; the reading is the gap between the line's distance from the centre
    and the radius, held to the margin."""
    o, c, p, b, d = v
    cn = _circle_of(o, c, p)
    C, B, D = xy(c), xy(b), xy(d)
    assert dist(B, D) > EPS, "not a straight line"
    u = sub(D, B)
    h = abs(cross(u, sub(C, B))) / math.hypot(*u)
    r = dist(C, xy(p))
    _read("a straight line against a circle", _gap_deg(abs(h - r)), (C, B, D))
    assert abs(h - r) > EPS, "the line touches the circle: an exact relation, read only from a datum"
    return "cuts" if h < r else "without"


reg("rec.line_circle", "recognize", arity=5, run=_line_circle)
PRODUCTIONS["rec.line_circle"]["ports"] = [[OB + ":circle"] + _P4]

_t12_circle_numeric = circle_numeric


def circle_numeric(f, m):
    if f[0] == "polar":
        cn, K, (Q, N) = f[1], f[2], f[3]
        O = m[cn[0]]
        r2 = dist(O, m[cn[1]]) ** 2
        u, w = sub(m[K], O), sub(m[Q], O)
        z = sub(m[N], m[Q])
        return (abs(cross(u, w)) < 1e-6 and dot(u, w) > 0 and abs(dist(O, m[K]) * dist(O, m[Q]) - r2) < 1e-6 * max(1.0, r2)
                and abs(dot(u, z)) < 1e-6 * max(1.0, math.hypot(*u) * math.hypot(*z)))
    return _t12_circle_numeric(f, m)


CIRCLE_KINDS = CIRCLE_KINDS + ("polar",)


def _two_lines(v):
    """Two straight lines cannot enclose a space (the uniqueness Postulate 1 assumes; post.1.on_line and
    post.1.one_line are the same principle where the second line is one the trace knows): two straight lines
    proved to pass through the same two points are one straight line, so any three of their points lie on one
    straight line. Inputs: the fact that three points lie on one straight line, the fact that three points lie on
    one straight line, the two facts sharing two points, then three of their points. Result: the straight line of
    the three, in the order they lie."""
    f1, f2 = one_fact(v[0]), one_fact(v[1])
    assert f1 is not None and f2 is not None and f1[0] == "line" and f2[0] == "line", "not two straight lines"
    assert len(set(f1[1])) == 3 and len(set(f2[1])) == 3, "not three points on each straight line"
    shared = set(f1[1]) & set(f2[1])
    assert len(shared) == 2, "the two straight lines do not share two points"
    ps = v[2:5]
    assert all(is_point(p) for p in ps)
    A, B, C = names(ps)
    assert len({A, B, C}) == 3 and {A, B, C} <= set(f1[1]) | set(f2[1]), "not three points of the two lines"
    assert {A, B, C} != set(f1[1]) and {A, B, C} != set(f2[1]), "a straight line given already"
    return norm(["line", order_on_line([A, B, C], coords(ps))])


reg("post.1.two_lines", "infer", arity=5, run=_held("post.1.two_lines", _two_lines))
PRODUCTIONS["post.1.two_lines"].update(ports=[["fact:line", "fact:line"] + _P3], concludes=frozenset({"line"}))
