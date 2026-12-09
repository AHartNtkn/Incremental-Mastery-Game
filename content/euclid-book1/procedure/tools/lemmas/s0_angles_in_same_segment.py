"""Lemma (III.21, for a segment greater than a semicircle): in a circle the angles in the same
segment are equal. Proved from
lem:angle_at_centre_double_angle_at_circumference: each is half the angle at the centre on
the same base (halves of equals)."""


def s0_angles_in_same_segment(t, k, O, W, X, Y, V1, V2, ons=None, reason=None):
    """V1, V2 on the circle k (centre O, drawn through W), on the same side of XY, on its greater arc.
    Returns the step concluding the angle X V1 Y equals the angle X V2 Y."""
    On, Xn, Yn, V1n, V2n = (x.value["pt"] for x in (O, X, Y, V1, V2))
    with t.use("lem:angles_in_same_segment_equal",
               reason or f"the angles {Xn}{V1n}{Yn} and {Xn}{V2n}{Yn} are in the same segment: they are equal"):
        e1 = s0_angle_at_centre_double(t, k, O, W, V1, X, Y, ons)
        e2 = s0_angle_at_centre_double(t, k, O, W, V2, X, Y, ons)
        e = t.step("ax.trans", [e1, e2], f"both doubles equal the angle {Xn}{On}{Yn}: twice the angle {Xn}{V1n}{Yn} equals twice the angle {Xn}{V2n}{Yn}")
        return t.step("ax.halves", [e], f"halves of equals are equal: the angle {Xn}{V1n}{Yn} equals the angle {Xn}{V2n}{Yn}")
