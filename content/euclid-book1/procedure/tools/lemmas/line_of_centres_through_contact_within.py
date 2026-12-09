"""Lemma (III.11, proved from Book I): where two circles touch one another within, the straight line joining their
centres, produced, falls on the point of contact (the touching entering by its definition, III Def. 3)."""


def line_of_centres_through_contact_within(t, k1, O, Q, T, touch_in, reason):
    """Two circles touch within at T: k1 (centre O) the greater, the less with centre Q, each drawn through T or
    through another point of it, as the touching names them (a circle drawn through another point has T on it by
    a step or a datum). The straight line from O through Q, produced, falls on T (III.11, proved from Book I).
    Suppose O, Q, T were not in one straight line: OQ produced beyond Q meets the less circle at D, and OD is OQ
    and QD together, that is OQ and QT, greater than OT (I.20): D would be without the greater circle, which the
    touching within forbids (III Def. 3). Returns the step stating O, Q, T in one straight line."""
    nO, nQ, nT = (x.value["pt"] for x in (O, Q, T))
    k1n, k2n = touch_in.value[1], touch_in.value[2]
    a1, a2 = k1n[1], k2n[1]
    with t.use("lem:line_of_centres_through_contact_within", reason, inputs=[k1, O, Q, T, touch_in]):
        m = t.coords
        nD = fresh_names(t, 1)[0]
        # the supposed figure (not drawn to scale): Q off the straight line OT
        u = P.sub(m[nT], m[nO])
        off = P.add_at(m[nO], (u[0] * 0.55 - u[1] * 0.35, u[1] * 0.55 + u[0] * 0.35), 0.5 * math.hypot(*u))
        c1, c2 = {"circle": [nO, a1]}, {"circle": [nQ, a2]}
        fig = {nO: pt(nO, *m[nO]), nT: pt(nT, *m[nT]), nQ: pt(nQ, *off), "k1": c1, "k2": c2}
        # a circle drawn through another point than T: that point, and T on the circle (its datum here)
        if a1 != nT:
            fig[a1] = pt(a1, *P.add_at(m[nO], P.sub(m[a1], m[nO]), math.dist(m[nO], m[nT])))
        if a2 != nT:
            r2 = math.dist(off, m[nT])
            w = P.sub(m[a2], m[nQ])
            fig[a2] = pt(a2, *P.add_at(off, w, r2))
        ons = [c for c, a in ((c1, a1), (c2, a2)) if a != nT]
        if ons:
            fig[nT] = dict(fig[nT], on=ons)

        def argue(sub, s_, args):
            O_, Q_, T_ = (sub.g(x) for x in (nO, nQ, nT))
            A1, A2 = sub.g(a1), sub.g(a2)
            ray = sub.produce(O_, Q_, f"produce {nO}{nQ} beyond {nQ}")
            mm = sub.coords
            d = P.sub(mm[nQ], mm[nO])
            at = P.add_at(mm[nQ], d, P.dist(mm[nQ], mm[nT]))
            D = sub.step("g.mark", [sub.g("k2"), ray, Q_, A2, O_, Q_], f"mark {nD} where it meets the less circle",
                         result=pt(nD, *at))
            sub.step("g.join", [Q_, T_], f"join {nQ}{nT}")
            sub.step("g.join", [O_, T_], f"join {nO}{nT}")
            if a2 == nT:
                r = sub.step("def.circle", [sub.g("k2"), Q_, T_, D], f"{nD} is on the less circle: {nQ}{nD} equals {nQ}{nT}")
            else:
                r1 = sub.step("def.circle", [sub.g("k2"), Q_, A2, D], f"{nD} is on the less circle: {nQ}{nD} equals {nQ}{a2}")
                r2_ = sub.step("def.circle", [sub.g("k2"), Q_, A2, T_], f"{nT} is on the less circle: {nQ}{nT} equals {nQ}{a2}")
                r = sub.step("ax.trans", [r1, r2_], f"so {nQ}{nD} equals {nQ}{nT}")
            a = sub.step("I.20", [O_, Q_, T_], f"{nO}{nQ}, {nQ}{nT} together are greater than {nO}{nT}")
            a = sub.step("ax.subst", [a, r], f"put {nQ}{nD} for its equal {nQ}{nT}", out=seg(nQ, nT))
            w = sub.step("fig.seg_sum", [O_, Q_, D], f"{nQ} is on {nO}{nD}: {nO}{nD} is {nO}{nQ} and {nQ}{nD} together")
            a = sub.step("ax.subst", [a, w], f"so {nO}{nD} is greater than {nO}{nT}", out=seg(nO, nQ))
            n = sub.step("def.III.3", [args[0], D], f"the less circle touches the greater within: {nD}, a point of it, is not without the greater")
            if a1 == nT:
                n = sub.step("def.circle", [sub.g("k1"), O_, T_, D, n], f"so {nO}{nD} is not greater than {nO}{nT}")
            else:
                n = sub.step("def.circle", [sub.g("k1"), O_, A1, D, n], f"so {nO}{nD} is not greater than the radius {nO}{a1}")
                e = sub.step("def.circle", [sub.g("k1"), O_, A1, T_], f"{nT} is on the greater circle: {nO}{nT} equals {nO}{a1}")
                a = sub.step("ax.subst", [a, e], f"and {nO}{nT} equals {nO}{a1}: so {nO}{nD} is greater than {nO}{a1}", out=seg(nO, nT))
            sub.step("ax.absurd", [a, n], "impossible")
        nl = t.suppose(["not", P.line_fact(nO, nQ, nT)], fig, [touch_in],
                       f"suppose {nO}, {nQ}, {nT} were not in one straight line", argue)
        return t.step("ax.not_not", [nl], f"so {nO}{nQ} produced falls on {nT}: {nO}, {nQ}, {nT} are in one straight line")
