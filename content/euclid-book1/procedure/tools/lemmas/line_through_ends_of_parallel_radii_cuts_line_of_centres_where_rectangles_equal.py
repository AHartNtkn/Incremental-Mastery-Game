"""Lemma: the straight line through the ends U, V of parallel radii OU, EV of two circles meets the line of centres
OE at the point S such that the rectangle OS, (the difference of the radii, where the radii are drawn the same way;
their sum, where they are drawn opposite ways) equals the rectangle contained by the radius OU and OE. Proved by
Book I: on EV (produced beyond E, where the radii are drawn opposite ways) cut off EC equal to OU; UC is equal and
parallel to OE (I.33), so UV meets OE (Postulate 5, where the radii are drawn the same way), and the triangles OSU,
CUV have their sides parallel each to each, so are equiangular (I.29); in equiangular triangles the rectangles
of the sides about the equal angles taken crosswise are equal
(lem:equiangular_triangles_contain_equal_rectangles_crosswise), and CV is the difference (sum) of the radii."""


def line_through_ends_of_parallel_radii_cuts_line_of_centres_where_rectangles_equal(
        t, k1, O, A0, k2, E, B0, L, eL, U, V, pUV, reason, h=None, ons=None, name=None):
    """k1: the circle with centre O drawn through A0; k2: the circle with centre E drawn through B0. eL: EL equals
    OA0, L on EB0 (the radii drawn the same way: h, EB0 greater than OA0) or on B0E produced beyond E (drawn
    opposite ways), so that LB0 is the difference or the sum of the radii. U on k1, V on k2 (ons: name -> the step
    or datum saying so, for a point not marked on its circle and not the point it was drawn through); pUV: OU
    parallel to EV. The straight line UV meets OE at a new point S (kept for the solution), beyond O where the radii
    are drawn the same way, between O and E where opposite. S is named `name` where given. Returns (S, the step concluding the rectangle OS, LB0
    equals the rectangle OA0, OE)."""
    o, a0, e, b0, l, u, v = (x.value["pt"] for x in (O, A0, E, B0, L, U, V))
    m = t.coords
    same = P.dot(P.sub(m[u], m[o]), P.sub(m[v], m[e])) > 0
    s_ = name or fresh_names(t, 1)[0]
    ins = [k1, O, A0, k2, E, B0, L, eL, U, V, pUV] + ([h] if h is not None else []) + ons_of(ons)
    with t.use("lem:line_through_ends_of_parallel_radii_cuts_line_of_centres_where_rectangles_equal", reason,
               inputs=ins, keeps=[s_]):
        R = t.points
        c_ = fresh_names(t, 1, avoid=s_)[0]
        for x, y in ((o, e), (o, u), (e, v), (e, b0)):
            if not t.drawn(x, y):
                t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        rU = radius_to(t, k1, O, A0, U, ons)
        rV = radius_to(t, k2, E, B0, V, ons)
        if same:
            g1 = t.step("ax.subst", [h, rV], f"{e}{v} equals the radius {e}{b0}: so {e}{v} is greater than {o}{a0}", out=seg(e, b0)) if rV is not None else h
            g1 = t.step("ax.subst", [g1, rU], f"{o}{u} equals the radius {o}{a0}: so {e}{v} is greater than {o}{u}", out=seg(o, a0)) if rU is not None else g1
            C = t.tool("c.I3.on", [V, E, O, U, g1], c_, f"from {e}{v} cut off {e}{c_} equal to {o}{u}")
        else:
            ray = t.produce(V, E, f"produce {v}{e} beyond {e}")
            C = t.tool("c.I3", [ray, V, E, O, U], c_, f"on {v}{e} produced cut off {e}{c_} equal to {o}{u}")
        eC = pick(C, eq([seg(e, c_)], [seg(o, u)]))
        pC = t.step("fig.par_on_line", [pUV, E, V, C], f"{c_} is on the straight line {e}{v}: {o}{u} is parallel to {e}{c_}")
        t.step("g.join", [U, C], f"join {u}{c_}")
        i33 = t.step("I.33", [eC, pC, O, U, E, C],
                     f"{o}{u} and {e}{c_} are equal and parallel, and drawn the same way: {o}{e} and {u}{c_}, joining their ends, are equal and parallel")
        pUC = pick(i33, P.par(o + e, u + c_))
        eUC = pick(i33, eq([seg(o, e)], [seg(u, c_)]))
        S = line_meet(t, V, U, E, O, s_)
        # the angles at O and C
        if same:
            a1 = t.step("I.29.ext", [pUV, O, U, E, V, O, E, S],
                        f"{s_}{e} falls on the parallels {o}{u}, {e}{v}: the exterior angle {s_}{o}{u} equals the interior and opposite angle {o}{e}{v}")
            a2 = t.step("I.29.ext", [pUC, C, U, E, O, C, E, V],
                        f"{v}{e} falls on the parallels {c_}{u}, {e}{o}: the exterior angle {v}{c_}{u} equals the interior and opposite angle {c_}{e}{o}")
            a3 = t.step("fig.same_angle", [V, E, O, C], f"{c_} is on {e}{v}: the angle {c_}{e}{o} is the angle {v}{e}{o}")
            x = t.step("ax.trans", [a1, a3], f"so the angle {s_}{o}{u} equals the angle {c_}{e}{o}")
            eV = t.step("ax.trans", [x, a2], f"which equals the angle {v}{c_}{u}: the angles at {o} and {c_} are equal")
            pS = t.step("fig.par_on_line", [pUC, E, O, S], f"{s_} is on {e}{o} produced: {u}{c_} is parallel to {o}{s_}")
            b1 = t.step("I.29.ext", [pS, U, C, S, O, U, S, V],
                        f"{v}{s_} falls on the parallels {c_}{u}, {o}{s_}: the exterior angle {v}{u}{c_} equals the interior and opposite angle {u}{s_}{o}")
            eA = b1
        else:
            a1 = t.step("I.29.alt", [pUV, U, O, E, V, O, E],
                        f"{o}{e} falls on the parallels {o}{u}, {e}{v}: the alternate angles {u}{o}{e}, {o}{e}{v} are equal")
            a2 = t.step("I.29.ext", [pUC, E, O, C, U, E, C, V],
                        f"{v}{c_} falls on the parallels {e}{o}, {c_}{u}: the exterior angle {v}{e}{o} equals the interior and opposite angle {e}{c_}{u}")
            a3 = t.step("fig.same_angle", [E, O, U, S], f"{s_} is on {o}{e}: the angle {s_}{o}{u} is the angle {e}{o}{u}")
            a4 = t.step("fig.same_angle", [E, C, U, V], f"{v} is on {c_}{e} produced: the angle {u}{c_}{v} is the angle {u}{c_}{e}")
            x = t.step("ax.trans", [a3, a1], f"so the angle {s_}{o}{u} equals the angle {o}{e}{v}")
            x = t.step("ax.trans", [x, a2], f"which equals the angle {e}{c_}{u}")
            eV = t.step("ax.trans", [x, a4], f"which is the angle {u}{c_}{v}: the angles at {o} and {c_} are equal")
            pS = t.step("fig.par_on_line", [pUC, O, E, S], f"{s_} is on {o}{e}: {u}{c_} is parallel to {o}{s_}")
            b1 = t.step("I.29.alt", [pS, O, S, U, C, S, U],
                        f"{s_}{u} falls on the parallels {o}{s_}, {u}{c_}: the alternate angles {o}{s_}{u}, {s_}{u}{c_} are equal")
            b2 = t.step("fig.same_angle", [S, U, C, V], f"{v} is on {u}{s_} produced: the angle {s_}{u}{c_} is the angle {v}{u}{c_}")
            eA = t.step("ax.trans", [b1, b2], f"so the angle {o}{s_}{u} equals the angle {v}{u}{c_}")
        # CV is the difference (sum) of the radii, equal to LB0
        w1 = t.step("fig.seg_sum", [E, C, V] if same else [C, E, V], f"{c_} is on {e}{v}: {e}{v} is {e}{c_} and {c_}{v} together" if same
                    else f"{e} is on {c_}{v}: {c_}{v} is {c_}{e} and {e}{v} together")
        w2 = t.step("fig.seg_sum", [E, L, B0] if same else [L, E, B0], f"{l} is on {e}{b0}: {e}{b0} is {e}{l} and {l}{b0} together" if same
                    else f"{e} is on {l}{b0}: {l}{b0} is {l}{e} and {e}{b0} together")
        eCL = t.step("ax.trans", [eC, rU], f"{e}{c_} equals {o}{u}, which equals {o}{a0}") if rU is not None else eC
        eCL = t.step("ax.trans", [eCL, eL], f"and {e}{l} equals {o}{a0}: so {e}{c_} equals {e}{l}")
        if same:
            x = t.step("ax.subst", [w1, rV], f"{e}{v} equals {e}{b0}", out=seg(e, v)) if rV is not None else w1
            x = t.step("ax.trans", [x, w2], f"so {e}{c_}, {c_}{v} together equal {e}{l}, {l}{b0} together")
            eCV = t.step("ax.subtract", [x, eCL], f"take the equals {e}{c_}, {e}{l} away: {c_}{v} equals {l}{b0}")
        else:
            if rV is None:
                rV = t.step("ax.common", [E, V], f"{e}{v} is equal to itself")
            x = t.step("ax.add", [eCL, rV], f"add {e}{v} to {e}{c_} and {e}{b0} to {e}{l}",
                       result=eq([seg(e, c_), seg(e, v)], [seg(e, l), seg(e, b0)]))
            x = t.step("ax.trans", [w1, x], f"so {c_}{v} equals {l}{e}, {e}{b0} together")
            eCV = t.step("ax.trans", [x, w2], f"which is {l}{b0}: {c_}{v} equals {l}{b0}")
        rect_ = equiangular_triangles_contain_equal_rectangles_crosswise(
            t, O, S, U, C, U, V, eV, eA,
            f"the triangles {o}{s_}{u}, {c_}{u}{v} are equiangular: the rectangle {o}{s_}, {c_}{v} equals the rectangle {o}{u}, {c_}{u}, "
            f"that is, the rectangle {o}{s_}, {l}{b0} equals the rectangle {o}{a0}, {c_}{u}",
            as_rect={seg(c_, v): eCV, **({seg(o, u): rU} if rU is not None else {})})
        e2 = rectangles_contained_by_equal_straight_lines_equal(
            t, O, A0, U, C, None, eUC, f"{u}{c_} equals {o}{e}: the rectangle {o}{a0}, {u}{c_} equals the rectangle {o}{a0}, {o}{e}")
        return S, t.step("ax.trans", [rect_, e2], f"so the rectangle {o}{s_}, {l}{b0} equals the rectangle {o}{a0}, {o}{e}")
