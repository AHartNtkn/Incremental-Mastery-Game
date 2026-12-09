"""Lemma: a four-sided figure whose opposite sides are equal is a parallelogram. Proved from Book I: the diameter
cuts it into two triangles with their sides equal each to each (I.8), so the alternate angles at the diameter are
equal and the opposite sides parallel (I.27)."""


def quadrilateral_with_opposite_sides_equal_is_parallelogram(t, A, B, C, D, eAB, eBC, reason):
    """ABCD a four-sided figure (corners in order, the diameter AC drawn) with AB equal to CD (eAB) and BC equal
    to DA (eBC). Returns the ref of ABCD a parallelogram."""
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    with t.use("lem:quadrilateral_with_opposite_sides_equal_is_parallelogram", reason, inputs=[A, B, C, D, eAB, eBC]):
        if not t.drawn(a, c):
            t.step("g.join", [A, C], f"join the diameter {a}{c}")
        k = t.step("ax.common", [A, C], f"{a}{c} is common to the triangles {a}{b}{c}, {c}{d}{a}")
        s1 = t.step("I.8", [eAB, k, eBC],
                    f"{b}{a}, {a}{c} equal {d}{c}, {c}{a} and the bases {b}{c}, {d}{a} are equal: the angles {b}{a}{c}, {a}{c}{d} are equal")
        p1 = t.step("I.27", [s1, B, A, C, D, A, C],
                    f"{a}{c} falls on {a}{b} and {c}{d} making the alternate angles {b}{a}{c}, {a}{c}{d} equal: {a}{b} is parallel to {c}{d}")
        s2 = t.step("I.8", [eBC, k, eAB],
                    f"{b}{c}, {c}{a} equal {d}{a}, {a}{c} and the bases {b}{a}, {d}{c} are equal: the angles {b}{c}{a}, {c}{a}{d} are equal")
        p2 = t.step("I.27", [s2, B, C, A, D, C, A],
                    f"{a}{c} falls on {c}{b} and {a}{d} making the alternate angles {b}{c}{a}, {c}{a}{d} equal: {b}{c} is parallel to {a}{d}")
        return t.step("def.parallelogram_from", [A, B, C, D, p1, p2],
                      f"both pairs of opposite sides are parallel: {a}{b}{c}{d} is a parallelogram")
