"""Lemmas (III.27-III.29 in one circle, for angles at the circumference on the greater
arcs): equal chords subtend equal angles at the circumference, and equal angles at the
circumference stand on equal chords. Proved by Book I: the radii to the ends of the chords
are equal; equal chords make the angles at the centre equal (I.8), equal angles at the
circumference make them equal (halves and doubles of equals, by
lem:angle_at_centre_double_angle_at_circumference), and equal angles at the centre make the
chords equal (I.4)."""


def s0_equal_chords_equal_angles(t, k, O, W, X1, Y1, V1, X2, Y2, V2, e_chords, ons=None, reason=None):
    """The chords X1Y1 and X2Y2 of the circle k (centre O, drawn through W) are equal (e_chords); V1, V2
    on the circle on their greater arcs. Returns the step concluding the angle X1 V1 Y1 equals the angle
    X2 V2 Y2."""
    On = O.value["pt"]
    a1, b1, c1, a2, b2, c2 = (x.value["pt"] for x in (X1, Y1, V1, X2, Y2, V2))
    with t.use("lem:equal_chords_subtend_equal_angles_at_circumference",
               reason or f"the chords {a1}{b1} and {a2}{b2} are equal: the angles {a1}{c1}{b1} and {a2}{c2}{b2} on them are equal"):
        for a, b in ((O, X1), (O, Y1), (O, X2), (O, Y2)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        r1 = s0_equal_radii(t, k, O, W, X1, X2, ons)
        r2 = s0_equal_radii(t, k, O, W, Y1, Y2, ons)
        c = t.step("I.8", [r1, r2, e_chords],
                   f"the triangles {On}{a1}{b1} and {On}{a2}{b2} have their three sides equal: the angles {a1}{On}{b1} and {a2}{On}{b2} at the centre are equal")
        d1 = s0_angle_at_centre_double(t, k, O, W, V1, X1, Y1, ons)
        d2 = s0_angle_at_centre_double(t, k, O, W, V2, X2, Y2, ons)
        e = t.step("ax.trans", [d1, pick(c, eq([ang(a1, On, b1)], [ang(a2, On, b2)]))],
                   f"so twice the angle {a1}{c1}{b1} equals the angle {a2}{On}{b2}")
        e = t.step("ax.trans", [e, d2], f"which is twice the angle {a2}{c2}{b2}")
        return t.step("ax.halves", [e], f"halves of equals are equal: the angle {a1}{c1}{b1} equals the angle {a2}{c2}{b2}")


def s0_equal_angles_equal_chords(t, k, O, W, X1, Y1, V1, X2, Y2, V2, e_angles, ons=None, reason=None):
    """The angles X1 V1 Y1 and X2 V2 Y2 at the circumference of k (centre O, drawn through W), V1 and V2
    on the greater arcs, are equal (e_angles). Returns the step concluding X1Y1 equals X2Y2."""
    On = O.value["pt"]
    a1, b1, c1, a2, b2, c2 = (x.value["pt"] for x in (X1, Y1, V1, X2, Y2, V2))
    with t.use("lem:equal_angles_at_circumference_stand_on_equal_chords",
               reason or f"the angles {a1}{c1}{b1} and {a2}{c2}{b2} at the circumference are equal: the chords {a1}{b1} and {a2}{b2} are equal"):
        for a, b in ((O, X1), (O, Y1), (O, X2), (O, Y2)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        d1 = s0_angle_at_centre_double(t, k, O, W, V1, X1, Y1, ons)
        d2 = s0_angle_at_centre_double(t, k, O, W, V2, X2, Y2, ons)
        e = t.step("ax.doubles", [e_angles], f"doubles of equals are equal: twice the angle {a1}{c1}{b1} equals twice the angle {a2}{c2}{b2}")
        e = t.step("ax.trans", [d1, e], f"so the angle {a1}{On}{b1} equals twice the angle {a2}{c2}{b2}")
        e = t.step("ax.trans", [e, d2], f"which is the angle {a2}{On}{b2}: the angles at the centre are equal")
        r1 = s0_equal_radii(t, k, O, W, X1, X2, ons)
        r2 = s0_equal_radii(t, k, O, W, Y1, Y2, ons)
        c = t.step("I.4", [r1, r2, e],
                   f"{On}{a1}, {On}{b1} equal {On}{a2}, {On}{b2} and contain equal angles: the bases {a1}{b1} and {a2}{b2} are equal")
        return pick(c, eq([seg(a1, b1)], [seg(a2, b2)]))
