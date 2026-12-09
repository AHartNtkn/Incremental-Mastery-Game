"""Lemma (III.12, proved from Book I): where two circles touch one another without, the straight line joining their
centres passes through the point of contact (the touching entering by its definition, III Def. 3)."""


def line_of_centres_through_contact_without(t, O, Q, T, touch_out, reason):
    """Two circles touch without at T, the one with centre O, the other with centre Q, each drawn through T or
    through another point of it, as the touching names them (a circle drawn through another point has T on it by a
    step or a datum). The straight line OQ passes through T. Euclid's proof by Book I: suppose O, T, Q were not in
    one straight line. OQ meets the circle with centre Q at D, and OD, DQ together are OQ, less than OT, TQ
    together (I.20); DQ equals TQ, both radii, so OD is less than OT, the radius: D, a point of the circle with
    centre Q, would be within the other, which the touching without forbids (III Def. 3). Returns the step
    stating O, T, Q in one straight line, T between O and Q."""
    nO, nQ, nT = (x.value["pt"] for x in (O, Q, T))
    k1n, k2n = [c for c in touch_out.value[1:3] if c[0] == nO][0], [c for c in touch_out.value[1:3] if c[0] == nQ][0]
    a1, a2 = k1n[1], k2n[1]
    with t.use("lem:line_of_centres_through_contact_without", reason, inputs=[O, Q, T, touch_out]):
        m = t.coords
        nD = fresh_names(t, 1)[0]
        # the supposed figure (not drawn to scale): T off the straight line OQ, the radii kept
        r1, r2 = math.dist(m[nO], m[nT]), math.dist(m[nQ], m[nT])
        d = math.dist(m[nO], m[nQ]) * 0.85
        u = P.sub(m[nQ], m[nO])
        u = (u[0] / math.hypot(*u), u[1] / math.hypot(*u))
        Qf = P.add_at(m[nO], u, d)
        x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
        h = math.sqrt(max(r1 * r1 - x * x, 0.0))
        Tf = (m[nO][0] + x * u[0] - h * u[1], m[nO][1] + x * u[1] + h * u[0])
        c1, c2 = {"circle": [nO, a1]}, {"circle": [nQ, a2]}
        fig = {nO: pt(nO, *m[nO]), nQ: pt(nQ, *Qf), nT: pt(nT, *Tf), "k1": c1, "k2": c2}
        if a1 != nT:
            fig[a1] = pt(a1, *P.add_at(m[nO], P.sub(m[a1], m[nO]), r1))
        if a2 != nT:
            fig[a2] = pt(a2, *P.add_at(Qf, P.sub(m[a2], m[nQ]), r2))
        ons = [c for c, a in ((c1, a1), (c2, a2)) if a != nT]
        if ons:
            fig[nT] = dict(fig[nT], on=ons)

        def radius(sub, k, C_, A_, X_, cn, an):
            """CX equals the radius CA (X marked on the circle or on it by its datum), or X is A."""
            return sub.step("def.circle", [sub.g(k), C_, A_, X_], f"{X_.value['pt']} is on the circle with centre {cn}: {cn}{X_.value['pt']} equals {cn}{an}")

        def argue(sub, s_, args):
            O_, Q_, T_ = (sub.g(x) for x in (nO, nQ, nT))
            A1, A2 = sub.g(a1), sub.g(a2)
            j = sub.step("g.join", [O_, Q_], f"join {nO}{nQ}")
            mm = sub.coords
            at = P.add_at(mm[nQ], P.sub(mm[nO], mm[nQ]), r2)
            D = sub.step("g.mark", [j, sub.g("k2"), O_, Q_, Q_, A2], f"mark {nD} where it meets the circle with centre {nQ}",
                         result=pt(nD, *at))
            sub.step("g.join", [O_, T_], f"join {nO}{nT}")
            sub.step("g.join", [Q_, T_], f"join {nQ}{nT}")
            if a2 == nT:
                r = radius(sub, "k2", Q_, T_, D, nQ, nT)
            else:
                r = sub.step("ax.trans", [radius(sub, "k2", Q_, A2, D, nQ, a2), radius(sub, "k2", Q_, A2, T_, nQ, a2)],
                             f"so {nQ}{nD} equals {nQ}{nT}")
            a = sub.step("I.20", [O_, T_, Q_], f"{nO}{nT}, {nT}{nQ} together are greater than {nO}{nQ}")
            w = sub.step("fig.seg_sum", [O_, D, Q_], f"{nD} is on {nO}{nQ}: {nO}{nQ} is {nO}{nD} and {nD}{nQ} together")
            a = sub.step("ax.subst", [a, w], f"so {nO}{nT}, {nT}{nQ} together are greater than {nO}{nD}, {nD}{nQ} together",
                         out=seg(nO, nQ))
            a = sub.step("ax.subst", [a, r], f"put {nT}{nQ} for its equal {nD}{nQ}", out=seg(nQ, nD))
            a = sub.step("ax.cancel", [a], f"take {nT}{nQ} from both: {nO}{nT} is greater than {nO}{nD}")
            if a1 != nT:
                a = sub.step("ax.subst", [a, radius(sub, "k1", O_, A1, T_, nO, a1)],
                             f"and {nO}{nT} equals the radius {nO}{a1}: so {nO}{a1} is greater than {nO}{nD}", out=seg(nO, nT))
            w = sub.step("def.circle", [sub.g("k1"), O_, A1 if a1 != nT else T_, D, a],
                         f"{nO}{nD} is less than the radius: {nD} is within the circle with centre {nO}")
            n = sub.step("def.III.3", [args[0], D], f"the circles touch without: {nD}, a point of the circle with centre {nQ}, is not within the other")
            sub.step("ax.absurd", [w, n], "impossible")
        nl = t.suppose(["not", P.line_fact(nO, nT, nQ)], fig, [touch_out],
                       f"suppose {nO}, {nT}, {nQ} were not in one straight line", argue)
        return t.step("ax.not_not", [nl], f"so {nO}{nQ} passes through {nT}: {nO}, {nT}, {nQ} are in one straight line")
