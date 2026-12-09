"""Lemma (proved from Book I by I.47): two right-angled triangles whose hypotenuses are equal and which have one
side about the right angle equal have the remaining sides equal.

right_triangles_hypotenuse_and_side(t, r1, r2, e_hyp, e_side, reason): r1 states that the angle X1 V1 Y1 is a right angle and r2
that the angle X2 V2 Y2 is; e_hyp states the hypotenuses X1Y1, X2Y2 equal, or is None where they are one straight
line (common to both triangles); e_side states the sides about the right angles V1X1, V2X2 equal. Returns the ref of
V1Y1 = V2Y2."""


def right_triangles_hypotenuse_and_side(t, r1, r2, e_hyp, e_side, reason):
    def corner(r):
        a = next(x for x in P.eq_sides_of(P.one_fact(r.value)) if x != ["R"])[0]
        return P.letters(a)
    x1, v1, y1 = corner(r1)
    x2, v2, y2 = corner(r2)
    with t.use("lem:right_triangles_hypotenuse_and_side", reason, inputs=[r1, r2, e_side] + ([e_hyp] if e_hyp is not None else [])):
        q1 = t.step("I.47", [r1], f"the triangle {x1}{v1}{y1} is right-angled at {v1}: the square on {x1}{y1} equals the squares on {v1}{x1} and {v1}{y1}")
        q2 = t.step("I.47", [r2], f"the triangle {x2}{v2}{y2} is right-angled at {v2}: the square on {x2}{y2} equals the squares on {v2}{x2} and {v2}{y2}")
        if e_hyp is None:
            s = t.step("ax.trans", [q1, q2], "both equal the square on the common hypotenuse: so the squares on the sides about the two right angles are together equal")
        else:
            h1, h2 = (P.letters(x[0]) for x in P.eq_sides_of(P.one_fact(e_hyp.value)))
            hq = t.step("lem.sq_of_equal", [e_hyp], f"the hypotenuses {h1} and {h2} are equal, so the squares on them are equal")
            s = t.step("ax.trans", [q1, hq], f"so the square on {h2} equals the squares on the sides about the first right angle")
            s = t.step("ax.trans", [s, q2], "so the squares on the sides about the two right angles are together equal")
        a, b = (P.letters(x[0]) for x in P.eq_sides_of(P.one_fact(e_side.value)))
        sq = t.step("lem.sq_of_equal", [e_side], f"{a} equals {b}, so the squares on them are equal")
        s = t.step("ax.subtract", [s, sq], f"take away the equal squares on {a} and {b}: the squares on the remaining sides are equal")
        return t.step("lem.equal_squares", [s], "equal squares stand on equal straight lines: the remaining sides are equal")
