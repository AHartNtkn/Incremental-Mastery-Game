"""Lemma (the squares on two sides of a triangle and the median to the third, proved from Book I): the squares on
two sides of a triangle together are double the square on the straight line from their common vertex to the
middle of the third side and the square on half the third side.

squares_on_two_sides_double_median_and_half_base(t, A, B, C, M, eBM, on, reason): ABC is a triangle, M is the
middle of BC (eBM: BM equals MC), AM is drawn, and `on` is the step that saw the perpendicular from A on MC fall
between M and C. Returns the ref of its conclusion: the squares on AB, AC together equal twice the square on AM
and twice the square on BM.

The proof: let fall AD perpendicular to BC. The squares on AB, AC are the squares on AD, DB and on AD, DC (I.47);
BC is cut equally at M and unequally at D, so the squares on BD, DC are double the squares on BM, MD (II.9,
lem:unequal_parts_squares_double_half_and_between); and the squares on AD, DM are the square on AM (I.47)."""


def squares_on_two_sides_double_median_and_half_base(t, A, B, C, M, eBM, on, reason):
    a, b, c, mm = (r.value["pt"] for r in (A, B, C, M))
    assert on.value == f"between {mm} and {c}", "the perpendicular from A falls between M and C"
    S = P.sq
    # II.9's figure is set up on the side of BC away from A
    side = -1 if P.cross(P.sub(t.coords[c], t.coords[b]), P.sub(t.coords[a], t.coords[b])) > 0 else 1
    with t.use("lem:squares_on_two_sides_double_median_and_half_base", reason, inputs=[A, B, C, M, eBM, on]):
        nD = fresh_names(t, 1)[0]
        D = t.tool("c.I12", [A, B, C], nD, f"from {a} let fall {a}{nD} perpendicular to {b}{c}")
        t.step("g.join", [A, D], f"draw {a}{nD}")
        rB = pick(D, P.facts_of(D.value)[0])
        q1 = t.step("I.47", [rB], f"{a}{nD}{b} is right-angled at {nD}: the square on {a}{b} equals the squares on {a}{nD}, {nD}{b}")
        s = t.step("I.13", [A, D, B, C], f"{a}{nD} stands on {b}{c}: the angles {a}{nD}{b}, {a}{nD}{c} together equal two right angles")
        s = t.step("ax.subst", [s, rB], f"the angle {a}{nD}{b} is a right angle", out=ang(a, nD, b))
        rC = t.step("ax.cancel", [s], f"take one right angle from both: the angle {a}{nD}{c} is a right angle")
        q2 = t.step("I.47", [rC], f"{a}{nD}{c} is right-angled at {nD}: the square on {a}{c} equals the squares on {a}{nD}, {nD}{c}")
        s = t.step("fig.same_angle", [B, D, A, M], f"{mm} is on {nD}{b}, so the angle {a}{nD}{mm} is the angle {a}{nD}{b}")
        rM = t.step("ax.trans", [s, rB], f"so the angle {a}{nD}{mm} is a right angle")
        q3 = t.step("I.47", [rM], f"{a}{nD}{mm} is right-angled at {nD}: the square on {a}{mm} equals the squares on {a}{nD}, {nD}{mm}")
        k = unequal_parts_squares_double_half_and_between(
            t, B, C, M, D, eBM,
            f"{b}{c} is cut equally at {mm} and unequally at {nD}: the squares on {b}{nD}, {nD}{c} together are double "
            f"the squares on {b}{mm}, {mm}{nD}", side=side)
        s = t.step("ax.add", [q1, q2], f"add: the squares on {a}{b}, {a}{c} together equal twice the square on {a}{nD} "
                   f"and the squares on {b}{nD}, {nD}{c}",
                   result=eq([S(a, b), S(a, c)], [S(a, nD), S(b, nD), S(a, nD), S(c, nD)]))
        s = t.step("ax.subst", [s, k], f"put twice the squares on {b}{mm}, {mm}{nD} for the squares on {b}{nD}, {nD}{c}",
                   out=S(b, nD))
        d2 = t.step("ax.doubles", [q3], f"doubles of equals: twice the square on {a}{mm} equals twice the squares on "
                    f"{a}{nD}, {nD}{mm}")
        return t.step("ax.subst", [s, d2], f"and twice the square on {a}{mm} for twice the squares on {a}{nD}, "
                      f"{nD}{mm}: the squares on {a}{b}, {a}{c} together are double the squares on {a}{mm}, {b}{mm}",
                      out=S(a, nD))
