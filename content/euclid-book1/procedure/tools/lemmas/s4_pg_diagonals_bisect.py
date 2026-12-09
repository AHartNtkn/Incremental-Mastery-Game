"""Lemma: the diagonals of a parallelogram bisect one another. Proved from Book I (I.29, I.34, I.26)."""


def s4_pg_diagonals_bisect(t, pg, A, B, C, D, O, reason):
    """`pg` states ABCD a parallelogram (corners in order); its diagonals AC and BD are drawn and O is where they
    cut. Writes the proof beneath one step named "lem:pg_diagonals_bisect" and returns the refs of AO equal to
    OC and of BO equal to OD."""
    a, b, c, d, o = (x.value["pt"] for x in (A, B, C, D, O))
    with t.use("lem:pg_diagonals_bisect", reason):
        p1 = t.step("def.parallelogram", [pg], f"{a}{b}{c}{d} is a parallelogram, so {a}{b} is parallel to {c}{d}",
                    result=P.par(a + b, c + d))
        s1 = t.step("I.29.alt", [p1, B, A, C, D, A, C],
                    f"{a}{c} falls on the parallels {a}{b}, {c}{d}: the alternate angles {b}{a}{c}, {a}{c}{d} are equal")
        s2 = t.step("I.29.alt", [p1, A, B, D, C, B, D],
                    f"{b}{d} falls on the parallels {a}{b}, {c}{d}: the alternate angles {a}{b}{d}, {b}{d}{c} are equal")
        s3 = t.step("I.34", [pg], f"the opposite sides of the parallelogram are equal: {a}{b} equals {c}{d}")
        x1 = t.step("fig.same_angle", [C, A, B, O], f"{o} is on {a}{c}, so the angle {b}{a}{c} is the angle {b}{a}{o}")
        x2 = t.step("fig.same_angle", [A, C, D, O], f"{o} is on {c}{a}, so the angle {a}{c}{d} is the angle {o}{c}{d}")
        y1 = t.step("ax.trans", [x1, s1], f"so the angle {b}{a}{o} equals the angle {a}{c}{d}")
        y2 = t.step("ax.trans", [y1, x2], f"and so the angle {b}{a}{o} equals the angle {o}{c}{d}")
        x3 = t.step("fig.same_angle", [D, B, A, O], f"{o} is on {b}{d}, so the angle {a}{b}{d} is the angle {a}{b}{o}")
        x4 = t.step("fig.same_angle", [B, D, C, O], f"{o} is on {d}{b}, so the angle {b}{d}{c} is the angle {o}{d}{c}")
        y3 = t.step("ax.trans", [x3, s2], f"so the angle {a}{b}{o} equals the angle {b}{d}{c}")
        y4 = t.step("ax.trans", [y3, x4], f"and so the angle {a}{b}{o} equals the angle {o}{d}{c}")
        k = t.step("I.26", [y2, y4, pick(s3, eq([seg(a, b)], [seg(c, d)])), A, B, O, C, D, O],
                   f"the triangles {o}{a}{b}, {o}{c}{d} have two angles equal and the sides {a}{b}, {c}{d} between them "
                   f"equal: they are equal in every respect, so {a}{o} equals {o}{c} and {b}{o} equals {o}{d}")
        return pick(k, eq([seg(a, o)], [seg(c, o)])), pick(k, eq([seg(b, o)], [seg(d, o)]))
