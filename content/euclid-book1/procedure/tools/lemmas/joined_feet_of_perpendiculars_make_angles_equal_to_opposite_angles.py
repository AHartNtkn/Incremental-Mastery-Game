"""Lemma: the straight line joining the feet of two perpendiculars of a triangle makes with the sides angles equal
to the opposite angles of the triangle, proved from Book I."""


def joined_feet_of_perpendiculars_make_angles_equal_to_opposite_angles(t, B, A, C, F, D, rF, rD, reason):
    """F on BA and D on BC are the feet of the perpendiculars CF, AD of the triangle ABC (rF: the angle AFC
    right; rD: the angle ADC right), FD joined: the angle BDF equals the angle BAC and the angle BFD equals
    the angle BCA. Book I proves it: the middle point N of AC is as far from F and D as from A and C (the
    right angles), so the triangles NAF, NFD, NDC are isosceles (I.5), and the four angles of AFDC, four right
    angles, are twice the angles NAF, NFD, NDC; each of BDF, BFD makes two right angles with the angle next to
    it (I.13). Returns (the ref of BDF = BAC, the ref of BFD = BCA)."""
    b, a, c, f, d = (x.value["pt"] for x in (B, A, C, F, D))
    with t.use("lem:joined_feet_of_perpendiculars_make_angles_equal_to_opposite_angles", reason, inputs=[B, A, C, F, D, rF, rD]):
        n = fresh_names(t, 1)[0]
        N = t.tool("c.I10", [A, C], n, f"bisect {a}{c} at {n}")
        eAN = pick(N, eq([seg(a, n)], [seg(c, n)]))
        t.step("g.join", [N, F], f"join {n}{f}")
        t.step("g.join", [N, D], f"join {n}{d}")
        m1 = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(t, A, F, C, N, eAN, rF, f"the angle {a}{f}{c} is right: {n}{f} equals {n}{a}")
        m2 = middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(t, C, D, A, N, eAN, rD, f"the angle {a}{d}{c} is right: {n}{d} equals {n}{c}")
        i1 = t.step("I.5", [m1], f"{n}{f} equals {n}{a}: the angles {n}{a}{f}, {n}{f}{a} are equal")
        e1 = t.step("ax.trans", [m1, eAN], f"{n}{f} equals {n}{a}, which equals {n}{c}")
        e2 = t.step("ax.trans", [e1, m2], f"so {n}{f} equals {n}{d}")
        i2 = t.step("I.5", [e2], f"{n}{f} equals {n}{d}: the angles {n}{f}{d}, {n}{d}{f} are equal")
        i3 = t.step("I.5", [m2], f"{n}{d} equals {n}{c}: the angles {n}{d}{c}, {n}{c}{d} are equal")
        q = quadrilateral_angles_equal_four_right_angles(t, A, F, D, C, f"the four angles of {a}{f}{d}{c} together equal four right angles")
        x1 = t.step("fig.same_angle", [C, A, F, N], f"{n} is on {a}{c}: the angle {c}{a}{f} is the angle {n}{a}{f}")
        x2 = t.step("fig.ang_sum", [A, F, D, N], f"{f}{n} is within the angle {a}{f}{d}: it is the angles {a}{f}{n}, {n}{f}{d} together")
        x3 = t.step("fig.ang_sum", [F, D, C, N], f"{d}{n} is within the angle {f}{d}{c}: it is the angles {f}{d}{n}, {n}{d}{c} together")
        x4 = t.step("fig.same_angle", [A, C, D, N], f"{n} is on {c}{a}: the angle {a}{c}{d} is the angle {n}{c}{d}")
        aNAF, aNFA = ang(n, a, f), ang(n, f, a)
        aNFD, aNDF = ang(n, f, d), ang(n, d, f)
        aNDC, aNCD = ang(n, d, c), ang(n, c, d)
        R4 = ["R"] * 4
        s = t.step("ax.subst", [q, x1], f"put the angle {n}{a}{f} for {c}{a}{f}", out=ang(c, a, f))
        s = t.step("ax.subst", [s, x2], f"put the angles {a}{f}{n}, {n}{f}{d} for {a}{f}{d}", out=ang(a, f, d))
        s = t.step("ax.subst", [s, x3], f"put the angles {f}{d}{n}, {n}{d}{c} for {f}{d}{c}", out=ang(f, d, c))
        s = t.step("ax.subst", [s, x4], f"put the angle {n}{c}{d} for {a}{c}{d}", out=ang(a, c, d))
        s = t.step("ax.subst", [s, i1], f"put the angle {n}{a}{f} for its equal {n}{f}{a}", out=aNFA)
        s = t.step("ax.subst", [s, i2], f"put the angle {n}{f}{d} for its equal {n}{d}{f}", out=aNDF)
        s = t.step("ax.subst", [s, i3], f"put the angle {n}{d}{c} for its equal {n}{c}{d}: the angles {n}{a}{f}, {n}{f}{d}, {n}{d}{c} twice "
                   f"together equal four right angles", out=aNCD)
        h = t.step("ax.halves", [s], f"halves of equals: the angles {n}{a}{f}, {n}{f}{d}, {n}{d}{c} together equal two right angles")
        # the angle BDF
        u1 = t.step("I.13", [F, D, B, C], f"{f}{d} stands on {b}{c}: the angles {f}{d}{b}, {f}{d}{c} together equal two right angles")
        u2 = t.step("ax.subst", [u1, x3], f"put the angles {f}{d}{n}, {n}{d}{c} for {f}{d}{c}", out=ang(f, d, c))
        u3 = t.step("ax.subst", [u2, i2], f"put the angle {n}{f}{d} for its equal {n}{d}{f}", out=aNDF)
        u4 = t.step("ax.trans", [u3, h], f"so the angles {f}{d}{b}, {n}{f}{d}, {n}{d}{c} together equal the angles {n}{a}{f}, {n}{f}{d}, {n}{d}{c}")
        u5 = t.step("ax.cancel", [u4], f"take away the angles {n}{f}{d}, {n}{d}{c}: the angle {f}{d}{b} equals the angle {n}{a}{f}")
        u6 = t.step("fig.same_angle", [B, A, C, F], f"{f} is on {a}{b}: the angle {b}{a}{c} is the angle {f}{a}{c}")
        u7 = t.step("ax.trans", [u5, x1], f"the angle {n}{a}{f} is the angle {c}{a}{f}: so the angle {f}{d}{b} equals the angle {c}{a}{f}")
        r1 = t.step("ax.trans", [u7, u6], f"and so the angle {b}{d}{f} equals the angle {b}{a}{c}")
        # the angle BFD
        w1 = t.step("I.13", [D, F, A, B], f"{d}{f} stands on {a}{b}: the angles {d}{f}{a}, {d}{f}{b} together equal two right angles")
        w2 = t.step("ax.subst", [w1, x2], f"put the angles {a}{f}{n}, {n}{f}{d} for {a}{f}{d}", out=ang(a, f, d))
        w3 = t.step("ax.subst", [w2, i1], f"put the angle {n}{a}{f} for its equal {n}{f}{a}", out=aNFA)
        w4 = t.step("ax.trans", [w3, h], f"so the angles {d}{f}{b}, {n}{a}{f}, {n}{f}{d} together equal the angles {n}{a}{f}, {n}{f}{d}, {n}{d}{c}")
        w5 = t.step("ax.cancel", [w4], f"take away the angles {n}{a}{f}, {n}{f}{d}: the angle {d}{f}{b} equals the angle {n}{d}{c}")
        w6 = t.step("ax.trans", [w5, i3], f"which equals the angle {n}{c}{d}")
        w7 = t.step("ax.trans", [w6, x4], f"the angle {n}{c}{d} is the angle {a}{c}{d}: so the angle {d}{f}{b} equals the angle {a}{c}{d}")
        w8 = t.step("fig.same_angle", [B, C, A, D], f"{d} is on {c}{b}: the angle {b}{c}{a} is the angle {d}{c}{a}")
        r2 = t.step("ax.trans", [w7, w8], f"and so the angle {b}{f}{d} equals the angle {b}{c}{a}")
        return r1, r2
