"""Lemma (III.26-III.29 in one circle, for angles at the circumference on the lesser arcs): equal angles in
segments less than semicircles stand on equal chords. Proved by Book I: each angle at the centre, with twice the
angle at the circumference, makes four right angles
(lem:angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles), so the angles at the centre are equal
(equals taken from equals), and the radii to the ends of the chords are equal, so the chords are (I.4)."""


def equal_angles_in_segments_less_than_semicircles_stand_on_equal_chords(t, k, O, W, X1, Y1, V1, X2, Y2, V2, e_angles, ons=None, reason=None):
    """The angles X1 V1 Y1 and X2 V2 Y2 at the circumference of k (centre O, drawn through W), V1 and V2 on the
    lesser arcs, are equal (e_angles). Returns the step concluding X1Y1 equals X2Y2."""
    On = O.value["pt"]
    a1, b1, c1, a2, b2, c2 = (x.value["pt"] for x in (X1, Y1, V1, X2, Y2, V2))
    with t.use("lem:equal_angles_in_segments_less_than_semicircles_stand_on_equal_chords",
               reason or f"the angles {a1}{c1}{b1} and {a2}{c2}{b2} in segments less than semicircles are equal: the chords {a1}{b1} and {a2}{b2} are equal",
               inputs=[k, O, W, X1, Y1, V1, X2, Y2, V2, e_angles] + ons_of(ons)):
        for a, b in ((O, X1), (O, Y1), (O, X2), (O, Y2)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        f1 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, k, O, W, V1, X1, Y1, ons)
        f2 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, k, O, W, V2, X2, Y2, ons)
        e = t.step("ax.trans", [f1, f2],
                   f"both make four right angles: the angle {a1}{On}{b1} with twice the angle {a1}{c1}{b1} equals the angle {a2}{On}{b2} with twice the angle {a2}{c2}{b2}")
        d = t.step("ax.doubles", [e_angles], f"doubles of equals are equal: twice the angle {a1}{c1}{b1} equals twice the angle {a2}{c2}{b2}")
        e = t.step("ax.subtract", [e, d], f"take them away: the angles {a1}{On}{b1} and {a2}{On}{b2} at the centre are equal",
                   result=eq([ang(a1, On, b1)], [ang(a2, On, b2)]))
        r1 = equal_radii(t, k, O, W, X1, X2, ons)
        r2 = equal_radii(t, k, O, W, Y1, Y2, ons)
        c = t.step("I.4", [r1, r2, e],
                   f"{On}{a1}, {On}{b1} equal {On}{a2}, {On}{b2} and contain equal angles: the bases {a1}{b1} and {a2}{b2} are equal")
        return pick(c, eq([seg(a1, b1)], [seg(a2, b2)]))
