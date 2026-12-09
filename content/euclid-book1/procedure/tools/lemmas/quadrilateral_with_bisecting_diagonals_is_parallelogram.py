"""Lemma: a four-sided figure whose diagonals bisect one another is a parallelogram (the converse of
lem:parallelogram_diagonals_bisect_one_another), proved from Book I (I.15, I.4, I.27)."""


def quadrilateral_with_bisecting_diagonals_is_parallelogram(t, A, B, C, D, O, eAO, eBO, reason):
    """A four-sided figure ABCD whose diagonals AC, BD cut at O and bisect one another (eAO: AO = OC,
    eBO: BO = OD) is a parallelogram. Book I proves it: the vertical angles at O (I.15) make the triangles on
    the halves equal (I.4), so the alternate angles at each diagonal are equal and the opposite sides parallel
    (I.27). Returns the ref of the parallelogram."""
    a, b, c, d, o = (x.value["pt"] for x in (A, B, C, D, O))
    with t.use("lem:quadrilateral_with_bisecting_diagonals_is_parallelogram", reason, inputs=[A, B, C, D, O, eAO, eBO]):
        out = []
        for (x, y, X, Y) in ((b, d, B, D), (d, b, D, B)):
            v = t.step("I.15", [A, C, X, Y, O], f"{a}{c} and {x}{y} cut at {o}: the vertical angles {a}{o}{x}, {c}{o}{y} are equal")
            k = t.step("I.4", [eAO, eBO, v], f"{a}{o}, {o}{x} equal {c}{o}, {o}{y} and contain equal angles: "
                       f"the triangles {a}{o}{x} and {c}{o}{y} are equal in every respect")
            s1 = t.step("fig.same_angle", [C, A, X, O], f"{o} is on {a}{c}, so the angle {o}{a}{x} is the angle {c}{a}{x}")
            s2 = t.step("fig.same_angle", [A, C, Y, O], f"{o} is on {c}{a}, so the angle {o}{c}{y} is the angle {a}{c}{y}")
            s3 = t.step("ax.trans", [s1, pick(k, eq([ang(o, a, x)], [ang(o, c, y)]))], f"so the angle {c}{a}{x} equals the angle {o}{c}{y}")
            s4 = t.step("ax.trans", [s3, s2], f"and so the alternate angles {c}{a}{x}, {a}{c}{y} are equal")
            out.append(t.step("I.27", [s4, X, A, C, Y, A, C],
                              f"{a}{c} falls on {a}{x} and {c}{y} making the alternate angles equal: {a}{x} is parallel to {c}{y}"))
        return t.step("def.parallelogram_from", [A, B, C, D, out[0], out[1]],
                      f"both pairs of opposite sides are parallel: {a}{b}{c}{d} is a parallelogram")
