# The quad group's families (note 134 C3, note 54: full traces of admitted
# items whose worked solutions choose an axiom at a step read for a statement
# about quadrilaterals, or quadrilaterals and triangles). Run by solve.py in
# its own namespace (solver, P, Trace and the helpers there).


def _pg_points(params, extra=()):
    """The parallelogram ABCD on AB with the angle at A, and further points
    given as fractions (u along AB, v along AD) of it."""
    ab, ad, th = params["AB"], params["AD"], math.radians(params["angle_A_deg"])
    D0 = (ad * math.cos(th), ad * math.sin(th))
    at = lambda u, v: (u * ab + v * D0[0], v * D0[1])
    pts = [("A", at(0, 0)), ("B", at(1, 0)), ("C", at(1, 1)), ("D", at(0, 1))]
    return pts + [(k, at(u, v)) for k, (u, v) in extra]


# ---------------------------------------------------------------- two_triangles_half_parallelogram

@solver("two_triangles_half_parallelogram")
def two_triangles_half(params):
    pts = _pg_points(params, [("P", (params["P_u"], params["P_v"]))])
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "PA", "PB", "PC", "PD"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")])
    t, (A, B, C, D, Pp) = setup(g, "A", "B", "C", "D", "P")
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of the parallelogram are parallel", result=P.par("AB", "CD"))
    pAD = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AD and BC of the parallelogram are parallel", result=P.par("AD", "BC"))
    E, fPE, line = parallel_meet(t, Pp, A, B, A, D, "E", None, line_reason="through P draw a straight line parallel to AB",
                                 then=[(B, C)])
    F = line_meet(t, Pp, line["K"], B, C, "F")
    pEF = t.step("fig.par_on_line", [fPE, E, Pp, F], "F is on EP produced, so EF is parallel to AB")
    pAE = t.step("fig.par_on_line", [pAD, A, D, E], "E is on AD, so AE is parallel to BC")
    pBF = t.step("fig.par_on_line", [pAE, B, C, F], "F is on BC, so BF is parallel to AE")
    pDE = t.step("fig.par_on_line", [pAD, D, A, E], "E is on DA, so DE is parallel to BC")
    pCF = t.step("fig.par_on_line", [pDE, C, B, F], "F is on CB, so CF is parallel to DE")
    pEFDC = t.step("I.30", i30(t, pEF, pAB), "EF and DC are both parallel to AB, so they are parallel to one another")
    q1 = t.step("def.parallelogram_from", [A, B, F, E, pEF, pBF], "AB is parallel to EF and AE to BF: ABFE is a parallelogram")
    q2 = t.step("def.parallelogram_from", [E, F, C, D, pEFDC, pCF], "EF is parallel to DC and ED to FC: EFCD is a parallelogram")
    d1 = t.step("I.41", [pEF, q1, A, B, F, E, Pp],
                "the parallelogram ABFE and the triangle PAB are on the same base AB and between the same parallels AB and EF: the parallelogram is double of the triangle")
    d2 = t.step("I.41", [pEFDC, q2, D, C, F, E, Pp],
                "the parallelogram DCFE and the triangle PCD are on the same base DC and between the same parallels DC and EF: the parallelogram is double of the triangle")
    s = t.step("ax.add", [d1, d2], "add the equals: the parallelograms ABFE and EFCD together are double of the triangles PAB and PCD together",
               result=eq([P.quad(*"ABFE"), P.quad(*"EFCD")], [tri("P", "A", "B")] * 2 + [tri("P", "C", "D")] * 2))
    w = t.step("fig.area_split", [A, B, C, D, E, F], "EF cuts the parallelogram ABCD into ABFE and EFCD")
    t.step("ax.trans", [w, s], "so the parallelogram ABCD is double of the triangles PAB and PCD together: they are half of it")
    return g, [("parallel_through_P", t)]


# ---------------------------------------------------------------- parallelogram_double_triangles_cut_off

@solver("parallelogram_double_triangles_cut_off")
def double_triangles_cut_off(params):
    e, k = params["E_frac"], params["k"]
    ab, ad, th = params["AB"], params["AD"], math.radians(params["angle_A_deg"])
    D0 = (ad * math.cos(th), ad * math.sin(th))
    E0, C0 = (e * ab, 0.0), (ab + D0[0], D0[1])
    lerp = lambda p, q, s: (p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1]))
    pts = _pg_points(params, [("E", (e, 0)), ("H", (0, k)), ("K", (1, k))]) + [("F", lerp(E0, D0, k)), ("G", lerp(E0, C0, k))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "ED", "EC", "HK"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=P.par("AB", "HK"))
    t, refs = setup(g, *"ABCDEFGHK")
    A, B, C, D, Ee, F, G, H, K = refs
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of the parallelogram are parallel", result=P.par("AB", "CD"))
    pAD = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AD and BC of the parallelogram are parallel", result=P.par("AD", "BC"))
    pHK = t.step("I.30", i30(t, t.g("h2"), pAB), "HK and DC are both parallel to AB, so they are parallel to one another")
    pDH = t.step("fig.par_on_line", [pAD, D, A, H], "H is on DA, so DH is parallel to BC")
    pCK = t.step("fig.par_on_line", [pDH, C, B, K], "K is on CB, so CK is parallel to DH")
    q = t.step("def.parallelogram_from", [H, K, C, D, pHK, pCK], "HK is parallel to DC and HD to KC: HKCD is a parallelogram")
    d0 = t.step("I.41", [pAB, t.g("h1"), D, C, B, A, Ee],
                "the parallelogram ABCD and the triangle EDC are on the same base DC and between the same parallels DC and AB: the parallelogram is double of the triangle")
    w = t.step("fig.area_split", [A, B, C, D, H, K], "HK cuts the parallelogram ABCD into ABKH and HKCD")
    t.step("g.join", [D, G], "join DG")
    s1 = t.step("fig.area_split_tri", [D, Ee, C, G], "G is on EC: the triangle EDC is made up of EDG and GDC")
    s2 = t.step("ax.subst", [d0, s1], "put EDG and GDC for one of the two triangles EDC", out=tri("C", "D", "E"))
    s2 = t.step("ax.subst", [s2, s1], "and for the other: the parallelogram ABCD is double of EDG and GDC together", out=tri("C", "D", "E"))
    d1 = t.step("I.41", [pHK, q, D, C, K, H, G],
                "the parallelogram HKCD and the triangle GDC are on the same base DC and between the same parallels DC and HK: the parallelogram is double of the triangle")
    s3 = t.step("ax.trans", [w, s2], "ABKH and HKCD together are double of EDG and GDC together")
    r1 = t.step("ax.subtract", [s3, d1], "take away HKCD and the double of GDC, which are equal: the parallelogram ABKH is double of the triangle EDG",
                result=eq([P.quad(*"ABKH")], [tri("E", "D", "G")] * 2))
    t.step("g.join", [C, F], "join CF")
    s4 = t.step("fig.area_split_tri", [C, Ee, D, F], "F is on ED: the triangle ECD is made up of ECF and FCD")
    s5 = t.step("ax.subst", [d0, s4], "put ECF and FCD for one of the two triangles ECD", out=tri("C", "D", "E"))
    s5 = t.step("ax.subst", [s5, s4], "and for the other: the parallelogram ABCD is double of ECF and FCD together", out=tri("C", "D", "E"))
    d2 = t.step("I.41", [pHK, q, D, C, K, H, F],
                "the parallelogram HKCD and the triangle FDC are on the same base DC and between the same parallels DC and HK: the parallelogram is double of the triangle")
    s6 = t.step("ax.trans", [w, s5], "ABKH and HKCD together are double of ECF and FCD together")
    r2 = t.step("ax.subtract", [s6, d2], "take away HKCD and the double of FCD, which are equal: the parallelogram ABKH is double of the triangle ECF",
                result=eq([P.quad(*"ABKH")], [tri("E", "C", "F")] * 2))
    t.step("g.state", [r1, r2], "so the parallelogram AHKB is double of either of the triangles EDG and ECF")
    return g, [("double_of_EDC", t)]


# ---------------------------------------------------------------- square_greater_than_rhombus

@solver("square_greater_than_rhombus")
def square_rhombus(params):
    s, th = params["side"], math.radians(params["angle_deg"])
    F0 = (s * math.cos(th), s * math.sin(th))
    g = place([("A", (0, 0)), ("B", (s, 0)), ("C", (s, s)), ("D", (0, s)), ("E", (s + F0[0], F0[1])), ("F", F0)],
              params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "BE", "EF", "FA"))
    g.update(h1=["sq", P.fig_name("sq", "ABCD")], h2=["rh", P.fig_name("rh", "ABEF")])
    t, (A, B, C, D, Ee, F) = setup(g, *"ABCDEF")
    # the rhombus is a parallelogram
    t.step("g.join", [A, Ee], "join AE, a diameter of the rhombus")
    cAE = t.step("ax.common", [A, Ee], "AE is a side of both triangles AEF and EAB")
    eEF = t.step("def.rhombus", [t.g("h2")], "a rhombus has all its sides equal: EF equals AB", result=eq([seg("E", "F")], [seg("A", "B")]))
    eAF = t.step("def.rhombus", [t.g("h2")], "and AF equals BE", result=eq([seg("A", "F")], [seg("B", "E")]))
    a1 = t.step("I.8", [cAE, eEF, eAF], "the triangles AEF and EAB have EA, EF equal to AE, AB and the base AF equal to EB: the angle AEF equals the angle EAB")
    pAB = t.step("I.27", [a1, B, A, Ee, F, A, Ee], "AE falls on AB and EF making the alternate angles EAB and AEF equal: AB is parallel to EF")
    a2 = t.step("I.8", [eAF, cAE, eEF], "the triangles FAE and BEA have AF, AE equal to EB, EA and the base FE equal to BA: the angle FAE equals the angle AEB")
    pAF = t.step("I.27", [a2, F, A, Ee, B, A, Ee], "AE falls on AF and EB making the alternate angles FAE and AEB equal: AF is parallel to BE")
    rh = t.step("def.parallelogram_from", [A, B, Ee, F, pAB, pAF], "both pairs of opposite sides of ABEF are parallel: the rhombus is a parallelogram")
    # the sides AD, BC of the square are parallel
    rA = t.step("def.square", [t.g("h1")], "ABCD is a square, so its angle DAB is a right angle", result=eq([ang("D", "A", "B")], ["R"]))
    rB = t.step("def.square", [t.g("h1")], "and its angle ABC is a right angle", result=eq([ang("A", "B", "C")], ["R"]))
    s2 = t.step("ax.add", [rA, rB], "the angles DAB and ABC together make two right angles",
                result=eq(["R", "R"], [ang("A", "B", "C"), ang("B", "A", "D")]))
    pAD = t.step("I.28", [s2, A, D, B, C, A, B],
                 "AB falls on AD and BC making the interior angles on one side two right angles: AD is parallel to BC")
    # FE meets AD and BC: the parallelogram ABGH between the same parallels
    H = line_meet(t, F, Ee, A, D, "H")
    G = line_meet(t, F, Ee, B, C, "G")
    p1 = t.step("fig.par_on_line", [pAB, F, Ee, H], "H is on EF produced, so FH is parallel to AB")
    pHG = t.step("fig.par_on_line", [p1, H, F, G], "G is on the same straight line, so HG is parallel to AB")
    p2 = t.step("fig.par_on_line", [pAD, A, D, H], "H is on AD, so AH is parallel to BC")
    pBG = t.step("fig.par_on_line", [p2, B, C, G], "G is on BC, so BG is parallel to AH")
    pg = t.step("def.parallelogram_from", [A, B, G, H, pHG, pBG], "AB is parallel to HG and AH to BG: ABGH is a parallelogram")
    c = t.step("ax.common", [A, B], "AB is the base of both parallelograms")
    e = t.step("I.35", i36(t, [c, pAB, rh, pg, A, B, Ee, F, A, B, G, H]),
               "the rhombus ABEF and the parallelogram ABGH are on the same base AB and between the same parallels AB and FE: they are equal")
    w = t.step("fig.area_split", [A, B, C, D, H, G], "HG cuts the square ABCD into ABGH and HGCD")
    w = t.step("ax.whole_part_sum", [w], "the whole square ABCD is greater than its part ABGH")
    t.step("ax.trans_unequal", [pick(w, gt([P.quad(*"ABCD")], [P.quad(*"ABGH")])), e],
           "and ABGH equals the rhombus: so the square ABCD is greater than the rhombus ABEF")
    return g, [("same_parallels", t)]


# ---------------------------------------------------------------- parallelograms_on_two_sides (Pappus)

def _pappus_points(params):
    A0, B0, C0 = ((params[k + "x"], params[k + "y"]) for k in "ABC")
    u, w = (params["ux"], params["uy"]), (params["wx"], params["wy"])
    add = lambda p, q, s=1.0: (p[0] + s * q[0], p[1] + s * q[1])
    D0, E0, F0, G0 = add(B0, u), add(A0, u), add(B0, w), add(C0, w)
    H0 = _line_meet(E0, D0, G0, F0)[0]
    if H0 is None:
        raise OutsideBox("ED and GF are parallel and do not meet")
    v = (B0[0] - H0[0], B0[1] - H0[1])
    return [("A", A0), ("B", B0), ("C", C0), ("D", D0), ("E", E0), ("F", F0), ("G", G0), ("H", H0),
            ("K", add(C0, v)), ("L", add(A0, v))]


@solver("parallelograms_on_two_sides")
def pappus(params):
    pts = _pappus_points(params)
    m0 = dict(pts)
    for X, Y, Z, W in (("A", "B", "E", "C"), ("B", "C", "F", "A"), ("A", "C", "L", "B")):
        if P.side(m0[Z], m0[X], m0[Y]) == P.side(m0[W], m0[X], m0[Y]):
            raise OutsideBox(f"the parallelogram on {X}{Y} does not fall without the triangle")
    g = place(pts, 0)
    g.update(segs("AB", "BC", "CA", "BD", "DE", "EA", "BF", "FG", "GC", "DH", "FH", "HB", "CK", "KL", "LA"))
    g.update(h1=["pg", P.fig_name("pg", "ABDE")], h2=["pg", P.fig_name("pg", "BFGC")], h3=["pg", P.fig_name("pg", "ACKL")],
             h4=P.par("AL", "BH"), h5=eq([seg("A", "L")], [seg("B", "H")]))
    t, refs = setup(g, *"ABCDEFGHKL")
    A, B, C, D, Ee, F, G, H, K, L = refs
    # the sides of the parallelograms that the argument uses
    pDE = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and ED of the parallelogram ABDE are parallel", result=P.par("AB", "DE"))
    pFG = t.step("def.parallelogram", [t.g("h2")], "the opposite sides BC and FG of the parallelogram BFGC are parallel", result=P.par("BC", "FG"))
    pKL = t.step("def.parallelogram", [t.g("h3")], "the opposite sides AC and LK of the parallelogram ACKL are parallel", result=P.par("AC", "KL"))
    pCK = t.step("def.parallelogram", [t.g("h3")], "and AL and CK are parallel", result=P.par("AL", "CK"))
    eCK = t.step("I.34", [t.g("h3")], "the opposite sides of a parallelogram are equal: AL equals CK")
    eCK = pick(eCK, eq([seg("A", "L")], [seg("C", "K")]))
    # where HB produced meets AC and LK
    M = line_meet(t, H, B, A, C, "M")
    N = line_meet(t, H, B, L, K, "N")
    # ABDE is double the triangle ABH (I.41), and ABH is half the parallelogram ALBH (I.34)
    d1 = t.step("I.41", [pDE, t.g("h1"), A, B, D, Ee, H],
                "the parallelogram ABDE and the triangle ABH are on the same base AB and between the same parallels AB and EH: the parallelogram is double of the triangle")
    t.step("g.join", [A, H], "join AH")
    t.step("g.join", [L, B], "join LB")
    j = t.step("I.33", [t.g("h5"), t.g("h4"), A, L, H, B], "AL and HB are equal and parallel, so AH and LB, which join their ends, are equal and parallel")
    q1 = t.step("def.parallelogram_from", [A, L, B, H, pick(j, P.par("AH", "LB")), t.g("h4")], "AL is parallel to BH and LB to AH: ALBH is a parallelogram")
    k1 = t.step("I.34", [q1], "the diameter AB bisects the parallelogram ALBH: the triangles ABH and ABL are equal")
    k1 = pick(k1, eq([P.tri("A", "B", "H")], [P.tri("A", "B", "L")]))
    # AMNL is double the triangle ABL
    p2 = t.step("fig.par_on_line", [pKL, A, C, M], "M is on AC, so AM is parallel to LK")
    pLN = t.step("fig.par_on_line", [p2, L, K, N], "N is on LK, so LN is parallel to AM")
    p3 = t.step("fig.par_on_line", [t.g("h4"), H, B, M], "M is on HB produced, so HM is parallel to AL")
    pMN = t.step("fig.par_on_line", [p3, M, H, N], "N is on the same straight line, so MN is parallel to AL")
    q2 = t.step("def.parallelogram_from", [A, M, N, L, pLN, pMN], "AM is parallel to LN and AL to MN: AMNL is a parallelogram")
    d4 = t.step("I.41", [pMN, q2, L, A, M, N, B],
                "the parallelogram AMNL and the triangle LAB are on the same base LA and between the same parallels AL and MN: the parallelogram is double of the triangle")
    r1 = t.step("ax.subst", [d1, k1], "put the triangle ABL for one of the triangles ABH", out=P.tri("A", "B", "H"))
    r1 = t.step("ax.subst", [r1, k1], "and for the other: ABDE is double the triangle ABL", out=P.tri("A", "B", "H"))
    r1 = t.step("ax.trans", [r1, d4], "as AMNL is: so the parallelogram ABDE equals AMNL")
    # BFGC is double the triangle CBH (I.41), and CBH is half the parallelogram CKBH (I.34)
    d5 = t.step("I.41", [pFG, t.g("h2"), C, B, F, G, H],
                "the parallelogram BFGC and the triangle CBH are on the same base BC and between the same parallels BC and GH: the parallelogram is double of the triangle")
    pCB = t.step("I.30", i30(t, pCK, t.g("h4")), "CK and BH are both parallel to AL, so they are parallel to one another")
    e5 = t.step("ax.trans", [eCK, t.g("h5")], "CK and BH both equal AL: so CK equals BH")
    t.step("g.join", [C, H], "join CH")
    t.step("g.join", [K, B], "join KB")
    j2 = t.step("I.33", [e5, pCB, C, K, H, B], "CK and HB are equal and parallel, so CH and KB, which join their ends, are equal and parallel")
    q3 = t.step("def.parallelogram_from", [C, K, B, H, pick(j2, P.par("CH", "KB")), pCB], "CK is parallel to BH and KB to CH: CKBH is a parallelogram")
    k2 = t.step("I.34", [q3], "the diameter CB bisects the parallelogram CKBH: the triangles CBH and CBK are equal")
    k2 = pick(k2, eq([P.tri("C", "B", "H")], [P.tri("C", "B", "K")]))
    # MCKN is double the triangle KCB
    p5 = t.step("fig.par_on_line", [pKL, C, A, M], "M is on CA, so CM is parallel to KL")
    pKN = t.step("fig.par_on_line", [p5, K, L, N], "N is on KL, so KN is parallel to CM")
    pNK = t.step("I.30", i30(t, pMN, pCK), "MN and CK are both parallel to AL, so they are parallel to one another")
    q4 = t.step("def.parallelogram_from", [M, C, K, N, pKN, pNK], "MC is parallel to NK and MN to CK: MCKN is a parallelogram")
    d8 = t.step("I.41", [pNK, q4, K, C, M, N, B],
                "the parallelogram MCKN and the triangle KCB are on the same base KC and between the same parallels CK and MN: the parallelogram is double of the triangle")
    r2 = t.step("ax.subst", [d5, k2], "put the triangle CBK for one of the triangles CBH", out=P.tri("C", "B", "H"))
    r2 = t.step("ax.subst", [r2, k2], "and for the other: BFGC is double the triangle CBK", out=P.tri("C", "B", "H"))
    r2 = t.step("ax.trans", [r2, d8], "as MCKN is: so the parallelogram BFGC equals MCKN")
    # together
    s = t.step("ax.add", [r1, r2], "add the equals: ABDE and BFGC together equal AMNL and MCKN together",
               result=eq([P.quad(*"ABDE"), P.quad(*"BFGC")], [P.quad(*"AMNL"), P.quad(*"MCKN")]))
    w = t.step("fig.area_split", [A, C, K, L, M, N], "MN cuts the parallelogram ACKL into AMNL and MCKN")
    t.step("ax.trans", [w, s], "so the parallelogram ACKL equals the parallelograms ABDE and BFGC together")
    return g, [("halves_of_parallelograms", t)]


# ---------------------------------------------------------------- quadrilateral_half_the_triangle

@solver("quadrilateral_half_the_triangle")
def quadrilateral_half(params):
    bc, ax_, ay = params["BC"], params["D_frac"], params["height"]
    A0, B0, C0 = (ax_ * bc, ay), (0.0, 0.0), (bc, 0.0)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    g = place([("A", A0), ("B", B0), ("C", C0), ("D", (ax_ * bc, 0.0)), ("E", mid(A0, B0)), ("F", mid(A0, C0))], params["turn_deg"])
    g.update(segs("AB", "BC", "CA", "AD"))
    g.update(h1=eq([ang("A", "D", "B")], ["R"]), h2=eq([seg("A", "E")], [seg("B", "E")]), h3=eq([seg("A", "F")], [seg("C", "F")]))
    t, (A, B, C, D, Ee, F) = setup(g, *"ABCDEF")
    t.step("g.join", [D, Ee], "join DE")
    t.step("g.join", [D, F], "join DF")
    K = free_point(t, "c.I31.line", [D, A, B], "K", "through D draw a straight line parallel to AB, so that AED and EBD lie between the same parallels")
    L_ = free_point(t, "c.I31.line", [D, A, C], "L", "through D draw a straight line parallel to AC, so that AFD and FCD lie between the same parallels")
    t.step("g.join", [D, K], "draw the parallel DK")
    t.step("g.join", [D, L_], "draw the parallel DL")
    fK, fL = pick(K, P.par("DK", "AB")), pick(L_, P.par("DL", "AC"))
    e1 = t.step("I.38", [t.g("h2"), fK, A, Ee, Ee, B, D, D, K], "AE equals EB, on one straight line, and D is on the parallel to AB: the triangles AED and EBD are equal")
    e2 = t.step("I.38", [t.g("h3"), fL, A, F, F, C, D, D, L_], "AF equals FC, on one straight line, and D is on the parallel to AC: the triangles AFD and FCD are equal")
    w1 = t.step("fig.area_split_tri", [D, A, B, Ee], "E is on AB: the triangle ABD is made up of AED and EBD")
    w1 = t.step("ax.subst", [w1, e1], "put AED for its equal EBD: the triangle ABD is double of AED", out=tri("B", "D", "E"))
    w2 = t.step("fig.area_split_tri", [D, A, C, F], "F is on AC: the triangle ACD is made up of AFD and FCD")
    w2 = t.step("ax.subst", [w2, e2], "put AFD for its equal FCD: the triangle ACD is double of AFD", out=tri("C", "D", "F"))
    s = t.step("ax.add", [w1, w2], "add the equals: the triangles ABD and ACD together are double of AED and AFD together",
               result=eq([tri("A", "B", "D"), tri("A", "C", "D")], [tri("A", "D", "E")] * 2 + [tri("A", "D", "F")] * 2))
    w = t.step("fig.area_split_tri", [A, B, C, D], "D is on BC: the triangle ABC is made up of ABD and ADC")
    w = t.step("ax.trans", [w, s], "so the triangle ABC is double of AED and AFD together")
    q = t.step("fig.area_split", [A, Ee, D, F, A, D], "AD cuts the quadrilateral AEDF into AED and AFD")
    q = t.step("ax.doubles", [q], "doubles of equals are equal: the quadrilateral AEDF taken twice is AED and AFD each taken twice")
    t.step("ax.trans", [w, q], "so the triangle ABC is double of the quadrilateral EDFA: the quadrilateral is half the triangle")
    return g, [("halves_of_the_sides", t)]


# ---------------------------------------------------------------- converse of I.43 (shared)

def _converse_I43(t, pgA, pBC, cmp, R, case=""):
    """The parallelogram AEHD (pgA), K a point within it, BKC parallel to AD
    (pBC: BC parallel to AD; B on AE, C on DH) and GKF parallel to AE (G on
    AD, F on EH), and the complements BEFK and GKCD equal (cmp): K lies on
    the diameter AH (I.43 read backwards). Suppose not: the diameter meets
    BC at M; the parallel to AE through M makes the complements BEPM and
    CDNM equal (I.43), and BEPM is greater than BEFK while CDNM is less than
    GKCD, which is impossible. Returns the step stating A, K, H in one
    straight line."""
    fig = {"A": pt("A", 0, 0), "E": pt("E", 1, 0), "H": pt("H", 1, 1), "D": pt("D", 0, 1),
           "B": pt("B", 0.4, 0), "C": pt("C", 0.4, 1), "G": pt("G", 0, 0.3), "F": pt("F", 1, 0.3), "K": pt("K", 0.4, 0.3)}
    fig.update(segs("AE", "EH", "HD", "DA", "BC", "GF"))

    def argue(sub, s_, args):
        A, E_, H, D, B, C, G, F, K = (sub.g(x) for x in "AEHDBCGFK")
        M = line_meet(sub, A, H, B, C, "M")
        X = free_point(sub, "c.I31.line", [M, A, E_], "X", "through M draw a straight line parallel to AE")
        N = line_meet(sub, M, X, A, D, "N")
        Pp = line_meet(sub, M, X, E_, H, "P")
        pMX = pick(X, P.par("MX", "AE"))
        pAE = sub.step("def.parallelogram", [args[0]], "the opposite sides AE and DH of the parallelogram are parallel", result=P.par("AE", "DH"))
        pAD = sub.step("def.parallelogram", [args[0]], "and AD and EH are parallel", result=P.par("AD", "EH"))
        pMN = sub.step("fig.par_on_line", [pMX, M, X, N], "N is on the parallel through M, so MN is parallel to AE")
        pAN = sub.step("fig.par_on_line", [args[1], A, D, N], "N is on AD, so AN is parallel to BC")
        pBM = sub.step("fig.par_on_line", [pAN, B, C, M], "M is on BC, so BM is parallel to AN")
        q1 = sub.step("def.parallelogram_from", [A, B, M, N, pMN, pBM], "AB is parallel to NM and AN to BM: ABMN is a parallelogram")
        pMP = sub.step("fig.par_on_line", [pMX, M, X, Pp], "P is on the parallel through M, so MP is parallel to AE")
        pMD = sub.step("I.30", i30(sub, pMP, pAE), "MP and DH are both parallel to AE, so they are parallel to one another")
        pCH = sub.step("I.30", i30(sub, args[1], pAD), "BC and EH are both parallel to AD, so they are parallel to one another")
        q2 = sub.step("def.parallelogram_from", [M, Pp, H, C, pMD, pCH], "MP is parallel to CH and MC to PH: MPHC is a parallelogram")
        c = sub.step("I.43", [args[0], q1, q2, A, E_, H, D, B, Pp, C, N, M],
                     "ABMN and MPHC are the parallelograms about the diameter AH: their complements BEPM and NMCD are equal")
        w1 = sub.step("fig.area_split", [G, K, C, D, N, M], "NM cuts GKCD into GKMN and NMCD")
        s1 = sub.step("ax.whole_part_sum", [w1], "the whole GKCD is greater than its part NMCD")
        w2 = sub.step("fig.area_split", [B, E_, Pp, M, K, F], "KF cuts BEPM into BEFK and KFPM")
        s2 = sub.step("ax.whole_part_sum", [w2], "the whole BEPM is greater than its part BEFK")
        s3 = sub.step("ax.subst", [pick(s2, gt([P.quad(*"BEPM")], [P.quad(*"BEFK")])), c],
                      "put NMCD for its equal BEPM: NMCD is greater than BEFK", out=P.quad(*"BEPM"))
        s4 = sub.step("ax.subst", [s3, args[2]], "put GKCD for its equal BEFK: NMCD is greater than GKCD", out=P.quad(*"BEFK"))
        sub.step("ax.absurd", [s4, pick(s1, gt([P.quad(*"GKCD")], [P.quad(*"CDNM")]))],
                 "the part NMCD greater than the whole GKCD, which is impossible")
    nl = t.suppose(["not", P.line_fact("A", "K", "H")], fig, [pgA, pBC, cmp],
                   "suppose K were not on the diameter AH; let AH meet BC at M (if it met GF instead, the same argument holds with BC and GF exchanged)" + case,
                   argue)
    return t.step("ax.not_not", [nl], "it is impossible that K is not on AH: K lies on the diameter AH")


# ---------------------------------------------------------------- equal_rectangles_common_angle

@solver("equal_rectangles_common_angle")
def equal_rectangles(params):
    b, d, e = params["AB"], params["AD"], params["AE"]
    gg = b * d / e
    if e <= b:
        raise OutsideBox("AE must be longer than AB")
    pts = [("A", (0, 0)), ("B", (b, 0)), ("C", (b, d)), ("D", (0, d)), ("E", (e, 0)), ("F", (e, gg)), ("G", (0, gg)),
           ("H", (e, d)), ("K", (b, gg))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "BE", "EF", "FG", "FH", "CH"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=["pg", P.fig_name("pg", "AEFG")],
             h3=eq([ang("B", "A", "D")], ["R"]), h4=eq([P.quad(*"ABCD")], [P.quad(*"AEFG")]))
    t, refs = setup(g, *"ABCDEFGHK")
    A, B, C, D, Ee, F, G, H, K = refs
    # the complements are equal
    w1 = t.step("fig.area_split", [A, B, C, D, G, K], "GK cuts the rectangle ABCD into ABKG and GKCD")
    w2 = t.step("fig.area_split", [A, Ee, F, G, B, K], "BK cuts the rectangle AEFG into ABKG and BEFK")
    w = t.step("ax.trans", [w1, t.g("h4")], "ABCD equals AEFG: so AEFG is ABKG with GKCD")
    w = t.step("ax.trans", [w, w2], "and AEFG is ABKG with BEFK: ABKG with GKCD equals ABKG with BEFK")
    cmp = t.step("ax.cancel", [w], "take away the common ABKG: GKCD equals BEFK")
    # AEHD is a parallelogram, with K within it on parallels to its sides
    pCD = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of ABCD are parallel", result=P.par("AB", "CD"))
    pBC = t.step("def.parallelogram", [t.g("h1")], "and AD and BC are parallel", result=P.par("AD", "BC"))
    pEF = t.step("def.parallelogram", [t.g("h2")], "the opposite sides AG and EF of AEFG are parallel", result=P.par("AG", "EF"))
    p1 = t.step("fig.par_on_line", [pCD, D, C, H], "H is on DC produced, so DH is parallel to AB")
    pAE = t.step("fig.par_on_line", [p1, A, B, Ee], "E is on AB produced, so AE is parallel to DH")
    p2 = t.step("fig.par_on_line", [pEF, A, G, D], "D is on AG produced, so AD is parallel to EF")
    pEH = t.step("fig.par_on_line", [p2, Ee, F, H], "H is on EF produced, so EH is parallel to AD")
    pg = t.step("def.parallelogram_from", [A, Ee, H, D, pAE, pEH], "AE is parallel to DH and AD to EH: AEHD is a parallelogram")
    r = _converse_I43(t, pg, pBC, cmp, {})
    return g, [("complements", t)]


# ---------------------------------------------------------------- equilateral_parallelogram_greatest

@solver("equilateral_parallelogram_greatest")
def equilateral_greatest(params):
    a, x, th = params["side"], params["x_frac"] * params["side"], math.radians(params["angle_A_deg"])
    u, w = (1.0, 0.0), (math.cos(th), math.sin(th))
    at = lambda p, q: (p * u[0] + q * w[0], p * u[1] + q * w[1])
    pts = [("A", at(0, 0)), ("B", at(a, 0)), ("C", at(a, a)), ("D", at(0, a)), ("E", at(a + x, 0)),
           ("F", at(a + x, a - x)), ("G", at(0, a - x)), ("K", at(a, a - x))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA", "BE", "EF", "FG"))
    g.update(h1=["pg", P.fig_name("pg", "ABCD")], h2=["pg", P.fig_name("pg", "AEFG")], h3=eq([seg("A", "B")], [seg("A", "D")]),
             h4=eq([seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A")], [seg("A", "E"), seg("E", "F"), seg("F", "G"), seg("G", "A")]))
    t, refs = setup(g, *"ABCDEFGK")
    A, B, C, D, Ee, F, G, K = refs
    # BE equals AB less AG: from the equal perimeters
    o1 = t.step("I.34", [t.g("h1")], "the opposite sides of the parallelogram ABCD are equal")
    o2 = t.step("I.34", [t.g("h2")], "the opposite sides of the parallelogram AEFG are equal")
    eCD, eBC = pick(o1, eq([seg("A", "B")], [seg("C", "D")])), pick(o1, eq([seg("A", "D")], [seg("B", "C")]))
    eFG, eEF = pick(o2, eq([seg("A", "E")], [seg("F", "G")])), pick(o2, eq([seg("A", "G")], [seg("E", "F")]))
    s = t.step("ax.subst", [t.g("h4"), eCD], "put AB for its equal CD in the perimeter of ABCD", out=seg("C", "D"))
    s = t.step("ax.subst", [s, eBC], "and AD for BC", out=seg("B", "C"))
    s = t.step("ax.subst", [s, eFG], "put AE for its equal FG in the perimeter of AEFG", out=seg("F", "G"))
    s = t.step("ax.subst", [s, eEF], "and AG for EF: twice AB and AD equal twice AE and AG", out=seg("E", "F"))
    s = t.step("ax.halves", [s], "halves of equals are equal: AB and AD together equal AE and AG together")
    sAE = t.step("fig.seg_sum", [A, B, Ee], "B is on AE: AE is AB and BE together")
    s = t.step("ax.subst", [s, sAE], "put AB and BE for AE", out=seg("A", "E"))
    s = t.step("ax.cancel", [s], "take away AB from both: AD equals AG and BE together")
    sAB = t.step("ax.subst", [s, t.g("h3")], "AD equals AB: AB equals AG and BE together", out=seg("A", "D"))
    # the diameter AC bisects the angle BAD
    t.step("g.join", [A, C], "join AC, the diameter")
    e = t.step("ax.trans", [eBC, t.g("h3")], "BC equals AD, which equals AB")
    e = t.step("ax.trans", [e, eCD], "and AB equals CD: BC equals CD")
    cAC = t.step("ax.common", [A, C], "AC is a side of both triangles ABC and ADC")
    bis = t.step("I.8", [t.g("h3"), cAC, e], "the triangles BAC and DAC have AB, AC equal to AD, AC and the base BC equal to DC: the angle BAC equals the angle DAC")
    # L, where the diameter meets GK; GL equals GA
    L_ = line_meet(t, A, C, G, F, "L")
    pAB = t.step("def.parallelogram", [t.g("h1")], "the opposite sides AB and DC of ABCD are parallel", result=P.par("AB", "CD"))
    pAD = t.step("def.parallelogram", [t.g("h1")], "and AD and BC are parallel", result=P.par("AD", "BC"))
    pGF = t.step("def.parallelogram", [t.g("h2")], "the opposite sides AE and GF of AEFG are parallel", result=P.par("AE", "FG"))
    pEF = t.step("def.parallelogram", [t.g("h2")], "and AG and EF are parallel", result=P.par("AG", "EF"))
    a1 = t.step("I.29.alt", [pGF, B, A, K, G, A, L_], "AL falls on the parallels AB and GK: the alternate angles BAL and ALG are equal")
    a2 = t.step("fig.same_angle", [C, A, B, L_], "L is on AC: the angle BAL is the angle BAC")
    a3 = t.step("fig.same_angle", [D, A, C, G], "G is on AD: the angle DAC is the angle GAC")
    a4 = t.step("fig.same_angle", [C, A, G, L_], "L is on AC: the angle GAC is the angle GAL")
    a = t.step("ax.trans", [a1, a2], "so the angle ALG equals the angle BAC")
    a = t.step("ax.trans", [a, bis], "which equals the angle DAC")
    a = t.step("ax.trans", [a, a3], "which is the angle GAC")
    a = t.step("ax.trans", [a, a4], "which is the angle GAL: the angles GLA and GAL are equal")
    eGL = t.step("I.6", [a], "the angles GAL, GLA of the triangle AGL are equal: GL equals GA")
    # LK equals BE
    q0 = t.step("def.parallelogram_from", [A, B, K, G, pGF, pAD], "AB is parallel to GK and AG to BK: ABKG is a parallelogram")
    o3 = t.step("I.34", [q0], "the opposite sides of ABKG are equal: GK equals AB")
    sGK = t.step("fig.seg_sum", [G, L_, K], "L is on GK: GK is GL and LK together")
    s = t.step("ax.trans", [pick(o3, eq([seg("A", "B")], [seg("G", "K")])), sGK], "AB equals GL and LK together")
    s = t.step("ax.subst", [s, eGL], "put AG for its equal GL: AB equals AG and LK together", out=seg("G", "L"))
    s = t.step("ax.trans", [s, sAB], "and AB equals AG and BE together: AG with LK equals AG with BE")
    eLK = t.step("ax.cancel", [s], "take away AG from both: LK equals BE")
    # the parallel to AD through L: the parallelograms about the diameter and the complements
    Y = free_point(t, "c.I31.line", [L_, A, D], "Y", "through L draw a straight line parallel to AD")
    N = line_meet(t, L_, Y, A, B, "N")
    M = line_meet(t, L_, Y, D, C, "M")
    pLY = pick(Y, P.par("LY", "AD"))
    pLN = t.step("fig.par_on_line", [pLY, L_, Y, N], "N is on the parallel through L, so LN is parallel to AD")
    pLM = t.step("fig.par_on_line", [pLY, L_, Y, M], "M is on the parallel through L, so LM is parallel to AD")
    pNB = t.step("I.30", i30(t, pLN, pAD), "LN and BC are both parallel to AD, so they are parallel to one another")
    pMK = t.step("I.30", i30(t, pLM, pAD), "LM and BC are both parallel to AD, so they are parallel to one another")
    pGC = t.step("I.30", i30(t, pGF, pAB), "GF and DC are both parallel to AB, so they are parallel to one another")
    pBF = t.step("I.30", i30(t, pAD, pEF), "BC and EF are both parallel to AD, so they are parallel to one another")
    q1 = t.step("def.parallelogram_from", [A, N, L_, G, pGF, pLN], "AN is parallel to GL and AG to NL: ANLG is a parallelogram")
    q2 = t.step("def.parallelogram_from", [L_, K, C, M, pGC, pMK], "LK is parallel to MC and LM to KC: LKCM is a parallelogram")
    q3 = t.step("def.parallelogram_from", [N, B, K, L_, pGF, pNB], "NB is parallel to LK and NL to BK: NBKL is a parallelogram")
    q4 = t.step("def.parallelogram_from", [B, Ee, F, K, pGF, pBF], "BE is parallel to KF and BK to EF: BEFK is a parallelogram")
    c = t.step("I.43", [t.g("h1"), q1, q2, A, B, C, D, N, K, M, G, L_],
               "ANLG and LKCM are the parallelograms about the diameter AC of ABCD: their complements NBKL and GLMD are equal")
    o4 = t.step("I.34", [q3], "the opposite sides of NBKL are equal: NB equals LK")
    eNB = t.step("ax.trans", [pick(o4, eq([seg("B", "N")], [seg("K", "L")])), eLK], "and LK equals BE: NB equals BE")
    c2 = t.step("I.36", i36(t, [eNB, pGF, q3, q4, N, B, K, L_, B, Ee, F, K]),
                "NBKL and BEFK are on the equal bases NB and BE, in one straight line, and between the same parallels AE and GF: they are equal")
    # GKCD is greater than BEFK; add ABKG to both
    w = t.step("fig.area_split", [G, K, C, D, L_, M], "LM cuts GKCD into GLMD and LKCM")
    w = t.step("ax.whole_part_sum", [w], "the whole GKCD is greater than its part GLMD")
    s = t.step("ax.subst", [pick(w, gt([P.quad(*"GKCD")], [P.quad(*"GLMD")])), c], "put NBKL for its equal GLMD: GKCD is greater than NBKL",
               out=P.quad(*"GLMD"))
    s = t.step("ax.subst", [s, c2], "put BEFK for its equal NBKL: GKCD is greater than BEFK", out=P.quad(*"NBKL"))
    cm = t.step("ax.common_figure", [A, B, K, G], "the parallelogram ABKG is common to both figures")
    s = t.step("ax.add_unequal", [s, cm], "add ABKG to both: ABKG with GKCD is greater than ABKG with BEFK")
    w1 = t.step("fig.area_split", [A, B, C, D, G, K], "GK cuts ABCD into ABKG and GKCD")
    w2 = t.step("fig.area_split", [A, Ee, F, G, B, K], "BK cuts AEFG into ABKG and BEFK")
    s = t.step("ax.subst", [s, w1], "ABKG with GKCD is the parallelogram ABCD",
               result=gt([P.quad(*"ABCD")], [P.quad(*"ABKG"), P.quad(*"BEFK")]))
    t.step("ax.subst", [s, w2], "and ABKG with BEFK is AEFG: the equilateral parallelogram ABCD is greater than AEFG",
           result=gt([P.quad(*"ABCD")], [P.quad(*"AEFG")]))
    return g, [("complements", t)]
