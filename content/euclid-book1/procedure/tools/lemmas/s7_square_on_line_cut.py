"""Lemma (Book II.4, proved from Book I): if a straight line be cut at random, the square on the whole equals
the squares on the parts together with twice the rectangle contained by the parts.

s7_square_on_line_cut(t, A, C, B, reason): C lies on AB between A and B, and AB is drawn. Describes the square
on AB on the left of the direction A to B (I.46), draws its diameter from B, the parallel through C to the
side at A and the parallel to AB through the point where it cuts the diameter (Euclid's figure), shows that
the figures about the diameter are the squares on CB and on a line equal to AC and the complements the
rectangles contained by AC, CB, and adds them up. Writes the solution beneath one step named
"lem:square_on_line_cut" and returns the ref of: the square on AB equals the squares on AC, CB with twice the
rectangle AC, CB."""


def s7_square_on_line_cut(t, A, C, B, reason):
    a, c, b = (x.value["pt"] for x in (A, C, B))
    e, d, gg, f, h, k, x1, x2 = fresh_names(t, 8)
    with t.use("lem:square_on_line_cut", reason):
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
        lineC = _s7_parallel(t, C, A, D, x1, f"through {c} draw a straight line parallel to {a}{d}", [(B, D), (D, E)])
        G, pCG, _ = parallel_meet(t, C, A, D, B, D, gg, None, line=lineC)
        F, pCF, _ = parallel_meet(t, C, A, D, D, E, f, None, line=lineC)
        R.update({gg: G, f: F})
        # the parallel through G to AB cuts AD at H and BE at K
        lineG = _s7_parallel(t, G, A, B, x2, f"through {gg} draw a straight line parallel to {a}{b}", [(A, D), (B, E)])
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
        rK = t.step("ax.trans", [rC, _s7_fact(i34C, ang(b, c, gg))], f"the opposite angle {b}{k}{gg} equals it: it is a right angle")
        rG = t.step("ax.trans", [rB, _s7_fact(i34C, ang(c, b, k))], f"the opposite angle {c}{gg}{k} equals the angle {c}{b}{k}: it is a right angle")
        sqC = t.step("def.square_from", [C, B, K, G, eCB_CG, _s7_fact(i34C, seg(b, c)), _s7_fact(i34C, seg(c, gg)), rC, rB, rK, rG],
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
        rF = t.step("ax.trans", [rH, _s7_fact(i34H, ang(d, h, gg))], f"the opposite angle {gg}{f}{d} equals it: it is a right angle")
        rG2 = t.step("ax.trans", [rD, _s7_fact(i34H, ang(h, d, f))], f"the opposite angle {h}{gg}{f} equals the angle {h}{d}{f}: it is a right angle")
        sqH = t.step("def.square_from", [H, G, F, D, eHD_HG, _s7_fact(i34H, seg(h, gg)), _s7_fact(i34H, seg(gg, f)), rH, rG2, rF, rD],
                     f"the four sides of {h}{gg}{f}{d} are equal and its four angles right angles: it is a square")
        # the complement ACGH is the rectangle AC, CB
        pgA = t.step("def.parallelogram_from", [A, C, G, H, pGH, pCG],
                     f"{a}{c} is parallel to {h}{gg} and {a}{h} to {c}{gg}: {a}{c}{gg}{h} is a parallelogram")
        i34A = t.step("I.34", [pgA], f"the opposite sides of the parallelogram {a}{c}{gg}{h} are equal")
        u = t.step("fig.same_angle", [B, A, D, C], f"{c} is on {a}{b}, so the angle {d}{a}{b} is the angle {d}{a}{c}")
        u = t.step("ax.trans", [right[ang(d, a, b)], u], f"so the angle {d}{a}{c} is a right angle")
        u2 = t.step("fig.same_angle", [D, A, C, H], f"{h} is on {a}{d}, so the angle {d}{a}{c} is the angle {h}{a}{c}")
        rA = t.step("ax.trans", [u, u2], f"so the angle {h}{a}{c} is a right angle")
        eAH = t.step("ax.trans", [_s7_fact(i34A, seg(a, h)), eCB_CG], f"{a}{h} equals {c}{gg}, which equals {c}{b}: {a}{h} equals {c}{b}")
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
        eEF = t.step("ax.trans", [_s7_fact(i34K, seg(e, f)), _s7_fact(i34C, seg(gg, k))], f"{e}{f} equals {gg}{k}, which equals {c}{b}")
        eEK = t.step("ax.trans", [_s7_fact(i34K, seg(e, k)), _s7_fact(i34H, seg(gg, f))], f"{e}{k} equals {gg}{f}, which equals {h}{d}")
        eEK = t.step("ax.trans", [eEK, eHD_HG], f"which equals {h}{gg}")
        eEK = t.step("ax.trans", [eEK, _s7_fact(i34A, seg(a, c))], f"which equals {a}{c}: {e}{k} equals {a}{c}")
        rect2 = t.step("def.II.1", [pgK, rE, eEF, eEK],
                       f"{gg}{k}{e}{f} is right-angled at {e}: it is contained by {e}{f}, {e}{k}, which equal {c}{b}, {a}{c}, so it is the rectangle {a}{c}, {c}{b}")
        # the square on AB is the four figures
        a1 = t.step("fig.area_split", [A, B, E, D, C, F], f"{c}{f} cuts the square {a}{b}{e}{d} into {a}{c}{f}{d} and {c}{b}{e}{f}")
        a2 = t.step("fig.area_split", [A, C, F, D, H, G], f"{h}{gg} cuts {a}{c}{f}{d} into {a}{c}{gg}{h} and {h}{gg}{f}{d}")
        a3 = t.step("fig.area_split", [C, B, E, F, G, K], f"{gg}{k} cuts {c}{b}{e}{f} into {c}{b}{k}{gg} and {gg}{k}{e}{f}")
        x = t.step("ax.subst", [a1, a2], f"put {a}{c}{gg}{h} and {h}{gg}{f}{d} for {a}{c}{f}{d}", out=q(a, c, f, d))
        x = t.step("ax.subst", [x, a3], f"put {c}{b}{k}{gg} and {gg}{k}{e}{f} for {c}{b}{e}{f}: the square {a}{b}{e}{d} is the four figures", out=q(c, b, e, f))
        f1 = t.step("lem.square_figure", [sqf, A, B], f"the figure {a}{b}{e}{d} is the square on {a}{b}")
        f2 = t.step("lem.square_figure", [sqC, C, B], f"the figure {c}{b}{k}{gg} is the square on {c}{b}")
        f3 = t.step("lem.square_figure", [sqH, H, G], f"the figure {h}{gg}{f}{d} is the square on {h}{gg}")
        f4 = t.step("lem.sq_of_equal", [_s7_fact(i34A, seg(a, c))], f"{h}{gg} equals {a}{c}, so the squares on them are equal")
        x = t.step("ax.subst", [x, f1], f"the square {a}{b}{e}{d} is the square on {a}{b}", out=q(a, b, e, d))
        x = t.step("ax.subst", [x, f2], f"{c}{b}{k}{gg} is the square on {c}{b}", out=q(c, b, k, gg))
        x = t.step("ax.subst", [x, f3], f"{h}{gg}{f}{d} is the square on {h}{gg}", out=q(h, gg, f, d))
        x = t.step("ax.subst", [x, f4], f"which equals the square on {a}{c}", out=P.sq(h, gg))
        x = t.step("ax.subst", [x, rect1], f"{a}{c}{gg}{h} is the rectangle {a}{c}, {c}{b}", out=q(a, c, gg, h))
        return t.step("ax.subst", [x, rect2],
                      f"and so is {gg}{k}{e}{f}: the square on {a}{b} equals the squares on {a}{c}, {c}{b} with twice the rectangle {a}{c}, {c}{b}",
                      out=q(gg, k, e, f))


def _s7_fact(ref, term):
    """The conclusion of a step with several conclusions that names the term."""
    for f in P.facts_of(ref.value):
        if any(term in side for side in f[1:]):
            return pick(ref, f)
    raise AssertionError(f"no conclusion names {term}")


def _s7_parallel(t, Pr, Ar, Br, aux, reason, meets):
    """Through P draw the parallel to AB (I.31), its naming point `aux` kept apart from where it will meet the
    straight lines `meets`; the line as parallel_meet takes it."""
    m = t.coords
    k0 = P.WANT["c.I31.line"]([Pr.value, Ar.value, Br.value], aux)[0]
    pn = Pr.value["pt"]
    hits = [_line_meet(m[pn], k0, m[c.value["pt"]], m[d.value["pt"]])[0] for c, d in meets]
    K = free_point(t, "c.I31.line", [Pr, Ar, Br], aux, reason, avoid=[h for h in hits if h is not None],
                   avoid_lines=[(m[c.value["pt"]], m[d.value["pt"]]) for c, d in meets])
    return {"K": K, "aux": aux, "fact": pick(K, P.par(pn + aux, Ar.value["pt"] + Br.value["pt"])), "rays": {}}
