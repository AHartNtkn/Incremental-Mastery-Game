"""Lemma (Book II.9, proved from Book I by Euclid's own figure): if a straight line is cut into equal and into
unequal parts, the squares on the unequal parts are together double of the square on the half and of the square
on the straight line between the points of section.

s5_unequal_parts_squares(t, X, Y, O, Pt, half, reason): O is the middle of XY (the fact `half`, OX equal to OY)
and P is a point of XY between O and Y. Writes the proof beneath one step named
"lem:unequal_parts_squares_double_half_and_between" and returns the ref of its conclusion: the squares on PX,
PY together equal twice the square on OX and twice the square on OP. `side` says on which side of XY the figure
of the proof is drawn (1: the left of the direction X to Y); `circle`, a circle with centre O through X that is
drawn already, is used rather than drawn again.

The proof: at O draw OE at right angles to XY and equal to OX; join EX, EY; through P draw PF parallel to OE,
meeting EY at F, and through F draw FG parallel to XY, meeting OE at G; join XF. Each of the angles OEX, OEY is
half a right angle (I.5, I.32), so XEY is right; EGF and FPY are right (I.29), so GF equals GE and PF equals
PY (I.32, I.6). Then the square on XF is the squares on XP, PF (I.47), that is on XP, PY; and it is also the
squares on XE, EF, that is twice the squares on OX and on GF (I.47), and GF equals OP (I.34)."""


def s5_unequal_parts_squares(t, X, Y, O, Pt, half, reason, side=1, circle=None):
    x, y, o, p = (r.value["pt"] for r in (X, Y, O, Pt))
    S, A_ = P.sq, ang
    with t.use("lem:unequal_parts_squares_double_half_and_between", reason), s5_own_figure(t, [X, Y, O, Pt] + ([circle] if circle else [])):
        new = lambda: trace_fresh(t, 1)[0]
        nK, nE = new(), None
        m = t.coords
        r = math.dist(m[o], m[x])
        base = [O, X, Y] if side == 1 else [O, Y, X]
        u = P.WANT["c.I11"]([b.value for b in base], nK)[0]
        d = (u[0] - m[o][0], u[1] - m[o][1])
        k = r / math.hypot(*d)
        E0 = (m[o][0] + k * d[0], m[o][1] + k * d[1])
        K = free_point(t, "c.I11", base, nK, f"at {o} draw {o}{nK} at right angles to {x}{y}", avoid=[E0], past=[E0])
        jK = t.step("g.join", [O, K], f"join {o}{nK}")
        c = circle or t.step("g.circle", [O, X], f"with centre {o} and distance {o}{x} describe a circle")
        nE = new()
        E = t.step("g.mark", [c, jK, O, X, O, K], f"mark {nE} where the circle meets {o}{nK}", result=pt(nE, *E0))
        eOE = t.step("def.circle", [c, O, X, E], f"{nE} is on the circle with centre {o} through {x}: {o}{nE} equals {o}{x}")
        eOEY = t.step("ax.trans", [eOE, half], f"{o}{x} equals {o}{y}, so {o}{nE} equals {o}{y}")
        t.step("g.join", [E, X], f"join {nE}{x}")
        t.step("g.join", [E, Y], f"join {nE}{y}")
        V1, V2 = (X, Y) if side == 1 else (Y, X)
        v1, v2 = V1.value["pt"], V2.value["pt"]
        s = t.step("fig.same_angle", [K, O, V1, E], f"{nE} is on {o}{nK}, so the angle {v1}{o}{nE} is the angle {v1}{o}{nK}")
        r1 = t.step("ax.trans", [s, pick(K, K.value["facts"][0])], f"so the angle {v1}{o}{nE} is a right angle")
        s = t.step("I.13", [E, O, X, Y], f"{nE}{o} stands on {x}{y}: the angles {nE}{o}{x}, {nE}{o}{y} together equal two right angles")
        s = t.step("ax.subst", [s, r1], f"the angle {nE}{o}{v1} is a right angle", out=A_(nE, o, v1))
        r2 = t.step("ax.cancel", [s], f"take a right angle from both: the angle {nE}{o}{v2} is a right angle")
        rX, rY = (r1, r2) if side == 1 else (r2, r1)

        def half_right(V, rV, eq_):
            """In the triangle V O E, right-angled at O with OV equal to OE: twice the angle OEV is a right angle."""
            v = V.value["pt"]
            i5 = t.step("I.5", [eq_], f"{o}{v} equals {o}{nE}: the angles {o}{v}{nE} and {o}{nE}{v} are equal")
            s = t.step("I.32.sum", [O, V, E], f"the three angles of the triangle {o}{v}{nE} together equal two right angles")
            s = t.step("ax.subst", [s, rV], f"the angle at {o} is a right angle", out=A_(v, o, nE))
            s = t.step("ax.cancel", [s], f"take a right angle from both: the angles {o}{v}{nE}, {o}{nE}{v} together make a right angle")
            return i5, t.step("ax.subst", [s, i5], f"they are equal: so twice the angle {o}{nE}{v} is a right angle", out=A_(o, v, nE))

        _, hX = half_right(X, rX, eOE)
        i5Y, hY = half_right(Y, rY, eOEY)
        w = t.step("fig.ang_sum", [X, E, Y, O], f"{nE}{o} lies within the angle {x}{nE}{y}: it is made up of the angles {x}{nE}{o}, {o}{nE}{y}")
        w = t.step("ax.doubles", [w], f"so twice the angle {x}{nE}{y} is twice the angles {x}{nE}{o}, {o}{nE}{y}")
        w = t.step("ax.subst", [w, hX], f"twice the angle {x}{nE}{o} is a right angle", out=A_(x, nE, o))
        w = t.step("ax.subst", [w, hY], f"and so is twice the angle {o}{nE}{y}: twice the angle {x}{nE}{y} is two right angles", out=A_(o, nE, y))
        rE = t.step("ax.halves", [w], f"halves of equals are equal: the angle {x}{nE}{y} is a right angle")
        nM = new()
        M = free_point(t, "c.I31.line", [Pt, O, E], nM, f"through {p} draw {p}{nM} parallel to {o}{nE}")
        nF = new()
        F = line_meet(t, Pt, M, E, Y, nF)
        nN = new()
        N = free_point(t, "c.I31.line", [F, X, Y], nN, f"through {nF} draw {nF}{nN} parallel to {x}{y}")
        nG = new()
        G = line_meet(t, F, N, O, E, nG)
        t.step("g.join", [X, F], f"join {x}{nF}")
        pPF = t.step("fig.par_on_line", [pick(M, M.value["facts"][0]), Pt, M, F], f"{nF} is on {p}{nM}, so {p}{nF} is parallel to {o}{nE}")
        pGF = t.step("fig.par_on_line", [pick(N, N.value["facts"][0]), F, N, G], f"{nG} is on {nF}{nN}, so {nF}{nG} is parallel to {x}{y}")
        # the right angles at P and at G
        e1 = t.step("I.29.ext", [pPF, Pt, F, O, E, Pt, O, Y],
                    f"{x}{y} falls on the parallels {p}{nF}, {o}{nE}: the exterior angle {y}{p}{nF} equals the interior opposite angle {p}{o}{nE}")
        s = t.step("fig.same_angle", [Y, O, E, Pt], f"{p} is on {o}{y}, so the angle {p}{o}{nE} is the angle {y}{o}{nE}")
        s = t.step("ax.trans", [e1, s], f"so the angle {y}{p}{nF} equals the angle {y}{o}{nE}")
        rP = t.step("ax.trans", [s, rY], f"which is a right angle: the angle {nF}{p}{y} is a right angle")
        e2 = t.step("I.29.ext", [pGF, G, F, O, Y, G, O, E],
                    f"{o}{nE} falls on the parallels {nG}{nF}, {o}{y}: the exterior angle {nE}{nG}{nF} equals the interior opposite angle {nG}{o}{y}")
        s = t.step("fig.same_angle", [E, O, Y, G], f"{nG} is on {o}{nE}, so the angle {nG}{o}{y} is the angle {nE}{o}{y}")
        s = t.step("ax.trans", [e2, s], f"so the angle {nE}{nG}{nF} equals the angle {nE}{o}{y}")
        rG = t.step("ax.trans", [s, rY], f"which is a right angle: the angle {nE}{nG}{nF} is a right angle")

        def isosceles(V, W, U, rW, same, hv, why):
            """The triangle V W U, right-angled at W, with twice the angle at V a right angle: WV equals WU."""
            v, w_, u = (r.value["pt"] for r in (V, W, U))
            h = hv
            for sm in same:
                h = t.step("ax.subst", [h, sm[0]], sm[1], out=sm[2])
                h = t.step("ax.subst", [h, sm[0]], "and again", out=sm[2])
            s = t.step("I.32.sum", [W, V, U], f"the three angles of the triangle {w_}{v}{u} together equal two right angles")
            s = t.step("ax.subst", [s, rW], f"the angle at {w_} is a right angle", out=A_(v, w_, u))
            s = t.step("ax.cancel", [s], f"take a right angle from both: the angles at {v} and {u} together make a right angle")
            s = t.step("ax.trans", [s, h], f"and twice the angle at {v} makes a right angle")
            s = t.step("ax.cancel", [s], f"take the angle at {v} from both: the angle {w_}{u}{v} equals the angle {w_}{v}{u}")
            return t.step("I.6", [s], why)

        sG1 = t.step("fig.same_angle", [O, E, Y, G], f"{nG} is on {nE}{o}, so the angle {o}{nE}{y} is the angle {nG}{nE}{y}")
        sG2 = t.step("fig.same_angle", [Y, E, G, F], f"{nF} is on {nE}{y}, so the angle {nG}{nE}{y} is the angle {nG}{nE}{nF}")
        eGF = isosceles(E, G, F, rG, [(sG1, f"the angle {o}{nE}{y} is the angle {nG}{nE}{y}", A_(o, nE, y)),
                                      (sG2, f"which is the angle {nG}{nE}{nF}", A_(nG, nE, y))], hY,
                        f"the angles at {nE} and {nF} of the triangle {nE}{nG}{nF} are equal: {nG}{nE} equals {nG}{nF}")
        h = t.step("ax.subst", [hY, i5Y], f"the angle {o}{y}{nE} equals the angle {o}{nE}{y}: so twice the angle {o}{y}{nE} is a right angle",
                   out=A_(o, nE, y))
        h = t.step("ax.subst", [h, i5Y], "and again", out=A_(o, nE, y))
        sP1 = t.step("fig.same_angle", [O, Y, E, Pt], f"{p} is on {y}{o}, so the angle {o}{y}{nE} is the angle {p}{y}{nE}")
        sP2 = t.step("fig.same_angle", [E, Y, Pt, F], f"{nF} is on {y}{nE}, so the angle {p}{y}{nE} is the angle {p}{y}{nF}")
        ePF = isosceles(Y, Pt, F, rP, [(sP1, f"the angle {o}{y}{nE} is the angle {p}{y}{nE}", A_(o, y, nE)),
                                      (sP2, f"which is the angle {p}{y}{nF}", A_(p, y, nE))], h,
                        f"the angles at {y} and {nF} of the triangle {y}{p}{nF} are equal: {p}{y} equals {p}{nF}")
        # the squares
        s = t.step("I.13", [F, Pt, X, Y], f"{nF}{p} stands on {x}{y}: the angles {nF}{p}{x}, {nF}{p}{y} together equal two right angles")
        s = t.step("ax.subst", [s, rP], f"the angle {nF}{p}{y} is a right angle", out=A_(nF, p, y))
        rPX = t.step("ax.cancel", [s], f"take a right angle from both: the angle {nF}{p}{x} is a right angle")
        q1 = t.step("I.47", [rPX], f"the square on {x}{nF} equals the squares on {x}{p}, {p}{nF}")
        q1 = t.step("ax.subst", [q1, t.step("lem.sq_of_equal", [ePF], f"{p}{nF} equals {p}{y}, so their squares are equal")],
                    f"so the square on {x}{nF} equals the squares on {x}{p}, {p}{y}", out=S(p, nF))
        s = t.step("fig.same_angle", [Y, E, X, F], f"{nF} is on {nE}{y}, so the angle {x}{nE}{nF} is the angle {x}{nE}{y}")
        rEF = t.step("ax.trans", [s, rE], f"so the angle {x}{nE}{nF} is a right angle")
        q2 = t.step("I.47", [rEF], f"the square on {x}{nF} equals the squares on {x}{nE}, {nE}{nF}")
        q3 = t.step("I.47", [rX], f"the square on {x}{nE} equals the squares on {x}{o}, {o}{nE}")
        q3 = t.step("ax.subst", [q3, t.step("lem.sq_of_equal", [eOE], f"{o}{nE} equals {o}{x}, so their squares are equal")],
                    f"so the square on {x}{nE} is twice the square on {o}{x}", out=S(o, nE))
        q4 = t.step("I.47", [rG], f"the square on {nE}{nF} equals the squares on {nE}{nG}, {nG}{nF}")
        q4 = t.step("ax.subst", [q4, t.step("lem.sq_of_equal", [eGF], f"{nG}{nE} equals {nG}{nF}, so their squares are equal")],
                    f"so the square on {nE}{nF} is twice the square on {nG}{nF}", out=S(nE, nG))
        pg = t.step("def.parallelogram_from", [O, Pt, F, G, pPF, pGF],
                    f"{o}{p} is parallel to {nG}{nF} and {p}{nF} to {o}{nG}: {o}{p}{nF}{nG} is a parallelogram")
        k = t.step("I.34", [pg], f"the opposite sides of the parallelogram are equal: {nG}{nF} equals {o}{p}")
        sq = t.step("lem.sq_of_equal", [pick(k, next(f for f in P.facts_of(k.value) if f == eq([seg(nG, nF)], [seg(o, p)])))],
                    f"so the squares on {nG}{nF} and {o}{p} are equal")
        q4 = t.step("ax.subst", [q4, sq], f"so the square on {nE}{nF} is twice the square on {o}{p}", out=S(nG, nF))
        q4 = t.step("ax.subst", [q4, sq], "and again", out=S(nG, nF))
        s = t.step("ax.subst", [q2, q3], f"the square on {x}{nF} is twice the square on {o}{x} and the square on {nE}{nF}", out=S(x, nE))
        s = t.step("ax.subst", [s, q4], f"and so twice the squares on {o}{x} and on {o}{p}", out=S(nE, nF))
        return t.step("ax.trans", [q1, s], f"so the squares on {x}{p}, {p}{y} together are twice the squares on {o}{x} and on {o}{p}")
