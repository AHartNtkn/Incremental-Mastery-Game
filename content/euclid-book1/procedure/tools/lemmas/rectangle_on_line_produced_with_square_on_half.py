"""Lemma (Book II.6, proved from Book I): if a straight line AB is bisected at C and produced to D, the rectangle
contained by AD, DB together with the square on CB equals the square on CD.

rectangle_on_line_produced_with_square_on_half(t, A, B, C, D, eAC, reason, side=None, also=None): C is on the drawn
straight line AB with eAC the fact that AC equals CB; D is on AB produced beyond B (drawn). Returns the ref of the
conclusion that the rectangle
contained by AD, DB and the square on CB together equal the square on CD.

The proof is Euclid's: on CD describe the square CDFE and join the diameter DE; through B draw BG parallel to CE,
meeting DE at H; through H draw KM parallel to AB, meeting CE at L and DF at M; through A draw AK parallel to CE.
The parallelograms AL, CH are equal (I.36) and CH equals the complement HF (I.43), so the rectangle AM, which is
contained by AD, DB, equals the gnomon of the square CF about LG; and LG is the square on CB.
`side`: a point the square is described away from (default: on the left of the direction C to D).
`also`: two facts, AD equal to a straight line U and DB equal to a straight line V; the rectangle AM is then
read also as the rectangle contained by U, V (Book II Def. 1 reads a rectangle by straight lines equal to its
sides), and the lemma returns the two conclusions, the second with the rectangle contained by U, V."""


def rectangle_on_line_produced_with_square_on_half(t, A, B, C, D, eAC, reason, side=None, also=None):
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    q, sq = P.quad, P.sq
    # the square on CD, away from `side`
    U, V = (C, D) if side is None or P.side(t.coords[side.value["pt"]], t.coords[c], t.coords[d]) < 0 else (D, C)
    with t.use("lem:rectangle_on_line_produced_with_square_on_half", reason, inputs=[A, B, C, D, eAC] + list(also or ())):
        R_ = t.points
        f_, e_ = fresh_names(t, 2)
        if U is C:
            S = t.tool("c.I46", [C, D], f_ + e_, f"on {c}{d} describe the square {c}{d}{f_}{e_}")
            nm = c + d + f_ + e_
        else:
            S = t.tool("c.I46", [D, C], e_ + f_, f"on {c}{d} describe the square {d}{c}{e_}{f_}")
            nm = d + c + e_ + f_
        for x, y in ((d, f_), (f_, e_), (e_, c)):
            t.step("g.join", [R_[x], R_[y]], f"join {x}{y}")
        hS = pick(S, ["sq", P.fig_name("sq", nm)])
        pg, right, (p1, p2) = square_is_pg(t, hS, nm, R_, pars=True)
        # p1, p2: the square's opposite sides parallel
        pCE = p1 if set(P.one_fact(p1.value)[1] + P.one_fact(p1.value)[2]) == {c, e_, d, f_} and "".join(sorted(c + e_)) in P.one_fact(p1.value)[1:] else p2
        pCD = p2 if pCE is p1 else p1
        E_, F_ = R_[e_], R_[f_]
        t.step("g.join", [D, E_], f"join the diameter {d}{e_}")
        # BG parallel to CE, meeting DE at H and EF at G
        H, pBH, line = parallel_to_meet(t, B, C, E_, D, E_, f"through {b} draw a straight line parallel to {c}{e_}", then=[(F_, E_)])
        G, pBG, _ = parallel_to_meet(t, B, C, E_, F_, E_, "", line=line)
        h_, g_ = H.value["pt"], G.value["pt"]
        # through H, KM parallel to AB, meeting CE at L and DF at M
        L, pHL, line2 = parallel_to_meet(t, H, A, B, C, E_, f"through {h_} draw a straight line parallel to {a}{b}", then=[(D, F_)])
        M, pHM, _ = parallel_to_meet(t, H, A, B, D, F_, "", line=line2)
        l_, m_ = L.value["pt"], M.value["pt"]
        # through A, AK parallel to CE, meeting LH produced at K
        K, pAK, _ = parallel_to_meet(t, A, C, E_, L, H, f"through {a} draw a straight line parallel to {c}{e_}")
        k_ = K.value["pt"]
        Ln, Mn, Hn, Gn, Kn = l_, m_, h_, g_, k_
        # the parallels each figure needs
        pAK_DF = t.step("I.30", i30(t, pAK, pCE), f"{a}{k_} and {d}{f_} are both parallel to {c}{e_}, so they are parallel to one another")
        pBH_DF = t.step("I.30", i30(t, pBH, pCE), f"{b}{h_} and {d}{f_} are both parallel to {c}{e_}, so they are parallel to one another")
        pHL_EF = t.step("I.30", i30(t, pHL, pCD), f"{h_}{l_} and {e_}{f_} are both parallel to {c}{d}, so they are parallel to one another")

        def pgram(ns, f1, f2, why):
            return t.step("def.parallelogram_from", [R_[x] for x in ns] + [f1, f2] + parallel_extras(t, [f1, f2], ns), why)
        gACLK = pgram(a + c + Ln + Kn, pHL, pAK, f"{a}{c} is parallel to {l_}{k_} and {a}{k_} to {c}{l_}: {a}{c}{l_}{k_} is a parallelogram")
        gCBHL = pgram(c + b + Hn + Ln, pHL, pBH, f"{c}{b} is parallel to {h_}{l_} and {b}{h_} to {c}{l_}: {c}{b}{h_}{l_} is a parallelogram")
        gDMHB = pgram(d + Mn + Hn + b, pBH_DF, pHM, f"{d}{m_} is parallel to {b}{h_} and {m_}{h_} to {d}{b}: {d}{m_}{h_}{b} is a parallelogram")
        gEGHL = pgram(e_ + Gn + Hn + Ln, pHL_EF, pBG, f"{e_}{g_} is parallel to {h_}{l_} and {g_}{h_} to {e_}{l_}: {e_}{g_}{h_}{l_} is a parallelogram")
        gAKMD = pgram(a + Kn + Mn + d, pHM, pAK_DF, f"{a}{d} is parallel to {k_}{m_} and {a}{k_} to {d}{m_}: {a}{k_}{m_}{d} is a parallelogram")
        # AL equals CH, and CH equals the complement HF
        i36 = t.step("I.36", [eAC, pHL, gACLK, gCBHL, A, C, R_[Ln], R_[Kn], C, B, R_[Hn], R_[Ln]] + parallel_extras(t, [pHL], a + c + Ln + Kn + b + Hn),
                     f"the parallelograms {a}{c}{l_}{k_}, {c}{b}{h_}{l_} are on the equal bases {a}{c}, {c}{b} and between the same parallels {a}{b}, {k_}{m_}: they are equal")
        i43 = t.step("I.43", [pg, gDMHB, gEGHL, D, F_, E_, C, R_[Mn], R_[Gn], R_[Ln], B, R_[Hn]],
                     f"the complements {m_}{f_}{g_}{h_} and {b}{h_}{l_}{c} of the parallelograms about the diameter {d}{e_} of the square are equal")
        eq1 = t.step("ax.trans", [i36, i43], f"so {a}{c}{l_}{k_} equals {m_}{f_}{g_}{h_}")
        # the rectangle AM is contained by AD, DB
        x1 = t.step("I.29.ext", [pBH, R_[Hn], B, E_, C, R_[Hn], E_, D] + parallel_extras(t, [pBH], Hn + b + e_ + c + d),
                    f"{d}{e_} falls on the parallels {b}{h_}, {c}{e_}: the exterior angle {d}{h_}{b} equals the interior and opposite angle {h_}{e_}{c}")
        y1 = t.step("fig.same_angle", [D, E_, C, R_[Hn]], f"{h_} is on {e_}{d}, so the angle {h_}{e_}{c} is the angle {d}{e_}{c}")
        e1 = t.step("def.square", [hS], f"{nm} is a square, so its sides {c}{d}, {c}{e_} are equal", result=eq([seg(c, d)], [seg(c, e_)]))
        i5 = t.step("I.5", [e1], f"{c}{d} equals {c}{e_}, so the angles {c}{d}{e_}, {c}{e_}{d} at the base of the triangle {c}{d}{e_} are equal")
        y2 = t.step("fig.same_angle", [E_, D, C, R_[Hn]], f"{h_} is on {d}{e_}, so the angle {c}{d}{h_} is the angle {c}{d}{e_}")
        y3 = t.step("fig.same_angle", [C, D, R_[Hn], B], f"{b} is on {d}{c}, so the angle {b}{d}{h_} is the angle {c}{d}{h_}")
        s = t.step("ax.trans", [x1, y1], f"so the angle {d}{h_}{b} equals the angle {d}{e_}{c}")
        s = t.step("ax.trans", [s, i5], f"which equals the angle {c}{d}{e_}")
        s = t.step("ax.trans", [s, y2], f"which is the angle {c}{d}{h_}")
        s = t.step("ax.trans", [s, y3], f"which is the angle {b}{d}{h_}: so the angles {b}{d}{h_}, {b}{h_}{d} are equal")
        i6 = t.step("I.6", [s], f"the angles at {d} and {h_} of the triangle {b}{d}{h_} are equal, so the sides opposite them are equal: {b}{d} equals {b}{h_}")
        o1 = t.step("I.34", [gDMHB], f"the opposite sides of the parallelogram {d}{m_}{h_}{b} are equal")
        dm = t.step("ax.trans", [pick(o1, eq([seg(d, Mn)], [seg(Hn, b)])), i6], f"{d}{m_} equals {b}{h_}, which equals {b}{d}: so {d}{m_} equals {d}{b}")
        rD = right[ang(c, d, f_)]
        z1 = t.step("fig.same_angle", [C, D, F_, A], f"{a} is on {d}{c}, so the angle {a}{d}{f_} is the angle {c}{d}{f_}")
        z2 = t.step("fig.same_angle", [F_, D, A, R_[Mn]], f"{m_} is on {d}{f_}, so the angle {a}{d}{m_} is the angle {a}{d}{f_}")
        rD = t.step("ax.trans", [rD, z1], f"so the angle {a}{d}{f_} is a right angle")
        rD = t.step("ax.trans", [rD, z2], f"so the angle {a}{d}{m_} is a right angle")
        rect = t.step("def.II.1", [gAKMD, rD, dm],
                      f"{a}{k_}{m_}{d} is a parallelogram right-angled at {d}: it is the rectangle contained by {a}{d}, {d}{m_}, that is by {a}{d}, {d}{b}")
        # LG is the square on CB
        x2 = t.step("I.29.ext", [pHL, R_[Hn], R_[Ln], D, C, R_[Hn], D, E_] + parallel_extras(t, [pHL], Hn + Ln + d + c + e_),
                    f"{e_}{d} falls on the parallels {l_}{h_}, {c}{d}: the exterior angle {e_}{h_}{l_} equals the interior and opposite angle {h_}{d}{c}")
        w1 = t.step("fig.same_angle", [C, E_, D, R_[Ln]], f"{l_} is on {e_}{c}, so the angle {d}{e_}{l_} is the angle {d}{e_}{c}")
        w2 = t.step("fig.same_angle", [D, E_, R_[Ln], R_[Hn]], f"{h_} is on {e_}{d}, so the angle {h_}{e_}{l_} is the angle {d}{e_}{l_}")
        s = t.step("ax.trans", [x2, y2], f"so the angle {e_}{h_}{l_} equals the angle {c}{d}{e_}")
        s = t.step("ax.trans", [s, i5], f"which equals the angle {c}{e_}{d}")
        s = t.step("ax.trans", [s, w1], f"which is the angle {d}{e_}{l_}")
        s = t.step("ax.trans", [s, w2], f"which is the angle {h_}{e_}{l_}: so the angles {l_}{h_}{e_}, {l_}{e_}{h_} are equal")
        i6b = t.step("I.6", [s], f"the angles at {h_} and {e_} of the triangle {l_}{h_}{e_} are equal, so the sides opposite them are equal: {l_}{e_} equals {l_}{h_}")
        o2 = t.step("I.34", [gEGHL], f"the opposite sides and angles of the parallelogram {e_}{g_}{h_}{l_} are equal")
        def sq_angle(X, Y, Z):
            k = ang(X, Y, Z)
            if k not in right:
                right[k] = t.step("def.square", [hS], f"{nm} is a square, so its angle {X}{Y}{Z} is a right angle", result=eq([k], ["R"]))
            return right[k]
        rE = sq_angle(f_, e_, c)
        v1 = t.step("fig.same_angle", [F_, E_, C, R_[Gn]], f"{g_} is on {e_}{f_}, so the angle {c}{e_}{g_} is the angle {c}{e_}{f_}")
        v2 = t.step("fig.same_angle", [C, E_, R_[Gn], R_[Ln]], f"{l_} is on {e_}{c}, so the angle {g_}{e_}{l_} is the angle {g_}{e_}{c}")
        rE = t.step("ax.trans", [rE, v1], f"so the angle {c}{e_}{g_} is a right angle")
        rE = t.step("ax.trans", [rE, v2], f"so the angle {g_}{e_}{l_} is a right angle")
        rH = t.step("ax.trans", [rE, pick(o2, eq([ang(Gn, Hn, Ln)], [ang(Gn, e_, Ln)]))],
                    f"the angle {g_}{h_}{l_} equals its opposite angle {g_}{e_}{l_}, so it is a right angle")
        ii = t.step("I.29.int", [pHL_EF, R_[Ln], R_[Hn], E_, R_[Gn], R_[Ln], E_] + parallel_extras(t, [pHL_EF], Hn + Ln + Gn + e_),
                    f"{l_}{e_} falls on the parallels {h_}{l_}, {g_}{e_}: the interior angles {h_}{l_}{e_}, {l_}{e_}{g_} together equal two right angles")
        ii = t.step("ax.subst", [ii, rE], f"the angle {l_}{e_}{g_} is a right angle", out=ang(Ln, e_, Gn))
        rL = t.step("ax.cancel", [ii], f"take one right angle from both: the angle {h_}{l_}{e_} is a right angle")
        rG = t.step("ax.trans", [rL, pick(o2, eq([ang(e_, Gn, Hn)], [ang(Hn, Ln, e_)]))],
                    f"the angle {e_}{g_}{h_} equals its opposite angle {h_}{l_}{e_}, so it is a right angle")
        sqL = t.step("def.square_from", [R_[Ln], R_[Hn], R_[Gn], E_, i6b, pick(o2, eq([seg(Ln, Hn)], [seg(e_, Gn)])),
                                         pick(o2, eq([seg(Ln, e_)], [seg(Hn, Gn)])), rL, rH, rG, rE],
                     f"{l_}{h_}{g_}{e_} has its four sides equal and its four angles right angles: it is a square")
        fL = t.step("lem.square_figure", [sqL, R_[Ln], R_[Hn]], f"the figure {l_}{h_}{g_}{e_} is the square on {l_}{h_}")
        o3 = t.step("I.34", [gCBHL], f"the opposite sides of the parallelogram {c}{b}{h_}{l_} are equal: {l_}{h_} equals {c}{b}")
        s = t.step("lem.sq_of_equal", [pick(o3, eq([seg(c, b)], [seg(Hn, Ln)]))], f"so the squares on {l_}{h_}, {c}{b} are equal")
        fL = t.step("ax.trans", [fL, s], f"so the figure {l_}{h_}{g_}{e_} is the square on {c}{b}")
        # the square on CD is the rectangle AM with the square LG
        fC = t.step("lem.square_figure", [hS, C, D], f"the figure {nm} is the square on {c}{d}")
        w1 = t.step("fig.area_split", [C, D, F_, E_, B, R_[Gn]], f"{b}{g_} divides the square into {c}{b}{g_}{e_} and {b}{d}{f_}{g_}")
        x = t.step("fig.area_split", [C, B, R_[Gn], E_, R_[Ln], R_[Hn]], f"{l_}{h_} divides {c}{b}{g_}{e_} into {c}{b}{h_}{l_} and {l_}{h_}{g_}{e_}")
        w1 = t.step("ax.subst", [w1, x], f"put {c}{b}{h_}{l_} and {l_}{h_}{g_}{e_} for {c}{b}{g_}{e_}", out=q(c, b, Gn, e_))
        x = t.step("fig.area_split", [B, D, F_, R_[Gn], R_[Hn], R_[Mn]], f"{h_}{m_} divides {b}{d}{f_}{g_} into {b}{d}{m_}{h_} and {h_}{m_}{f_}{g_}")
        w1 = t.step("ax.subst", [w1, x], f"put {b}{d}{m_}{h_} and {h_}{m_}{f_}{g_} for {b}{d}{f_}{g_}", out=q(b, d, f_, Gn))
        w2 = t.step("fig.area_split", [A, D, R_[Mn], R_[Kn], C, R_[Ln]], f"{c}{l_} divides {a}{d}{m_}{k_} into {a}{c}{l_}{k_} and {c}{d}{m_}{l_}")
        x = t.step("fig.area_split", [C, D, R_[Mn], R_[Ln], B, R_[Hn]], f"{b}{h_} divides {c}{d}{m_}{l_} into {c}{b}{h_}{l_} and {b}{d}{m_}{h_}")
        w2 = t.step("ax.subst", [w2, x], f"put {c}{b}{h_}{l_} and {b}{d}{m_}{h_} for {c}{d}{m_}{l_}", out=q(c, d, Mn, Ln))
        w2 = t.step("ax.subst", [w2, eq1], f"put the equal {m_}{f_}{g_}{h_} for {a}{c}{l_}{k_}: {a}{d}{m_}{k_} is the gnomon {c}{b}{h_}{l_}, {b}{d}{m_}{h_}, {h_}{m_}{f_}{g_}",
                    out=q(a, c, Ln, Kn))
        whole = sorted(P.facts_of(w2.value)[0][1] if len(P.facts_of(w2.value)[0][1]) == 3 else P.facts_of(w2.value)[0][2])
        rest = [x_ for x_ in (P.facts_of(w1.value)[0][1] if len(P.facts_of(w1.value)[0][1]) == 4 else P.facts_of(w1.value)[0][2])]
        for y_ in whole:
            rest.remove(y_)
        w = t.step("ax.subst", [w1, w2], f"put {a}{d}{m_}{k_} for the gnomon: the square {nm} is {a}{d}{m_}{k_} with {l_}{h_}{g_}{e_}",
                   result=eq([q(c, d, f_, e_)], [q(a, d, Mn, Kn)] + rest))
        w = t.step("ax.subst", [w, fC], f"the square {nm} is the square on {c}{d}", out=q(c, d, f_, e_))
        w = t.step("ax.subst", [w, fL], f"and {l_}{h_}{g_}{e_} is the square on {c}{b}", out=q(Ln, Hn, Gn, e_))
        main = t.step("ax.subst", [w, rect], f"and {a}{d}{m_}{k_} is the rectangle contained by {a}{d}, {d}{b}: so the rectangle {a}{d}, {d}{b} with the square on {c}{b} equals the square on {c}{d}",
                      out=q(a, d, Mn, Kn))
        if also is None:
            return main
        eU, eV = also
        u_ = "".join(sorted(set(P.letters([z for z in P.eq_sides_of(P.one_fact(eU.value)) if z != [seg(a, d)]][0][0]))))
        v_ = "".join(sorted(set(P.letters([z for z in P.eq_sides_of(P.one_fact(eV.value)) if z != [seg(d, b)]][0][0]))))
        dv = t.step("ax.trans", [dm, eV], f"{d}{m_} equals {d}{b}, which equals {v_}: so {d}{m_} equals {v_}")
        alt = t.step("def.II.1", [gAKMD, rD, eU, dv],
                     f"{a}{d} equals {u_} and {d}{m_} equals {v_}: {a}{k_}{m_}{d} is also the rectangle contained by {u_}, {v_}")
        alt = t.step("ax.subst", [w, alt], f"so the rectangle {u_}, {v_} with the square on {c}{b} equals the square on {c}{d}",
                     out=q(a, d, Mn, Kn))
        return main, alt
