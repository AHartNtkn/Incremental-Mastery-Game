"""Lemma (Book II.4, proved from Book I): if a straight line be cut at random, the square on the whole equals the
squares on the parts together with twice the rectangle contained by the parts.

Euclid's figure (_helpers.square_cut_about_diameter): on AB the square ABED (I.46), its diameter BD, the parallel
through C to AD and the parallel to AB through the point G where it cuts the diameter. The figures about the
diameter are the squares on CB and on a line equal to AC and the complements the rectangles contained by AC, CB;
the square on AB is the four figures."""


def square_on_line_cut(t, A, C, B, reason):
    """C lies on AB between A and B, and AB is drawn. The square is described on the left of the direction A to B.
    Returns the ref of: the square on AB equals the squares on AC, CB with twice the rectangle AC, CB."""
    a, c, b = (x.value["pt"] for x in (A, C, B))
    with t.use("lem:square_on_line_cut", reason, inputs=[A, C, B]):
        f = square_cut_about_diameter(t, A, C, B, False)
        e, d, gg, f_, h, k = f["names"]
        R, q = f["R"], P.quad
        E, D, G, F, H, K = (R[x] for x in f["names"])
        a1 = t.step("fig.area_split", [A, B, E, D, C, F], f"{c}{f_} cuts the square {a}{b}{e}{d} into {a}{c}{f_}{d} and {c}{b}{e}{f_}")
        a2 = t.step("fig.area_split", [A, C, F, D, H, G], f"{h}{gg} cuts {a}{c}{f_}{d} into {a}{c}{gg}{h} and {h}{gg}{f_}{d}")
        a3 = t.step("fig.area_split", [C, B, E, F, G, K], f"{gg}{k} cuts {c}{b}{e}{f_} into {c}{b}{k}{gg} and {gg}{k}{e}{f_}")
        x = t.step("ax.subst", [a1, a2], f"put {a}{c}{gg}{h} and {h}{gg}{f_}{d} for {a}{c}{f_}{d}", out=q(a, c, f_, d))
        x = t.step("ax.subst", [x, a3], f"put {c}{b}{k}{gg} and {gg}{k}{e}{f_} for {c}{b}{e}{f_}: the square {a}{b}{e}{d} is the four figures", out=q(c, b, e, f_))
        f1 = t.step("lem.square_figure", [f["sqf"], A, B], f"the figure {a}{b}{e}{d} is the square on {a}{b}")
        f2 = t.step("lem.square_figure", [f["sqC"], C, B], f"the figure {c}{b}{k}{gg} is the square on {c}{b}")
        f3 = t.step("lem.square_figure", [f["sqH"], H, G], f"the figure {h}{gg}{f_}{d} is the square on {h}{gg}")
        f4 = t.step("lem.sq_of_equal", [conclusion_naming(f["i34A"], seg(a, c))], f"{h}{gg} equals {a}{c}, so the squares on them are equal")
        x = t.step("ax.subst", [x, f1], f"the square {a}{b}{e}{d} is the square on {a}{b}", out=q(a, b, e, d))
        x = t.step("ax.subst", [x, f2], f"{c}{b}{k}{gg} is the square on {c}{b}", out=q(c, b, k, gg))
        x = t.step("ax.subst", [x, f3], f"{h}{gg}{f_}{d} is the square on {h}{gg}", out=q(h, gg, f_, d))
        x = t.step("ax.subst", [x, f4], f"which equals the square on {a}{c}", out=P.sq(h, gg))
        x = t.step("ax.subst", [x, f["rect1"]], f"{a}{c}{gg}{h} is the rectangle {a}{c}, {c}{b}", out=q(a, c, gg, h))
        return t.step("ax.subst", [x, f["rect2"]],
                      f"and so is {gg}{k}{e}{f_}: the square on {a}{b} equals the squares on {a}{c}, {c}{b} with twice the rectangle {a}{c}, {c}{b}",
                      out=q(gg, k, e, f_))
