# Lemmas of the s6 solutions (tools/lemmas/): the straight line touching a circle (Book III's notion, entering by
# its definition, III Def. 2) and what Book I proves of it.


def s6_tangents_from_a_point(t, c, V, T1, T2, r1, r2, e12, reason):
    """V without the circle with centre c; the straight lines from V touch it at T1 and T2, so that the angles
    cT1V and cT2V are right angles (r1, r2), and cT1 equals cT2 (e12, radii). Then VT1 equals VT2, and the angles
    T1Vc, T2Vc are equal (the two tangents from a point are equal and equally inclined to the straight line to the
    centre): the base angles of the isosceles triangle cT1T2 taken from the right angles leave equal angles at
    T1 and T2 in the triangle VT1T2 (I.5, I.6), and then I.8. Returns the two steps."""
    nc, nV, n1, n2 = (x.value["pt"] for x in (c, V, T1, T2))
    with t.use("lem:tangents_from_a_point_equal", reason):
        t.step("g.join", [T1, T2], f"join {n1}{n2}")
        a1 = t.step("I.5", [e12], f"{nc}{n1} equals {nc}{n2}: the angles {nc}{n1}{n2}, {nc}{n2}{n1} at the base of the triangle {nc}{n1}{n2} are equal")
        w1 = t.step("fig.ang_sum", [c, T1, V, T2], f"{n1}{n2} lies within the angle {nc}{n1}{nV}: it is the angles {nc}{n1}{n2}, {n2}{n1}{nV} together")
        w2 = t.step("fig.ang_sum", [c, T2, V, T1], f"{n2}{n1} lies within the angle {nc}{n2}{nV}: it is the angles {nc}{n2}{n1}, {n1}{n2}{nV} together")
        q = t.step("ax.trans", [r1, r2], f"the angles {nc}{n1}{nV}, {nc}{n2}{nV} are right angles, so they are equal")
        q = t.step("ax.subst", [q, w1], f"put its parts for the angle {nc}{n1}{nV}", out=ang(nc, n1, nV))
        q = t.step("ax.subst", [q, w2], f"and for the angle {nc}{n2}{nV}", out=ang(nc, n2, nV))
        q = t.step("ax.subtract", [q, a1], f"take away the equal angles {nc}{n1}{n2}, {nc}{n2}{n1}: the angles {n2}{n1}{nV}, {n1}{n2}{nV} are equal",
                   result=eq([ang(n2, n1, nV)], [ang(n1, n2, nV)]))
        e = t.step("I.6", [q], f"the angles at {n1} and {n2} of the triangle {nV}{n1}{n2} are equal, so {nV}{n1} equals {nV}{n2}")
        if not t.drawn(nV, nc):
            t.step("g.join", [V, c], f"join {nV}{nc}")
        cm = t.step("ax.common", [V, c], f"{nV}{nc} is common to the triangles {nV}{n1}{nc}, {nV}{n2}{nc}")
        b = t.step("I.8", [cm, e, e12], f"{nc}{nV}, {nV}{n1} equal {nc}{nV}, {nV}{n2} and the base {nc}{n1} equals the base {nc}{n2}: the angles {n1}{nV}{nc}, {n2}{nV}{nc} are equal")
        return e, b


def s6_centres_in_line_with_contact(t, k1, O, Q, T, touch_in, reason):
    """Two circles touch within at T: k1 (centre O, drawn through T) the greater, the less with centre Q, drawn
    through T. The straight line from O through Q, produced, falls on T (III.11, proved from Book I). Suppose O, Q,
    T were not in one straight line: OQ produced beyond Q meets the less circle at D, and OD is OQ and QD
    together, that is OQ and QT, greater than OT (I.20): D would be without the greater circle, which the
    touching within forbids (III Def. 3). Returns the step stating O, Q, T in one straight line."""
    nO, nQ, nT = (x.value["pt"] for x in (O, Q, T))
    k1n, k2n = touch_in.value[1], touch_in.value[2]
    with t.use("lem:line_of_centres_through_contact", reason):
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
