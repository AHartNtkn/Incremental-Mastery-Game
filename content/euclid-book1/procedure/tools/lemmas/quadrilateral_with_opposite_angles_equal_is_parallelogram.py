"""Lemma: a four-sided figure whose opposite angles are equal is a parallelogram. Proved from Book I: its four
angles make four right angles (lem:quadrilateral_angles_equal_four_right_angles), so two neighbouring angles make
two right angles, and the sides they stand on are parallel (I.28)."""


def quadrilateral_with_opposite_angles_equal_is_parallelogram(t, A, B, C, D, eA, eB, reason):
    """ABCD a four-sided figure (corners in order) with the angles DAB, BCD equal (eA) and the angles ABC, CDA
    equal (eB). Returns the ref of ABCD a parallelogram."""
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    with t.use("lem:quadrilateral_with_opposite_angles_equal_is_parallelogram", reason, inputs=[A, B, C, D, eA, eB]):
        s = quadrilateral_angles_equal_four_right_angles(
            t, A, B, C, D, f"the four angles of {a}{b}{c}{d} together equal four right angles")
        s = t.step("ax.subst", [s, eA], f"put the angle {d}{a}{b} for its equal {b}{c}{d}", out=ang(b, c, d))
        s = t.step("ax.subst", [s, eB], f"and the angle {a}{b}{c} for its equal {c}{d}{a}: twice the angles {d}{a}{b}, "
                   f"{a}{b}{c} make four right angles", out=ang(c, d, a))
        s = t.step("ax.halves", [s], f"halves of equals are equal: the angles {d}{a}{b}, {a}{b}{c} together make two right angles")
        p1 = t.step("I.28", [s, A, D, B, C, A, B],
                    f"{a}{b} falls on {a}{d} and {b}{c} making the interior angles on the same side equal to two right "
                    f"angles: {a}{d} is parallel to {b}{c}")
        s = t.step("ax.subst", [s, eB], f"put the angle {c}{d}{a} for its equal {a}{b}{c}: the angles {d}{a}{b}, {c}{d}{a} "
                   f"together make two right angles", out=ang(a, b, c))
        p2 = t.step("I.28", [s, D, C, A, B, D, A],
                    f"{a}{d} falls on {d}{c} and {a}{b} making the interior angles on the same side equal to two right "
                    f"angles: {a}{b} is parallel to {d}{c}")
        return t.step("def.parallelogram_from", [A, B, C, D, p2, p1],
                      f"both pairs of opposite sides are parallel: {a}{b}{c}{d} is a parallelogram")
