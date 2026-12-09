"""Lemma (Book II.7, proved from Book I): if a straight line be cut at random, the square on the whole and the square
on one of the parts together equal twice the rectangle contained by the whole and that part together with the square
on the other part.

Euclid's figure, as for II.4 (lem:square_on_line_cut, _helpers.square_cut_about_diameter): on AB the square ABED
(I.46), its diameter BD, the parallel through C to AD cutting BD at G and DE at F, the parallel through G to AB
cutting AD at H and BE at K. CBKG is the square on CB, HGFD the square on HG, which equals AC; ABKH and CBEF are each
the rectangle AB, BC (Book II Def. 1). The square ABED with CBKG is ACGH, CBKG, HGFD and CBEF with CBKG, that is
ABKH, CBEF and HGFD."""


def squares_on_whole_and_part(t, A, C, B, reason, away=None):
    """C lies on AB between A and B, and AB is drawn; the part is CB. The square is described on the side of AB away
    from the point `away` (a ref), if given, else on the left of the direction A to B. Returns the ref of: the
    squares on AB, BC together equal twice the rectangle AB, BC with the square on AC."""
    a, c, b = (x.value["pt"] for x in (A, C, B))
    flip = away is not None and left_of(t, a, b, away.value["pt"])
    with t.use("lem:squares_on_whole_and_part", reason, inputs=[A, C, B]):
        f = square_cut_about_diameter(t, A, C, B, flip)
        e, d, gg, _, h, k = f["names"]
        R, q = f["R"], P.quad
        E, D, G, F, H, K = (R[x] for x in f["names"])
        # ABKH is the rectangle AB, BC: right-angled at B, and BK equals CB
        pgAB = t.step("def.parallelogram_from", [A, B, K, H, f["pGH"], f["pAD_BE"]],
                      f"{a}{b} is parallel to {h}{k} and {a}{h} to {b}{k}: {a}{b}{k}{h} is a parallelogram")
        s = t.step("fig.same_angle", [E, B, A, K], f"{k} is on {b}{e}, so the angle {a}{b}{e} is the angle {a}{b}{k}")
        rBK = t.step("ax.trans", [f["right"][ang(a, b, e)], s], f"so the angle {a}{b}{k} is a right angle")
        eBK = t.step("ax.trans", [conclusion_naming(f["i34C"], seg(b, k)), f["eCB_CG"]], f"{b}{k} equals {c}{gg}, which equals {c}{b}: {b}{k} equals {c}{b}")
        rect3 = t.step("def.II.1", [pgAB, rBK, eBK],
                       f"{a}{b}{k}{h} is right-angled at {b}: it is contained by {a}{b}, {b}{k}, and {b}{k} equals {b}{c}, so it is the rectangle {a}{b}, {b}{c}")
        # CBEF is the rectangle AB, BC: right-angled at B, and BE equals AB
        f_ = f["names"][3]
        pgCE = t.step("def.parallelogram_from", [C, B, E, F, f["pAB_DE"], f["pCG_BE"]],
                      f"{c}{b} is parallel to {f_}{e} and {c}{f_} to {b}{e}: {c}{b}{e}{f_} is a parallelogram")
        eBE = t.step("def.square", [f["sqf"]], f"{b}{e} equals {a}{b}, sides of the square", result=eq([seg(b, e)], [seg(a, b)]))
        rect4 = t.step("def.II.1", [pgCE, f["rCBE"], eBE],
                       f"{c}{b}{e}{f_} is right-angled at {b}: it is contained by {c}{b}, {b}{e}, and {b}{e} equals {a}{b}, so it is the rectangle {a}{b}, {b}{c}")
        # the square on AB with the square on CB is twice the rectangle AB, BC with the square on AC
        a1 = t.step("fig.area_split", [A, B, E, D, C, F], f"{c}{f_} cuts the square {a}{b}{e}{d} into {a}{c}{f_}{d} and {c}{b}{e}{f_}")
        a2 = t.step("fig.area_split", [A, C, F, D, H, G], f"{h}{gg} cuts {a}{c}{f_}{d} into {a}{c}{gg}{h} and {h}{gg}{f_}{d}")
        a4 = t.step("fig.area_split", [A, B, K, H, C, G], f"{c}{gg} cuts {a}{b}{k}{h} into {a}{c}{gg}{h} and {c}{b}{k}{gg}")
        w = t.step("ax.subst", [a1, a2], f"put {a}{c}{gg}{h} and {h}{gg}{f_}{d} for {a}{c}{f_}{d}: the square {a}{b}{e}{d} is {a}{c}{gg}{h}, {h}{gg}{f_}{d} and {c}{b}{e}{f_}",
                   out=q(a, c, f_, d))
        w = t.step("ax.add", [w, t.step("ax.common_figure", [C, B, K, G], f"the figure {c}{b}{k}{gg} is common")],
                   f"add {c}{b}{k}{gg} to each", result=eq([q(a, b, e, d), q(c, b, k, gg)], [q(a, c, gg, h), q(c, b, k, gg), q(h, gg, f_, d), q(c, b, e, f_)]))
        w = t.step("ax.subst", [w, a4], f"{a}{c}{gg}{h} and {c}{b}{k}{gg} together are {a}{b}{k}{h}", out=q(c, b, k, gg))
        w = t.step("ax.subst", [w, rect3], f"{a}{b}{k}{h} is the rectangle {a}{b}, {b}{c}", out=q(a, b, k, h))
        w = t.step("ax.subst", [w, rect4], f"and so is {c}{b}{e}{f_}", out=q(c, b, e, f_))
        f1 = t.step("lem.square_figure", [f["sqf"], A, B], f"the figure {a}{b}{e}{d} is the square on {a}{b}")
        f2 = t.step("lem.square_figure", [f["sqC"], C, B], f"the figure {c}{b}{k}{gg} is the square on {c}{b}")
        f3 = t.step("lem.square_figure", [f["sqH"], H, G], f"the figure {h}{gg}{f_}{d} is the square on {h}{gg}")
        f4 = t.step("lem.sq_of_equal", [conclusion_naming(f["i34A"], seg(a, c))], f"{h}{gg} equals {a}{c}, so the squares on them are equal")
        w = t.step("ax.subst", [w, f1], f"the square {a}{b}{e}{d} is the square on {a}{b}", out=q(a, b, e, d))
        w = t.step("ax.subst", [w, f2], f"{c}{b}{k}{gg} is the square on {c}{b}", out=q(c, b, k, gg))
        w = t.step("ax.subst", [w, f3], f"{h}{gg}{f_}{d} is the square on {h}{gg}", out=q(h, gg, f_, d))
        return t.step("ax.subst", [w, f4],
                      f"which equals the square on {a}{c}: the squares on {a}{b}, {b}{c} together equal twice the rectangle {a}{b}, {b}{c} with the square on {a}{c}",
                      out=P.sq(h, gg))
