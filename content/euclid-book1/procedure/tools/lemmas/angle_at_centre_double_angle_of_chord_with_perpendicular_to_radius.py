"""Lemma (the part of III.32 that Book I proves): the angle at the centre on a chord BC is double the angle the chord
makes with the straight line at right angles to the radius at B. Proved by the isosceles triangle OBC (I.5) and its
angles (I.32).

angle_at_centre_double_angle_of_chord_with_perpendicular_to_radius(t, O, B, C, D, ob_oc, right, reason): OB = OC
(ob_oc), and BD is drawn at right angles to OB at B (right: the angle OBD, or DBO, is a right angle), with BC within
the angle OBD. Returns the ref of the conclusion: the angle BOC is double the angle CBD."""


def angle_at_centre_double_angle_of_chord_with_perpendicular_to_radius(t, O, B, C, D, ob_oc, right, reason):
    o, b, c, d = (x.value["pt"] for x in (O, B, C, D))
    with t.use("lem:angle_at_centre_double_angle_of_chord_with_perpendicular_to_radius", reason,
               inputs=[O, B, C, D, ob_oc, right]):
        if not t.drawn(o, c):
            t.step("g.join", [O, C], f"join {o}{c}")
        s6 = t.step("fig.ang_sum", [O, B, D, C], f"{b}{c} is within the angle {o}{b}{d}: the angle {o}{b}{d} is the angles {o}{b}{c}, {c}{b}{d} together")
        s7 = t.step("ax.trans", [right, s6], f"so the angles {o}{b}{c}, {c}{b}{d} together are a right angle")
        s8 = t.step("ax.doubles", [s7], f"doubles of equals: twice the angles {o}{b}{c}, {c}{b}{d} together are two right angles")
        i1 = t.step("I.5", [ob_oc], f"{o}{b} equals {o}{c}, so the angles {o}{b}{c}, {o}{c}{b} are equal")
        s9 = t.step("I.32.sum", [O, B, C], f"the three angles of the triangle {o}{b}{c} together are two right angles")
        s9 = t.step("ax.subst", [s9, i1], f"the angle {o}{c}{b} equals the angle {o}{b}{c}", out=P.ang(o, c, b))
        s10 = t.step("ax.trans", [s9, s8], f"so the angle {b}{o}{c} and twice the angle {o}{b}{c} equal twice the angles {o}{b}{c}, {c}{b}{d}")
        return t.step("ax.cancel", [s10], f"take away twice the angle {o}{b}{c}: the angle {b}{o}{c} is double the angle {c}{b}{d}")
