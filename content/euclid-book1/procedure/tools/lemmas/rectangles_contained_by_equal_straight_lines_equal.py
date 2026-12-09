"""Lemma: rectangles contained by equal straight lines are equal. Euclid uses it throughout Book II without
stating it (Book II Def. 1 reads a rectangle by straight lines equal to its sides); proved from Book I by
describing one rectangle and reading it both ways: at A draw a straight line at right angles to AB and cut off
from it AX equal to CD; the parallels through X to AB and through B to AX meet at Y (I.31), and ABYX is a
parallelogram right-angled at A. It is contained by AB, AX, that is by AB, CD; and, AB, CD being equal to the other
two straight lines, by those (Book II Def. 1). So the two rectangles are one figure, and equal."""


def rectangles_contained_by_equal_straight_lines_equal(t, A, B, C, D, eAB, eCD, reason):
    """The rectangle contained by AB, CD; eAB states AB equal to a straight line A'B', eCD states CD equal to a
    straight line C'D' (either may be None, the side then kept). Returns the ref of: the rectangle AB, CD equals the
    rectangle A'B', C'D'."""
    a, b, c, d = (x.value["pt"] for x in (A, B, C, D))
    assert eAB is not None or eCD is not None

    def other(fact, mine):
        u, v = P.eq_sides_of(P.one_fact(fact.value))
        return (v if u == [seg(*mine)] else u)[0][2:]

    a2 = other(eAB, a + b) if eAB is not None else a + b
    c2 = other(eCD, c + d) if eCD is not None else c + d
    with t.use("lem:rectangles_contained_by_equal_straight_lines_equal", reason,
               inputs=[A, B, C, D] + [x for x in (eAB, eCD) if x is not None]):
        m = t.coords
        nk, nx, nz, ny = fresh_names(t, 4)
        # the straight line at right angles to AB at A, drawn through A to the side away from K
        K = free_point(t, "c.I11", [A, A, B], nk, f"at {a} draw {a}{nk} at right angles to {a}{b}")
        t.step("g.join", [A, K], f"join {a}{nk}")
        ray = t.produce(K, A, f"produce {nk}{a} beyond {a}")
        X = t.tool("c.I3", [ray, K, A, C, D], nx, f"from {nk}{a} produced cut off {a}{nx} equal to {c}{d}")
        eAX = pick(X, P.facts_of(X.value)[0])
        r = t.step("I.13", [B, A, K, X], f"{b}{a} stands on the straight line {nk}{nx}: the angles {b}{a}{nk}, {b}{a}{nx} together equal two right angles")
        r = t.step("ax.subst", [r, pick(K, P.facts_of(K.value)[0])], f"the angle {b}{a}{nk} is a right angle", out=ang(b, a, nk))
        rA = t.step("ax.cancel", [r], f"take one right angle from both: the angle {b}{a}{nx} is a right angle")
        # the parallels through B to AX and through X to AB, meeting at Y
        y0 = (m[b][0] + m[nx][0] - m[a][0], m[b][1] + m[nx][1] - m[a][1])
        Z = free_point(t, "c.I31.line", [B, A, X], nz, f"through {b} draw a straight line parallel to {a}{nx}", avoid=[y0])
        Y, pXY, _ = parallel_to_meet(t, X, A, B, B, Z, f"through {nx} draw a straight line parallel to {a}{b}", name=ny)
        pBY = t.step("fig.par_on_line", [pick(Z, P.facts_of(Z.value)[0]), B, Z, Y], f"{ny} is on {b}{nz}, so {b}{ny} is parallel to {a}{nx}")
        pg = t.step("def.parallelogram_from", [A, B, Y, X, pXY, pBY],
                    f"{a}{b} is parallel to {nx}{ny} and {a}{nx} to {b}{ny}: {a}{b}{ny}{nx} is a parallelogram")
        fig = P.quad(*P.one_fact(pg.value)[1])
        # the step writes which side each equality puts another straight line for: where that line is the other
        # side of the figure (CD or C'D' is AB itself) the definition reads the equality either way
        r1 = t.step("def.II.1", [pg, rA, eAX],
                    f"{a}{b}{ny}{nx} is right-angled at {a}: it is contained by {a}{b}, {a}{nx}, and {a}{nx} equals {c}{d}, so it is the rectangle {a}{b}, {c}{d}",
                    result=eq([fig], [P.rect(a, b, c, d)]))
        e2 = t.step("ax.trans", [eAX, eCD], f"{a}{nx} equals {c}{d}, which equals {c2}: {a}{nx} equals {c2}") if eCD is not None else eAX
        r2 = t.step("def.II.1", [pg, rA, e2] + ([eAB] if eAB is not None else []),
                    (f"and, {a}{b} and {a}{nx} being equal to {a2} and {c2}, it is the rectangle {a2}, {c2}" if eAB is not None else
                     f"and, {a}{nx} being equal to {c2}, it is the rectangle {a2}, {c2}"),
                    result=eq([fig], [P.rect(*a2, *c2)]))
        return t.step("ax.trans", [r1, r2], f"so the rectangle {a}{b}, {c}{d} equals the rectangle {a2}, {c2}")
