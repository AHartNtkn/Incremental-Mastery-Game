"""Lemma (III.20 with III.22, for the lesser arc, proved from Book I): in a circle, the angle at the centre on a
chord, less than two right angles, together with twice the angle at a point of the lesser arc on the same chord,
equals four right angles. The centre O lies within the angle XWY at the point W of the lesser arc; the triangles
OXW, OYW have two radii for sides (I.5), so the angles OXW, OYW at X and Y together equal the angle XWY; the four
angles of the four-sided figure OXWY, the angle at the centre, OXW, XWY, WYO, together equal four right angles."""


def angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles(t, k, O, A, W, X, Y, ons=None, reason=None):
    """The circle k with centre O drawn through A; W, X, Y on it (ons: name -> the step or datum saying a point is
    on it, where it was not marked or taken on it), W on the lesser arc XY, the angle XOY less than two right
    angles. Returns the step concluding that the angle XOY and twice the angle XWY together equal four right
    angles."""
    On, Wn, Xn, Yn = (x.value["pt"] for x in (O, W, X, Y))
    with t.use("lem:angle_at_centre_with_twice_angle_on_lesser_arc_equals_four_right_angles",
               reason or f"the angle {Xn}{On}{Yn} at the centre together with twice the angle {Xn}{Wn}{Yn} on the lesser arc "
                         f"equals four right angles",
               inputs=[k, O, A, W, X, Y] + ons_of(ons)):
        for a, b in ((W, O), (O, X), (O, Y), (W, X), (W, Y)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        eX = equal_radii(t, k, O, A, W, X, ons)
        eY = equal_radii(t, k, O, A, W, Y, ons)
        bX = t.step("I.5", [eX], f"{On}{Wn} equals {On}{Xn}, so the angles {On}{Wn}{Xn} and {On}{Xn}{Wn} at the base are equal")
        bY = t.step("I.5", [eY], f"{On}{Wn} equals {On}{Yn}, so the angles {On}{Wn}{Yn} and {On}{Yn}{Wn} at the base are equal")
        q = quadrilateral_angles_equal_four_right_angles(
            t, O, X, W, Y, f"the four angles of the four-sided figure {On}{Xn}{Wn}{Yn} together equal four right angles")
        s = t.step("ax.subst", [q, bX], f"put the angle {On}{Wn}{Xn} for the equal angle {On}{Xn}{Wn}", out=ang(On, Xn, Wn))
        s = t.step("ax.subst", [s, bY], f"put the angle {On}{Wn}{Yn} for the equal angle {On}{Yn}{Wn}", out=ang(On, Yn, Wn))
        w = t.step("fig.ang_sum", [X, W, Y, O],
                   f"{Wn}{On} lies within the angle {Xn}{Wn}{Yn}: it is the angles {Xn}{Wn}{On}, {On}{Wn}{Yn} together")
        return t.step("ax.subst", [s, w], f"the angles {Xn}{Wn}{On}, {On}{Wn}{Yn} together are the angle {Xn}{Wn}{Yn}: so the "
                      f"angle {Xn}{On}{Yn} and twice the angle {Xn}{Wn}{Yn} together equal four right angles", out=ang(Xn, Wn, On))
