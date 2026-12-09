"""Lemma (Book II.9, proved from Book I by Euclid's own figure): if a straight line is cut into equal and into
unequal parts, the squares on the unequal parts are together double of the square on the half and of the square
on the straight line between the points of section.

unequal_parts_squares_double_half_and_between(t, X, Y, O, Pt, half, reason, side=1, circle=None): O is the middle
of XY (the fact `half`, OX equal to OY) and P is a point of XY between O and Y. Returns the ref of its conclusion:
the squares on PX, PY together equal twice the square on OX and twice the square on OP. `side` says on which side of XY the figure
of the proof is drawn (1: the left of the direction X to Y); `circle`, a circle with centre O through X that is
drawn already, is used rather than drawn again.

The proof: at O draw OE at right angles to XY and equal to OX; join EX, EY; through P draw PF parallel to OE,
meeting EY at F, and through F draw FG parallel to XY, meeting OE at G; join XF. Each of the angles OEX, OEY is
half a right angle (I.5, I.32), so XEY is right; EGF and FPY are right (I.29), so GF equals GE and PF equals
PY (I.32, I.6). Then the square on XF is the squares on XP, PF (I.47), that is on XP, PY; and it is also the
squares on XE, EF, that is twice the squares on OX and on GF (I.47), and GF equals OP (I.34)."""



def unequal_parts_squares_double_half_and_between(t, X, Y, O, Pt, half, reason, side=1, circle=None):
    x, y, o, p = (r.value["pt"] for r in (X, Y, O, Pt))
    S, A_ = P.sq, ang
    with t.use("lem:unequal_parts_squares_double_half_and_between", reason,
               inputs=[X, Y, O, Pt, half] + ([circle] if circle is not None else [])):
        h = right_isosceles_on_half(t, X, Y, O, half, side == 1, circle)
        E, nE, eOE, rX, rY, i5Y, hY, rE = (h[k] for k in ("E", "nE", "eOE", "rX", "rY", "i5Y", "hY", "rE"))
        nM, nF, nN, nG = fresh_names(t, 4)
        M = free_point(t, "c.I31.line", [Pt, O, E], nM, f"through {p} draw {p}{nM} parallel to {o}{nE}")
        F = line_meet(t, Pt, M, E, Y, nF)
        N = free_point(t, "c.I31.line", [F, X, Y], nN, f"through {nF} draw {nF}{nN} parallel to {x}{y}")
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

        sG1 = t.step("fig.same_angle", [O, E, Y, G], f"{nG} is on {nE}{o}, so the angle {o}{nE}{y} is the angle {nG}{nE}{y}")
        sG2 = t.step("fig.same_angle", [Y, E, G, F], f"{nF} is on {nE}{y}, so the angle {nG}{nE}{y} is the angle {nG}{nE}{nF}")
        hG = twice_angle_moved(t, hY, [(sG1, A_(o, nE, y)), (sG2, A_(nG, nE, y))])
        eGF = isosceles_from_half_right(t, E, G, F, rG, hG,
                                        f"the angles at {nE} and {nF} of the triangle {nE}{nG}{nF} are equal: {nG}{nE} equals {nG}{nF}")
        h = t.step("ax.subst", [hY, i5Y], f"the angle {o}{y}{nE} equals the angle {o}{nE}{y}: so twice the angle {o}{y}{nE} is a right angle",
                   out=A_(o, nE, y))
        h = t.step("ax.subst", [h, i5Y], "and again", out=A_(o, nE, y))
        sP1 = t.step("fig.same_angle", [O, Y, E, Pt], f"{p} is on {y}{o}, so the angle {o}{y}{nE} is the angle {p}{y}{nE}")
        sP2 = t.step("fig.same_angle", [E, Y, Pt, F], f"{nF} is on {y}{nE}, so the angle {p}{y}{nE} is the angle {p}{y}{nF}")
        h = twice_angle_moved(t, h, [(sP1, A_(o, y, nE)), (sP2, A_(p, y, nE))])
        ePF = isosceles_from_half_right(t, Y, Pt, F, rP, h,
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
