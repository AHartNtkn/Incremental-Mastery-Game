"""Lemma (Book II.7, proved from Book I): if a straight line be cut at random, the square on the whole and the
square on one of the parts together equal twice the rectangle contained by the whole and that part together with
the square on the other part.

s1_squares_whole_and_part(t, A, C, B, reason): C lies on AB between A and B, and AB is drawn; the part is CB.
Euclid's figure (as for II.4, lem:square_on_line_cut): on AB the square ABED (I.46), its diameter BD, the parallel
through C to AD cutting BD at G and DE at F, the parallel through G to AB cutting AD at H and BE at K. CBKG is the
square on CB, HGFD the square on HG, which equals AC; ABKH and CBEF are each the rectangle AB, BC (Book II Def. 1).
The square ABED with CBKG is ACGH, CBKG, HGFD and CBEF with CBKG, that is ABKH, CBEF and HGFD. The square is
described on the side of AB away from the point `away` (a ref), if given, else on the left of the direction A to B. Writes the proof beneath one step named
"lem:squares_on_whole_and_part" and returns the ref of: the squares on AB, BC together equal twice the rectangle
AB, BC with the square on AC."""


def s1_squares_whole_and_part(t, A, C, B, reason, away=None):
    a, c, b = (x.value["pt"] for x in (A, C, B))
    e, d, gg, f, h, k, x1, x2 = fresh_names(t, 8)
    with t.use("lem:squares_on_whole_and_part", reason):
        m = t.coords
        if away is not None and P.cross(P.sub(m[b], m[a]), P.sub(m[away.value["pt"]], m[a])) > 0:
            sq = t.tool("c.I46", [B, A], d + e, f"on {a}{b} describe the square {a}{b}{e}{d}, on the side away from {away.value['pt']}")
        else:
            sq = t.tool("c.I46", [A, B], e + d, f"on {a}{b} describe the square {a}{b}{e}{d}")
        E, D = t.points[e], t.points[d]
        R = {a: A, b: B, c: C, e: E, d: D}
        for x, y in ((b, e), (e, d), (d, a)):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        t.step("g.join", [B, D], f"join the diameter {b}{d}")
        sqf = pick(sq, ["sq", P.fig_name("sq", a + b + e + d)])
        pg, right, (pAD_BE, pAB_DE) = square_is_pg(t, sqf, a + b + e + d, R, pars=True)
        m = t.coords
        # the parallel through C to AD cuts BD at G and DE at F
        lineC = _s1_parallel(t, C, A, D, x1, f"through {c} draw a straight line parallel to {a}{d}", [(B, D), (D, E)])
        G, pCG, _ = parallel_meet(t, C, A, D, B, D, gg, None, line=lineC)
        F, pCF, _ = parallel_meet(t, C, A, D, D, E, f, None, line=lineC)
        R.update({gg: G, f: F})
        # the parallel through G to AB cuts AD at H and BE at K
        lineG = _s1_parallel(t, G, A, B, x2, f"through {gg} draw a straight line parallel to {a}{b}", [(A, D), (B, E)])
        H, pGH, _ = parallel_meet(t, G, A, B, A, D, h, None, line=lineG)
        K, pGK, _ = parallel_meet(t, G, A, B, B, E, k, None, line=lineG)
        R.update({h: H, k: K})
        q = P.quad
        # CBKG is the square on CB
        eAB = t.step("def.square", [sqf], f"{a}{b} equals {a}{d}, sides of the square", result=eq([seg(a, b)], [seg(a, d)]))
        s1 = t.step("I.5", [eAB], f"{a}{b} equals {a}{d}, so the angles {a}{b}{d} and {a}{d}{b} are equal")
        s2 = t.step("I.29.ext", [pCG, F, C, D, A, G, D, B],
                    f"{b}{d} falls on the parallels {c}{f} and {a}{d}: the exterior angle {b}{gg}{c} equals the interior opposite angle {gg}{d}{a}")
        s3 = t.step("fig.same_angle", [B, D, A, G], f"{gg} is on {d}{b}, so the angle {gg}{d}{a} is the angle {b}{d}{a}")
        s4 = t.step("fig.same_angle", [A, B, D, C], f"{c} is on {b}{a}, so the angle {a}{b}{d} is the angle {c}{b}{d}")
        s5 = t.step("fig.same_angle", [D, B, C, G], f"{gg} is on {b}{d}, so the angle {c}{b}{d} is the angle {c}{b}{gg}")
        x = t.step("ax.trans", [s2, s3], f"so the angle {b}{gg}{c} equals the angle {b}{d}{a}")
        x = t.step("ax.trans", [x, s1], f"which equals the angle {a}{b}{d}")
        x = t.step("ax.trans", [x, s4], f"which is the angle {c}{b}{d}")
        x = t.step("ax.trans", [x, s5], f"which is the angle {c}{b}{gg}: the angles {c}{gg}{b} and {c}{b}{gg} are equal")
        eCB_CG = t.step("I.6", [x], f"so {c}{b} equals {c}{gg}")
        pCG_BE = t.step("I.30", i30(t, pCG, pAD_BE), f"{c}{gg} and {b}{e} are both parallel to {a}{d}, so they are parallel to one another")
        pgC = t.step("def.parallelogram_from", [C, B, K, G, pGK, pCG_BE],
                     f"{c}{b} is parallel to {gg}{k} and {c}{gg} to {b}{k}: {c}{b}{k}{gg} is a parallelogram")
        i34C = t.step("I.34", [pgC], f"the opposite sides and angles of the parallelogram {c}{b}{k}{gg} are equal")
        y = t.step("fig.same_angle", [A, B, E, C], f"{c} is on {b}{a}, so the angle {a}{b}{e} is the angle {c}{b}{e}")
        y = t.step("ax.trans", [right[ang(a, b, e)], y], f"so the angle {c}{b}{e} is a right angle")
        y2 = t.step("fig.same_angle", [E, B, C, K], f"{k} is on {b}{e}, so the angle {c}{b}{e} is the angle {c}{b}{k}")
        rB = t.step("ax.trans", [y, y2], f"so the angle {c}{b}{k} is a right angle")
        z = t.step("I.29.int", [pCG_BE, C, G, B, K, C, B],
                   f"{c}{b} falls on the parallels {c}{gg} and {b}{k}: the interior angles {gg}{c}{b}, {c}{b}{k} together equal two right angles")
        z = t.step("ax.subst", [z, rB], f"the angle {c}{b}{k} is a right angle", out=ang(c, b, k))
        rC = t.step("ax.cancel", [z], f"take a right angle from both: the angle {gg}{c}{b} is a right angle")
        rK = t.step("ax.trans", [rC, _s1_fact(i34C, ang(b, c, gg))], f"the opposite angle {b}{k}{gg} equals it: it is a right angle")
        rG = t.step("ax.trans", [rB, _s1_fact(i34C, ang(c, b, k))], f"the opposite angle {c}{gg}{k} equals the angle {c}{b}{k}: it is a right angle")
        sqC = t.step("def.square_from", [C, B, K, G, eCB_CG, _s1_fact(i34C, seg(b, c)), _s1_fact(i34C, seg(c, gg)), rC, rB, rK, rG],
                     f"the four sides of {c}{b}{k}{gg} are equal and its four angles right angles: it is a square")
        # HGFD is a square, on HG
        w = t.step("I.29.ext", [pGH, K, H, B, A, G, B, D],
                   f"{d}{b} falls on the parallels {h}{k} and {a}{b}: the exterior angle {d}{gg}{h} equals the interior opposite angle {gg}{b}{a}")
        w1 = t.step("fig.same_angle", [D, B, A, G], f"{gg} is on {b}{d}, so the angle {gg}{b}{a} is the angle {d}{b}{a}")
        w2 = s3
        w3 = t.step("fig.same_angle", [A, D, G, H], f"{h} is on {d}{a}, so the angle {gg}{d}{a} is the angle {gg}{d}{h}")
        w = t.step("ax.trans", [w, w1], f"so the angle {d}{gg}{h} equals the angle {d}{b}{a}")
        w = t.step("ax.trans", [w, s1], f"which equals the angle {b}{d}{a}")
        w = t.step("ax.trans", [w, w2], f"which is the angle {gg}{d}{a}")
        w = t.step("ax.trans", [w, w3], f"which is the angle {gg}{d}{h}: the angles {d}{gg}{h} and {gg}{d}{h} are equal")
        eHD_HG = t.step("I.6", [w], f"so {h}{d} equals {h}{gg}")
        pHG_DE = t.step("I.30", i30(t, pGH, pAB_DE), f"{gg}{h} and {d}{e} are both parallel to {a}{b}, so they are parallel to one another")
        pgH = t.step("def.parallelogram_from", [H, G, F, D, pHG_DE, pCF],
                     f"{h}{gg} is parallel to {d}{f} and {gg}{f} to {h}{d}: {h}{gg}{f}{d} is a parallelogram")
        i34H = t.step("I.34", [pgH], f"the opposite sides and angles of the parallelogram {h}{gg}{f}{d} are equal")
        v = t.step("fig.same_angle", [A, D, E, H], f"{h} is on {d}{a}, so the angle {a}{d}{e} is the angle {h}{d}{e}")
        rD0 = t.step("def.square", [sqf], f"{a}{b}{e}{d} is a square, so its angle {a}{d}{e} is a right angle", result=eq([ang(a, d, e)], ["R"]))
        v = t.step("ax.trans", [rD0, v], f"so the angle {h}{d}{e} is a right angle")
        v2 = t.step("fig.same_angle", [E, D, H, F], f"{f} is on {d}{e}, so the angle {h}{d}{e} is the angle {h}{d}{f}")
        rD = t.step("ax.trans", [v, v2], f"so the angle {h}{d}{f} is a right angle")
        z = t.step("I.29.int", [pHG_DE, H, G, D, F, H, D],
                   f"{h}{d} falls on the parallels {h}{gg} and {d}{f}: the interior angles {gg}{h}{d}, {h}{d}{f} together equal two right angles")
        z = t.step("ax.subst", [z, rD], f"the angle {h}{d}{f} is a right angle", out=ang(h, d, f))
        rH = t.step("ax.cancel", [z], f"take a right angle from both: the angle {gg}{h}{d} is a right angle")
        rF = t.step("ax.trans", [rH, _s1_fact(i34H, ang(d, h, gg))], f"the opposite angle {gg}{f}{d} equals it: it is a right angle")
        rG2 = t.step("ax.trans", [rD, _s1_fact(i34H, ang(h, d, f))], f"the opposite angle {h}{gg}{f} equals the angle {h}{d}{f}: it is a right angle")
        sqH = t.step("def.square_from", [H, G, F, D, eHD_HG, _s1_fact(i34H, seg(h, gg)), _s1_fact(i34H, seg(gg, f)), rH, rG2, rF, rD],
                     f"the four sides of {h}{gg}{f}{d} are equal and its four angles right angles: it is a square")
        # the complement ACGH is the rectangle AC, CB
        pgA = t.step("def.parallelogram_from", [A, C, G, H, pGH, pCG],
                     f"{a}{c} is parallel to {h}{gg} and {a}{h} to {c}{gg}: {a}{c}{gg}{h} is a parallelogram")
        i34A = t.step("I.34", [pgA], f"the opposite sides of the parallelogram {a}{c}{gg}{h} are equal")
        u = t.step("fig.same_angle", [B, A, D, C], f"{c} is on {a}{b}, so the angle {d}{a}{b} is the angle {d}{a}{c}")
        u = t.step("ax.trans", [right[ang(d, a, b)], u], f"so the angle {d}{a}{c} is a right angle")
        u2 = t.step("fig.same_angle", [D, A, C, H], f"{h} is on {a}{d}, so the angle {d}{a}{c} is the angle {h}{a}{c}")
        rA = t.step("ax.trans", [u, u2], f"so the angle {h}{a}{c} is a right angle")
        eAH = t.step("ax.trans", [_s1_fact(i34A, seg(a, h)), eCB_CG], f"{a}{h} equals {c}{gg}, which equals {c}{b}: {a}{h} equals {c}{b}")
        rect1 = t.step("def.II.1", [pgA, rA, eAH],
                       f"{a}{c}{gg}{h} is right-angled at {a}: it is contained by {a}{c}, {a}{h}, and {a}{h} equals {c}{b}, so it is the rectangle {a}{c}, {c}{b}")
        # the complement GKEF is the rectangle AC, CB
        pgK = t.step("def.parallelogram_from", [G, K, E, F, pHG_DE, pCG_BE],
                     f"{gg}{k} is parallel to {f}{e} and {gg}{f} to {k}{e}: {gg}{k}{e}{f} is a parallelogram")
        i34K = t.step("I.34", [pgK], f"the opposite sides of the parallelogram {gg}{k}{e}{f} are equal")
        o = t.step("fig.same_angle", [B, E, D, K], f"{k} is on {e}{b}, so the angle {b}{e}{d} is the angle {k}{e}{d}")
        o = t.step("ax.trans", [right[ang(b, e, d)], o], f"so the angle {k}{e}{d} is a right angle")
        o2 = t.step("fig.same_angle", [D, E, K, F], f"{f} is on {e}{d}, so the angle {k}{e}{d} is the angle {k}{e}{f}")
        rE = t.step("ax.trans", [o, o2], f"so the angle {k}{e}{f} is a right angle")
        eEF = t.step("ax.trans", [_s1_fact(i34K, seg(e, f)), _s1_fact(i34C, seg(gg, k))], f"{e}{f} equals {gg}{k}, which equals {c}{b}")
        eEK = t.step("ax.trans", [_s1_fact(i34K, seg(e, k)), _s1_fact(i34H, seg(gg, f))], f"{e}{k} equals {gg}{f}, which equals {h}{d}")
        eEK = t.step("ax.trans", [eEK, eHD_HG], f"which equals {h}{gg}")
        eEK = t.step("ax.trans", [eEK, _s1_fact(i34A, seg(a, c))], f"which equals {a}{c}: {e}{k} equals {a}{c}")
        rect2 = t.step("def.II.1", [pgK, rE, eEF, eEK],
                       f"{gg}{k}{e}{f} is right-angled at {e}: it is contained by {e}{f}, {e}{k}, which equal {c}{b}, {a}{c}, so it is the rectangle {a}{c}, {c}{b}")
        # ABKH is the rectangle AB, BC: right-angled at B, and BK equals CB
        pgAB = t.step("def.parallelogram_from", [A, B, K, H, pGH, pAD_BE],
                      f"{a}{b} is parallel to {h}{k} and {a}{h} to {b}{k}: {a}{b}{k}{h} is a parallelogram")
        rBK = t.step("ax.trans", [right[ang(a, b, e)], t.step("fig.same_angle", [E, B, A, K], f"{k} is on {b}{e}, so the angle {a}{b}{e} is the angle {a}{b}{k}")],
                     f"so the angle {a}{b}{k} is a right angle")
        eBK = t.step("ax.trans", [_s1_fact(i34C, seg(b, k)), eCB_CG], f"{b}{k} equals {c}{gg}, which equals {c}{b}: {b}{k} equals {c}{b}")
        rect3 = t.step("def.II.1", [pgAB, rBK, eBK],
                       f"{a}{b}{k}{h} is right-angled at {b}: it is contained by {a}{b}, {b}{k}, and {b}{k} equals {b}{c}, so it is the rectangle {a}{b}, {b}{c}")
        # CBEF is the rectangle AB, BC: right-angled at B, and BE equals AB
        pgCE = t.step("def.parallelogram_from", [C, B, E, F, pAB_DE, pCG_BE],
                      f"{c}{b} is parallel to {f}{e} and {c}{f} to {b}{e}: {c}{b}{e}{f} is a parallelogram")
        eBE = t.step("def.square", [sqf], f"{b}{e} equals {a}{b}, sides of the square", result=eq([seg(b, e)], [seg(a, b)]))
        rect4 = t.step("def.II.1", [pgCE, y, eBE],
                       f"{c}{b}{e}{f} is right-angled at {b}: it is contained by {c}{b}, {b}{e}, and {b}{e} equals {a}{b}, so it is the rectangle {a}{b}, {b}{c}")
        # the square on AB with the square on CB is twice the rectangle AB, BC with the square on AC
        a1 = t.step("fig.area_split", [A, B, E, D, C, F], f"{c}{f} cuts the square {a}{b}{e}{d} into {a}{c}{f}{d} and {c}{b}{e}{f}")
        a2 = t.step("fig.area_split", [A, C, F, D, H, G], f"{h}{gg} cuts {a}{c}{f}{d} into {a}{c}{gg}{h} and {h}{gg}{f}{d}")
        a4 = t.step("fig.area_split", [A, B, K, H, C, G], f"{c}{gg} cuts {a}{b}{k}{h} into {a}{c}{gg}{h} and {c}{b}{k}{gg}")
        w = t.step("ax.subst", [a1, a2], f"put {a}{c}{gg}{h} and {h}{gg}{f}{d} for {a}{c}{f}{d}: the square {a}{b}{e}{d} is {a}{c}{gg}{h}, {h}{gg}{f}{d} and {c}{b}{e}{f}",
                   out=q(a, c, f, d))
        w = t.step("ax.add", [w, t.step("ax.common_figure", [C, B, K, G], f"the figure {c}{b}{k}{gg} is common")],
                   f"add {c}{b}{k}{gg} to each", result=eq([q(a, b, e, d), q(c, b, k, gg)], [q(a, c, gg, h), q(c, b, k, gg), q(h, gg, f, d), q(c, b, e, f)]))
        w = t.step("ax.subst", [w, a4], f"{a}{c}{gg}{h} and {c}{b}{k}{gg} together are {a}{b}{k}{h}", out=q(c, b, k, gg))
        w = t.step("ax.subst", [w, rect3], f"{a}{b}{k}{h} is the rectangle {a}{b}, {b}{c}", out=q(a, b, k, h))
        w = t.step("ax.subst", [w, rect4], f"and so is {c}{b}{e}{f}", out=q(c, b, e, f))
        f1 = t.step("lem.square_figure", [sqf, A, B], f"the figure {a}{b}{e}{d} is the square on {a}{b}")
        f2 = t.step("lem.square_figure", [sqC, C, B], f"the figure {c}{b}{k}{gg} is the square on {c}{b}")
        f3 = t.step("lem.square_figure", [sqH, H, G], f"the figure {h}{gg}{f}{d} is the square on {h}{gg}")
        f4 = t.step("lem.sq_of_equal", [_s1_fact(i34A, seg(a, c))], f"{h}{gg} equals {a}{c}, so the squares on them are equal")
        w = t.step("ax.subst", [w, f1], f"the square {a}{b}{e}{d} is the square on {a}{b}", out=q(a, b, e, d))
        w = t.step("ax.subst", [w, f2], f"{c}{b}{k}{gg} is the square on {c}{b}", out=q(c, b, k, gg))
        w = t.step("ax.subst", [w, f3], f"{h}{gg}{f}{d} is the square on {h}{gg}", out=q(h, gg, f, d))
        return t.step("ax.subst", [w, f4],
                      f"which equals the square on {a}{c}: the squares on {a}{b}, {b}{c} together equal twice the rectangle {a}{b}, {b}{c} with the square on {a}{c}",
                      out=P.sq(h, gg))


def _s1_fact(ref, term):
    """The conclusion of a step with several conclusions that names the term."""
    for f in P.facts_of(ref.value):
        if any(term in side for side in f[1:]):
            return pick(ref, f)
    raise AssertionError(f"no conclusion names {term}")


def _s1_parallel(t, Pr, Ar, Br, aux, reason, meets):
    """Through P draw the parallel to AB (I.31), its naming point `aux` kept apart from where it will meet the
    straight lines `meets`; the line as parallel_meet takes it."""
    m = t.coords
    k0 = P.WANT["c.I31.line"]([Pr.value, Ar.value, Br.value], aux)[0]
    pn = Pr.value["pt"]
    hits = [_line_meet(m[pn], k0, m[c.value["pt"]], m[d.value["pt"]])[0] for c, d in meets]
    K = free_point(t, "c.I31.line", [Pr, Ar, Br], aux, reason, avoid=[h for h in hits if h is not None],
                   avoid_lines=[(m[c.value["pt"]], m[d.value["pt"]]) for c, d in meets])
    return {"K": K, "aux": aux, "fact": pick(K, P.par(pn + aux, Ar.value["pt"] + Br.value["pt"])), "rays": {}}
