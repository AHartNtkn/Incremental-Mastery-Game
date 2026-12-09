# Primitive steps added for the Book I solving job, tag t10 (exec'd in productions.py's namespace).
#
# def.inverse_figure: the definition of the figure into which a figure is inverted. Inversion is not
# Euclid's; the item's statement names it, so the notion enters by its definition (DOMAIN.md, "The trace
# test") and every property the solution needs is proved from Book I. The definitions used:
#   - inverse points. Two points X, Y are inverse with respect to the point O and the square on the straight
#     line OK when they lie on one ray from O and the rectangle contained by OX, OY equals the square on OK.
#     The fact ["inverse", "OK", "XY"] (the two points' letters in order) states it.
#   - the inverse figure. The figure into which a figure is inverted (with respect to O and the square on OK)
#     is the figure the inverses of its points make up: the inverse of each of its points is on it, and each
#     of its points is the inverse of some point of the first figure. The fact
#     ["inverse_figure", "OK", c1, c2] states that the circle c2 is the figure into which the circle c1 is
#     inverted.
# The production reads the second definition, as Def. 15 is read (def.circle): its two clauses, one each way.


def _inverse_at(o, k, y):
    """The place of the inverse of the place y with respect to o and the square on ok: on the ray from o
    through y, at the distance whose rectangle with oy is the square on ok."""
    d2 = dist(o, y) ** 2
    s = dist(o, k) ** 2 / d2
    return (o[0] + s * (y[0] - o[0]), o[1] + s * (y[1] - o[1]))


def _def_inverse_figure(v, r):
    """The figure into which a circle is inverted. Two readings, one per clause of the definition:
    - the inverse of each point of the first figure is on the inverse figure. Inputs: the fact
      ["inverse_figure", "OK", c1, c2], a point X on c1 (by a step or a datum), a point Y, the fact that X and Y
      are inverse with respect to O and the square on OK, and the fact that puts X on c1 if any. Result:
      ["on", Y, c2].
    - each point of the inverse figure is the inverse of a point of the first figure. Inputs: the fact
      ["inverse_figure", "OK", c1, c2], the points O and K, a point Y on c2 (by a step or a datum, Y not O:
      every point of the inverse figure is an inverse point, so lies on a ray from O, never at O), and the fact
      that puts Y on c2 if any. Result: that point of c1, named by the step, with the facts that it is on c1,
      that it and Y are inverse, and that it lies on one straight line with O and Y (the ray from O through
      Y)."""
    f = one_fact(v[0])
    assert f is not None and f[0] == "inverse_figure", "not a figure inverted into another"
    ok, c1, c2 = f[1], f[2], f[3]
    if is_point(r):
        o, k, y = v[1:4]
        assert (o["pt"], k["pt"]) == (ok[0], ok[1]), "not the point and the square of the inversion"
        _on_all([y], c2, v[4:])
        Y, X = y["pt"], r["pt"]
        assert Y != ok[0] and dist(xy(o), xy(y)) > EPS, "the point of inversion is no point's inverse"
        at = _inverse_at(xy(o), xy(k), xy(y))
        if dist(at, xy(r)) >= 1e-6:
            return False
        m = {ok[0]: xy(o), X: xy(r), Y: xy(y)}
        want = [["on", X, c1], ["inverse", ok, "".join(sorted(X + Y))], ["line", order_on_line([ok[0], X, Y], m)]]
        return sorted(map(str, r.get("facts", []))) == sorted(map(str, want))
    x, y, g = v[1:4]
    _on_all([x], c1, v[4:])
    h = one_fact(g)
    X, Y = x["pt"], y["pt"]
    assert h == ["inverse", ok, "".join(sorted(X + Y))], "not X and Y inverse with respect to this point and square"
    return r == ["on", Y, c2]


reg("def.inverse_figure", "infer", arity=None, check=_def_inverse_figure)

_t10_circle_numeric = circle_numeric


def circle_numeric(f, m):
    if f[0] == "inverse":
        (O, K), (X, Y) = f[1], f[2]
        return abs(dist(m[O], m[X]) * dist(m[O], m[Y]) - dist(m[O], m[K]) ** 2) < 1e-6 and \
            abs(cross(sub(m[X], m[O]), sub(m[Y], m[O]))) < 1e-6 and dot(sub(m[X], m[O]), sub(m[Y], m[O])) > 0
    if f[0] == "inverse_figure":
        (O, K), c1, c2 = f[1], f[2], f[3]
        c, r = m[c1[0]], dist(m[c1[0]], m[c1[1]])
        ok = True
        for i in range(5):
            a = 2 * math.pi * i / 5 + 0.3
            p = (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
            q = _inverse_at(m[O], m[K], p)
            ok = ok and abs(dist(m[c2[0]], q) - dist(m[c2[0]], m[c2[1]])) < 1e-6
        return ok
    return _t10_circle_numeric(f, m)


CIRCLE_KINDS = CIRCLE_KINDS + ("inverse", "inverse_figure")
