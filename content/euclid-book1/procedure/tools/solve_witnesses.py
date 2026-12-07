# Families traced as witnesses of where-to-apply choices the sample holds and no
# traced family had (note 134 C7). Run by solve.py in its own namespace.


def mid_parallel(t, A, B, C, D, Ee, hD, hE):
    """D and E the middle points of AB and AC (hD: AD = DB, hE: AE = EC): DE
    is parallel to BC. The triangles DBE and EDC each equal ADE (I.38, between
    the parallels through E to AB and through D to AC), so they are equal, on
    the base DE and on one side of it, and between the same parallels (I.39).
    Returns the I.39 step."""
    a, b, c, d, e = (x.value["pt"] for x in (A, B, C, D, Ee))
    if not t.drawn(b, e):
        t.step("g.join", [B, Ee], f"join {b}{e}: the triangles {a}{d}{e} and {d}{b}{e} now stand on the halves of {a}{b}")
    if not t.drawn(c, d):
        t.step("g.join", [C, D], f"join {c}{d}: the triangles {a}{d}{e} and {e}{d}{c} now stand on the halves of {a}{c}")
    nK, nL = fresh_names(t, 2)
    K = free_point(t, "c.I31.line", [Ee, A, B], nK, f"through {e} draw a straight line parallel to {a}{b}, so that {a}{d}{e} and {d}{b}{e} lie between the same parallels")
    L_ = free_point(t, "c.I31.line", [D, A, C], nL, f"through {d} draw a straight line parallel to {a}{c}, so that {a}{d}{e} and {e}{d}{c} lie between the same parallels")
    t.step("g.join", [Ee, K], f"draw the parallel {e}{nK}")
    t.step("g.join", [D, L_], f"draw the parallel {d}{nL}")
    fK, fL = pick(K, P.par(e + nK, a + b)), pick(L_, P.par(d + nL, a + c))
    s5 = t.step("I.38", [hD, fK, A, D, D, B, Ee, Ee, K], f"{a}{d} equals {d}{b}, on one straight line, and {e} is on the parallel to {a}{b}: the triangles {a}{d}{e} and {d}{b}{e} are equal")
    s6 = t.step("I.38", [hE, fL, A, Ee, Ee, C, D, D, L_], f"{a}{e} equals {e}{c}, on one straight line, and {d} is on the parallel to {a}{c}: the triangles {a}{d}{e} and {e}{d}{c} are equal")
    s7 = t.step("ax.trans", [s5, s6], f"both equal the triangle {a}{d}{e}, so the triangles {d}{b}{e} and {e}{d}{c} are equal")
    return t.step("I.39", [s7, s7, D, Ee, D, Ee, B, C], f"the equal triangles {d}{b}{e} and {d}{c}{e} stand on the same base {d}{e} on the same side of it, so they are between the same parallels: {d}{e} is parallel to {b}{c}")


def _angle_at(fs, v):
    """The equality of opposite angles among I.34's conclusions whose first angle is at v."""
    for f in fs:
        if f[0] == "=" and all(x.startswith("a:") for x in f[1] + f[2]):
            for x, y in ((f[1][0], f[2][0]), (f[2][0], f[1][0])):
                if x[3] == v:
                    return f, x, y
    raise AssertionError(f"no angle at {v}")


# ---------------------------------------------------------------- medial_triangle_equiangular

@solver("medial_triangle_equiangular")
def medial_triangle_equiangular(params):
    pts = [(k, (params[k + "x"], params[k + "y"])) for k in "ABC"]
    m0 = dict(pts)
    mid = lambda p, q: ((m0[p][0] + m0[q][0]) / 2, (m0[p][1] + m0[q][1]) / 2)
    g = {k: pt(k, *xy) for k, xy in pts}
    g.update(D=pt("D", *mid("B", "C")), E=pt("E", *mid("C", "A")), F=pt("F", *mid("A", "B")))
    g.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
    g.update(h1=eq([seg("B", "D")], [seg("D", "C")]), h2=eq([seg("C", "E")], [seg("E", "A")]), h3=eq([seg("A", "F")], [seg("F", "B")]))
    t, (A, B, C, D, Ee, F) = setup(g, "A", "B", "C", "D", "E", "F")
    R = {"A": A, "B": B, "C": C, "D": D, "E": Ee, "F": F}
    h1, h2, h3 = t.g("h1"), t.g("h2"), t.g("h3")
    pFE = mid_parallel(t, A, B, C, F, Ee, h3, h2)     # FE parallel to BC
    pFD = mid_parallel(t, B, A, C, F, D, h3, h1)      # FD parallel to AC
    pED = mid_parallel(t, C, A, B, Ee, D, h2, h1)     # ED parallel to AB
    out = []
    # each angle of DEF is the opposite angle of a parallelogram with a vertex of ABC: (its vertex, the
    # parallelogram, its parallels, the angle of ABC, the middle points on that angle's arms in order)
    for v, quad, p1, p2, (w0, o, w2), (n0, n2) in (("D", "AFDE", pED, pFD, "BAC", "FE"),
                                                    ("E", "BDEF", pFE, pED, "ABC", "FD"),
                                                    ("F", "CEFD", pFD, pFE, "ACB", "ED")):
        pg = t.step("def.parallelogram_from", [R[c] for c in quad] + [p1, p2],
                    f"{quad} has its opposite sides parallel, so it is a parallelogram")
        k = t.step("I.34", [pg], f"the opposite angles of the parallelogram {quad} are equal")
        e1 = pick(k, next(f for f in P.facts_of(k.value) if f[0] == "=" and {x[3] for x in f[1] + f[2] if x.startswith("a:")} == {v, o}))
        s1 = t.step("fig.same_angle", [R[w0], R[o], R[n2], R[n0]], f"{n0} is on {o}{w0}, so the angle {n0}{o}{n2} is the angle {w0}{o}{n2}")
        s2 = t.step("fig.same_angle", [R[w2], R[o], R[w0], R[n2]], f"{n2} is on {o}{w2}, so the angle {w0}{o}{n2} is the angle {w0}{o}{w2}")
        e2 = t.step("ax.trans", [e1, s1], f"so the angle of DEF at {v} equals the angle {w0}{o}{n2}")
        out.append(t.step("ax.trans", [e2, s2], f"and so the angle of DEF at {v} equals the angle {w0}{o}{w2} of ABC"))
    t.step("g.state", out, "the triangle DEF is equiangular to the triangle ABC")
    return g, [("parallelograms_on_the_middle_points", t)]


# ---------------------------------------------------------------- incentre_divides_bisector

def _incentre(a, b, c):
    la, lb, lc = math.dist(b, c), math.dist(c, a), math.dist(a, b)
    s = la + lb + lc
    return ((la * a[0] + lb * b[0] + lc * c[0]) / s, (la * a[1] + lb * b[1] + lc * c[1]) / s)


@solver("incentre_divides_bisector")
def incentre_divides_bisector(params):
    a, b, c = ((params[k + "x"], params[k + "y"]) for k in "ABC")
    o = _incentre(a, b, c)
    d = _line_meet(a, o, b, c)[0]
    g = {k: pt(k, *xy) for k, xy in (("A", a), ("B", b), ("C", c), ("O", o), ("D", d))}
    g.update(segs("AB", "BC", "CA", "AD", "BO"))
    g.update(h1=eq([ang("B", "A", "O")], [ang("O", "A", "C")]), h2=eq([ang("A", "B", "O")], [ang("O", "B", "C")]))
    t, (A, B, C, O, D) = setup(g, "A", "B", "C", "O", "D")
    h1, h2 = t.g("h1"), t.g("h2")
    # BA is greater than BD: the angle ADB is greater than BAD
    x = t.step("I.16", [A, C, D, B], "CD of the triangle ACD is produced to B: the exterior angle ADB is greater than the interior opposite angle CAD")
    x = pick(x, gt([ang("A", "D", "B")], [ang("C", "A", "D")]))
    s = t.step("fig.same_angle", [D, A, C, O], "O is on AD, so the angle CAD is the angle CAO")
    x = t.step("ax.subst", [x, s], "so the angle ADB is greater than the angle CAO", out=ang("C", "A", "D"))
    x = t.step("ax.subst", [x, h1], "and the angle CAO equals BAO, AO bisecting the angle at A", out=ang("C", "A", "O"))
    s = t.step("fig.same_angle", [D, A, B, O], "O is on AD, so the angle BAD is the angle BAO")
    x = t.step("ax.subst", [x, s], "so the angle ADB is greater than the angle BAD", out=ang("B", "A", "O"))
    gBA = t.step("I.19", [x], "in the triangle ABD the greater angle ADB has the greater side AB opposite it: BA is greater than BD")
    Ee = t.tool("c.I3.on", [A, B, B, D, gBA], "E", "from BA cut off BE equal to BD")
    t.step("g.join", [O, Ee], "join OE")
    eE = pick(Ee, eq([seg("B", "E")], [seg("B", "D")]))
    s1 = t.step("fig.same_angle", [A, B, O, Ee], "E is on BA, so the angle ABO is the angle EBO")
    s2 = t.step("fig.same_angle", [C, B, O, D], "D is on BC, so the angle CBO is the angle DBO")
    s3 = t.step("ax.trans", [s1, h2], "so the angle EBO equals the angle CBO, BO bisecting the angle at B")
    s3 = t.step("ax.trans", [s3, s2], "and so equals the angle DBO")
    cB = t.step("ax.common", [B, O], "BO is common to the triangles EBO and DBO")
    k = t.step("I.4", [eE, cB, s3], "the triangles EBO and DBO have EB, BO equal to DB, BO and the angles between them equal: OE equals OD, and the angle BEO equals the angle BDO")
    eO = pick(k, eq([seg("E", "O")], [seg("D", "O")]))
    eA = pick(k, eq([ang("B", "E", "O")], [ang("B", "D", "O")]))
    # the angle AEO is greater than the angle EAO
    l1 = t.step("I.17", [B, A, D], "the angles BAD and BDA of the triangle ABD are together less than two right angles")
    l2 = t.step("I.13", [O, Ee, A, B], "OE stands on the straight line AB: the angles OEA and OEB together equal two right angles")
    s4 = t.step("fig.same_angle", [A, D, B, O], "O is on DA, so the angle BDA is the angle BDO")
    s4 = t.step("ax.trans", [s4, eA], "so the angle BDA equals the angle BEO")
    x = t.step("ax.subst", [l1, l2], "so the angles OEA, OEB together are greater than the angles BAD, BDA together", out="R")
    x = t.step("ax.subst", [x, s4], "put the angle BEO for the angle BDA", out=ang("A", "D", "B"))
    x = t.step("ax.cancel", [x], "take the angle BEO from both: the angle OEA is greater than the angle BAD")
    s5 = t.step("fig.same_angle", [B, A, D, Ee], "E is on AB, so the angle BAD is the angle EAD")
    s6 = t.step("fig.same_angle", [D, A, Ee, O], "O is on AD, so the angle EAD is the angle EAO")
    x = t.step("ax.subst", [x, s5], "so the angle OEA is greater than the angle EAD", out=ang("B", "A", "D"))
    x = t.step("ax.subst", [x, s6], "and so greater than the angle EAO", out=ang("D", "A", "E"))
    x = t.step("I.19", [x], "in the triangle AEO the greater angle AEO has the greater side AO opposite it: AO is greater than OE")
    t.step("ax.subst", [x, eO], "and OE equals OD: so AO is greater than OD", out=seg("E", "O"))
    return g, [("cut_off_the_equal_on_BA", t)]


# ---------------------------------------------------------------- triangle_on_three_sides_perpendiculars

@solver("triangle_on_three_sides_perpendiculars")
def triangle_on_three_sides_perpendiculars(params):
    fg, ab, cd, turn = params["FG"], params["AB"], params["CD"], params["turn_deg"]
    # the triangle on FG: K with FK = AB, GK = CD (I.22), above FG
    x = (fg * fg + ab * ab - cd * cd) / (2 * fg)
    h2 = ab * ab - x * x
    if h2 <= 0:
        raise OutsideBox("no two of the lines together greater than the third")
    k0 = (x, math.sqrt(h2))
    for p_, q_, r_ in ((k0, (0, 0), (fg, 0)), ((0, 0), (fg, 0), k0), ((fg, 0), k0, (0, 0))):
        # 1° short of a degenerate triangle, and of a right angle (a foot at a corner)
        u, w = P.sub(q_, p_), P.sub(r_, p_)
        deg = math.degrees(math.acos(max(-1, min(1, P.dot(u, w) / (math.hypot(*u) * math.hypot(*w))))))
        if P.within_margin(deg) or P.within_margin(abs(deg - 90)) or P.within_margin(180 - deg):
            raise OutsideBox("the triangle is within the margin of a degenerate figure or of a right angle")
    low = -0.15
    g = place([("F", (0, 0)), ("G", (fg, 0)), ("A", (0, low)), ("B", (ab, low)),
               ("C", (0, 2 * low)), ("D", (cd, 2 * low))], turn)
    g.update(segs("FG", "AB", "CD"))
    g.update(h1=gt([seg("F", "G"), seg("A", "B")], [seg("C", "D")]), h2=gt([seg("F", "G"), seg("C", "D")], [seg("A", "B")]),
             h3=gt([seg("A", "B"), seg("C", "D")], [seg("F", "G")]))
    t, (A, B, C, D, F, G) = setup(g, "A", "B", "C", "D", "F", "G")
    K = t.tool("c.I22", [F, G, A, B, C, D, t.g("h1"), t.g("h2"), t.g("h3")], "K",
               "on FG construct the triangle FGK with FK equal to AB and GK equal to CD")
    t.step("g.join", [F, K], "draw its side FK")
    t.step("g.join", [G, K], "draw its side GK")
    out = [pick(K, eq([seg("F", "K")], [seg("A", "B")])), pick(K, eq([seg("G", "K")], [seg("C", "D")]))]
    for (v, a, b), n in (((K, F, G), "L"), ((F, G, K), "M"), ((G, F, K), "N")):
        vn, an, bn = (x.value["pt"] for x in (v, a, b))
        foot = t.tool("c.I12", [v, a, b], n, f"from {vn} let fall the perpendicular {vn}{n} on {an}{bn}")
        line_through(t, a, b, t.coords[n])
        t.step("g.join", [v, foot], f"draw the perpendicular {vn}{n}")
        out.append(pick(foot, P.facts_of(foot.value)[0]))
    t.step("g.state", out, "the triangle FGK has its sides equal to the three given straight lines, and KL, FM, GN are its perpendiculars")
    return g, [("I.22_then_I.12", t)]


# ---------------------------------------------------------------- parallels_through_diagonal_joins_parallel

@solver("parallels_through_diagonal_joins_parallel")
def parallels_through_diagonal_joins_parallel(params):
    ab, ad, th, k_ = params["AB"], params["AD"], math.radians(params["angle_A_deg"]), params["K_frac"]
    D0 = (ad * math.cos(th), ad * math.sin(th))
    C0 = (ab + D0[0], D0[1])
    pts = [("A", (0, 0)), ("B", (ab, 0)), ("C", C0), ("D", D0), ("H", (k_ * D0[0], k_ * D0[1])), ("K", (k_ * C0[0], k_ * C0[1])),
           ("L", (ab + k_ * D0[0], k_ * D0[1])), ("E", (k_ * ab, 0)), ("F", (k_ * ab + D0[0], D0[1]))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "AC", "HL", "EF"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=P.par("AB", "HL"), h3=P.par("AD", "EF"))
    t, (A, B, C, D, Ee, F, H, K, L) = setup(g, *"ABCDEFHKL")
    pAD = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AD and BC of the parallelogram are parallel", result=P.par("AD", "BC"))
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of the parallelogram are parallel", result=P.par("AB", "CD"))
    pEK = t.step("fig.par_on_line", [t.g("h3"), Ee, F, K], "K is on EF, so EK is parallel to AD")
    pEB = t.step("I.30", i30(t, pEK, pAD), "EK and BC are both parallel to AD, so they are parallel to one another")
    pHD = t.step("I.30", i30(t, t.g("h2"), pAB), "HL and DC are both parallel to AB, so they are parallel to one another")
    q1 = t.step("def.parallelogram_from", [A, Ee, K, H, t.g("h2"), pEK], "AE is parallel to HK and AH to EK: AEKH is a parallelogram")
    q2 = t.step("def.parallelogram_from", [K, L, C, F, pHD, pEB], "KL is parallel to FC and KF to LC: KLCF is a parallelogram")
    q3 = t.step("def.parallelogram_from", [A, B, L, H, t.g("h2"), pAD], "AB is parallel to HL and AH to BL: ABLH is a parallelogram")
    q4 = t.step("def.parallelogram_from", [A, Ee, F, D, pAB, t.g("h3")], "AE is parallel to DF and AD to EF: AEFD is a parallelogram")
    c = t.step("I.43", [t.g("h1"), q1, q2, A, B, C, D, Ee, L, F, H, K],
               "AEKH and KLCF are the parallelograms about the diameter AC of ABCD: their complements EBLK and HKFD are equal")
    w1 = t.step("fig.area_split", [A, B, L, H, Ee, K], "EK cuts ABLH into AEKH and EBLK")
    w2 = t.step("fig.area_split", [A, Ee, F, D, K, H], "HK cuts AEFD into AEKH and HKFD")
    w = t.step("ax.subst", [w1, c], "put HKFD for its equal EBLK: ABLH is AEKH with HKFD", out=P.quad(*"EBLK"))
    w = t.step("ax.trans", [w, w2], "both are AEKH with HKFD: the parallelograms ABLH and AEFD are equal")
    t.step("g.join", [Ee, H], "join EH")
    t.step("g.join", [Ee, L], "join EL")
    t.step("g.join", [H, F], "join HF")
    d1 = t.step("I.41", [t.g("h2"), q3, H, L, B, A, Ee],
                "the parallelogram HLBA and the triangle HLE are on the same base HL and between the same parallels HL and AB: the parallelogram is double of the triangle")
    d2 = t.step("I.41", [t.g("h3"), q4, Ee, F, D, A, H],
                "the parallelogram EFDA and the triangle EFH are on the same base EF and between the same parallels EF and AD: the parallelogram is double of the triangle")
    w = t.step("ax.trans", [d1, w], "so the triangle HLE twice equals the parallelogram AEFD")
    w = t.step("ax.trans", [w, d2], "which is the triangle EFH twice")
    w = t.step("ax.halves", [w], "halves of equals are equal: the triangle HLE equals the triangle EFH")
    t.step("g.join", [F, L], "join FL")
    t.step("I.39", [w, w, H, Ee, H, Ee, F, L],
           "the equal triangles HEF and HEL stand on the same base HE on the same side of it, so they are between the same parallels: EH is parallel to FL")
    return g, [("complements", t)]


# ---------------------------------------------------------------- opposite_angles_equal_parallelogram

@solver("opposite_angles_equal_parallelogram")
def opposite_angles_equal_parallelogram(params):
    ab, ad, th = params["AB"], params["AD"], math.radians(params["angle_A_deg"])
    D0 = (ad * math.cos(th), ad * math.sin(th))
    g = place([("A", (0, 0)), ("B", (ab, 0)), ("C", (ab + D0[0], D0[1])), ("D", D0)], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=eq([ang("D", "A", "B")], [ang("B", "C", "D")]), h2=eq([ang("A", "B", "C")], [ang("C", "D", "A")]))
    t, (A, B, C, D) = setup(g, *"ABCD")
    h1, h2 = t.g("h1"), t.g("h2")
    s = t.step("I.32.cor1", [A, B, C, D], "the interior angles of the four-sided figure ABCD, with four right angles, equal eight right angles")
    s = t.step("ax.cancel", [s], "take four right angles from both: the four angles of ABCD together equal four right angles")
    a = t.step("ax.subst", [s, h1], "put the angle DAB for its equal BCD", out=ang("B", "C", "D"))
    a = t.step("ax.subst", [a, h2], "put the angle ABC for its equal CDA", out=ang("C", "D", "A"))
    a = t.step("ax.halves", [a], "halving: the angles DAB and ABC together equal two right angles")
    pAD = t.step("I.28.int", [a, A, D, B, C, A, B],
                 "AB falls on AD and BC making the interior angles on one side together two right angles: AD is parallel to BC")
    b = t.step("ax.subst", [s, h1], "put the angle BCD for its equal DAB", out=ang("D", "A", "B"))
    b = t.step("ax.subst", [b, h2], "put the angle ABC for its equal CDA", out=ang("C", "D", "A"))
    b = t.step("ax.halves", [b], "halving: the angles ABC and BCD together equal two right angles")
    pAB = t.step("I.28.int", [b, B, A, C, D, B, C],
                 "BC falls on AB and DC making the interior angles on one side together two right angles: AB is parallel to DC")
    t.step("def.parallelogram_from", [A, B, C, D, pAB, pAD], "both pairs of opposite sides of ABCD are parallel: it is a parallelogram")
    return g, [("angle_sum", t)]
