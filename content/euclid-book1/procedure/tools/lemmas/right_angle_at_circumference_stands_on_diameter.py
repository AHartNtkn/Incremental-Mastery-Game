"""Lemma (the converse of III.31's first part, proved by Book I): a chord on which a right angle at the
circumference stands passes through the centre. The diameter through the vertex cuts the right angle into two angles
whose doubles are the angles at the centre between the diameter produced and the radii to the ends of the chord
(lem:angle_at_centre_double_angle_at_circumference_on_diameter); these together are twice a right angle, so the radii
are in one straight line (I.14)."""


def right_angle_at_circumference_stands_on_diameter(t, k, O, W, V, X, Y, e_right, ons=None, reason=None):
    """The circle k (centre O, drawn through W); V, X, Y on it (ons: name -> the step or datum saying a point is on
    it), the angle XVY a right angle (e_right). Returns the step concluding X, O, Y are in one straight line."""
    On, Vn, Xn, Yn = (x.value["pt"] for x in (O, V, X, Y))
    with t.use("lem:right_angle_at_circumference_stands_on_diameter",
               reason or f"the angle {Xn}{Vn}{Yn} at the circumference is right: {Xn}{Yn} passes through the centre {On}",
               inputs=[k, O, W, V, X, Y, e_right] + ons_of(ons)):
        Fn = fresh_names(t, 1)[0]
        if not t.drawn(Vn, On):
            t.step("g.join", [V, O], f"join {Vn}{On}")
        ray = t.produce(V, O, f"produce {Vn}{On} beyond {On}")
        F = t.step("g.mark", [ray, k, V, O, O, W], f"mark {Fn}, where it meets the circle again: {Vn}{Fn} is a diameter",
                   result=pt(Fn, *ray_circle(t.coords, Vn, On, On, W.value["pt"])))
        dX = angle_at_centre_double_angle_at_circumference_on_diameter(t, k, O, W, V, F, X, ons)
        dY = angle_at_centre_double_angle_at_circumference_on_diameter(t, k, O, W, V, F, Y, ons)
        s = t.step("ax.add", [dX, dY],
                   f"add them: the angles {Fn}{On}{Xn}, {Fn}{On}{Yn} together are twice the angles {Fn}{Vn}{Xn}, {Fn}{Vn}{Yn} together",
                   result=eq([ang(Fn, On, Xn), ang(Fn, On, Yn)], [ang(Fn, Vn, Xn)] * 2 + [ang(Fn, Vn, Yn)] * 2))
        w = t.step("fig.ang_sum", [X, V, Y, F], f"{Fn} is within the angle {Xn}{Vn}{Yn}: it is the angles {Xn}{Vn}{Fn}, {Fn}{Vn}{Yn} together")
        s = t.step("ax.subst", [s, w], f"put the angle {Xn}{Vn}{Yn} for its parts", out=ang(Xn, Vn, Fn))
        s = t.step("ax.subst", [s, w], f"and again: the angles {Fn}{On}{Xn}, {Fn}{On}{Yn} together are twice the angle {Xn}{Vn}{Yn}",
                   out=ang(Xn, Vn, Fn))
        d = t.step("ax.doubles", [e_right], f"the angle {Xn}{Vn}{Yn} is right: twice it is two right angles")
        s = t.step("ax.trans", [s, d], f"so the angles {Fn}{On}{Xn}, {Fn}{On}{Yn} together equal two right angles")
        for Z in (X, Y):
            if not t.drawn(On, Z.value["pt"]):
                t.step("g.join", [O, Z], f"join {On}{Z.value['pt']}")
        return t.step("I.14", [s, F, O, X, Y],
                      f"with {Fn}{On}, at {On}, {On}{Xn} and {On}{Yn} on opposite sides make the adjacent angles two right angles: {Xn}, {On}, {Yn} are in one straight line")
