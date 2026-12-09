"""Lemma (from Def. 15 and Def. 17): the diameters of a circle are equal, each being two radii."""


def diameters_equal(t, k, O, W, X, Y, C, D, lines, ons=None, reason=None):
    """The circle k (centre O, drawn through W); XY and CD diameters (X, O, Y and C, O, D in straight lines).
    `lines`: name pair ("XY" or "CD") -> the step proving that straight line, where a proposition proved it (a step
    reads a proved line only by citing it); a straight line the figure knows is not listed. Returns the step
    concluding XY equals CD."""
    On, Xn, Yn, Cn, Dn = (x.value["pt"] for x in (O, X, Y, C, D))
    with t.use("lem:diameters_equal", reason or f"{Xn}{Yn} and {Cn}{Dn} are diameters: they are equal",
               inputs=[k, O, W, X, Y, C, D] + list(lines.values()) + ons_of(ons)):
        def parts(A, B):
            An, Bn = A.value["pt"], B.value["pt"]
            L = lines.get(An + Bn)
            if L is None:
                return t.step("fig.seg_sum", [A, O, B], f"{On} is on {An}{Bn}: {An}{Bn} is {An}{On}, {On}{Bn} together")
            return t.step("fig.seg_sum_on_line", [A, O, B, L], f"{On} is on {An}{Bn}: {An}{Bn} is {An}{On}, {On}{Bn} together")
        s = parts(X, Y)
        r1 = equal_radii(t, k, O, W, X, C, ons)
        r2 = equal_radii(t, k, O, W, Y, D, ons)
        s = t.step("ax.subst", [s, r1], f"put {On}{Cn} for its equal {On}{Xn}", out=seg(On, Xn))
        s = t.step("ax.subst", [s, r2], f"and {On}{Dn} for its equal {On}{Yn}", out=seg(On, Yn))
        c = parts(C, D)
        return t.step("ax.trans", [s, c], f"and {Cn}{On}, {On}{Dn} together are {Cn}{Dn}: {Xn}{Yn} equals {Cn}{Dn}")
