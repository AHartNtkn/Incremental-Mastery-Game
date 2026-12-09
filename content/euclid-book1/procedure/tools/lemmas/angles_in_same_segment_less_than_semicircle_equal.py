"""Lemma (III.21, for a segment less than a semicircle): in a circle the angles in the same segment are equal.
Proved by Book I: each angle, doubled, makes four right angles with the angle at the centre on the same base
(lem:angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles); take the angle at the centre away from
both, and halve."""


def angles_in_same_segment_less_than_semicircle_equal(t, k, O, W, X, Y, V1, V2, ons=None, reason=None):
    """V1, V2 on the circle k (centre O, drawn through W), on the same side of XY, on its lesser arc. Returns the
    step concluding the angle X V1 Y equals the angle X V2 Y."""
    On, Xn, Yn, V1n, V2n = (x.value["pt"] for x in (O, X, Y, V1, V2))
    with t.use("lem:angles_in_same_segment_less_than_semicircle_equal",
               reason or f"the angles {Xn}{V1n}{Yn} and {Xn}{V2n}{Yn} are in the same segment, less than a semicircle: they are equal",
               inputs=[k, O, W, X, Y, V1, V2] + ons_of(ons)):
        f1 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, k, O, W, V1, X, Y, ons)
        f2 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, k, O, W, V2, X, Y, ons)
        e = t.step("ax.trans", [f1, f2],
                   f"both make four right angles: the angle {Xn}{On}{Yn} with twice the angle {Xn}{V1n}{Yn} equals the angle {Xn}{On}{Yn} with twice the angle {Xn}{V2n}{Yn}")
        e = t.step("ax.cancel", [e], f"take the angle {Xn}{On}{Yn} from both: twice the angle {Xn}{V1n}{Yn} equals twice the angle {Xn}{V2n}{Yn}")
        return t.step("ax.halves", [e], f"halves of equals are equal: the angle {Xn}{V1n}{Yn} equals the angle {Xn}{V2n}{Yn}")
