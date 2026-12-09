"""Lemma: parallels through the ends of two equal parts of one straight line cut off equal parts of another. On AC
and its produced part CkCk1 equal to AC, the parallels CP1, CkPk, Ck1Pk1 meet the straight line AB at P1, Pk, Pk1:
PkPk1 equals AP1. By Book I: through Pk the parallel to AC meets Ck1Pk1 at K; CkCk1KPk is a parallelogram (I.30,
I.34), so PkK equals CkCk1, that is AC; the triangles AP1C and PkPk1K have two angles equal (I.29) and the sides
AC, PkK opposite the equal angles at P1 and Pk1 equal, so they are equal (I.26)."""


def parallels_through_equal_parts_cut_off_equal_parts(t, A, C, P1, Pk, Pk1, Ck, Ck1, L1, Lk, Lk1, unit, reason=None):
    """A, P1, Pk, Pk1 on one straight line in that order (P1 may be Pk), A, C, Ck, Ck1 on another (C may be Ck);
    L1, Lk, Lk1: C P1, Ck Pk, Ck1 Pk1 each parallel to one straight line (Lk1 is None where that straight line is
    Ck1 Pk1 itself); unit: Ck Ck1 equals A C. Returns the step concluding PkPk1 equals
    AP1."""
    An, Cn, nP1, nPk, nPk1, nCk, nCk1 = (x.value["pt"] for x in (A, C, P1, Pk, Pk1, Ck, Ck1))
    pars = [x for x in (L1, Lk, Lk1) if x is not None]
    # the straight line the parallels are parallel to
    to = next(x for x in P.one_fact(Lk.value)[1:] if nCk not in x)
    with t.use("lem:parallels_through_equal_parts_cut_off_equal_parts",
               reason or f"{nCk}{nCk1} equals {An}{Cn}, and the parallels through their ends cut {An}{nPk1}: {nPk}{nPk1} equals {An}{nP1}",
               inputs=[A, C, P1, Pk, Pk1, Ck, Ck1, unit] + pars):
        m = t.coords
        gname, nK = fresh_names(t, 2)
        g = free_point(t, "c.I31.line", [Pk, A, C], gname, f"through {nPk} draw a straight line parallel to {An}{Cn}",
                       avoid_lines=[(m[An], m[nPk1])])
        K = line_meet(t, Pk, g, Ck1, Pk1, nK)
        # CkPk and Ck1K are parallel
        if Lk1 is not None:
            p2 = t.step("I.30", i30(t, Lk, Lk1), f"{nCk}{nPk} and {nCk1}{nPk1} are both parallel to {to}: they are parallel to one another")
        else:
            p2 = Lk
        p1 = pick(g, P.facts_of(g.value)[0])
        pg = t.step("def.parallelogram_from", [Ck, Ck1, K, Pk, p1, p2],
                    f"{nCk}{nCk1}{nK}{nPk} has its opposite sides parallel: it is a parallelogram")
        s34 = t.step("I.34", [pg], f"the opposite sides {nPk}{nK} and {nCk}{nCk1} of the parallelogram are equal")
        eK = pick(s34, P.facts_of(s34.value)[0])
        eK = t.step("ax.trans", [eK, unit], f"and {nCk}{nCk1} equals {An}{Cn}: so {nPk}{nK} equals {An}{Cn}")
        # the angles at Pk and at A
        a1 = t.step("I.29.ext", [p1, Pk, K, A, C, Pk, A, Pk1],
                    f"{An}{nPk1} falls on the parallels {nPk}{nK} and {An}{Cn}: the exterior angle {nPk1}{nPk}{nK} equals the interior and opposite angle {nPk}{An}{Cn}")
        if nPk != nP1:
            s = t.step("fig.same_angle", [Pk, A, C, P1],
                       f"{nP1} is on {An}{nPk}, so the angle {nPk}{An}{Cn} is the angle {nP1}{An}{Cn}")
            a1 = t.step("ax.trans", [a1, s], f"so the angle {nPk1}{nPk}{nK} equals the angle {nP1}{An}{Cn}")
        # the angles at Pk1 and at P1
        if nPk == nP1:
            par1 = p2
        elif Lk1 is not None:
            par1 = t.step("I.30", i30(t, L1, Lk1),
                          f"{Cn}{nP1} and {nCk1}{nPk1} are both parallel to {to}: they are parallel to one another")
        else:
            par1 = L1
        a2 = t.step("I.29.ext", [par1, P1, C, Pk1, K, P1, Pk1, A],
                    f"{An}{nPk1} falls on the parallels {nP1}{Cn} and {nPk1}{nK}: the exterior angle {An}{nP1}{Cn} equals the interior and opposite angle {nP1}{nPk1}{nK}")
        if nPk != nP1:
            s = t.step("fig.same_angle", [P1, Pk1, K, Pk],
                       f"{nPk} is on {nPk1}{nP1}, so the angle {nP1}{nPk1}{nK} is the angle {nPk}{nPk1}{nK}")
            a2 = t.step("ax.trans", [a2, s], f"so the angle {An}{nP1}{Cn} equals the angle {nPk}{nPk1}{nK}")
        k26 = t.step("I.26", [a1, a2, eK, A, C, P1, Pk, K, Pk1],
                     f"two angles of the triangle {An}{Cn}{nP1} equal two angles of {nPk}{nK}{nPk1} each to each, and the sides {An}{Cn}, {nPk}{nK} opposite the equal angles at {nP1} and {nPk1} are equal: {nPk}{nPk1} equals {An}{nP1}")
        return pick(k26, eq([seg(An, nP1)], [seg(nPk, nPk1)]))
