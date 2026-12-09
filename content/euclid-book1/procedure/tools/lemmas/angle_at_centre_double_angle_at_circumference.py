"""Lemma (III.20, where the angle at the centre is less than two right angles): in a circle the angle at the centre
is double the angle at the circumference on the same base. Euclid's proof by Book I: join the point of the
circumference to the centre and produce it; each triangle with two radii for sides is isosceles (I.5), so each
angle at the centre made with the produced line, the exterior angle of such a triangle, is double the angle at the
circumference (I.32); the angles at the centre and at the circumference are the sums (centre within the angle) or
the differences (centre without it) of these."""


def angle_at_centre_double_angle_at_circumference(t, k, O, W, V, X, Y, ons=None, reason=None):
    """The circle k with centre O drawn through W; V, X, Y on it (ons: name -> the step or datum saying a point is
    on it, where it was not marked or taken on it), O not on VX or VY, and the angle XOY at the centre not greater
    than two right angles (V on the greater arc). Returns the step concluding the angle XOY is twice the angle
    XVY."""
    On, Wn, Vn, Xn, Yn = (x.value["pt"] for x in (O, W, V, X, Y))
    with t.use("lem:angle_at_centre_double_angle_at_circumference",
               reason or f"the angle {Xn}{On}{Yn} at the centre is double the angle {Xn}{Vn}{Yn} at the circumference on the same base",
               inputs=[k, O, W, V, X, Y] + ons_of(ons)):
        for a, b in ((V, O), (O, X), (O, Y), (V, X), (V, Y)):
            if not t.drawn(a.value["pt"], b.value["pt"]):
                t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        En = fresh_names(t, 1)[0]
        m = t.coords
        d = P.sub(m[On], m[Vn])
        at = (m[On][0] + 0.45 * d[0], m[On][1] + 0.45 * d[1])
        along = t.on_drawn(Vn, On, at)
        if along is None:
            ray = t.produce(V, O, f"produce {Vn}{On} beyond {On}")
            E = t.step("g.point", [ray, V, O], f"take a point {En} on {Vn}{On} produced", result=pt(En, *at),
                       free="any point of the straight line produced beyond the centre: the same argument")
        else:
            # VO produced is a straight line drawn already (V's other end of a drawn diameter)
            a_, b_ = along.value["seg"]
            E = t.step("g.point", [along, t.points[a_], t.points[b_]],
                       f"{Vn}{On} produced beyond {On} lies along {a_}{b_}, drawn already: take a point {En} of it beyond {On}", result=pt(En, *at),
                       free="any point of the straight line beyond the centre: the same argument")
        rad = lambda P_: radius_to(t, k, O, W, P_, ons)

        def double(Z):
            # the angle Z O E is twice the angle Z V O (the triangle Z V O has two radii for sides)
            Zn = Z.value["pt"]
            rV, rZ = rad(V), rad(Z)
            if rV is None:
                e = rZ
            elif rZ is None:
                e = rV
            else:
                e = t.step("ax.trans", [rV, rZ], f"{On}{Vn} and {On}{Zn} both equal the radius {On}{Wn}: they are equal")
            b = t.step("I.5", [e], f"{On}{Vn} equals {On}{Zn}, so the angles {On}{Vn}{Zn} and {On}{Zn}{Vn} at the base are equal")
            x = t.step("I.32.ext", [Z, V, O, E],
                       f"{Vn}{On} of the triangle {Zn}{Vn}{On} is produced to {En}: the exterior angle {Zn}{On}{En} equals the angles {On}{Vn}{Zn}, {On}{Zn}{Vn} together")
            return t.step("ax.subst", [x, b], f"and those are equal: the angle {Zn}{On}{En} is twice the angle {Zn}{Vn}{On}",
                          out=ang(On, Z.value["pt"], Vn))
        where = t.step("rec.between", [V, X, Y, O], "", decision=(
            [Vn + On, Vn + Xn, Vn + Yn],
            f"which of the straight lines {Vn}{Xn}, {Vn}{Yn}, {Vn}{On} lies within the angle made by the other two: whether the centre is within the angle {Xn}{Vn}{Yn} or without it")).value
        t.steps[-1]["reason"] = f"{where} lies within the angle made by the other two"
        dX, dY = double(X), double(Y)
        if where == Vn + On:
            s = t.step("ax.add", [dX, dY], f"so the angles {Xn}{On}{En}, {En}{On}{Yn} together are twice the angles {Xn}{Vn}{On}, {On}{Vn}{Yn} together",
                       result=eq([ang(Xn, On, En), ang(Yn, On, En)], [ang(Xn, Vn, On)] * 2 + [ang(Yn, Vn, On)] * 2))
            c = t.step("fig.ang_sum", [X, O, Y, E], f"{On}{En} lies within the angle {Xn}{On}{Yn}: it is the angles {Xn}{On}{En}, {En}{On}{Yn} together")
            s = t.step("ax.subst", [s, c], f"so the angle {Xn}{On}{Yn} is twice the angles {Xn}{Vn}{On}, {On}{Vn}{Yn} together", out=ang(Xn, On, En))
            v = t.step("fig.ang_sum", [X, V, Y, O], f"{Vn}{On} lies within the angle {Xn}{Vn}{Yn}: it is the angles {Xn}{Vn}{On}, {On}{Vn}{Yn} together")
            s = t.step("ax.subst", [s, v], f"put the angle {Xn}{Vn}{Yn} for the angles {Xn}{Vn}{On}, {On}{Vn}{Yn}", out=ang(Xn, Vn, On))
            return t.step("ax.subst", [s, v], f"and again: the angle {Xn}{On}{Yn} is twice the angle {Xn}{Vn}{Yn}",
                          out=ang(Xn, Vn, On))
        # the centre without the angle: the nearer arm lies between the other and the centre
        near, far = (X, Y) if where == Vn + Xn else (Y, X)
        dN, dF = (dX, dY) if near is X else (dY, dX)
        nn, fn = near.value["pt"], far.value["pt"]
        c = t.step("fig.ang_sum", [far, O, E, near], f"{On}{nn} lies within the angle {fn}{On}{En}: it is the angles {fn}{On}{nn}, {nn}{On}{En} together")
        s = t.step("ax.subst", [dF, c], f"so the angles {fn}{On}{nn}, {nn}{On}{En} together are twice the angle {fn}{Vn}{On}", out=ang(fn, On, En))
        s = t.step("ax.subst", [s, dN], f"and the angle {nn}{On}{En} is twice the angle {nn}{Vn}{On}", out=ang(nn, On, En))
        v = t.step("fig.ang_sum", [far, V, O, near], f"{Vn}{nn} lies within the angle {fn}{Vn}{On}: it is the angles {fn}{Vn}{nn}, {nn}{Vn}{On} together")
        s = t.step("ax.subst", [s, v], f"put the angles {fn}{Vn}{nn}, {nn}{Vn}{On} for the angle {fn}{Vn}{On}", out=ang(fn, Vn, On))
        s = t.step("ax.subst", [s, v], f"in both places", out=ang(fn, Vn, On))
        return t.step("ax.cancel", [s], f"take twice the angle {nn}{Vn}{On} from both: the angle {Xn}{On}{Yn} is twice the angle {Xn}{Vn}{Yn}")
