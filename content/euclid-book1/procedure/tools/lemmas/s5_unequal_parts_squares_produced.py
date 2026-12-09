"""Lemma (Book II.10, proved from Book I by Euclid's own figure): if a straight line is bisected and a straight
line is added to it in a straight line, the square on the whole with the added straight line and the square on
the added straight line together are double of the square on the half and of the square on the straight line
made up of the half and the added straight line.

s5_unequal_parts_squares_produced(t, X, Y, O, Pt, half, reason, side=1, circle=None): O is the middle of XY (the
fact `half`, OX equal to OY) and P is a point of XY produced beyond Y. Writes the proof beneath one step named
"lem:bisected_line_produced_squares_double_half_and_whole" and returns the ref of its conclusion: the squares on
PX, PY together equal twice the square on OX and twice the square on OP. `side` says on which side of XY the
figure of the proof is drawn (1: the left of the direction X to Y); `circle`, a circle with centre O through X
that is drawn already, is used rather than drawn again.

The proof: at O draw OE at right angles to XY and equal to OX; join EX, EY; through E draw EF parallel to XP
and through P draw PF parallel to OE, meeting at F; EY and FP produced meet beyond Y and P at G (Post. 5); join
XG. Each of the angles OEX, OEY, OXE, OYE is half a right angle (I.5, I.32), so XEG is right; the angles at P
and F are right (I.29), and the angles PYG and FEG are half right (I.15, I.29), so PG equals PY and FG equals
FE (I.32, I.6); EF equals OP (I.34). Then the square on XG is the squares on XP, PG, that is on XP, PY (I.47);
and it is also the squares on XE, EG, that is twice the squares on OX and on EF, that is on OP (I.47)."""


def s5_unequal_parts_squares_produced(t, X, Y, O, Pt, half, reason, side=1, circle=None):
    x, y, o, p = (r.value["pt"] for r in (X, Y, O, Pt))
    S, A_ = P.sq, ang
    with t.use("lem:bisected_line_produced_squares_double_half_and_whole", reason), s5_own_figure(t, [X, Y, O, Pt] + ([circle] if circle else [])):
        new = lambda: trace_fresh(t, 1)[0]
        m = t.coords
        r = math.dist(m[o], m[x])
        base = [O, X, Y] if side == 1 else [O, Y, X]
        nK = new()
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
        # twice the angle OYE is a right angle
        hYo = t.step("ax.subst", [hY, i5Y], f"the angle {o}{y}{nE} equals the angle {o}{nE}{y}: so twice the angle {o}{y}{nE} is a right angle",
                     out=A_(o, nE, y))
        hYo = t.step("ax.subst", [hYo, i5Y], "and again", out=A_(o, nE, y))
        # through E the parallel to XP, through P the parallel to OE, meeting at F
        nN = new()
        N = free_point(t, "c.I31.line", [E, X, Pt], nN, f"through {nE} draw {nE}{nN} parallel to {x}{p}")
        nM = new()
        M = free_point(t, "c.I31.line", [Pt, O, E], nM, f"through {p} draw {p}{nM} parallel to {o}{nE}")
        nF = new()
        F = line_meet(t, E, N, Pt, M, nF)
        pEF = t.step("fig.par_on_line", [pick(N, N.value["facts"][0]), E, N, F], f"{nF} is on {nE}{nN}, so {nE}{nF} is parallel to {x}{p}")
        pPF = t.step("fig.par_on_line", [pick(M, M.value["facts"][0]), Pt, M, F], f"{nF} is on {p}{nM}, so {p}{nF} is parallel to {o}{nE}")
        # EY and FP produced meet beyond Y and P, at G
        nG = new()
        G = line_meet(t, E, Y, F, Pt, nG)
        t.step("g.join", [X, G], f"join {x}{nG}")
        # the right angles at P and F
        s = t.step("I.29.int", [pPF, O, E, Pt, F, O, Pt],
                   f"{o}{p} falls on the parallels {o}{nE}, {p}{nF}: the angles {nE}{o}{p}, {o}{p}{nF} together equal two right angles")
        s = t.step("ax.subst", [s, t.step("ax.trans", [t.step("fig.same_angle", [Y, O, E, Pt], f"{p} is on {o}{y}, so the angle {y}{o}{nE} is the angle {p}{o}{nE}"), rY],
                                          f"so the angle {p}{o}{nE} is a right angle")],
                   f"the angle {nE}{o}{p} is a right angle", out=A_(nE, o, p))
        rPF = t.step("ax.cancel", [s], f"take a right angle from both: the angle {o}{p}{nF} is a right angle")
        s = t.step("I.13", [Y, Pt, F, G], f"{y}{p} stands on {nF}{nG}: the angles {y}{p}{nF}, {y}{p}{nG} together equal two right angles")
        s = t.step("ax.subst", [s, t.step("ax.trans", [t.step("fig.same_angle", [O, Pt, F, Y], f"{y} is on {p}{o}, so the angle {o}{p}{nF} is the angle {y}{p}{nF}"), rPF],
                                          f"so the angle {y}{p}{nF} is a right angle")],
                   f"the angle {y}{p}{nF} is a right angle", out=A_(y, p, nF))
        rP = t.step("ax.cancel", [s], f"take a right angle from both: the angle {y}{p}{nG} is a right angle")
        s = t.step("I.29.int", [pEF, F, E, X, O, F, Pt],
                   f"{nF}{p} falls on the parallels {nE}{nF}, {x}{p}: the angles {nE}{nF}{p}, {nF}{p}{o} together equal two right angles")
        s = t.step("ax.subst", [s, rPF], f"the angle {nF}{p}{o} is a right angle", out=A_(nF, p, o))
        rF = t.step("ax.cancel", [s], f"take a right angle from both: the angle {nE}{nF}{p} is a right angle")
        rF = t.step("ax.trans", [t.step("fig.same_angle", [Pt, F, E, G], f"{nG} is on {nF}{p}, so the angle {nE}{nF}{p} is the angle {nE}{nF}{nG}"), rF],
                    f"so the angle {nE}{nF}{nG} is a right angle")
        # the half right angles at Y (in the triangle Y P G) and at E (in the triangle E F G)
        v15 = t.step("I.15", [O, Pt, E, G, Y], f"{o}{p} and {nE}{nG} cut one another at {y}: the vertical angles {o}{y}{nE} and {p}{y}{nG} are equal")
        hYG = t.step("ax.subst", [hYo, v15], f"so twice the angle {p}{y}{nG} is a right angle", out=A_(o, y, nE))
        hYG = t.step("ax.subst", [hYG, v15], "and again", out=A_(o, y, nE))
        alt = t.step("I.29.alt", [pEF, F, E, X, O, E, Y],
                     f"{nE}{y} falls on the parallels {nE}{nF}, {x}{p}: the alternate angles {nF}{nE}{y} and {nE}{y}{o} are equal")
        hEG = t.step("ax.subst", [hYo, alt], f"so twice the angle {nF}{nE}{y} is a right angle", out=A_(o, y, nE))
        hEG = t.step("ax.subst", [hEG, alt], "and again", out=A_(o, y, nE))
        sg = t.step("fig.same_angle", [Y, E, F, G], f"{nG} is on {nE}{y}, so the angle {nF}{nE}{y} is the angle {nF}{nE}{nG}")
        hEG = t.step("ax.subst", [hEG, sg], f"so twice the angle {nF}{nE}{nG} is a right angle", out=A_(nF, nE, y))
        hEG = t.step("ax.subst", [hEG, sg], "and again", out=A_(nF, nE, y))

        def isosceles(V, W, U, rW, hv, why):
            """The triangle V W U, right-angled at W, with twice the angle at V a right angle: WV equals WU."""
            v, w_, u = (r.value["pt"] for r in (V, W, U))
            s = t.step("I.32.sum", [W, V, U], f"the three angles of the triangle {w_}{v}{u} together equal two right angles")
            s = t.step("ax.subst", [s, rW], f"the angle at {w_} is a right angle", out=A_(v, w_, u))
            s = t.step("ax.cancel", [s], f"take a right angle from both: the angles at {v} and {u} together make a right angle")
            s = t.step("ax.trans", [s, hv], f"and twice the angle at {v} makes a right angle")
            s = t.step("ax.cancel", [s], f"take the angle at {v} from both: the angle {w_}{u}{v} equals the angle {w_}{v}{u}")
            return t.step("I.6", [s], why)

        ePG = isosceles(Y, Pt, G, rP, hYG, f"the angles at {y} and {nG} of the triangle {y}{p}{nG} are equal: {p}{y} equals {p}{nG}")
        eFG = isosceles(E, F, G, rF, hEG, f"the angles at {nE} and {nG} of the triangle {nE}{nF}{nG} are equal: {nF}{nE} equals {nF}{nG}")
        pEFop = t.step("fig.par_on_line", [pEF, X, Pt, O], f"{o} is on {x}{p}, so {nE}{nF} is parallel to {o}{p}")
        pg = t.step("def.parallelogram_from", [O, Pt, F, E, pEFop, pPF],
                    f"{o}{p} is parallel to {nE}{nF} and {p}{nF} to {o}{nE}: {o}{p}{nF}{nE} is a parallelogram")
        k = t.step("I.34", [pg], f"the opposite sides of the parallelogram are equal: {nE}{nF} equals {o}{p}")
        sq = t.step("lem.sq_of_equal", [pick(k, next(f for f in P.facts_of(k.value) if f == eq([seg(nE, nF)], [seg(o, p)])))],
                    f"so the squares on {nE}{nF} and {o}{p} are equal")
        # the squares
        rXPG = t.step("ax.trans", [t.step("fig.same_angle", [Y, Pt, G, X], f"{x} is on {p}{y}, so the angle {y}{p}{nG} is the angle {x}{p}{nG}"), rP],
                      f"so the angle {x}{p}{nG} is a right angle")
        q1 = t.step("I.47", [rXPG], f"the square on {x}{nG} equals the squares on {x}{p}, {p}{nG}")
        q1 = t.step("ax.subst", [q1, t.step("lem.sq_of_equal", [ePG], f"{p}{nG} equals {p}{y}, so their squares are equal")],
                    f"so the square on {x}{nG} equals the squares on {x}{p}, {p}{y}", out=S(p, nG))
        rXEG = t.step("ax.trans", [t.step("fig.same_angle", [Y, E, X, G], f"{nG} is on {nE}{y}, so the angle {x}{nE}{y} is the angle {x}{nE}{nG}"), rE],
                      f"so the angle {x}{nE}{nG} is a right angle")
        q2 = t.step("I.47", [rXEG], f"the square on {x}{nG} equals the squares on {x}{nE}, {nE}{nG}")
        q3 = t.step("I.47", [rX], f"the square on {x}{nE} equals the squares on {x}{o}, {o}{nE}")
        q3 = t.step("ax.subst", [q3, t.step("lem.sq_of_equal", [eOE], f"{o}{nE} equals {o}{x}, so their squares are equal")],
                    f"so the square on {x}{nE} is twice the square on {o}{x}", out=S(o, nE))
        q4 = t.step("I.47", [rF], f"the square on {nE}{nG} equals the squares on {nE}{nF}, {nF}{nG}")
        q4 = t.step("ax.subst", [q4, t.step("lem.sq_of_equal", [eFG], f"{nF}{nG} equals {nF}{nE}, so their squares are equal")],
                    f"so the square on {nE}{nG} is twice the square on {nE}{nF}", out=S(nF, nG))
        q4 = t.step("ax.subst", [q4, sq], f"so the square on {nE}{nG} is twice the square on {o}{p}", out=S(nE, nF))
        q4 = t.step("ax.subst", [q4, sq], "and again", out=S(nE, nF))
        s = t.step("ax.subst", [q2, q3], f"the square on {x}{nG} is twice the square on {o}{x} and the square on {nE}{nG}", out=S(x, nE))
        s = t.step("ax.subst", [s, q4], f"and so twice the squares on {o}{x} and on {o}{p}", out=S(nE, nG))
        return t.step("ax.trans", [q1, s], f"so the squares on {x}{p}, {p}{y} together are twice the squares on {o}{x} and on {o}{p}")
