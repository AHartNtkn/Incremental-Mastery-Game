"""Lemma (Book II.5, proved from Book I): if a straight line be cut into equal and unequal segments, the
rectangle contained by the unequal segments of the whole together with the square on the straight line
between the points of section is equal to the square on the half. Euclid's figure and argument, with the
gnomon read as the figures that make it up: the complements about the diameter of the square on the half are
equal (I.43), the parallelograms on the equal halves between the same parallels are equal (I.36), and the
square on the half is made up of the rectangle and the square on the line between the points."""


def rectangle_unequal_parts_with_square_between(t, A, B, C, D, hC, reason, away=None, as_rect=None):
    """The straight line AB (drawn) is bisected at C (hC: AC equal to CB) and cut unequally at D, between C and
    B. Returns the ref of: the square on CB equals the rectangle AD, DB together with the square on CD. The square
    on CB is described on the side of AB away from the point `away` (a ref), if given. `as_rect`: two facts, AD equal to a straight line U and DB equal to
    a straight line V; the rectangle is then read as the rectangle contained by U, V (Book II Def. 1 reads a
    rectangle by straight lines equal to its sides). Either fact may be None: that side is read as itself."""
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    left = away is not None and left_of(t, b, c, away.value["pt"])
    with t.use("lem:rectangle_unequal_parts_with_square_between", reason, inputs=[A, B, C, D, hC] + [f for f in (as_rect or ()) if f is not None]):
        m = t.coords
        e_, f_ = fresh_names(t, 2)
        # the square on CB: CEFB, E next to C and F next to B
        if not left:
            sq = t.tool("c.I46", [B, C], e_ + f_, f"on {c}{b} describe the square {c}{e_}{f_}{b}")
        else:
            sq = t.tool("c.I46", [C, B], f_ + e_, f"on {c}{b} describe the square {c}{e_}{f_}{b}")
        E, F = t.points[e_], t.points[f_]
        R = {a: A, b: B, c: C, d: D, e_: E, f_: F}
        for x, y in ((c, e_), (e_, f_), (f_, b)):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        sqf = pick(sq, P.facts_of(sq.value)[0])
        nm = sqf.value[1]
        pgS, right, (q1, q2) = square_is_pg(t, sqf, nm, R, pars=True)
        for x, y, z in ((b, c, e_), (c, e_, f_)):
            if ang(x, y, z) not in right:
                right[ang(x, y, z)] = t.step("def.square", [sqf], f"{nm} is a square, so its angle {x}{y}{z} is a right angle",
                                             result=eq([ang(x, y, z)], ["R"]))
        par_ = {frozenset(map(frozenset, (P.facts_of(q.value)[0][1], P.facts_of(q.value)[0][2]))): q for q in (q1, q2)}

        def sq_par(u, w):
            return par_[frozenset({frozenset(u), frozenset(w)})]
        pCE_BF, pCB_EF = sq_par(c + e_, b + f_), sq_par(c + b, e_ + f_)
        eCB = t.step("def.square", [sqf], f"the sides {c}{b} and {c}{e_} of the square are equal",
                     result=eq([seg(c, b)], [seg(c, e_)]))
        eFB = t.step("def.square", [sqf], f"the sides {f_}{b} and {f_}{e_} of the square are equal",
                     result=eq([seg(f_, b)], [seg(f_, e_)]))
        t.step("g.join", [B, E], f"join the diameter {b}{e_}")
        m = t.coords
        # through D the parallel to CE, meeting BE at H and EF at G
        hits = [_line_meet(m[d], P.add_at(m[d], P.sub(m[e_], m[c]), 1.0), m[x], m[y])[0] for x, y in ((b, e_), (e_, f_))]
        x1 = fresh_names(t, 1)[0]
        X1 = free_point(t, "c.I31.line", [D, C, E], x1, f"through {d} draw {d}{x1} parallel to {c}{e_}", avoid=hits,
                        avoid_lines=[(m[b], m[e_]), (m[e_], m[f_])])
        h_ = fresh_names(t, 1)[0]
        H = line_meet(t, D, X1, B, E, h_)
        g_ = fresh_names(t, 1)[0]
        G = line_meet(t, D, X1, E, F, g_)
        R.update({h_: H, g_: G})
        pD = pick(X1, P.par(d + x1, c + e_))
        pDH = t.step("fig.par_on_line", [pD, D, X1, H], f"{h_} is on the parallel through {d}, so {d}{h_} is parallel to {c}{e_}")
        pDG = t.step("fig.par_on_line", [pD, D, X1, G], f"{g_} is on the parallel through {d}, so {d}{g_} is parallel to {c}{e_}")
        # through H the parallel to AB, meeting CE at L and BF at M
        m = t.coords
        hits = [_line_meet(m[h_], P.add_at(m[h_], P.sub(m[b], m[a]), 1.0), m[x], m[y])[0] for x, y in ((c, e_), (b, f_))]
        x2 = fresh_names(t, 1)[0]
        X2 = free_point(t, "c.I31.line", [H, A, B], x2, f"through {h_} draw {h_}{x2} parallel to {a}{b}", avoid=hits,
                        avoid_lines=[(m[c], m[e_]), (m[b], m[f_])])
        l_ = fresh_names(t, 1)[0]
        L = line_meet(t, H, X2, C, E, l_)
        m_ = fresh_names(t, 1)[0]
        M = line_meet(t, H, X2, B, F, m_)
        R.update({l_: L, m_: M})
        pH = pick(X2, P.par(h_ + x2, a + b))
        pHL = t.step("fig.par_on_line", [pH, H, X2, L], f"{l_} is on the parallel through {h_}, so {h_}{l_} is parallel to {a}{b}")
        pHM = t.step("fig.par_on_line", [pH, H, X2, M], f"{m_} is on the parallel through {h_}, so {h_}{m_} is parallel to {a}{b}")
        # through A the parallel to CE, meeting LH produced at K
        m = t.coords
        hit = _line_meet(m[a], P.add_at(m[a], P.sub(m[e_], m[c]), 1.0), m[h_], m[l_])[0]
        x3 = fresh_names(t, 1)[0]
        X3 = free_point(t, "c.I31.line", [A, C, E], x3, f"through {a} draw {a}{x3} parallel to {c}{e_}", avoid=[hit],
                        avoid_lines=[(m[h_], m[l_])])
        k_ = fresh_names(t, 1)[0]
        K = line_meet(t, A, X3, H, L, k_)
        R[k_] = K
        pAK = t.step("fig.par_on_line", [pick(X3, P.par(a + x3, c + e_)), A, X3, K],
                     f"{k_} is on the parallel through {a}, so {a}{k_} is parallel to {c}{e_}")
        # the parallelograms
        pDH_BF = t.step("I.30", i30(t, pDH, pCE_BF), f"{d}{h_} and {b}{f_} are both parallel to {c}{e_}, so they are parallel")
        pHL_EF = t.step("I.30", i30(t, pHL, pCB_EF), f"{h_}{l_} and {e_}{f_} are both parallel to {a}{b}, so they are parallel")
        pAK_DH = t.step("I.30", i30(t, pAK, pDH), f"{a}{k_} and {d}{h_} are both parallel to {c}{e_}, so they are parallel")
        gB = t.step("def.parallelogram_from", [D, B, M, H, pHM, pDH_BF],
                    f"{d}{b} is parallel to {h_}{m_} and {d}{h_} to {b}{m_}: {d}{b}{m_}{h_} is a parallelogram")
        gE = t.step("def.parallelogram_from", [E, L, H, G, pDG, pHL_EF],
                    f"{e_}{l_} is parallel to {g_}{h_} and {l_}{h_} to {e_}{g_}: {e_}{l_}{h_}{g_} is a parallelogram")
        gCD = t.step("def.parallelogram_from", [C, D, H, L, pHL, pDH],
                     f"{c}{d} is parallel to {h_}{l_} and {c}{l_} to {d}{h_}: {c}{d}{h_}{l_} is a parallelogram")
        gAC = t.step("def.parallelogram_from", [A, C, L, K, pHL, pAK],
                     f"{a}{c} is parallel to {l_}{k_} and {a}{k_} to {c}{l_}: {a}{c}{l_}{k_} is a parallelogram")
        gCB = t.step("def.parallelogram_from", [C, B, M, L, pHM, pCE_BF],
                     f"{c}{b} is parallel to {m_}{l_} and {c}{l_} to {b}{m_}: {c}{b}{m_}{l_} is a parallelogram")
        gAD = t.step("def.parallelogram_from", [A, D, H, K, pHL, pAK_DH],
                     f"{a}{d} is parallel to {h_}{k_} and {a}{k_} to {d}{h_}: {a}{d}{h_}{k_} is a parallelogram")
        # the complements about the diameter BE are equal, and CBML equals DBFG
        corners = [R[x] for x in nm]
        while corners[0].value["pt"] != b:
            corners = corners[1:] + corners[:1]
        if corners[1].value["pt"] != c:
            corners = [corners[0]] + corners[1:][::-1]
        cpl = t.step("I.43", [pgS, gB, gE, *corners, D, L, G, M, H],
                     f"{d}{b}{m_}{h_} and {e_}{l_}{h_}{g_} are the parallelograms about the diameter {b}{e_} of the square: "
                     f"their complements {c}{d}{h_}{l_} and {h_}{m_}{f_}{g_} are equal")
        w1 = t.step("fig.area_split", [C, B, M, L, D, H], f"{d}{h_} cuts {c}{b}{m_}{l_} into {c}{d}{h_}{l_} and {d}{b}{m_}{h_}")
        w2 = t.step("fig.area_split", [D, B, F, G, H, M], f"{h_}{m_} cuts {d}{b}{f_}{g_} into {d}{b}{m_}{h_} and {h_}{m_}{f_}{g_}")
        w = t.step("ax.subst", [w1, cpl], f"put {h_}{m_}{f_}{g_} for its equal {c}{d}{h_}{l_}", out=P.quad(c, d, h_, l_))
        w3 = t.step("ax.trans", [w, w2], f"so {c}{b}{m_}{l_} equals {d}{b}{f_}{g_}")
        # the parallelograms on the halves AC, CB
        i = t.step("I.36", i36(t, [hC, pHL, gAC, gCB, A, C, L, K, C, B, M, L]),
                   f"{a}{c}{l_}{k_} and {c}{b}{m_}{l_} are on the equal bases {a}{c}, {c}{b} and between the same parallels "
                   f"{a}{b}, {k_}{m_}: they are equal")
        w4 = t.step("ax.trans", [i, w3], f"so {a}{c}{l_}{k_} equals {d}{b}{f_}{g_}")
        w5 = t.step("fig.area_split", [A, D, H, K, C, L], f"{c}{l_} cuts {a}{d}{h_}{k_} into {a}{c}{l_}{k_} and {c}{d}{h_}{l_}")
        w6 = t.step("ax.subst", [w5, w4], f"put {d}{b}{f_}{g_} for its equal {a}{c}{l_}{k_}", out=P.quad(a, c, l_, k_))
        # the square on CB is made up of DBFG, CDHL and LHGE
        w7 = t.step("fig.area_split", [B, C, E, F, D, G], f"{d}{g_} cuts the square into {d}{b}{f_}{g_} and {c}{d}{g_}{e_}")
        w8 = t.step("fig.area_split", [C, D, G, E, H, L], f"{h_}{l_} cuts {c}{d}{g_}{e_} into {c}{d}{h_}{l_} and {l_}{h_}{g_}{e_}")
        w9 = t.step("ax.subst", [w7, w8], f"put {c}{d}{h_}{l_} and {l_}{h_}{g_}{e_} for {c}{d}{g_}{e_}", out=P.quad(c, d, g_, e_))
        w10 = t.step("ax.subst", [w9, w6], f"put {a}{d}{h_}{k_} for {d}{b}{f_}{g_} with {c}{d}{h_}{l_}: the square is "
                     f"{a}{d}{h_}{k_} with {l_}{h_}{g_}{e_}", side=[P.quad(a, d, h_, k_), P.quad(l_, h_, g_, e_)])
        # ADHK is the rectangle AD, DB: DH equals DB
        x_1 = t.step("I.29.ext", [pDH, H, D, E, C, H, E, B],
                     f"{d}{h_} is parallel to {c}{e_} and {b}{e_} falls on them: the exterior angle {b}{h_}{d} equals the "
                     f"interior opposite angle {h_}{e_}{c}")
        x_2 = t.step("fig.same_angle", [H, E, C, B], f"{h_} is on {e_}{b}, so the angle {h_}{e_}{c} is the angle {b}{e_}{c}")
        x_3 = t.step("I.5", [eCB], f"{c}{b} equals {c}{e_}, so the angles {c}{b}{e_} and {c}{e_}{b} at the base are equal")
        x_4 = t.step("fig.same_angle", [C, B, E, D], f"{d} is on {b}{c}, so the angle {c}{b}{e_} is the angle {d}{b}{e_}")
        x_5 = t.step("fig.same_angle", [E, B, D, H], f"{h_} is on {b}{e_}, so the angle {d}{b}{e_} is the angle {d}{b}{h_}")
        w = t.step("ax.trans", [x_1, x_2], f"so the angle {b}{h_}{d} equals the angle {b}{e_}{c}")
        w = t.step("ax.trans", [w, x_3], f"which equals the angle {c}{b}{e_}")
        w = t.step("ax.trans", [w, x_4], f"which is the angle {d}{b}{e_}")
        w = t.step("ax.trans", [w, x_5], f"which is the angle {d}{b}{h_}: the angles {b}{h_}{d} and {d}{b}{h_} are equal")
        eDH = t.step("I.6", [w], f"so the sides {d}{b} and {d}{h_} opposite them are equal")
        y_1 = t.step("I.13", [E, C, A, B], f"{e_}{c} stands on {a}{b}: the angles {e_}{c}{a} and {e_}{c}{b} together equal two right angles")
        y_2 = t.step("ax.subst", [y_1, right[ang(b, c, e_)]], f"the angle {e_}{c}{b} is a right angle", out=ang(b, c, e_))
        y_3 = t.step("ax.cancel", [y_2], f"take a right angle from both: the angle {a}{c}{e_} is a right angle")
        y_4 = t.step("I.29.ext", [pDH, C, E, D, H, C, D, A],
                     f"{d}{h_} is parallel to {c}{e_} and {a}{b} falls on them: the exterior angle {a}{c}{e_} equals the "
                     f"interior opposite angle {c}{d}{h_}")
        y_5 = t.step("fig.same_angle", [C, D, H, A], f"{c} is on {d}{a}, so the angle {c}{d}{h_} is the angle {a}{d}{h_}")
        w = t.step("ax.trans", [y_5, y_4], f"so the angle {a}{d}{h_} equals the angle {a}{c}{e_}")
        rD = t.step("ax.trans", [w, y_3], f"which is a right angle")
        if as_rect is None:
            rect_ = t.step("def.II.1", [gAD, rD, eDH], f"{a}{d}{h_}{k_} is right-angled at {d}: it is contained by {a}{d}, "
                           f"{d}{h_}, and {d}{h_} equals {d}{b}, so it is the rectangle {a}{d}, {d}{b}")
        else:
            eU, eV = as_rect
            # a side with no fact to read it by is read as itself
            u_ = [x for x in P.eq_sides_of(P.one_fact(eU.value)) if x != [seg(a, d)]][0][0][2:] if eU is not None else a + d
            v_ = [x for x in P.eq_sides_of(P.one_fact(eV.value)) if x != [seg(d, b)]][0][0][2:] if eV is not None else d + b
            eHV = t.step("ax.trans", [eDH, eV], f"{d}{h_} equals {d}{b}, which equals {v_}") if eV is not None else eDH
            rect_ = t.step("def.II.1", [gAD, rD] + ([eU] if eU is not None else []) + [eHV],
                           f"{a}{d}{h_}{k_} is right-angled at {d}: it is contained by {a}{d}, "
                           f"{d}{h_}, which equal {u_}, {v_}, so it is the rectangle {u_}, {v_}")
        # LHGE is the square on CD
        pDG_BF = t.step("I.30", i30(t, pDG, pCE_BF), f"{d}{g_} and {b}{f_} are both parallel to {c}{e_}, so they are parallel")
        z_1 = t.step("I.29.ext", [pDG_BF, H, G, B, F, H, B, E],
                     f"{h_}{g_} is parallel to {b}{f_} and {b}{e_} falls on them: the exterior angle {e_}{h_}{g_} equals "
                     f"the interior opposite angle {h_}{b}{f_}")
        z_2 = t.step("fig.same_angle", [H, B, F, E], f"{h_} is on {b}{e_}, so the angle {h_}{b}{f_} is the angle {e_}{b}{f_}")
        z_3 = t.step("I.5", [eFB], f"{f_}{b} equals {f_}{e_}, so the angles {f_}{b}{e_} and {f_}{e_}{b} at the base are equal")
        z_4 = t.step("fig.same_angle", [B, E, F, H], f"{h_} is on {e_}{b}, so the angle {f_}{e_}{b} is the angle {f_}{e_}{h_}")
        z_5 = t.step("fig.same_angle", [F, E, H, G], f"{g_} is on {e_}{f_}, so the angle {f_}{e_}{h_} is the angle {g_}{e_}{h_}")
        w = t.step("ax.trans", [z_1, z_2], f"so the angle {e_}{h_}{g_} equals the angle {e_}{b}{f_}")
        w = t.step("ax.trans", [w, z_3], f"which equals the angle {f_}{e_}{b}")
        w = t.step("ax.trans", [w, z_4], f"which is the angle {f_}{e_}{h_}")
        w = t.step("ax.trans", [w, z_5], f"which is the angle {g_}{e_}{h_}")
        eGH = t.step("I.6", [w], f"the angles {e_}{h_}{g_} and {h_}{e_}{g_} of the triangle {e_}{h_}{g_} are equal, so "
                     f"{g_}{h_} equals {g_}{e_}")
        oE = t.step("I.34", [gE], f"the opposite sides and angles of the parallelogram {e_}{l_}{h_}{g_} are equal")
        oC = t.step("I.34", [gCD], f"the opposite sides of the parallelogram {c}{d}{h_}{l_} are equal")
        u_1 = t.step("fig.same_angle", [C, E, F, L], f"{l_} is on {e_}{c}, so the angle {c}{e_}{f_} is the angle {l_}{e_}{f_}")
        u_2 = t.step("fig.same_angle", [F, E, L, G], f"{g_} is on {e_}{f_}, so the angle {l_}{e_}{f_} is the angle {l_}{e_}{g_}")
        w = t.step("ax.trans", [u_2, u_1], f"so the angle {l_}{e_}{g_} is the angle {c}{e_}{f_}")
        rE = t.step("ax.trans", [w, right[ang(c, e_, f_)]], "which is a right angle")
        rH = t.step("ax.trans", [pick(oE, eq([ang(g_, e_, l_)], [ang(l_, h_, g_)])), rE],
                    f"the angle {l_}{h_}{g_} equals its opposite angle {g_}{e_}{l_}, a right angle")
        v_1 = t.step("I.29.int", [pHL_EF, L, H, E, G, L, E],
                     f"{e_}{l_} falls on the parallels {l_}{h_}, {e_}{g_}: the interior angles {h_}{l_}{e_} and {l_}{e_}{g_} "
                     f"together equal two right angles")
        v_2 = t.step("ax.subst", [v_1, rE], f"the angle {l_}{e_}{g_} is a right angle", out=ang(l_, e_, g_))
        rL = t.step("ax.cancel", [v_2], f"take a right angle from both: the angle {e_}{l_}{h_} is a right angle")
        rG = t.step("ax.trans", [pick(oE, eq([ang(e_, l_, h_)], [ang(h_, g_, e_)])), rL],
                    f"the angle {h_}{g_}{e_} equals its opposite angle {e_}{l_}{h_}, a right angle")
        sL = t.step("def.square_from", [L, H, G, E, eGH, pick(oE, eq([seg(e_, g_)], [seg(h_, l_)])),
                                        pick(oE, eq([seg(e_, l_)], [seg(g_, h_)])), rL, rH, rG, rE],
                    f"{l_}{h_}{g_}{e_} has its four sides equal and its four angles right: it is a square")
        fL = t.step("lem.square_figure", [sL, L, H], f"the figure {l_}{h_}{g_}{e_} is the square on {l_}{h_}")
        sCD = t.step("lem.sq_of_equal", [pick(oC, eq([seg(c, d)], [seg(h_, l_)]))],
                     f"{l_}{h_} equals {c}{d}, so the squares on them are equal")
        fB = t.step("lem.square_figure", [sqf, C, B], f"the figure {c}{e_}{f_}{b} is the square on {c}{b}")
        w = t.step("ax.subst", [w10, rect_], f"put the rectangle for {a}{d}{h_}{k_}", out=P.quad(a, d, h_, k_))
        w = t.step("ax.subst", [w, fL], f"put the square on {l_}{h_} for {l_}{h_}{g_}{e_}", out=P.quad(l_, h_, g_, e_))
        w = t.step("ax.subst", [w, sCD], f"put the square on {c}{d} for the square on {l_}{h_}", out="S:" + "".join(sorted(h_ + l_)))
        return t.step("ax.subst", [w, fB], f"the square on {c}{b} equals the rectangle with the square on {c}{d}",
                      out=P.quad(*nm))
