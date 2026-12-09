# Primitive steps added for the Book I solving job, tag s9 (exec'd in productions.py's namespace).
#
# def.coaxal: the definition of a circle of the coaxal system whose limiting points are given. Coaxal systems
# are not Euclid's; the item's statement names one, so the notion enters by its definition (DOMAIN.md, "The
# trace test") and every property the solution needs is proved from Book I. The definition used is the one by
# inverse points: the limiting points of a coaxal system are inverse points with respect to every circle of
# the system, and the circles of the system are exactly the circles with respect to which they are inverse.
# Two points are inverse with respect to a circle when they lie on one straight line with its centre, on the
# same side of it, and the rectangle contained by their distances from the centre equals the square on the
# radius.


def _def_coaxal(v):
    """A circle of the coaxal system whose limiting points are A and B: A and B are inverse with respect to it.
    Inputs: the circle, its centre O, the point P it was drawn through, A, B, and the fact that the rectangle
    contained by OA, OB equals the square on OP. A and B are read on one straight line with O, on one ray
    from it. Result: ["coaxal", the circle, "AB"]."""
    o, c, p, a, b, f = v
    cn = _circle_of(o, c, p)
    f = one_fact(f)
    O, A, B = c["pt"], a["pt"], b["pt"]
    assert f is not None and f == eq([rect(O, A, O, B)], [sq(O, p["pt"])]), \
        "not the rectangle contained by the distances of A, B from the centre equal to the square on the radius"
    assert collinear(xy(c), xy(a), xy(b), ask=2) and on_ray(xy(b), xy(c), xy(a)), \
        "A and B are not on one ray from the centre"
    return ["coaxal", cn, "".join(sorted(A + B))]


reg("def.coaxal", "infer", arity=6, run=_def_coaxal)

_s9_circle_numeric = circle_numeric


def circle_numeric(f, m):
    if f[0] == "coaxal":
        cn, (A, B) = f[1], f[2]
        O = m[cn[0]]
        r2 = dist(O, m[cn[1]]) ** 2
        return (abs(cross(sub(m[A], O), sub(m[B], O))) < 1e-6 and dot(sub(m[A], O), sub(m[B], O)) > 0
                and abs(dist(O, m[A]) * dist(O, m[B]) - r2) < 1e-6 * max(1.0, r2))
    return _s9_circle_numeric(f, m)


CIRCLE_KINDS = CIRCLE_KINDS + ("coaxal",)
