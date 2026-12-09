"""Lemma (III.27-III.29 in one circle, for angles at the circumference on the lesser arcs): equal chords subtend
equal angles in the segments less than semicircles. Proved by Book I: the radii to the ends of the chords are equal,
so equal chords make the angles at the centre equal (I.8); each of these, with twice the angle at the circumference,
makes four right angles (lem:angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles); so the doubles of
the angles at the circumference are equal (equals taken from equals), and so are the angles."""


def equal_chords_subtend_equal_angles_in_segments_less_than_semicircles(t, k, O, W, X1, Y1, V1, X2, Y2, V2, e_chords, ons=None, reason=None):
    """The chords X1Y1 and X2Y2 of the circle k (centre O, drawn through W) are equal (e_chords); V1, V2 on the
    circle on their lesser arcs. Returns the step concluding the angle X1 V1 Y1 equals the angle X2 V2 Y2."""
    On = O.value["pt"]
    a1, b1, c1, a2, b2, c2 = (x.value["pt"] for x in (X1, Y1, V1, X2, Y2, V2))
    with t.use("lem:equal_chords_subtend_equal_angles_in_segments_less_than_semicircles",
               reason or f"the chords {a1}{b1} and {a2}{b2} are equal: the angles {a1}{c1}{b1} and {a2}{c2}{b2} in the segments on them less than semicircles are equal",
               inputs=[k, O, W, X1, Y1, V1, X2, Y2, V2, e_chords] + ons_of(ons)):
        for a, b in ((O, X1), (O, Y1), (O, X2), (O, Y2)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        r1 = equal_radii(t, k, O, W, X1, X2, ons)
        r2 = equal_radii(t, k, O, W, Y1, Y2, ons)
        c = t.step("I.8", [r1, r2, e_chords],
                   f"the triangles {On}{a1}{b1} and {On}{a2}{b2} have their three sides equal: the angles {a1}{On}{b1} and {a2}{On}{b2} at the centre are equal")
        f1 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, k, O, W, V1, X1, Y1, ons)
        f2 = angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, k, O, W, V2, X2, Y2, ons)
        e = t.step("ax.trans", [f1, f2],
                   f"both make four right angles: the angle {a1}{On}{b1} with twice the angle {a1}{c1}{b1} equals the angle {a2}{On}{b2} with twice the angle {a2}{c2}{b2}")
        e = t.step("ax.subtract", [e, pick(c, eq([ang(a1, On, b1)], [ang(a2, On, b2)]))],
                   f"take away the equal angles {a1}{On}{b1} and {a2}{On}{b2}: twice the angle {a1}{c1}{b1} equals twice the angle {a2}{c2}{b2}",
                   result=eq([ang(a1, c1, b1)] * 2, [ang(a2, c2, b2)] * 2))
        return t.step("ax.halves", [e], f"halves of equals are equal: the angle {a1}{c1}{b1} equals the angle {a2}{c2}{b2}")
