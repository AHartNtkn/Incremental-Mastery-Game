"""Lemma: the rectangle contained by a straight line and itself is the square on it, proved from Book I and Book II
Def. 1: on AB describe the square ABED (I.46). It is a parallelogram (its opposite sides are parallel, I.28) with a
right angle at B, contained by AB, BE, and BE equals AB (Def. 22); so it is the rectangle contained by AB, AB
(Book II Def. 1), and it is the square on AB."""


def rectangle_contained_by_straight_line_and_itself_is_square_on_it(t, A, B, reason):
    """Returns the ref of: the rectangle contained by AB, AB equals the square on AB."""
    a, b = A.value["pt"], B.value["pt"]
    with t.use("lem:rectangle_contained_by_straight_line_and_itself_is_square_on_it", reason, inputs=[A, B]):
        e, d = fresh_names(t, 2)
        sq = t.tool("c.I46", [A, B], e + d, f"on {a}{b} describe the square {a}{b}{e}{d}")
        E, D = t.points[e], t.points[d]
        R = {a: A, b: B, e: E, d: D}
        for x, y in ((b, e), (e, d), (d, a)):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        nm = a + b + e + d
        sqf = pick(sq, ["sq", P.fig_name("sq", nm)])
        pg, right = square_is_pg(t, sqf, nm, R)
        eBE = t.step("def.square", [sqf], f"the sides {b}{e} and {a}{b} of the square are equal", result=eq([seg(b, e)], [seg(a, b)]))
        eED = t.step("def.square", [sqf], f"the sides {e}{d} and {a}{b} of the square are equal", result=eq([seg(e, d)], [seg(a, b)]))
        rect = t.step("def.II.1", [pg, right[ang(b, e, d)], eBE, eED],
                      f"{nm} is right-angled at {e}: it is contained by {b}{e}, {e}{d}, and each equals {a}{b}, so it is the "
                      f"rectangle {a}{b}, {a}{b}")
        fig = t.step("lem.square_figure", [sqf, A, B], f"the figure {nm} is the square on {a}{b}")
        return t.step("ax.trans", [rect, fig], f"so the rectangle {a}{b}, {a}{b} is the square on {a}{b}")
