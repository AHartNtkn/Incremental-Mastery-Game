"""Lemma: a four-sided figure with two opposite sides parallel and two opposite angles equal is a parallelogram.
Proved from Book I: the interior angles on one of the other sides together make two right angles (I.29); put the
equal angle for one of them, and the interior angles on a parallel side make two right angles, so the other sides
are parallel (I.28)."""


def quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram(t, A, B, C, D, pAB, eA, reason):
    """ABCD a four-sided figure (corners in order) with AB parallel to CD (pAB) and the angles DAB, BCD equal (eA).
    Returns the ref of ABCD a parallelogram."""
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    with t.use("lem:quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram", reason,
               inputs=[A, B, C, D, pAB, eA]):
        s1 = t.step("I.29.int", [pAB, B, A, C, D, B, C],
                    f"{b}{c} falls on the parallels {a}{b}, {c}{d}: the interior angles {a}{b}{c}, {b}{c}{d} on the same "
                    f"side together equal two right angles")
        s2 = t.step("ax.subst", [s1, eA], f"put the angle {d}{a}{b}, equal to it, for the angle {b}{c}{d}: the angles "
                    f"{d}{a}{b}, {a}{b}{c} together equal two right angles", out=ang(b, c, d))
        p2 = t.step("I.28", [s2, A, D, B, C, A, B],
                    f"{a}{b} falls on {a}{d} and {b}{c} making the interior angles on the same side equal to two right "
                    f"angles: {a}{d} is parallel to {b}{c}")
        return t.step("def.parallelogram_from", [A, B, C, D, pAB, p2],
                      f"both pairs of opposite sides are parallel: {a}{b}{c}{d} is a parallelogram")
