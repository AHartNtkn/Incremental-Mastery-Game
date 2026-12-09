"""Lemma: a four-sided figure with two opposite sides parallel and one diagonal bisected by the other is a
parallelogram. Proved from Book I: the alternate angles at the bisected diagonal (I.29) and the vertical angles at
the crossing (I.15) make the triangles on the parallel sides equal in every respect (I.26), so the parallel sides
are equal, and the straight lines joining the ends of equal and parallel straight lines are parallel (I.33)."""


def quadrilateral_with_two_sides_parallel_and_one_diagonal_bisected_is_parallelogram(t, A, B, C, D, E, pAB, eAE, reason):
    """ABCD a four-sided figure (corners in order) with AB parallel to CD (pAB), its diagonals AC, BD cutting at E,
    and AE equal to EC (eAE). Returns the ref of ABCD a parallelogram."""
    a, b, c, d, e = (x.value["pt"] for x in (A, B, C, D, E))
    with t.use("lem:quadrilateral_with_two_sides_parallel_and_one_diagonal_bisected_is_parallelogram", reason,
               inputs=[A, B, C, D, E, pAB, eAE]):
        s1 = t.step("I.29.alt", [pAB, B, A, C, D, A, C],
                    f"{a}{c} falls on the parallels {a}{b}, {c}{d}: the alternate angles {b}{a}{c}, {a}{c}{d} are equal")
        x1 = t.step("fig.same_angle", [C, A, B, E], f"{e} is on {a}{c}, so the angle {b}{a}{c} is the angle {b}{a}{e}")
        x2 = t.step("fig.same_angle", [A, C, D, E], f"{e} is on {c}{a}, so the angle {a}{c}{d} is the angle {e}{c}{d}")
        y1 = t.step("ax.trans", [x1, s1], f"so the angle {b}{a}{e} equals the angle {a}{c}{d}")
        y2 = t.step("ax.trans", [y1, x2], f"and so the angle {b}{a}{e} equals the angle {e}{c}{d}")
        v = t.step("I.15", [A, C, B, D, E], f"{a}{c} and {b}{d} cut at {e}: the vertical angles {a}{e}{b}, {c}{e}{d} are equal")
        k = t.step("I.26", [y2, v, eAE, A, E, B, C, E, D],
                   f"the triangles {a}{e}{b}, {c}{e}{d} have the angles at {a}, {e} equal to those at {c}, {e} and the "
                   f"sides {a}{e}, {e}{c} between them equal: they are equal in every respect, so {a}{b} equals {c}{d}")
        s2 = t.step("I.33", [pick(k, eq([seg(a, b)], [seg(c, d)])), pAB, A, B, D, C],
                    f"{a}{b}, {d}{c} are equal and parallel: {a}{d}, {b}{c}, joining their ends towards the same parts, "
                    f"are parallel")
        return t.step("def.parallelogram_from", [A, B, C, D, pAB, pick(s2, P.par(a + d, b + c))],
                      f"both pairs of opposite sides are parallel: {a}{b}{c}{d} is a parallelogram")
