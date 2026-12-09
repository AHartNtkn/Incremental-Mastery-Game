"""Lemma (Book II.2, proved from Book I by Euclid's own figure): if a straight line AB be cut at random at C, the
rectangles contained by the whole and each of the parts together equal the square on the whole. Euclid's figure: on
AB the square ABED (I.46); through C the parallel to AD (I.31), meeting DE at F. Then ACFD is the rectangle AB, AC
(it is right-angled at A, and AD equals AB) and CBEF the rectangle AB, CB (right-angled at B, and BE equals AB)
(Book II Def. 1); CF cuts the square ABED into the two."""


def rectangles_whole_and_each_part_equal_square_on_whole(t, A, C, B, reason, away=None):
    """C lies on the drawn straight line AB, between A and B. The square on AB is described on the side of AB away
    from the point `away` (a ref), if given, else on the left of the direction A to B. Returns the ref of: the
    square on AB equals the rectangle AB, AC with the rectangle AB, CB."""
    a, c, b = (x.value["pt"] for x in (A, C, B))
    flip = away is not None and left_of(t, a, b, away.value["pt"])
    q = P.quad
    with t.use("lem:rectangles_whole_and_each_part_equal_square_on_whole", reason, inputs=[A, C, B]):
        e, d, f = fresh_names(t, 3)
        sq = t.tool("c.I46", [B, A] if flip else [A, B], d + e if flip else e + d,
                    f"on {a}{b} describe the square {a}{b}{e}{d}")
        E, D = t.points[e], t.points[d]
        R = {a: A, b: B, c: C, e: E, d: D}
        for x, y in ((b, e), (e, d), (d, a)):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        sqf = pick(sq, ["sq", P.fig_name("sq", a + b + e + d)])
        pg, right, (pAD_BE, pAB_DE) = square_is_pg(t, sqf, a + b + e + d, R, pars=True)
        # through C the parallel to AD, meeting DE at F
        F, pCF, _ = parallel_to_meet(t, C, A, D, D, E, f"through {c} draw a straight line parallel to {a}{d}", name=f)
        R[f] = F
        pCF_BE = t.step("I.30", i30(t, pCF, pAD_BE), f"{c}{f} and {b}{e} are both parallel to {a}{d}, so they are parallel to one another")
        x = t.step("fig.par_on_line", [pAB_DE, A, B, C], f"{c} is on {a}{b}: {a}{c} is parallel to {d}{e}")
        pAC_DF = t.step("fig.par_on_line", [x, D, E, F], f"{f} is on {d}{e}: {a}{c} is parallel to {d}{f}")
        x = t.step("fig.par_on_line", [pAB_DE, B, A, C], f"{c} is on {a}{b}: {c}{b} is parallel to {d}{e}")
        pCB_FE = t.step("fig.par_on_line", [x, E, D, F], f"{f} is on {d}{e}: {c}{b} is parallel to {f}{e}")
        pgL = t.step("def.parallelogram_from", [A, C, F, D, pAC_DF, pCF],
                     f"{a}{c} is parallel to {d}{f} and {c}{f} to {a}{d}: {a}{c}{f}{d} is a parallelogram")
        pgR = t.step("def.parallelogram_from", [C, B, E, F, pCB_FE, pCF_BE],
                     f"{c}{b} is parallel to {f}{e} and {c}{f} to {b}{e}: {c}{b}{e}{f} is a parallelogram")
        # the right angles at A and at B
        rA = t.step("fig.same_angle", [B, A, D, C], f"{c} is on {a}{b}, so the angle {c}{a}{d} is the angle {b}{a}{d}")
        rA = t.step("ax.trans", [right[ang(d, a, b)], rA], f"so the angle {c}{a}{d} is a right angle")
        rB = t.step("fig.same_angle", [A, B, E, C], f"{c} is on {b}{a}, so the angle {c}{b}{e} is the angle {a}{b}{e}")
        rB = t.step("ax.trans", [right[ang(a, b, e)], rB], f"so the angle {c}{b}{e} is a right angle")
        eAD = t.step("def.square", [sqf], f"{a}{d} equals {a}{b}, sides of the square", result=eq([seg(a, d)], [seg(a, b)]))
        eBE = t.step("def.square", [sqf], f"{b}{e} equals {a}{b}, sides of the square", result=eq([seg(b, e)], [seg(a, b)]))
        rL = t.step("def.II.1", [pgL, rA, eAD],
                    f"{a}{c}{f}{d} is right-angled at {a}: it is contained by {a}{c}, {a}{d}, and {a}{d} equals {a}{b}, "
                    f"so it is the rectangle {a}{b}, {a}{c}")
        rR = t.step("def.II.1", [pgR, rB, eBE],
                    f"{c}{b}{e}{f} is right-angled at {b}: it is contained by {c}{b}, {b}{e}, and {b}{e} equals {a}{b}, "
                    f"so it is the rectangle {a}{b}, {c}{b}")
        sqq = t.step("lem.square_figure", [sqf, A, B], f"the figure {a}{b}{e}{d} is the square on {a}{b}")
        x = t.step("fig.area_split", [A, B, E, D, C, F], f"{c}{f} cuts {a}{b}{e}{d} into {a}{c}{f}{d} and {c}{b}{e}{f}")
        x = t.step("ax.subst", [x, sqq], f"{a}{b}{e}{d} is the square on {a}{b}", out=q(a, b, e, d))
        x = t.step("ax.subst", [x, rL], f"{a}{c}{f}{d} is the rectangle {a}{b}, {a}{c}", out=q(a, c, f, d))
        return t.step("ax.subst", [x, rR],
                      f"and {c}{b}{e}{f} is the rectangle {a}{b}, {c}{b}: the square on {a}{b} equals the rectangles "
                      f"{a}{b}, {a}{c} and {a}{b}, {c}{b} together", out=q(c, b, e, f))
