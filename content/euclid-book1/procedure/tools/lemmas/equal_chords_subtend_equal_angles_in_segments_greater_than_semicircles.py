"""Lemma (III.27-III.29 in one circle, for angles at the circumference on the greater arcs): equal chords subtend
equal angles at the circumference. Proved by Book I: the radii to the ends of the chords are equal, so equal chords
make the angles at the centre equal (I.8), and the angles at the circumference are their halves
(lem:angle_at_centre_double_angle_at_circumference)."""


def equal_chords_subtend_equal_angles_in_segments_greater_than_semicircles(t, k, O, W, X1, Y1, V1, X2, Y2, V2, e_chords, ons=None, reason=None):
    """The chords X1Y1 and X2Y2 of the circle k (centre O, drawn through W) are equal (e_chords); V1, V2
    on the circle on their greater arcs. Returns the step concluding the angle X1 V1 Y1 equals the angle
    X2 V2 Y2."""
    On = O.value["pt"]
    a1, b1, c1, a2, b2, c2 = (x.value["pt"] for x in (X1, Y1, V1, X2, Y2, V2))
    with t.use("lem:equal_chords_subtend_equal_angles_in_segments_greater_than_semicircles",
               reason or f"the chords {a1}{b1} and {a2}{b2} are equal: the angles {a1}{c1}{b1} and {a2}{c2}{b2} on them are equal",
               inputs=[k, O, W, X1, Y1, V1, X2, Y2, V2, e_chords] + ons_of(ons)):
        for a, b in ((O, X1), (O, Y1), (O, X2), (O, Y2)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        r1 = equal_radii(t, k, O, W, X1, X2, ons)
        r2 = equal_radii(t, k, O, W, Y1, Y2, ons)
        c = t.step("I.8", [r1, r2, e_chords],
                   f"the triangles {On}{a1}{b1} and {On}{a2}{b2} have their three sides equal: the angles {a1}{On}{b1} and {a2}{On}{b2} at the centre are equal")
        d1 = angle_at_centre_double_angle_at_circumference(t, k, O, W, V1, X1, Y1, ons)
        d2 = angle_at_centre_double_angle_at_circumference(t, k, O, W, V2, X2, Y2, ons)
        e = t.step("ax.trans", [d1, pick(c, eq([ang(a1, On, b1)], [ang(a2, On, b2)]))],
                   f"so twice the angle {a1}{c1}{b1} equals the angle {a2}{On}{b2}")
        e = t.step("ax.trans", [e, d2], f"which is twice the angle {a2}{c2}{b2}")
        return t.step("ax.halves", [e], f"halves of equals are equal: the angle {a1}{c1}{b1} equals the angle {a2}{c2}{b2}")
