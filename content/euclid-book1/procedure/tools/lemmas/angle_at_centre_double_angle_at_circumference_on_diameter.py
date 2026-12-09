"""Lemma (III.20, Euclid's case where the centre is on one arm of the angle at the circumference): in a circle the
angle at the centre is double the angle at the circumference on the same base. Proved by Book I: the triangle with
two radii for sides is isosceles (I.5), and the angle at the centre is its exterior angle (I.32)."""


def angle_at_centre_double_angle_at_circumference_on_diameter(t, k, O, W, V, X, Y, ons=None, reason=None):
    """The circle k with centre O drawn through W; V, X, Y on it (ons: name -> the step or datum saying a point is
    on it, where it was not marked or taken on it), VX a diameter (V, O, X in one straight line, known to the
    figure). Returns the step concluding the angle XOY at the centre is twice the angle XVY."""
    On, Wn, Vn, Xn, Yn = (x.value["pt"] for x in (O, W, V, X, Y))
    with t.use("lem:angle_at_centre_double_angle_at_circumference_on_diameter",
               reason or f"{Vn}{Xn} is a diameter: the angle {Xn}{On}{Yn} at the centre is double the angle {Xn}{Vn}{Yn} at the circumference",
               inputs=[k, O, W, V, X, Y] + ons_of(ons)):
        for a, b in ((O, Y), (V, Y)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        rV, rY = radius_to(t, k, O, W, V, ons), radius_to(t, k, O, W, Y, ons)
        if rV is None:
            e = rY
        elif rY is None:
            e = rV
        else:
            e = t.step("ax.trans", [rV, rY], f"{On}{Vn} and {On}{Yn} both equal the radius {On}{Wn}: they are equal")
        b = t.step("I.5", [e], f"{On}{Vn} equals {On}{Yn}, so the angles {On}{Vn}{Yn} and {On}{Yn}{Vn} at the base are equal")
        x = t.step("I.32.ext", [Y, V, O, X],
                   f"{Vn}{On} of the triangle {Yn}{Vn}{On} is produced to {Xn}: the exterior angle {Yn}{On}{Xn} equals the angles {On}{Vn}{Yn}, {On}{Yn}{Vn} together")
        x = t.step("ax.subst", [x, b], f"and those are equal: the angle {Xn}{On}{Yn} is twice the angle {On}{Vn}{Yn}",
                   out=ang(On, Yn, Vn))
        s = t.step("fig.same_angle", [X, V, Y, O], f"{On} is on {Vn}{Xn}, so the angle {On}{Vn}{Yn} is the angle {Xn}{Vn}{Yn}")
        x = t.step("ax.subst", [x, s], f"put the angle {Xn}{Vn}{Yn} for the angle {On}{Vn}{Yn}", out=ang(On, Vn, Yn))
        return t.step("ax.subst", [x, s], f"and again: the angle {Xn}{On}{Yn} is twice the angle {Xn}{Vn}{Yn}", out=ang(On, Vn, Yn))
