"""Lemma: of two rectangles with one side equal, the one whose other side is the greater is the greater: if S1 lies
between O and S2, the rectangle OS2, ZW is greater than the rectangle OS1, ZW. By Book I and Book II Def. 1: at O set
up OK at right angles to OS2 (I.11), cut off OM equal to ZW (I.3), and draw through M the parallel to OS2 and through
S1, S2 the parallels to OM (I.31), meeting it at N1, N2; OS2N2M is the rectangle OS2, ZW and OS1N1M the rectangle
OS1, ZW (Book II Def. 1), and the first is made up of the second and S1S2N2N1, so is greater (the whole is greater
than the part)."""


def rectangle_on_greater_straight_line_greater(t, O, S1, S2, Z, W, reason):
    """S1 between O and S2 on a straight line the figure knows. Returns the step concluding the rectangle OS2, ZW is
    greater than the rectangle OS1, ZW."""
    o, s1, s2, z, w = (p.value["pt"] for p in (O, S1, S2, Z, W))
    with t.use("lem:rectangle_on_greater_straight_line_greater", reason, inputs=[O, S1, S2, Z, W]):
        m = t.coords
        k_, m_, n1, n2, a1, a2, a3 = fresh_names(t, 7)
        if not t.drawn(o, s2):
            t.step("g.join", [O, S2], f"join {o}{s2}")
        K = free_point(t, "c.I11", [O, S2, O], k_, f"at {o} draw {o}{k_} at right angles to {o}{s2}")
        rK = pick(K, eq([ang(s2, o, k_)], ["R"]))
        ray = t.produce(K, O, f"produce {k_}{o} beyond {o}")
        M = t.tool("c.I3", [ray, K, O, Z, W], m_, f"cut off {o}{m_} equal to {z}{w}")
        eM = pick(M, eq([seg(o, m_)], [seg(z, w)]))
        r = t.step("I.13", [S2, O, K, M], f"{s2}{o} stands on {k_}{m_}: the angles {s2}{o}{k_}, {s2}{o}{m_} together equal two right angles")
        r = t.step("ax.subst", [r, rK], f"the angle {s2}{o}{k_} is a right angle", out=ang(s2, o, k_))
        rM = t.step("ax.cancel", [r], f"take a right angle from both: the angle {s2}{o}{m_} is a right angle")
        rM1 = t.step("fig.same_angle", [S2, O, M, S1], f"{s1} is on {o}{s2}: the angle {s1}{o}{m_} is the angle {s2}{o}{m_}")
        rM1 = t.step("ax.trans", [rM, rM1], f"so the angle {s1}{o}{m_} is a right angle")
        m = t.coords
        d = P.sub(m[s2], m[o])
        n10, n20 = P.add_at(m[m_], d, math.dist(m[o], m[s1])), P.add_at(m[m_], d, math.dist(m[o], m[s2]))
        K1 = free_point(t, "c.I31.line", [M, O, S2], a1, f"through {m_} draw a straight line parallel to {o}{s2}", avoid=[n10, n20])
        K2 = free_point(t, "c.I31.line", [S2, O, M], a2, f"through {s2} draw a straight line parallel to {o}{m_}", avoid=[n20])
        N2 = line_meet(t, M, K1, S2, K2, n2)
        K3 = free_point(t, "c.I31.line", [S1, O, M], a3, f"through {s1} draw a straight line parallel to {o}{m_}", avoid=[n10])
        N1 = line_meet(t, M, K1, S1, K3, n1)
        p1 = t.step("fig.par_on_line", [pick(K1, P.par(m_ + a1, o + s2)), M, K1, N2], f"{n2} is on the parallel through {m_}: {m_}{n2} is parallel to {o}{s2}")
        p2 = t.step("fig.par_on_line", [pick(K2, P.par(s2 + a2, o + m_)), S2, K2, N2], f"{n2} is on the parallel through {s2}: {s2}{n2} is parallel to {o}{m_}")
        p3 = t.step("fig.par_on_line", [pick(K1, P.par(m_ + a1, o + s2)), M, K1, N1], f"{n1} is on the parallel through {m_}: {m_}{n1} is parallel to {o}{s2}")
        p4 = t.step("fig.par_on_line", [pick(K3, P.par(s1 + a3, o + m_)), S1, K3, N1], f"{n1} is on the parallel through {s1}: {s1}{n1} is parallel to {o}{m_}")
        g2 = t.step("def.parallelogram_from", [O, S2, N2, M, p1, p2],
                    f"{o}{s2} is parallel to {m_}{n2} and {s2}{n2} to {o}{m_}: {o}{s2}{n2}{m_} is a parallelogram")
        g1 = t.step("def.parallelogram_from", [O, S1, N1, M, p3, p4],
                    f"{o}{s1} is parallel to {m_}{n1} and {s1}{n1} to {o}{m_}: {o}{s1}{n1}{m_} is a parallelogram")
        r2 = t.step("def.II.1", [g2, rM, eM], f"{o}{s2}{n2}{m_} is right-angled at {o}, and {o}{m_} equals {z}{w}: it is the rectangle {o}{s2}, {z}{w}")
        r1 = t.step("def.II.1", [g1, rM1, eM], f"{o}{s1}{n1}{m_} is right-angled at {o}, and {o}{m_} equals {z}{w}: it is the rectangle {o}{s1}, {z}{w}")
        sp = t.step("fig.area_split", [O, S2, N2, M, S1, N1], f"{s1}{n1} cuts {o}{s2}{n2}{m_} into {o}{s1}{n1}{m_} and {s1}{s2}{n2}{n1}")
        g = pick(t.step("ax.whole_part_sum", [sp], f"the whole {o}{s2}{n2}{m_} is greater than its part {o}{s1}{n1}{m_}"),
                 P.gt([P.quad(o, s2, n2, m_)], [P.quad(o, s1, n1, m_)]))
        g = t.step("ax.subst", [g, r2], f"{o}{s2}{n2}{m_} is the rectangle {o}{s2}, {z}{w}", out=P.quad(o, s2, n2, m_))
        return t.step("ax.subst", [g, r1], f"and {o}{s1}{n1}{m_} the rectangle {o}{s1}, {z}{w}: so the rectangle {o}{s2}, {z}{w} is greater than the rectangle {o}{s1}, {z}{w}",
                      out=P.quad(o, s1, n1, m_))
