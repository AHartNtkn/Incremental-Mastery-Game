"""Lemma (Book II.5, proved from Book I by Euclid's own figure): if a straight line is cut into equal and into
unequal parts, the rectangle contained by the unequal parts of the whole together with the square on the
straight line between the points of section equals the square on the half.

s5_half_and_unequal_parts(t, A, Q, M, B, half, reason): M is the middle of AQ (the fact `half`, AM equal to MQ)
and B a point of AQ between M and Q. Writes the proof beneath one step named
"lem:rectangle_of_unequal_parts_with_square_between_equals_square_on_half" and returns the ref of its
conclusion: the rectangle AB, BQ with the square on MB equals the square on MQ.

The proof: on MQ describe the square MQEF and draw its diameter QF; through B draw BG parallel to QE, cutting
QF at H; through H draw a parallel to AQ, cutting MF at L and QE at N; through A draw AK parallel to MF,
meeting it at K. The complements MBHL, HNEG are equal (I.43), and AMLK equals MQNL (I.36), so the rectangle
ABHK, which is the rectangle AB, BQ (BH equals BQ, I.6), equals the gnomon about the diameter at Q
(Book II Def. 2); the gnomon with the square LHGF, which is the square on MB, makes up the square on MQ."""


def s5_half_and_unequal_parts(t, A, Q, M, B, half, reason):
    a, q, mm, b = (r.value["pt"] for r in (A, Q, M, B))
    S, quad = P.sq, P.quad
    with t.use("lem:rectangle_of_unequal_parts_with_square_between_equals_square_on_half", reason):
        new = lambda: fresh_names(t, 1, avoid="R")[0]
        R = {a: A, q: Q, mm: M, b: B}
        nE = new()
        nF = next(c for c in "EFGHKLMNPQSTUVWXYZ" if c not in set(t.points) | set(t.coords) | {nE, "R"})
        sq = t.tool("c.I46", [M, Q], nE + nF, f"on {mm}{q} describe the square {mm}{q}{nE}{nF}")
        E, F = t.points[nE], t.points[nF]
        R.update({nE: E, nF: F})
        for x, y in ((q, nE), (nE, nF), (nF, mm)):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        sqf = pick(sq, ["sq", P.fig_name("sq", mm + q + nE + nF)])
        pgS, right, (pMF, pMQ) = square_is_pg(t, sqf, mm + q + nE + nF, R, pars=True)
        rM, rQ = right[ang(nF, mm, q)], right[ang(mm, q, nE)]
        t.step("g.join", [Q, F], f"draw the diameter {q}{nF}")
        m = t.coords
        # through B the parallel to QE, cutting QF at H and FE at G
        nU = new()
        U = free_point(t, "c.I31.line", [B, Q, E], nU, f"through {b} draw {b}{nU} parallel to {q}{nE}",
                       avoid_lines=[(m[q], m[nF]), (m[nF], m[nE])])
        nH = new()
        H = line_meet(t, B, U, Q, F, nH)
        nG = new()
        G = line_meet(t, B, U, F, E, nG)
        pBU = pick(U, U.value["facts"][0])
        pBH = t.step("fig.par_on_line", [pBU, B, U, H], f"{nH} is on {b}{nU}, so {b}{nH} is parallel to {q}{nE}")
        pBG = t.step("fig.par_on_line", [pBU, B, U, G], f"{nG} is on {b}{nU}, so {b}{nG} is parallel to {q}{nE}")
        # through H the parallel to AQ, cutting MF at L and QE at N
        m = t.coords
        nV = new()
        V = free_point(t, "c.I31.line", [H, M, Q], nV, f"through {nH} draw {nH}{nV} parallel to {a}{q}",
                       avoid_lines=[(m[mm], m[nF]), (m[q], m[nE])])
        nL = new()
        L = line_meet(t, H, V, M, F, nL)
        nN = new()
        N = line_meet(t, H, V, Q, E, nN)
        pHV = pick(V, V.value["facts"][0])
        pHL = t.step("fig.par_on_line", [pHV, H, V, L], f"{nL} is on {nH}{nV}, so {nH}{nL} is parallel to {a}{q}")
        pHN = t.step("fig.par_on_line", [pHV, H, V, N], f"{nN} is on {nH}{nV}, so {nH}{nN} is parallel to {a}{q}")
        # through A the parallel to MF, meeting LH produced at K
        m = t.coords
        nW = new()
        W = free_point(t, "c.I31.line", [A, M, F], nW, f"through {a} draw {a}{nW} parallel to {mm}{nF}",
                       avoid_lines=[(m[nL], m[nH])])
        nK = new()
        K = line_meet(t, A, W, L, N, nK)
        pAK = t.step("fig.par_on_line", [pick(W, W.value["facts"][0]), A, W, K], f"{nK} is on {a}{nW}, so {a}{nK} is parallel to {mm}{nF}")
        pKL = t.step("fig.par_on_line", [pHL, H, L, K], f"{nK} is on {nH}{nL}, so {nK}{nH} is parallel to {a}{q}")
        # the right angles at B and L
        x1 = t.step("I.29.ext", [pBH, B, H, Q, E, B, Q, M],
                    f"{a}{q} falls on the parallels {b}{nH}, {q}{nE}: the exterior angle {mm}{b}{nH} equals the interior opposite angle {b}{q}{nE}")
        x2 = t.step("fig.same_angle", [M, Q, E, B], f"{b} is on {q}{mm}, so the angle {b}{q}{nE} is the angle {mm}{q}{nE}")
        rB = t.step("ax.trans", [t.step("ax.trans", [x1, x2], f"so the angle {mm}{b}{nH} equals the angle {mm}{q}{nE}"), rQ],
                    "which is a right angle")
        s = t.step("I.13", [H, B, M, Q], f"{nH}{b} stands on {a}{q}: the angles {nH}{b}{mm}, {nH}{b}{q} together equal two right angles")
        s = t.step("ax.subst", [s, rB], f"the angle {nH}{b}{mm} is a right angle", out=ang(nH, b, mm))
        rBQ = t.step("ax.cancel", [s], f"take a right angle from both: the angle {nH}{b}{q} is a right angle")
        y1 = t.step("I.29.ext", [pHL, L, H, M, Q, L, M, F],
                    f"{mm}{nF} falls on the parallels {nL}{nH}, {mm}{q}: the exterior angle {nF}{nL}{nH} equals the interior opposite angle {nL}{mm}{q}")
        y2 = t.step("fig.same_angle", [F, M, Q, L], f"{nL} is on {mm}{nF}, so the angle {nL}{mm}{q} is the angle {nF}{mm}{q}")
        rL = t.step("ax.trans", [t.step("ax.trans", [y1, y2], f"so the angle {nF}{nL}{nH} equals the angle {nF}{mm}{q}"), rM],
                    "which is a right angle")
        # the diameter halves the right angles at Q and F
        eMQF = t.step("def.square", [sqf], f"the sides {mm}{q}, {mm}{nF} of the square are equal", result=eq([seg(mm, q)], [seg(mm, nF)]))
        i5 = t.step("I.5", [eMQF], f"{mm}{q} equals {mm}{nF}: the angles {mm}{q}{nF} and {mm}{nF}{q} are equal")
        s = t.step("I.32.sum", [M, Q, F], f"the three angles of the triangle {mm}{q}{nF} together equal two right angles")
        s = t.step("ax.subst", [s, rM], f"the angle at {mm} is a right angle", out=ang(nF, mm, q))
        s = t.step("ax.cancel", [s], f"take a right angle from both: the angles {mm}{q}{nF}, {mm}{nF}{q} together make a right angle")
        hQ = t.step("ax.subst", [s, i5], f"they are equal: twice the angle {mm}{q}{nF} is a right angle", out=ang(mm, nF, q))
        hF = t.step("ax.subst", [s, i5], f"and twice the angle {mm}{nF}{q} is a right angle", out=ang(mm, q, nF))

        def isosceles(V0, W0, U0, rW, h, sames, why):
            """The triangle V0 W0 U0, right-angled at W0, with twice the angle at V0 a right angle: W0V0 equals W0U0."""
            v, w_, u = (r.value["pt"] for r in (V0, W0, U0))
            for sm, old in sames:
                f = P.facts_of(sm.value)[0]
                other = [x for x in f[1] + f[2] if x != old][0]
                h = t.step("ax.subst", [h, sm], f"the angle {old[2:]} is the angle {other[2:]}: put the one for the other", out=old)
                h = t.step("ax.subst", [h, sm], f"and again: twice the angle {other[2:]} is a right angle", out=old)
            s = t.step("I.32.sum", [W0, V0, U0], f"the three angles of the triangle {w_}{v}{u} together equal two right angles")
            s = t.step("ax.subst", [s, rW], f"the angle at {w_} is a right angle", out=ang(v, w_, u))
            s = t.step("ax.cancel", [s], f"take a right angle from both: the angles at {v} and {u} together make a right angle")
            s = t.step("ax.trans", [s, h], f"and twice the angle at {v} makes a right angle")
            s = t.step("ax.cancel", [s], f"take the angle at {v} from both: the angle {w_}{u}{v} equals the angle {w_}{v}{u}")
            return t.step("I.6", [s], why)

        q1 = t.step("fig.same_angle", [M, Q, F, B], f"{b} is on {q}{mm}, so the angle {mm}{q}{nF} is the angle {b}{q}{nF}")
        q2 = t.step("fig.same_angle", [F, Q, B, H], f"{nH} is on {q}{nF}, so the angle {b}{q}{nF} is the angle {b}{q}{nH}")
        eBH = isosceles(Q, B, H, rBQ, hQ, [(q1, ang(mm, q, nF)), (q2, ang(b, q, nF))],
                        f"the angles at {q} and {nH} of the triangle {b}{q}{nH} are equal: {b}{q} equals {b}{nH}")
        f1 = t.step("fig.same_angle", [Q, F, M, H], f"{nH} is on {nF}{q}, so the angle {mm}{nF}{q} is the angle {mm}{nF}{nH}")
        f2 = t.step("fig.same_angle", [M, F, H, L], f"{nL} is on {nF}{mm}, so the angle {mm}{nF}{nH} is the angle {nL}{nF}{nH}")
        eLH = isosceles(F, L, H, rL, hF, [(f1, ang(mm, nF, q)), (f2, ang(mm, nF, nH))],
                        f"the angles at {nF} and {nH} of the triangle {nL}{nF}{nH} are equal: {nL}{nF} equals {nL}{nH}")
        # the parallels each figure needs
        pBG_MF = t.step("I.30", i30(t, pBG, pMF), f"{b}{nG} and {mm}{nF} are both parallel to {q}{nE}, so they are parallel")
        pHL_FE = t.step("I.30", i30(t, pHL, pMQ), f"{nH}{nL} and {nF}{nE} are both parallel to {mm}{q}, so they are parallel")
        pBH_MF = t.step("I.30", i30(t, pBH, pMF), f"{b}{nH} and {mm}{nF} are both parallel to {q}{nE}, so they are parallel")
        pAK_BH = t.step("I.30", i30(t, pAK, pBH_MF), f"{a}{nK} and {b}{nH} are both parallel to {mm}{nF}, so they are parallel")
        gF = t.step("def.parallelogram_from", [F, L, H, G, pBG_MF, pHL_FE],
                    f"{nF}{nL} is parallel to {nG}{nH} and {nL}{nH} to {nF}{nG}: {nF}{nL}{nH}{nG} is a parallelogram")
        gQ = t.step("def.parallelogram_from", [Q, B, H, N, pHN, pBH],
                    f"{q}{b} is parallel to {nN}{nH} and {b}{nH} to {q}{nN}: {q}{b}{nH}{nN} is a parallelogram")
        gL = t.step("def.parallelogram_from", [L, M, B, H, pBH_MF, pHL],
                    f"{nL}{mm} is parallel to {nH}{b} and {mm}{b} to {nL}{nH}: {nL}{mm}{b}{nH} is a parallelogram")
        gA = t.step("def.parallelogram_from", [A, M, L, K, pKL, pAK],
                    f"{a}{mm} is parallel to {nK}{nL} and {a}{nK} to {mm}{nL}: {a}{mm}{nL}{nK} is a parallelogram")
        gM = t.step("def.parallelogram_from", [M, Q, N, L, pHL, pMF],
                    f"{mm}{q} is parallel to {nN}{nL} and {mm}{nL} to {q}{nN}: {mm}{q}{nN}{nL} is a parallelogram")
        gR = t.step("def.parallelogram_from", [A, B, H, K, pKL, pAK_BH],
                    f"{a}{b} is parallel to {nK}{nH} and {a}{nK} to {b}{nH}: {a}{b}{nH}{nK} is a parallelogram")
        # the rectangle AB, BQ
        s = t.step("fig.same_angle", [M, B, H, A], f"{a} is on {b}{mm}, so the angle {a}{b}{nH} is the angle {mm}{b}{nH}")
        rAB = t.step("ax.trans", [s, rB], f"so the angle {a}{b}{nH} is a right angle")
        rect = t.step("def.II.1", [gR, rAB, eBH],
                      f"{a}{b}{nH}{nK} is right-angled at {b}: it is contained by {a}{b}, {b}{nH}, and {b}{nH} equals {b}{q}, so it is the rectangle {a}{b}, {b}{q}")
        # LHGF is the square on LH, and LH equals MB
        fa = lambda r, f: pick(r, f)
        oF = t.step("I.34", [gF], f"the opposite sides and angles of the parallelogram {nF}{nL}{nH}{nG} are equal")
        oL = t.step("I.34", [gL], f"the opposite sides of the parallelogram {nL}{mm}{b}{nH} are equal: {nL}{nH} equals {mm}{b}")
        z1 = t.step("fig.same_angle", [M, F, E, L], f"{nL} is on {nF}{mm}, so the angle {mm}{nF}{nE} is the angle {nL}{nF}{nE}")
        z2 = t.step("fig.same_angle", [E, F, L, G], f"{nG} is on {nF}{nE}, so the angle {nL}{nF}{nE} is the angle {nL}{nF}{nG}")
        rEF = right.get(ang(nE, nF, mm)) or t.step("def.square", [sqf], f"the angle {nE}{nF}{mm} of the square is a right angle",
                                                   result=eq([ang(nE, nF, mm)], ["R"]))
        rFc = t.step("ax.trans", [t.step("ax.trans", [z2, z1], f"so the angle {nL}{nF}{nG} is the angle {mm}{nF}{nE}"), rEF],
                     f"which is a right angle")
        rHc = t.step("ax.trans", [fa(oF, eq([ang(nL, nH, nG)], [ang(nG, nF, nL)])), rFc],
                     f"the angle {nL}{nH}{nG} equals its opposite angle {nG}{nF}{nL}, a right angle")
        rGc = t.step("ax.trans", [fa(oF, eq([ang(nF, nG, nH)], [ang(nH, nL, nF)])), rL],
                     f"the angle {nF}{nG}{nH} equals its opposite angle {nH}{nL}{nF}, a right angle")
        sq2 = t.step("def.square_from", [L, H, G, F, eLH, fa(oF, eq([seg(nF, nL)], [seg(nG, nH)])),
                                         fa(oF, eq([seg(nF, nG)], [seg(nH, nL)])), rL, rHc, rGc, rFc],
                     f"{nL}{nH}{nG}{nF} has its four sides equal and its four angles right: it is a square")
        fL = t.step("lem.square_figure", [sq2, L, H], f"the figure {nL}{nH}{nG}{nF} is the square on {nL}{nH}")
        sMB = t.step("lem.sq_of_equal", [fa(oL, eq([seg(nH, nL)], [seg(b, mm)]))], f"{nL}{nH} equals {mm}{b}, so their squares are equal")
        # the gnomon about the diameter at Q
        cpl = t.step("I.43", [pgS, gF, gQ, F, M, Q, E, L, B, N, G, H],
                     f"{nF}{nL}{nH}{nG} and {q}{b}{nH}{nN} are the parallelograms about the diameter {nF}{q}: the complements {nL}{mm}{b}{nH} and {nG}{nH}{nN}{nE} are equal")
        gn = t.step("def.II.2", [pgS, gF, gQ, F, M, Q, E, L, B, N, G, H],
                    f"the parallelogram {q}{b}{nH}{nN} with the two complements is the gnomon about the diameter at {q}")
        # the square on MQ is the square LHGF with the gnomon
        w1 = t.step("fig.area_split", [M, Q, E, F, L, N], f"{nL}{nN} cuts the square into {mm}{q}{nN}{nL} and {nL}{nN}{nE}{nF}")
        w2 = t.step("fig.area_split", [L, N, E, F, H, G], f"{nH}{nG} cuts {nL}{nN}{nE}{nF} into {nL}{nH}{nG}{nF} and {nH}{nN}{nE}{nG}")
        w3 = t.step("fig.area_split", [M, Q, N, L, B, H], f"{b}{nH} cuts {mm}{q}{nN}{nL} into {mm}{b}{nH}{nL} and {b}{q}{nN}{nH}")
        w = t.step("ax.subst", [w1, w2], f"put {nL}{nH}{nG}{nF} and {nH}{nN}{nE}{nG} for {nL}{nN}{nE}{nF}", out=P.quad(nL, nN, nE, nF))
        w = t.step("ax.subst", [w, w3], f"and {mm}{b}{nH}{nL} and {b}{q}{nN}{nH} for {mm}{q}{nN}{nL}", out=P.quad(mm, q, nN, nL))
        w = t.step("ax.subst", [w, gn], f"the three figures about the square {nL}{nH}{nG}{nF} are the gnomon", out=P.quad(q, b, nH, nN))
        w = t.step("ax.subst", [w, fL], f"{nL}{nH}{nG}{nF} is the square on {nL}{nH}", out=P.quad(nL, nH, nG, nF))
        w = t.step("ax.subst", [w, sMB], f"which equals the square on {mm}{b}", out=S(nH, nL))
        fS = t.step("lem.square_figure", [sqf, M, Q], f"the figure {mm}{q}{nE}{nF} is the square on {mm}{q}")
        w = t.step("ax.subst", [w, fS], f"so the square on {mm}{q} is the gnomon with the square on {mm}{b}", out=P.quad(mm, q, nE, nF))
        # the rectangle ABHK is the gnomon
        v1 = t.step("fig.area_split", [A, B, H, K, M, L], f"{mm}{nL} cuts {a}{b}{nH}{nK} into {a}{mm}{nL}{nK} and {mm}{b}{nH}{nL}")
        bases = t.step("I.36", [half, pKL, gA, gM, A, M, L, K, M, Q, N, L],
                       f"{a}{mm}{nL}{nK} and {mm}{q}{nN}{nL} are on the equal bases {a}{mm}, {mm}{q} and between the same parallels: they are equal")
        v = t.step("ax.subst", [v1, bases], f"put {mm}{q}{nN}{nL} for {a}{mm}{nL}{nK}", out=P.quad(a, mm, nL, nK))
        v = t.step("ax.subst", [v, w3], f"and {mm}{b}{nH}{nL}, {b}{q}{nN}{nH} for {mm}{q}{nN}{nL}", out=P.quad(mm, q, nN, nL))
        v = t.step("ax.subst", [v, cpl], f"put the complement {nG}{nH}{nN}{nE} for its equal {nL}{mm}{b}{nH}", out=P.quad(nL, mm, b, nH))
        v = t.step("ax.subst", [v, gn], f"so {a}{b}{nH}{nK} is the gnomon", out=P.quad(q, b, nH, nN))
        v = t.step("ax.trans", [v, rect], f"so the rectangle {a}{b}, {b}{q} is the gnomon")
        return t.step("ax.subst", [w, v], f"so the square on {mm}{q} is the rectangle {a}{b}, {b}{q} with the square on {mm}{b}",
                      out=P.gnomon(nL, mm, q, nE, nG, nH))
