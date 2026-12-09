"""Lemma (III.16, its part used by IV.4 and IV.8): a straight line drawn at right angles to a radius at its end on the
circle touches the circle. Proved by Book I alone: any other point X of the line makes with the centre a triangle
right-angled at the foot (I.17), so the side from the centre to X, opposite the right angle, is the greater (I.19);
X is without the circle (Def. 15 read the other way), and a line that meets the circle and, produced, does not cut
it touches it (III Def. 2)."""


def line_at_right_angles_to_radius_at_its_end_touches(t, k, F, G, T, U, side, rT, Y0, frac, to_radius=None, on_T=None,
                                                      reason=None):
    """The circle k with centre F, drawn through G; T is on it (on_T: the step saying so, None when T is G); FT
    equals FG (to_radius, None when T is G); `side` is a drawn straight line through T and U, and rT says the angle
    F T Y0 is right (Y0, a name, on the line TU). The point taken on the line is at the fraction `frac` of the way
    from T to U. Returns the step concluding that TU touches k at T."""
    Fn, Gn, Tn, Un = (x.value["pt"] for x in (F, G, T, U))
    with t.use("lem:line_at_right_angles_to_radius_at_its_end_touches",
               reason or f"{Tn}{Un} is at right angles to the radius {Fn}{Tn} at its end {Tn}: it touches the circle at {Tn}",
               inputs=[k, F, G, T, U, side, rT] + [x for x in (to_radius, on_T) if x is not None]):
        R = t.points
        m = t.coords
        name = fresh_names(t, 1)[0]
        at = tuple(m[Tn][j] + frac * (m[Un][j] - m[Tn][j]) for j in (0, 1))
        ends = [R[e] for e in (side.value.get("seg") or side.value.get("ray"))]
        X = t.step("g.point", [side] + ends, f"take any point {name} of the straight line {Tn}{Un} other than {Tn}",
                   result=pt(name, *at),
                   free=f"any point of the straight line other than {Tn}, on either side of {Tn}: the same argument")
        t.step("g.join", [F, X], f"join {Fn}{name}")
        rX = _right_transfer(t, R, Tn, Y0, Fn, name, Fn, rT)
        s1 = t.step("I.17", [F, T, X], f"the angles {Fn}{Tn}{name} and {Fn}{name}{Tn} of the triangle {Fn}{Tn}{name} are together less than two right angles")
        s2 = t.step("ax.subst", [s1, rX], f"the angle {Fn}{Tn}{name} is a right angle",
                    result=gt(["R", "R"], ["R", ang(Fn, name, Tn)]))
        s3 = t.step("ax.cancel", [s2], f"take one right angle from both: the angle {Fn}{name}{Tn} is less than a right angle")
        s4 = t.step("ax.subst", [s3, rX], f"so the angle {Fn}{Tn}{name}, a right angle, is greater than the angle {Fn}{name}{Tn}",
                    result=gt([ang(Fn, Tn, name)], [ang(Fn, name, Tn)]))
        s5 = t.step("I.19", [s4], f"the greater angle has the greater side opposite it: {Fn}{name} is greater than {Fn}{Tn}")
        if to_radius is not None:
            s5 = t.step("ax.trans_unequal", [s5, to_radius], f"and {Fn}{Tn} equals {Fn}{Gn}, the radius: so {Fn}{name} is greater than {Fn}{Gn}")
        o = t.step("def.circle", [k, F, G, X, s5], f"{Fn}{name} is greater than the radius: {name} is without the circle")
        return t.step("def.III.2", [k, F, G, T, U, X, o] + ([on_T] if on_T is not None else []),
                      f"{Tn}{Un} meets the circle at {Tn}, and any other point of it is without the circle: it meets the circle and does not cut it, so it touches the circle at {Tn}")
