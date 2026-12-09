"""Lemma (IV.4): in a given triangle to inscribe a circle. Euclid's construction and
proof: the bisectors of two angles meet at F; the perpendiculars from F on the three
sides are equal (I.26); the circle about F through the foot on one side passes through
the other feet, and each side, at right angles to a radius at its end, touches it
(lem:line_at_right_angles_to_radius_at_its_end_touches); so the circle is inscribed
(IV Def. 5)."""


def circle_inscribed_in_triangle(t, A, B, C, sides, reason=None):
    """Inscribe a circle in the triangle ABC (its sides drawn: `sides` maps "AB", "BC", "CA" by their letters to the
    drawn segments). Returns (the circle, its centre, the step concluding it is inscribed). The centre and the
    points where the circle touches the sides, which the conclusion names, are kept for the solution."""
    An, Bn, Cn = (x.value["pt"] for x in (A, B, C))
    F_, G_, H_, K_ = fresh_names(t, 4)

    def angle_halves_at(t, V, a, c, D, F, Ka, Gc, fact):
        """D bisects the angle aVc (fact: aVD equals DVc), F is on VD, Ka on Va and Gc on Vc: the angle
        FVKa equals the angle FVGc."""
        nV, na, nc, nD, nF, nK, nG = (x.value["pt"] for x in (V, a, c, D, F, Ka, Gc))
        e = fact
        if nF != nD:
            a1 = t.step("fig.same_angle", [D, V, a, F], f"{nF} is on {nV}{nD}, so the angle {nD}{nV}{na} is the angle {nF}{nV}{na}")
            e = t.step("ax.subst", [e, a1], f"so the angle {na}{nV}{nF} equals the angle {nD}{nV}{nc}", out=ang(na, nV, nD))
            a2 = t.step("fig.same_angle", [D, V, c, F], f"and the angle {nD}{nV}{nc} is the angle {nF}{nV}{nc}")
            e = t.step("ax.subst", [e, a2], f"so the angle {na}{nV}{nF} equals the angle {nc}{nV}{nF}", out=ang(nD, nV, nc))
        if nG != nc:
            a3 = t.step("fig.same_angle", [c, V, F, Gc], f"{nG} is on {nV}{nc}, so the angle {nc}{nV}{nF} is the angle {nG}{nV}{nF}")
            e = t.step("ax.subst", [e, a3], f"so the angle {na}{nV}{nF} equals the angle {nF}{nV}{nG}", out=ang(nc, nV, nF))
        if nK != na:
            a4 = t.step("fig.same_angle", [a, V, F, Ka], f"{nK} is on {nV}{na}, so the angle {na}{nV}{nF} is the angle {nK}{nV}{nF}")
            e = t.step("ax.subst", [e, a4], f"so the angle {nF}{nV}{nK} equals the angle {nF}{nV}{nG}", out=ang(na, nV, nF))
        return e

    with t.use("lem:circle_inscribed_in_triangle", reason or f"inscribe a circle in the triangle {An}{Bn}{Cn}",
               inputs=[A, B, C] + list(sides.values()), keeps=[F_, G_, H_, K_]):
        D_, E_ = fresh_names(t, 2)
        m = t.coords
        d0 = P.WANT["c.I9"]([A.value, B.value, C.value], D_)[0]
        e0 = P.WANT["c.I9"]([A.value, C.value, B.value], E_)[0]
        hit = _line_meet(m[Bn], d0, m[Cn], e0)[0]
        D = free_point(t, "c.I9", [A, B, C], D_, f"bisect the angle {An}{Bn}{Cn} by the straight line {Bn}{D_}", avoid=[hit])
        E = free_point(t, "c.I9", [A, C, B], E_, f"bisect the angle {An}{Cn}{Bn} by the straight line {Cn}{E_}", avoid=[hit])
        F = line_meet(t, B, D, C, E, F_)
        G = t.tool("c.I12", [F, B, C], G_, f"from {F_} draw {F_}{G_} perpendicular to {Bn}{Cn}")
        H = t.tool("c.I12", [F, C, A], H_, f"from {F_} draw {F_}{H_} perpendicular to {Cn}{An}")
        K = t.tool("c.I12", [F, A, B], K_, f"from {F_} draw {F_}{K_} perpendicular to {An}{Bn}")
        for x in (G, H, K):
            t.step("g.join", [F, x], f"join {F_}{x.value['pt']}")
        R_ = t.points
        rG = pick(G, eq([ang(F_, G_, Bn)], ["R"]))
        rH = pick(H, eq([ang(F_, H_, Cn)], ["R"]))
        rK = pick(K, eq([ang(F_, K_, An)], ["R"]))
        # at B: the triangles F B K and F B G
        eB = angle_halves_at(t, B, A, C, D, F, K, G, pick(D, eq([ang(An, Bn, D_)], [ang(D_, Bn, Cn)])))
        rKB = _right_transfer(t, R_, K_, An, F_, Bn, F_, rK)
        rGB = _right_transfer(t, R_, G_, Bn, F_, Bn, F_, rG)
        r1 = t.step("ax.trans", [rGB, rKB], f"the angles {F_}{G_}{Bn} and {F_}{K_}{Bn} are right angles, so they are equal")
        c1 = t.step("ax.common", [F, B], f"{F_}{Bn} is common to the triangles {F_}{Bn}{K_} and {F_}{Bn}{G_}")
        k1 = t.step("I.26", [eB, r1, c1, F, B, K, F, B, G],
                    f"two angles of the triangle {F_}{Bn}{K_} equal two angles of {F_}{Bn}{G_} each to each, and the side {F_}{Bn} opposite the right angles is common: {F_}{K_} equals {F_}{G_}")
        # at C: the triangles F C H and F C G
        eC = angle_halves_at(t, C, A, B, E, F, H, G, pick(E, eq([ang(An, Cn, E_)], [ang(E_, Cn, Bn)])))
        rGC = _right_transfer(t, R_, G_, Bn, F_, Cn, F_, rG)
        rHC = _right_transfer(t, R_, H_, Cn, F_, Cn, F_, rH)
        r2 = t.step("ax.trans", [rGC, rHC], f"the angles {F_}{G_}{Cn} and {F_}{H_}{Cn} are right angles, so they are equal")
        c2 = t.step("ax.common", [F, C], f"{F_}{Cn} is common to the triangles {F_}{Cn}{H_} and {F_}{Cn}{G_}")
        k2 = t.step("I.26", [eC, r2, c2, F, C, H, F, C, G],
                    f"two angles of the triangle {F_}{Cn}{H_} equal two angles of {F_}{Cn}{G_} each to each, and the side {F_}{Cn} opposite the right angles is common: {F_}{H_} equals {F_}{G_}")
        eK, eH = pick(k1, eq([seg(F_, K_)], [seg(F_, G_)])), pick(k2, eq([seg(F_, H_)], [seg(F_, G_)]))
        k = t.step("g.circle", [F, G], f"with centre {F_} and distance {F_}{G_} describe a circle")
        oK = t.step("def.circle", [k, F, G, K, eK], f"{F_}{K_} equals {F_}{G_}, the radius: {K_} is on the circle")
        oH = t.step("def.circle", [k, F, G, H, eH], f"{F_}{H_} equals {F_}{G_}, the radius: {H_} is on the circle")
        side = lambda x, y: sides["".join(sorted(x + y))]
        tG = line_at_right_angles_to_radius_at_its_end_touches(t, k, F, G, G, B, side(Bn, Cn), rG, Bn, 0.5)
        tH = line_at_right_angles_to_radius_at_its_end_touches(t, k, F, G, H, C, side(Cn, An), rH, Cn, 0.5, eH, oH)
        tK = line_at_right_angles_to_radius_at_its_end_touches(t, k, F, G, K, A, side(An, Bn), rK, An, 0.5, eK, oK)
        ins = t.step("def.IV.5", [A, B, C, K, G, H, tK, tG, tH],
                     f"the circumference touches each side {An}{Bn}, {Bn}{Cn}, {Cn}{An} of the triangle: the circle is inscribed in it")
    # the centre as it comes back to the figure that uses the lemma
    return k, t.points[F_], ins
