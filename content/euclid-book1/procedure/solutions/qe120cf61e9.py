KIND = "relation"


def _foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    k = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + k * d[0], a[1] + k * d[1])


def solve():
    # the equilateral triangle ABC, P any point within it, PD, PE, PF the perpendiculars on BC, CA, AB
    B0, C0 = (0.10, 0.18), (0.90, 0.18)
    A0 = (0.50, 0.18 + 0.8 * math.sqrt(3) / 2)
    P0 = (0.41, 0.37)
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "P": pt("P", *P0),
         "D": pt("D", *_foot(P0, B0, C0)), "E": pt("E", *_foot(P0, C0, A0)), "F": pt("F", *_foot(P0, A0, B0))}
    g.update(segs("AB", "BC", "CA", "PD", "PE", "PF"))
    g.update(l1=P.line_fact("B", "D", "C"), l2=P.line_fact("C", "E", "A"), l3=P.line_fact("A", "F", "B"),
             h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "A")]),
             h3=eq([ang("P", "D", "B")], ["R"]), h4=eq([ang("P", "E", "C")], ["R"]), h5=eq([ang("P", "F", "A")], ["R"]),
             goal=eq([seg("A", "G")], [seg("P", "D"), seg("P", "E"), seg("P", "F")]))
    t, (A, B, C, Pp, D, E, F) = setup(g, *"ABCPDEF")
    R = {"A": A, "B": B, "C": C, "P": Pp, "D": D, "E": E, "F": F}
    # the angles of the equilateral triangle are equal
    k1 = t.step("I.5", [t.g("h1")], "BA equals BC, so the angles BAC and BCA are equal")
    h6 = t.step("ax.trans", [t.g("h1"), t.g("h2")], "AB and CA both equal BC, so AB equals AC")
    k2 = t.step("I.5", [h6], "AB equals AC, so the angles ABC and ACB are equal")
    # the perpendicular from A on BC, the constant
    G = t.tool("c.I12", [A, B, C], "G", "from A let fall AG perpendicular to BC: the sum is to be shown equal to AG")
    t.step("g.join", [A, G], "join AG")
    R["G"] = G
    # through P the parallel to BC, meeting AB at X, AC at Y and AG at H
    X, pPX, line = parallel_meet(t, Pp, B, C, A, B, "X", None, then=[(A, C), (A, G)])
    Y, pPY, _ = parallel_meet(t, Pp, B, C, A, C, "Y", None, line=line)
    H, pPH, _ = parallel_meet(t, Pp, B, C, A, G, "H", None, line=line)
    R.update(X=X, Y=Y, H=H)
    # the triangle AXY is equilateral in its angles: AX equals AY
    a1 = t.step("I.29.ext", [pPX, X, Y, B, C, X, B, A], "AB falls on the parallels XY and BC: the exterior angle AXY equals the interior opposite angle XBC")
    a2 = t.step("fig.same_angle", [A, B, C, X], "X is on BA, so the angle XBC is the angle ABC")
    a3 = t.step("ax.trans", [a1, a2], "so the angle AXY equals the angle ABC")
    a4 = t.step("I.29.ext", [pPY, Y, X, C, B, Y, C, A], "AC falls on the parallels YX and CB: the exterior angle AYX equals the interior opposite angle YCB")
    a5 = t.step("fig.same_angle", [A, C, B, Y], "Y is on CA, so the angle YCB is the angle ACB")
    a6 = t.step("ax.trans", [a4, a5], "so the angle AYX equals the angle ACB")
    a7 = t.step("ax.trans", [a3, k2], "the angle AXY equals the angle ABC, which equals the angle ACB")
    a8 = t.step("ax.trans", [a7, a6], "so the angles AXY and AYX are equal")
    # in the triangle AXY: the perpendicular XM from X on AY is PE and PF together
    M = t.tool("c.I12", [X, A, C], "M", "from X let fall XM perpendicular to AC")
    t.step("g.join", [X, M], "join XM")
    R["M"] = M
    N, pPN, _ = parallel_meet(t, Pp, A, C, X, M, "N", None)
    R["N"] = N
    rXMA = pick(M, eq([ang("X", "M", "A")], ["R"]))
    rNMC = _right_transfer(t, R, "M", "X", "A", "N", "C", rXMA)
    b1 = t.step("fig.same_angle", [C, M, N, E], "E is on MC, so the angle NME is the angle NMC")
    rNME = t.step("ax.trans", [b1, rNMC], "so the angle NME is a right angle")
    rPEM = _right_transfer(t, R, "E", "P", "C", "P", "M", t.g("h4"))
    b2 = t.step("ax.add", [rNME, rPEM], "the interior angles NME and MEP together make two right angles", side=["R", "R"])
    pNM = t.step("I.28.int", [b2, M, N, E, Pp, M, E], "so MN is parallel to EP")
    pg1 = t.step("def.parallelogram_from", [Pp, N, M, E, pPN, pNM], "PNME has its opposite sides parallel, so it is a parallelogram")
    k3 = t.step("I.34", [pg1], "the opposite sides of the parallelogram PNME are equal")
    eNM = pick(k3, eq([seg("E", "P")], [seg("N", "M")]))
    # XN equals PF (I.26)
    c1 = t.step("I.29.ext", [pPN, N, Pp, M, C, N, M, X], "XM falls on the parallels NP and MC: the exterior angle XNP equals the interior opposite angle NMC")
    rXNP = t.step("ax.trans", [c1, rNMC], "so the angle XNP is a right angle")
    rPFX = _right_transfer(t, R, "F", "P", "A", "P", "X", t.g("h5"))
    c2 = t.step("ax.trans", [rXNP, rPFX], "the angles XNP and PFX are both right angles, so they are equal")
    c3 = t.step("I.29.ext", [pPN, Pp, N, Y, A, Pp, Y, X], "XY falls on the parallels PN and YA: the exterior angle XPN equals the interior opposite angle PYA")
    c4 = t.step("fig.same_angle", [X, Y, A, Pp], "P is on YX, so the angle PYA is the angle XYA")
    c5 = t.step("ax.trans", [c3, c4], "so the angle XPN equals the angle AYX")
    c6 = t.step("ax.trans", [c5, a8], "and so equals the angle AXY")
    c7 = t.step("fig.same_angle", [Y, X, A, Pp], "P is on XY, so the angle AXP is the angle AXY")
    c8 = t.step("fig.same_angle", [A, X, Pp, F], "F is on XA, so the angle FXP is the angle AXP")
    c9 = t.step("ax.trans", [c6, c7], "so the angle XPN equals the angle AXP")
    c10 = t.step("ax.trans", [c9, c8], "and so equals the angle FXP")
    c11 = t.step("ax.common", [Pp, X], "PX is common to the triangles PNX and XFP")
    k4 = t.step("I.26.aas", [c2, c10, c11, N, Pp, X, F, X, Pp],
                "the triangles PNX and XFP have the right angles at N and F equal, the angles NPX and FXP equal, and the side PX, opposite the right angles, common: so XN equals PF")
    eXN = pick(k4, eq([seg("N", "X")], [seg("F", "P")]))
    d1 = t.step("fig.seg_sum", [X, N, M], "N is on XM: XM is XN and NM together")
    d2 = t.step("ax.subst", [d1, eXN], "XN equals PF", out=seg("N", "X"))
    d3 = t.step("ax.subst", [d2, eNM], "and NM equals PE: so XM equals PF and PE together", out=seg("N", "M"))
    # XM equals AH (I.26)
    e1 = t.step("I.29.ext", [pPH, H, X, G, B, H, G, A], "AG falls on the parallels HX and GB: the exterior angle AHX equals the interior opposite angle HGB")
    rAGB = pick(G, eq([ang("A", "G", "B")], ["R"]))
    e2 = t.step("fig.same_angle", [A, G, B, H], "H is on GA, so the angle HGB is the angle AGB")
    rHGB = t.step("ax.trans", [rAGB, e2], "so the angle HGB is a right angle")
    rAHX = t.step("ax.trans", [e1, rHGB], "so the angle AHX is a right angle")
    e4 = t.step("ax.trans", [rXMA, rAHX], "the angles XMA and AHX are both right angles, so they are equal")
    e5 = t.step("fig.same_angle", [C, A, X, M], "M is on AC, so the angle MAX is the angle CAX")
    e6 = t.step("fig.same_angle", [B, A, C, X], "X is on AB, so the angle CAX is the angle CAB")
    e7 = t.step("ax.trans", [e5, e6], "so the angle MAX is the angle CAB")
    e8 = t.step("ax.trans", [k1, k2], "the angles BAC and ABC both equal the angle ACB, so they are equal")
    e9 = t.step("ax.trans", [e7, e8], "so the angle MAX equals the angle ABC")
    e10 = t.step("ax.trans", [e9, a3], "and so equals the angle AXY")
    e11 = t.step("fig.same_angle", [Y, X, A, H], "H is on XY, so the angle AXH is the angle AXY")
    e12 = t.step("ax.trans", [e10, e11], "so the angle MAX equals the angle AXH")
    e13 = t.step("ax.common", [A, X], "AX is common to the triangles XMA and AHX")
    k5 = t.step("I.26.aas", [e4, e12, e13, X, M, A, A, H, X],
                "the triangles XMA and AHX have the right angles at M and H equal, the angles MAX and AXH equal, and the side AX, opposite the right angles, common: so XM equals AH")
    eXM = pick(k5, eq([seg("M", "X")], [seg("A", "H")]))
    # HG equals PD (I.34)
    rHGD = _right_transfer(t, R, "G", "H", "B", "H", "D", rHGB)
    rPDG = _right_transfer(t, R, "D", "P", "B", "P", "G", t.g("h3"))
    f1 = t.step("ax.add", [rHGD, rPDG], "the interior angles HGD and GDP together make two right angles", side=["R", "R"])
    pHG = t.step("I.28.int", [f1, G, H, D, Pp, G, D], "so GH is parallel to DP")
    pg2 = t.step("def.parallelogram_from", [Pp, H, G, D, pPH, pHG], "PHGD has its opposite sides parallel, so it is a parallelogram")
    k6 = t.step("I.34", [pg2], "the opposite sides of the parallelogram PHGD are equal")
    eHG = pick(k6, eq([seg("D", "P")], [seg("G", "H")]))
    # AG is AH and HG
    w1 = t.step("fig.seg_sum", [A, H, G], "H is on AG: AG is AH and HG together")
    w2 = t.step("ax.subst", [w1, eXM], "AH equals XM", out=seg("A", "H"))
    w3 = t.step("ax.subst", [w2, d3], "and XM equals PF and PE together", out=seg("M", "X"))
    t.step("ax.subst", [w3, eHG], "and HG equals PD: so AG equals PD, PE and PF together, whatever point within the triangle P is", out=seg("G", "H"))
    return g, [("parallel_through_the_point", t)]
