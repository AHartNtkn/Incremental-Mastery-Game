"""Lemma (Book II.10, proved from Book I by Euclid's own figure): if a straight line is bisected and a straight
line is added to it in a straight line, the square on the whole with the added straight line and the square on
the added straight line together are double of the square on the half and of the square on the straight line
made up of the half and the added straight line.

bisected_line_produced_squares_double_half_and_whole(t, X, Y, O, Pt, half, reason, side=1, circle=None): O is the
middle of XY (the fact `half`, OX equal to OY) and P is a point of XY produced beyond Y. Returns the ref of its
conclusion: the squares on
PX, PY together equal twice the square on OX and twice the square on OP. `side` says on which side of XY the
figure of the proof is drawn (1: the left of the direction X to Y); `circle`, a circle with centre O through X
that is drawn already, is used rather than drawn again.

The proof: at O draw OE at right angles to XY and equal to OX; join EX, EY; through E draw EF parallel to XP
and through P draw PF parallel to OE, meeting at F; EY and FP produced meet beyond Y and P at G (Post. 5); join
XG. Each of the angles OEX, OEY, OXE, OYE is half a right angle (I.5, I.32), so XEG is right; the angles at P
and F are right (I.29), and the angles PYG and FEG are half right (I.15, I.29), so PG equals PY and FG equals
FE (I.32, I.6); EF equals OP (I.34). Then the square on XG is the squares on XP, PG, that is on XP, PY (I.47);
and it is also the squares on XE, EG, that is twice the squares on OX and on EF, that is on OP (I.47)."""



def bisected_line_produced_squares_double_half_and_whole(t, X, Y, O, Pt, half, reason, side=1, circle=None):
    x, y, o, p = (r.value["pt"] for r in (X, Y, O, Pt))
    S, A_ = P.sq, ang
    with t.use("lem:bisected_line_produced_squares_double_half_and_whole", reason,
               inputs=[X, Y, O, Pt, half] + ([circle] if circle is not None else [])):
        h = right_isosceles_on_half(t, X, Y, O, half, side == 1, circle)
        E, nE, eOE, rX, rY, i5Y, hY, rE = (h[k] for k in ("E", "nE", "eOE", "rX", "rY", "i5Y", "hY", "rE"))
        # twice the angle OYE is a right angle
        hYo = t.step("ax.subst", [hY, i5Y], f"the angle {o}{y}{nE} equals the angle {o}{nE}{y}: so twice the angle {o}{y}{nE} is a right angle",
                     out=A_(o, nE, y))
        hYo = t.step("ax.subst", [hYo, i5Y], "and again", out=A_(o, nE, y))
        # through E the parallel to XP, through P the parallel to OE, meeting at F
        nN, nM, nF, nG = fresh_names(t, 4)
        N = free_point(t, "c.I31.line", [E, X, Pt], nN, f"through {nE} draw {nE}{nN} parallel to {x}{p}")
        M = free_point(t, "c.I31.line", [Pt, O, E], nM, f"through {p} draw {p}{nM} parallel to {o}{nE}")
        F = line_meet(t, E, N, Pt, M, nF)
        pEF = t.step("fig.par_on_line", [pick(N, N.value["facts"][0]), E, N, F], f"{nF} is on {nE}{nN}, so {nE}{nF} is parallel to {x}{p}")
        pPF = t.step("fig.par_on_line", [pick(M, M.value["facts"][0]), Pt, M, F], f"{nF} is on {p}{nM}, so {p}{nF} is parallel to {o}{nE}")
        # EY and FP produced meet beyond Y and P, at G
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

        ePG = isosceles_from_half_right(t, Y, Pt, G, rP, hYG, f"the angles at {y} and {nG} of the triangle {y}{p}{nG} are equal: {p}{y} equals {p}{nG}")
        eFG = isosceles_from_half_right(t, E, F, G, rF, hEG, f"the angles at {nE} and {nG} of the triangle {nE}{nF}{nG} are equal: {nF}{nE} equals {nF}{nG}")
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
