"""Lemma (III.11, proved from Book I): where two circles touch one another within, the straight line joining their
centres, produced, falls on the point of contact (the touching entering by its definition, III Def. 3)."""


def line_of_centres_through_contact(t, k1, O, Q, T, touch_in, reason):
    """Two circles touch within at T: k1 (centre O, drawn through T) the greater, the less with centre Q, drawn
    through T. The straight line from O through Q, produced, falls on T (III.11, proved from Book I). Suppose O, Q,
    T were not in one straight line: OQ produced beyond Q meets the less circle at D, and OD is OQ and QD
    together, that is OQ and QT, greater than OT (I.20): D would be without the greater circle, which the
    touching within forbids (III Def. 3). Returns the step stating O, Q, T in one straight line."""
    nO, nQ, nT = (x.value["pt"] for x in (O, Q, T))
    k1n, k2n = touch_in.value[1], touch_in.value[2]
    with t.use("lem:line_of_centres_through_contact", reason, inputs=[k1, O, Q, T, touch_in]):
        m = t.coords
        nD = fresh_names(t, 1)[0]
        # the supposed figure (not drawn to scale): Q off the straight line OT
        u = P.sub(m[nT], m[nO])
        off = P.add_at(m[nO], (u[0] * 0.55 - u[1] * 0.35, u[1] * 0.55 + u[0] * 0.35), 0.5 * math.hypot(*u))
        fig = {nO: pt(nO, *m[nO]), nT: pt(nT, *m[nT]), nQ: pt(nQ, *off),
               "k1": {"circle": [nO, nT]}, "k2": {"circle": [nQ, nT]}}

        def argue(sub, s_, args):
            O_, Q_, T_ = (sub.g(x) for x in (nO, nQ, nT))
            ray = sub.produce(O_, Q_, f"produce {nO}{nQ} beyond {nQ}")
            mm = sub.coords
            d = P.sub(mm[nQ], mm[nO])
            at = P.add_at(mm[nQ], d, P.dist(mm[nQ], mm[nT]))
            D = sub.step("g.mark", [sub.g("k2"), ray, Q_, T_, O_, Q_], f"mark {nD} where it meets the less circle",
                         result=pt(nD, *at))
            sub.step("g.join", [Q_, T_], f"join {nQ}{nT}")
            sub.step("g.join", [O_, T_], f"join {nO}{nT}")
            r = sub.step("def.circle", [sub.g("k2"), Q_, T_, D], f"{nD} is on the less circle: {nQ}{nD} equals {nQ}{nT}")
            a = sub.step("I.20", [O_, Q_, T_], f"{nO}{nQ}, {nQ}{nT} together are greater than {nO}{nT}")
            a = sub.step("ax.subst", [a, r], f"put {nQ}{nD} for its equal {nQ}{nT}", out=seg(nQ, nT))
            w = sub.step("fig.seg_sum", [O_, Q_, D], f"{nQ} is on {nO}{nD}: {nO}{nD} is {nO}{nQ} and {nQ}{nD} together")
            a = sub.step("ax.subst", [a, w], f"so {nO}{nD} is greater than {nO}{nT}", out=seg(nO, nQ))
            n = sub.step("def.III.3", [args[0], D], f"the less circle touches the greater within: {nD}, a point of it, is not without the greater")
            n = sub.step("def.circle", [sub.g("k1"), O_, T_, D, n], f"so {nO}{nD} is not greater than {nO}{nT}")
            sub.step("ax.absurd", [a, n], "impossible")
        nl = t.suppose(["not", P.line_fact(nO, nQ, nT)], fig, [touch_in],
                       f"suppose {nO}, {nQ}, {nT} were not in one straight line", argue)
        return t.step("ax.not_not", [nl], f"so {nO}{nQ} produced falls on {nT}: {nO}, {nQ}, {nT} are in one straight line")
