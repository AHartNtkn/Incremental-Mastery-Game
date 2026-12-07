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
    s = quad_angle_sum(t, A, B, C, D)
    a = t.step("ax.subst", [s, h1], "put the angle DAB for its equal BCD", out=ang("B", "C", "D"))
    a = t.step("ax.subst", [a, h2], "put the angle ABC for its equal CDA", out=ang("C", "D", "A"))
    a = t.step("ax.halves", [a], "halving: the angles DAB and ABC together equal two right angles")
    pAD = t.step("I.28", [a, A, D, B, C, A, B],
                 "AB falls on AD and BC making the interior angles on one side together two right angles: AD is parallel to BC")
    b = t.step("ax.subst", [s, h1], "put the angle BCD for its equal DAB", out=ang("D", "A", "B"))
    b = t.step("ax.subst", [b, h2], "put the angle ABC for its equal CDA", out=ang("C", "D", "A"))
    b = t.step("ax.halves", [b], "halving: the angles ABC and BCD together equal two right angles")
    pAB = t.step("I.28", [b, B, A, C, D, B, C],
                 "BC falls on AB and DC making the interior angles on one side together two right angles: AB is parallel to DC")
    t.step("def.parallelogram_from", [A, B, C, D, pAB, pAD], "both pairs of opposite sides of ABCD are parallel: it is a parallelogram")
    return g, [("angle_sum", t)]


# ---------------------------------------------------------------- equal_bisectors_isosceles

def _bisector_foot(v, x, y):
    """Where the bisector of the angle at v of the triangle v, x, y meets xy."""
    a, b = math.dist(v, x), math.dist(v, y)
    return ((b * x[0] + a * y[0]) / (a + b), (b * x[1] + a * y[1]) / (a + b))


@solver("equal_bisectors_isosceles")
def equal_bisectors_isosceles(params):
    bc, th = params["BC"], math.radians(params["base_angle_deg"])
    side = bc / 2 / math.cos(th)
    if side < bc / 5 or bc < side / 5:
        raise OutsideBox("a side less than a fifth of another (DOMAIN.md)")

    def tri(b_deg, c_deg):
        # the triangle on BC with these base angles, BC along the bottom
        b, c = math.radians(b_deg), math.radians(c_deg)
        h = bc * math.tan(b) * math.tan(c) / (math.tan(b) + math.tan(c))
        a = (h / math.tan(b), h)
        B, C = (0.0, 0.0), (bc, 0.0)
        return {"A": a, "B": B, "C": C, "D": _bisector_foot(B, a, C), "E": _bisector_foot(C, a, B)}

    m0 = tri(math.degrees(th), math.degrees(th))
    g = place(list(m0.items()), params["turn_deg"])
    g.update(segs("AB", "BC", "CA", "BD", "CE"))
    g.update(h1=eq([ang("A", "B", "D")], [ang("D", "B", "C")]), h2=eq([ang("A", "C", "E")], [ang("E", "C", "B")]),
             h3=eq([seg("B", "D")], [seg("C", "E")]))
    t, (A, B, C, D, Ee) = setup(g, *"ABCDE")

    def figure(b_deg, c_deg):
        # the supposed figure (note 51): the base angles as supposed
        f = {k: pt(k, *xy) for k, xy in tri(b_deg, c_deg).items()}
        f.update(segs("AB", "BC", "CA", "BD", "CE"))
        return f

    def argue(X, Y, Pn, Qn, bis):
        """Suppose the angle at X greater than the angle at Y (X, Y the base corners; Pn on the side
        opposite X and Qn on the side opposite Y the feet of their bisectors; bis the arguments'
        places of the two bisections and the equality of the bisectors)."""
        a_n = "A"

        def run(sub, s_, args):
            R = {k: sub.points[k] for k in sub.points}
            hX, hY, hE = args[bis[0]], args[bis[1]], args[2]
            # the halves: the angle PXY is greater than the angle QYX
            w1 = sub.step("fig.ang_sum", [R[a_n], R[X], R[Y], R[Pn]], f"{X}{Pn} lies inside the angle A{X}{Y}: it is the angles A{X}{Pn} and {Pn}{X}{Y} together")
            w1 = sub.step("ax.subst", [w1, hX], f"{X}{Pn} bisects it: the angle A{X}{Y} is twice {Pn}{X}{Y}", out=ang(a_n, X, Pn))
            w2 = sub.step("fig.ang_sum", [R[a_n], R[Y], R[X], R[Qn]], f"{Y}{Qn} lies inside the angle A{Y}{X}: it is the angles A{Y}{Qn} and {Qn}{Y}{X} together")
            w2 = sub.step("ax.subst", [w2, hY], f"{Y}{Qn} bisects it: the angle A{Y}{X} is twice {Qn}{Y}{X}", out=ang(a_n, Y, Qn))
            x = sub.step("ax.subst", [s_, w1], f"so twice the angle {Pn}{X}{Y} is greater than the angle A{Y}{X}", out=ang(a_n, X, Y))
            x = sub.step("ax.subst", [x, w2], f"and so greater than twice the angle {Qn}{Y}{X}", out=ang(a_n, Y, X))
            half = sub.step("ax.halves_unequal", [x], f"halves of unequals: the angle {Pn}{X}{Y} is greater than the angle {Qn}{Y}{X}")
            # the bases: YP is greater than XQ (I.24)
            cXY = sub.step("ax.common", [R[X], R[Y]], f"{X}{Y} is common to the triangles {Pn}{X}{Y} and {Qn}{Y}{X}")
            big = sub.step("I.24", [hE, cXY, half],
                           f"the triangles {Pn}{X}{Y} and {Qn}{Y}{X} have {X}{Pn}, {X}{Y} equal to {Y}{Qn}, {Y}{X}, and the angle at {X} greater: the base {Y}{Pn} is greater than the base {X}{Qn}")
            # the parallelogram on XP, XQ
            nK, nL, nF = fresh_names(sub, 3)
            mm = sub.coords
            F0 = (mm[Pn][0] + mm[Qn][0] - mm[X][0], mm[Pn][1] + mm[Qn][1] - mm[X][1])   # where the parallels meet
            K = free_point(sub, "c.I31.line", [R[Pn], R[X], R[Qn]], nK, f"through {Pn} draw a straight line parallel to {X}{Qn}", avoid=[F0])
            L_ = free_point(sub, "c.I31.line", [R[Qn], R[X], R[Pn]], nL, f"through {Qn} draw a straight line parallel to {X}{Pn}", avoid=[F0])
            F = line_meet(sub, R[Pn], K, R[Qn], L_, nF)
            pPF = sub.step("fig.par_on_line", [pick(K, P.par(Pn + nK, X + Qn)), R[Pn], K, F], f"{nF} is on the parallel through {Pn}: {Pn}{nF} is parallel to {X}{Qn}")
            pQF = sub.step("fig.par_on_line", [pick(L_, P.par(Qn + nL, X + Pn)), R[Qn], L_, F], f"{nF} is on the parallel through {Qn}: {Qn}{nF} is parallel to {X}{Pn}")
            pg = sub.step("def.parallelogram_from", [R[X], R[Pn], F, R[Qn], pPF, pQF], f"{X}{Pn}{nF}{Qn} has its opposite sides parallel: it is a parallelogram")
            k = sub.step("I.34", [pg], f"the opposite sides and angles of the parallelogram {X}{Pn}{nF}{Qn} are equal")
            fs = P.facts_of(k.value)
            eQF = pick(k, next(f for f in fs if set(f[1] + f[2]) == {seg(Qn, nF), seg(X, Pn)}))
            ePF = pick(k, next(f for f in fs if set(f[1] + f[2]) == {seg(Pn, nF), seg(X, Qn)}))
            aF = pick(k, next(f for f in fs if f[1][0].startswith("a:") and nF in (f[1][0][3], f[2][0][3])))
            sub.step("g.join", [R[Y], F], f"join {Y}{nF}")
            # the triangle QYF is isosceles: QF equals XP equals YQ
            e = sub.step("ax.trans", [eQF, hE], f"{Qn}{nF} equals {X}{Pn}, which equals {Y}{Qn}")
            base = sub.step("I.5", [e], f"{Qn}{nF} equals {Qn}{Y}: the angles at the base {Y}{nF} of the triangle {Qn}{Y}{nF} are equal")
            # the angle QFP equals PXQ, which is PXY; the angle QYP is QYX
            s1 = sub.step("fig.same_angle", [R[a_n], R[X], R[Pn], R[Qn]], f"{Qn} is on {X}A: the angle {Pn}{X}{Qn} is the angle {Pn}{X}A")
            s1 = sub.step("ax.trans", [aF, s1], f"so the angle {Pn}{nF}{Qn} equals the angle {Pn}{X}A")
            s1 = sub.step("ax.trans", [s1, hX], f"and so the angle {Pn}{X}{Y}")
            s2 = sub.step("fig.same_angle", [R[a_n], R[Y], R[Qn], R[Pn]], f"{Pn} is on {Y}A: the angle {Qn}{Y}{Pn} is the angle {Qn}{Y}A")
            s2 = sub.step("ax.trans", [s2, hY], f"so the angle {Qn}{Y}{Pn} equals the angle {Qn}{Y}{X}")
            g1 = sub.step("ax.subst", [half, s1], f"so the angle {Pn}{nF}{Qn} is greater than the angle {Qn}{Y}{X}", out=ang(Pn, X, Y))
            g1 = sub.step("ax.subst", [g1, s2], f"which is the angle {Qn}{Y}{Pn}", out=ang(Qn, Y, X))
            # the angle PYF is greater than the angle PFY
            u1 = sub.step("fig.ang_sum", [R[Qn], F, R[Y], R[Pn]], f"{Pn} lies inside the angle {Qn}{nF}{Y}: it is the angles {Qn}{nF}{Pn} and {Pn}{nF}{Y} together")
            u2 = sub.step("fig.ang_sum", [R[Qn], R[Y], F, R[Pn]], f"{Pn} lies inside the angle {Qn}{Y}{nF}: it is the angles {Qn}{Y}{Pn} and {Pn}{Y}{nF} together")
            z = sub.step("ax.subst", [base, u1], f"put its parts for the angle {Qn}{nF}{Y}", out=ang(Qn, nF, Y))
            z = sub.step("ax.subst", [z, u2], f"and for the angle {Qn}{Y}{nF}: the angles {Qn}{nF}{Pn}, {Pn}{nF}{Y} together equal {Qn}{Y}{Pn}, {Pn}{Y}{nF} together", out=ang(Qn, Y, nF))
            c1 = sub.step("ax.common", [R[Pn], F, R[Y]], f"the angle {Pn}{nF}{Y} is common")
            x = sub.step("ax.add_unequal", [g1, c1], f"add the angle {Pn}{nF}{Y}: the angles {Pn}{nF}{Qn}, {Pn}{nF}{Y} together are greater than {Qn}{Y}{Pn}, {Pn}{nF}{Y} together")
            x = sub.step("ax.subst", [x, z], f"the first two together equal {Qn}{Y}{Pn}, {Pn}{Y}{nF} together")
            x = sub.step("ax.cancel", [x], f"take the angle {Qn}{Y}{Pn} from both: the angle {Pn}{Y}{nF} is greater than the angle {Pn}{nF}{Y}")
            # but YP is greater than XQ, which is PF: the angle PFY is the greater
            y = sub.step("ax.subst", [big, ePF], f"{X}{Qn} equals {Pn}{nF}: so {Y}{Pn} is greater than {Pn}{nF}", out=seg(X, Qn))
            y = sub.step("I.18", [y], f"in the triangle {Pn}{Y}{nF} the greater side {Y}{Pn} has the greater angle opposite it: the angle {Pn}{nF}{Y} is greater than the angle {Pn}{Y}{nF}")
            sub.step("ax.absurd", [x, y], "impossible")
        return run

    h = [t.g("h1"), t.g("h2"), t.g("h3")]
    b0 = math.degrees(th)
    n1 = t.suppose(gt([ang("A", "B", "C")], [ang("A", "C", "B")]), figure(min(b0 + 15, 80), max(b0 - 15, 10)), h,
                   "suppose the angle ABC were greater than the angle ACB", argue("B", "C", "D", "E", (0, 1)))
    n2 = t.suppose(gt([ang("A", "C", "B")], [ang("A", "B", "C")]), figure(max(b0 - 15, 10), min(b0 + 15, 80)), h,
                   "suppose the angle ACB were greater than the angle ABC", argue("C", "B", "E", "D", (1, 0)))
    e = t.step("ax.trichotomy", [n1, n2], "neither angle is greater than the other: the angles ABC and ACB are equal")
    t.step("I.6", [e], "the angles at B and C of the triangle ABC are equal, so the sides opposite them are equal: AB equals AC")
    return g, [("suppose_one_base_angle_greater", t)]


# ---------------------------------------------------------------- bisector_divides_unequally (aux:I.20)

@solver("bisector_divides_unequally")
def bisector_divides_unequally(params):
    """AB a diameter of the circle with centre O, BP a chord, Q where the
    bisector of the angle ABP meets the circle: the triangle ABQ is greater
    than BPQ. The chord BP is less than the diameter (I.20 in the triangle BOP
    with the radii summed), so BP can be cut off from BA; the triangle so cut
    off equals BPQ (I.4) and is a part of ABQ."""
    r, phi, turn = params["OA"], params["P_deg"], params["turn_deg"]
    O0 = (0, 0)
    pts = [("O", O0), ("A", _circ_polar(O0, r, 180)), ("B", _circ_polar(O0, r, 0)),
           ("P", _circ_polar(O0, r, phi)), ("Q", _circ_polar(O0, r, (180 + phi) / 2))]
    g = place(pts, turn)
    for x in "BPQ":
        g[x] = dict(g[x], on=[_circ_circle_obj("O", "A")])
    g.update(segs("AB", "BP", "BQ", "AQ", "PQ"))
    g.update(k=_circ_circle_obj("O", "A"), h1=eq([ang("A", "B", "Q")], [ang("P", "B", "Q")]),
             goal=gt([tri("A", "B", "Q")], [tri("B", "P", "Q")]))
    t, (O, A, B, Pp, Q) = setup(g, "O", "A", "B", "P", "Q")
    k = t.g("k")
    t.step("g.join", [O, Pp], "join OP, a radius")
    s1 = t.step("I.20", [B, O, Pp], "in the triangle BOP the sides BO, OP together are greater than BP")
    r1 = t.step("def.circle", [k, O, A, Pp], "P is on the circle: OP equals OA")
    s2 = t.step("ax.subst", [s1, r1], "so BO, OA together are greater than BP", out=seg("O", "P"))
    w = t.step("fig.seg_sum", [A, O, B], "O is on the diameter AB: AB is AO and OB together")
    s3 = t.step("ax.subst", [s2, w], "so the diameter AB is greater than the chord BP")
    R = t.tool("c.I3.on", [A, B, B, Pp, s3], "R", "from BA, the greater, cut off BR equal to BP")
    t.step("g.join", [R, Q], "join RQ")
    a1 = t.step("fig.same_angle", [A, B, Q, R], "R is on BA: the angle RBQ is the angle ABQ")
    a2 = t.step("ax.trans", [a1, t.g("h1")], "so the angle RBQ equals the angle PBQ, BQ bisecting the angle ABP")
    c = t.step("ax.common", [B, Q], "BQ is common to the triangles RBQ and PBQ")
    e = t.step("I.4", [pick(R, eq([seg("B", "R")], [seg("B", "P")])), c, a2],
               "the triangles RBQ and PBQ have RB, BQ equal to PB, BQ and the angles between them equal: they are equal")
    w2 = t.step("fig.area_split_tri", [Q, A, B, R], "R is on AB: the triangle ABQ is made up of ARQ and RBQ")
    w3 = t.step("ax.whole_part_sum", [w2], "the whole triangle ABQ is greater than its part RBQ")
    t.step("ax.subst", [pick(w3, gt([tri("A", "B", "Q")], [tri("B", "Q", "R")])), pick(e, eq([tri("B", "P", "Q")], [tri("B", "Q", "R")]))], "and RBQ equals PBQ: the triangle ABQ is greater than the triangle BPQ")
    return g, [("I.20", t)]


# ---------------------------------------------------------------- square_equal_to_figure (aux:c.I45)

def ii5(t, R, a, f, g, b, hg, H, rH, through_a, V):
    """Book II.5, proved where it is used, since Book I does not state it: the
    straight line af is cut equally at g (hg: ag equals gf) and unequally at b,
    b between g and f. Then the rectangle contained by ab, bf with the square
    on gb equals the square on gf. H is a point with the angle gbH right (rH),
    on the side the square is described on, and V a drawn point on Hb produced
    beyond b. On gf describe the square gfPQ
    (P next to f) and join the diameter fQ; bH, parallel to gQ, meets fQ at h
    and PQ at n; through h draw lm parallel to af, meeting gQ at l and fP at
    m; through a the parallel to gQ (through_a: a point K and the fact that aK
    is parallel to bH, where one is drawn already) meets lm at k. The
    complements bhlg and mPnh are equal (I.43); aglk equals gfml (I.36), so
    abhk is the two complements with bfmh; lhnQ is the square on lh, which is
    gb; abhk is the rectangle ab, bh, and bh is bf. Returns the step
    concluding the square on gf equal to the rectangle ab, bf with the square
    on gb. R maps names to points."""
    A, F, G, B = (x.value["pt"] for x in (a, f, g, b))
    nP, nQ, nh, nn, nl, nm, nk, d2, d3 = fresh_names(t, 9)
    m0 = t.coords
    left = P.side(m0[H.value["pt"]], m0[G], m0[F]) == P.side(P.add_at(m0[G], (-(m0[F][1] - m0[G][1]), m0[F][0] - m0[G][0]), 1.0), m0[G], m0[F])
    if left:
        sq = t.tool("c.I46", [g, f], nP + nQ, f"on {G}{F} describe the square {G}{F}{nP}{nQ}, on the side of {H.value['pt']}")
        nm_sq = G + F + nP + nQ
    else:
        sq = t.tool("c.I46", [f, g], nQ + nP, f"on {F}{G} describe the square {F}{G}{nQ}{nP}, on the side of {H.value['pt']}")
        nm_sq = F + G + nQ + nP
    Pp, Q = t.points[nP], t.points[nQ]
    R.update({nP: Pp, nQ: Q})
    for x, y in ((F, nP), (nP, nQ), (nQ, G)):
        if not t.drawn(x, y):
            t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", nm_sq)])
    big, right, (q1, q2) = square_is_pg(t, sqf, nm_sq, R, pars=True)
    rG, rF = right[ang(nQ, G, F)], right[ang(G, F, nP)]
    t.step("g.join", [f, Q], f"join the diameter {F}{nQ}")
    sGQ = t.step("def.square", [sqf], f"the sides {G}{F} and {G}{nQ} of the square are equal",
                 result=eq([seg(G, F)], [seg(G, nQ)]))
    b5 = t.step("I.5", [sGQ], f"{G}{F} equals {G}{nQ}, so the angles {G}{F}{nQ} and {G}{nQ}{F} at the base {F}{nQ} are equal")
    # bH is parallel to gQ: the angles Hbg and bgQ are right
    a1 = t.step("fig.same_angle", [f, g, Q, b], f"{B} is on {G}{F}: the angle {B}{G}{nQ} is the angle {F}{G}{nQ}")
    a1 = t.step("ax.trans", [a1, rG], f"so the angle {B}{G}{nQ} is a right angle")
    s = t.step("ax.add", [rH, a1], f"the angles {G}{B}{H.value['pt']} and {B}{G}{nQ} together make two right angles",
               result=eq([ang(H.value["pt"], B, G), ang(B, G, nQ)], ["R", "R"]))
    pbH = t.step("I.28", [s, b, H, g, Q, b, g],
                 f"{B}{G} falls on {B}{H.value['pt']} and {G}{nQ} making the interior angles on one side two right angles: {B}{H.value['pt']} is parallel to {G}{nQ}")
    # read on the line from V, the drawn point beyond b, whose meetings lie well beyond b (H can fall
    # close to them, so a meeting is not read against H)
    h = line_meet(t, V, b, f, Q, nh)
    n = line_meet(t, V, b, Pp, Q, nn)
    R.update({nh: h, nn: n})
    m0 = t.coords
    D2 = free_point(t, "c.I31.line", [h, a, f], d2, f"through {nh} draw a straight line parallel to {A}{F}",
                    avoid_lines=[(m0[G], m0[nQ]), (m0[F], m0[nP])])
    t.step("g.join", [h, D2], f"draw the parallel {nh}{d2}")
    l = line_meet(t, h, D2, g, Q, nl)
    mm = line_meet(t, h, D2, f, Pp, nm)
    R.update({nl: l, nm: mm})
    pT = pick(D2, P.par(nh + d2, A + F))
    if through_a is not None:
        Kp, pa = through_a
        k = line_meet(t, a, Kp, l, mm, nk)
        pak = t.step("I.30", i30(t, pa, pbH), f"{A}{Kp.value['pt']} and {G}{nQ} are both parallel to {B}{H.value['pt']}, so they are parallel to one another")
    else:
        D3 = free_point(t, "c.I31.line", [a, g, Q], d3, f"through {A} draw a straight line parallel to {G}{nQ}",
                        avoid_lines=[(t.coords[nl], t.coords[nm])])
        t.step("g.join", [a, D3], f"draw the parallel {A}{d3}")
        k = line_meet(t, a, D3, l, mm, nk)
        pak = pick(D3, P.par(A + d3, G + nQ))
    R[nk] = k
    q = lambda *x: P.quad(*x)
    H_ = H.value["pt"]
    # the parallelograms about the diameter fQ, and the others the proof reads
    pfP = t.step("I.30", i30(t, q1, pbH), f"{F}{nP} and {B}{H_} are both parallel to {G}{nQ}, so they are parallel to one another")
    pPQ = t.step("I.30", i30(t, q2, pT), f"{nP}{nQ} and {nh}{d2} are both parallel to {A}{F}, so they are parallel to one another")
    g1 = t.step("def.parallelogram_from", [f, mm, h, b, pfP, pT], f"{F}{nm}{nh}{B} has its opposite sides parallel: it is a parallelogram")
    g2 = t.step("def.parallelogram_from", [Q, n, h, l, pPQ, pbH], f"{nQ}{nn}{nh}{nl} has its opposite sides parallel: it is a parallelogram")
    g3 = t.step("def.parallelogram_from", [g, b, h, l, pT, pbH], f"{G}{B}{nh}{nl} has its opposite sides parallel: it is a parallelogram")
    g4 = t.step("def.parallelogram_from", [a, b, h, k, pT, through_a[1]], f"{A}{B}{nh}{nk} has its opposite sides parallel: it is a parallelogram")
    g5 = t.step("def.parallelogram_from", [a, g, l, k, pT, pak], f"{A}{G}{nl}{nk} has its opposite sides parallel: it is a parallelogram")
    g6 = t.step("def.parallelogram_from", [g, f, mm, l, pT, q1], f"{G}{F}{nm}{nl} has its opposite sides parallel: it is a parallelogram")
    cpl = t.step("I.43", [big, g1, g2, f, Pp, Q, g, mm, n, l, b, h],
                 f"{F}{nm}{nh}{B} and {nQ}{nn}{nh}{nl} are the parallelograms about the diameter {F}{nQ}: their complements {nm}{nP}{nn}{nh} and {B}{nh}{nl}{G} are equal")
    e36 = t.step("I.36", i36(t, [hg, pT, g5, g6, a, g, l, k, g, f, mm, l]),
                 f"{A}{G}{nl}{nk} and {G}{F}{nm}{nl} stand on the equal bases {A}{G}, {G}{F} in one straight line and between the same parallels: they are equal")
    # lhnQ is a square
    x1 = t.step("I.29.ext", [pT, h, l, f, g, h, f, Q], f"{nh}{nl} is parallel to {F}{G} and {F}{nQ} falls on them: the exterior angle {nQ}{nh}{nl} equals the interior opposite angle {nh}{F}{G}")
    x2 = t.step("fig.same_angle", [Q, f, g, h], f"{nh} is on {F}{nQ}: the angle {nh}{F}{G} is the angle {nQ}{F}{G}")
    x3 = t.step("fig.same_angle", [g, Q, f, l], f"{nl} is on {nQ}{G}: the angle {nl}{nQ}{F} is the angle {G}{nQ}{F}")
    x4 = t.step("fig.same_angle", [f, Q, l, h], f"{nh} is on {nQ}{F}: the angle {nl}{nQ}{nh} is the angle {nl}{nQ}{F}")
    w = t.step("ax.trans", [x1, x2], f"so the angle {nQ}{nh}{nl} equals the angle {nQ}{F}{G}")
    w = t.step("ax.trans", [w, b5], f"which equals the angle {G}{nQ}{F}")
    w = t.step("ax.trans", [w, x3], f"which is the angle {nl}{nQ}{F}")
    w = t.step("ax.trans", [w, x4], f"which is the angle {nl}{nQ}{nh}: the angles {nl}{nh}{nQ} and {nl}{nQ}{nh} are equal")
    eQl = t.step("I.6", [w], f"the angles at {nh} and {nQ} of the triangle {nl}{nh}{nQ} are equal, so the sides opposite them, {nl}{nQ} and {nl}{nh}, are equal")
    o2 = t.step("I.34", [g2], f"the opposite sides and angles of the parallelogram {nQ}{nn}{nh}{nl} are equal")
    sQ = t.step("def.square", [sqf], f"the angle {nP}{nQ}{G} of the square is a right angle", result=eq([ang(nP, nQ, G)], ["R"]))
    y1 = t.step("fig.same_angle", [g, Q, Pp, l], f"{nl} is on {nQ}{G}: the angle {nl}{nQ}{nP} is the angle {G}{nQ}{nP}")
    y2 = t.step("fig.same_angle", [Pp, Q, l, n], f"{nn} is on {nQ}{nP}: the angle {nl}{nQ}{nn} is the angle {nl}{nQ}{nP}")
    rQ = t.step("ax.trans", [t.step("ax.trans", [y2, y1], f"so the angle {nl}{nQ}{nn} is the angle {G}{nQ}{nP}"), sQ], "a right angle")
    z1 = t.step("I.29.ext", [pT, l, h, g, f, l, g, Q], f"{nl}{nh} is parallel to {G}{F} and {nQ}{G} falls on them: the exterior angle {nQ}{nl}{nh} equals the interior opposite angle {nl}{G}{F}")
    z2 = t.step("fig.same_angle", [Q, g, f, l], f"{nl} is on {G}{nQ}: the angle {nl}{G}{F} is the angle {nQ}{G}{F}")
    rl = t.step("ax.trans", [t.step("ax.trans", [z1, z2], f"so the angle {nQ}{nl}{nh} equals the angle {nQ}{G}{F}"), rG], "a right angle")
    def having(ref, *terms):
        """The conclusion of the step `ref` that names every term."""
        return pick(ref, next(f for f in P.facts_of(ref.value)
                              if all(any(x in side for side in f[1:]) for x in terms)))
    rh = t.step("ax.trans", [having(o2, ang(nn, nh, nl), ang(nn, nQ, nl)), rQ],
                f"the angle {nn}{nh}{nl} equals its opposite angle {nn}{nQ}{nl}, a right angle")
    rn = t.step("ax.trans", [having(o2, ang(nQ, nn, nh), ang(nh, nl, nQ)), rl],
                f"the angle {nQ}{nn}{nh} equals its opposite angle {nh}{nl}{nQ}, a right angle")
    sqL = t.step("def.square_from", [l, h, n, Q, eQl, having(o2, seg(nQ, nl), seg(nn, nh)),
                                     having(o2, seg(nQ, nn), seg(nh, nl)), rl, rh, rn, rQ],
                 f"{nl}{nh}{nn}{nQ} has its four sides equal and its four angles right: it is a square")
    fL = t.step("lem.square_figure", [sqL, l, h], f"the figure {nl}{nh}{nn}{nQ} is the square on {nl}{nh}")
    o3 = t.step("I.34", [g3], f"the opposite sides of the parallelogram {G}{B}{nh}{nl} are equal")
    sGB = t.step("lem.sq_of_equal", [having(o3, seg(G, B), seg(nh, nl))], f"{nl}{nh} equals {G}{B}, so the squares on them are equal")
    # abhk is the rectangle ab, bf
    u1 = t.step("fig.same_angle", [a, b, H, g], f"{G} is on {B}{A}: the angle {G}{B}{H_} is the angle {A}{B}{H_}")
    u2 = t.step("fig.same_angle", [H, b, a, h], f"{nh} is on {B}{H_}: the angle {A}{B}{nh} is the angle {A}{B}{H_}")
    rb = t.step("ax.trans", [t.step("ax.trans", [u2, u1], f"so the angle {A}{B}{nh} is the angle {G}{B}{H_}"), rH], "a right angle")
    v1 = t.step("I.29.ext", [pbH, h, b, Q, g, h, Q, f], f"{nh}{B} is parallel to {nQ}{G} and {F}{nQ} falls on them: the exterior angle {F}{nh}{B} equals the interior opposite angle {nh}{nQ}{G}")
    v2 = t.step("fig.same_angle", [f, Q, g, h], f"{nh} is on {nQ}{F}: the angle {nh}{nQ}{G} is the angle {F}{nQ}{G}")
    v3 = t.step("fig.same_angle", [g, f, Q, b], f"{B} is on {F}{G}: the angle {B}{F}{nQ} is the angle {G}{F}{nQ}")
    v4 = t.step("fig.same_angle", [Q, f, b, h], f"{nh} is on {F}{nQ}: the angle {B}{F}{nh} is the angle {B}{F}{nQ}")
    w = t.step("ax.trans", [v1, v2], f"so the angle {F}{nh}{B} equals the angle {F}{nQ}{G}")
    w = t.step("ax.trans", [w, b5], f"which equals the angle {G}{F}{nQ}")
    w = t.step("ax.trans", [w, v3], f"which is the angle {B}{F}{nQ}")
    w = t.step("ax.trans", [w, v4], f"which is the angle {B}{F}{nh}: the angles {B}{nh}{F} and {B}{F}{nh} are equal")
    eBh = t.step("I.6", [w], f"the angles at {nh} and {F} of the triangle {B}{nh}{F} are equal, so the sides opposite them, {B}{F} and {B}{nh}, are equal")
    r4 = t.step("def.II.1", [g4, rb, eBh], f"{A}{B}{nh}{nk} is right-angled at {B}: it is contained by {A}{B}, {B}{nh}, and {B}{nh} equals {B}{F}, "
                                           f"so it is the rectangle {A}{B}, {B}{F}")
    # the square on gf is made up of four figures
    w1 = t.step("fig.area_split", [g, f, Pp, Q, b, n], f"{B}{nn} cuts the square {G}{F}{nP}{nQ} into {G}{B}{nn}{nQ} and {B}{F}{nP}{nn}")
    w2 = t.step("fig.area_split", [b, n, Q, g, h, l], f"{nh}{nl} cuts {G}{B}{nn}{nQ} into {B}{nh}{nl}{G} and {nh}{nn}{nQ}{nl}")
    w3 = t.step("fig.area_split", [f, Pp, n, b, mm, h], f"{nm}{nh} cuts {B}{F}{nP}{nn} into {F}{nm}{nh}{B} and {nm}{nP}{nn}{nh}")
    E = t.step("ax.subst", [w1, w2], f"put {B}{nh}{nl}{G} and {nh}{nn}{nQ}{nl} for {G}{B}{nn}{nQ}", out=q(G, B, nn, nQ))
    E = t.step("ax.subst", [E, w3], f"put {F}{nm}{nh}{B} and {nm}{nP}{nn}{nh} for {B}{F}{nP}{nn}", out=q(B, F, nP, nn))
    E = t.step("ax.subst", [E, cpl], f"put {B}{nh}{nl}{G} for its equal complement {nm}{nP}{nn}{nh}", out=q(nm, nP, nn, nh))
    w4 = t.step("fig.area_split", [a, b, h, k, g, l], f"{G}{nl} cuts {A}{B}{nh}{nk} into {A}{G}{nl}{nk} and {G}{B}{nh}{nl}")
    w5 = t.step("fig.area_split", [g, f, mm, l, b, h], f"{B}{nh} cuts {G}{F}{nm}{nl} into {G}{B}{nh}{nl} and {B}{F}{nm}{nh}")
    W = t.step("ax.subst", [w4, e36], f"put {G}{F}{nm}{nl} for its equal {A}{G}{nl}{nk}", out=q(A, G, nl, nk))
    W = t.step("ax.subst", [W, w5], f"put {G}{B}{nh}{nl} and {B}{F}{nm}{nh} for {G}{F}{nm}{nl}", out=q(G, F, nm, nl))
    E = t.step("ax.subst", [E, W], f"the two {B}{nh}{nl}{G} with {F}{nm}{nh}{B} are {A}{B}{nh}{nk}")
    E = t.step("ax.subst", [E, r4], f"which is the rectangle {A}{B}, {B}{F}", out=q(A, B, nh, nk))
    E = t.step("ax.subst", [E, fL], f"{nh}{nn}{nQ}{nl} is the square on {nl}{nh}", out=q(nl, nh, nn, nQ))
    E = t.step("ax.subst", [E, sGB], f"which equals the square on {G}{B}", out="S:" + "".join(sorted(nh + nl)))
    fG = t.step("lem.square_figure", [sqf, g, f], f"the figure {G}{F}{nP}{nQ} is the square on {G}{F}")
    return t.step("ax.subst", [E, fG], f"the square on {G}{F} is the rectangle {A}{B}, {B}{F} with the square on {G}{B}",
                  out=q(G, F, nP, nQ))


def _produce_drawn(t, U, B, reason):
    """Produce UB beyond B; where UB lies within a drawn straight line OB
    (U between O and B), that line is the one produced. Returns the produced
    line's other end and the produce."""
    m = t.coords
    u_, b_ = U.value["pt"], B.value["pt"]
    for kind, x, y, _ in t.objs:
        if kind == "seg" and b_ in (x, y):
            o = y if x == b_ else x
            if o != u_ and P.collinear(m[o], m[b_], m[u_]) and P.between(m[o], m[u_], m[b_]):
                return t.points[o], t.produce(t.points[o], B, reason)
    return U, t.produce(U, B, reason)


def ii14(t, R, A, B, X, Y, pg, rX, perpA=None, names="FGH"):
    """II.14 on the rectangle ABXY, right-angled at B (pg: it is a
    parallelogram; rX: the angle ABX is right), II.5 proved inline. The
    greater side is produced by the less ("let BE be the greater"), so that the
    parallel at the far end of the line it makes is a side of ABXY: produce
    UB to F with BF equal to BV ({U, V} = {A, X}, BU the greater), bisect UF
    at G, describe the circle with centre G through F, produce VB to meet it at
    H. GBH is right, so the square on GH, that is on GF, is the squares on
    GB, BH (I.47); by II.5 it is also the rectangle UB, BF with the square on
    GB; so the square on BH is the rectangle UB, BF, which is ABXY. perpA, if
    given, makes the parallel at A to BH from the right angle ABH (a point K
    and the fact AK parallel to BH), where producing YA would run along a line
    already drawn. Returns H and the step concluding the square on BH equal to
    ABXY."""
    a_, b_, x_, y_ = (p.value["pt"] for p in (A, B, X, Y))
    nF, nG, nH = names
    m = t.coords
    if P.dist(m[a_], m[b_]) > P.dist(m[b_], m[x_]):
        U, V = A, X        # produce AB by BX; H on XB produced; the parallel at A
    else:
        U, V = X, A        # produce XB by BA; H on AB produced; the parallel at X is XY
    u_, v_ = U.value["pt"], V.value["pt"]
    O_, ray = _produce_drawn(t, U, B, f"produce {u_}{b_} beyond {b_}")
    F = t.tool("c.I3", [ray, O_, B, B, V], nF, f"from {u_}{b_} produced cut off {b_}{nF} equal to {b_}{v_}")
    G = t.tool("c.I10", [U, F], nG, f"bisect {u_}{nF} at {nG}")
    R.update({nF: F, nG: G})
    circ = t.step("g.circle", [G, F], f"with centre {nG} and radius {nG}{nF} describe a circle")
    O2, ray2 = _produce_drawn(t, V, B, f"produce {v_}{b_} beyond {b_}")
    mm = t.coords
    d = P.sub(mm[b_], mm[v_])
    d = (d[0] / math.hypot(*d), d[1] / math.hypot(*d))
    w = P.sub(mm[b_], mm[nG])
    wd = P.dot(w, d)
    s_ = -wd + math.sqrt(wd * wd - P.dot(w, w) + P.dist(mm[nG], mm[nF]) ** 2)
    H = t.step("g.mark", [circ, ray2, G, F, O2, B], f"mark {nH} where {v_}{b_} produced meets the circle",
               result=pt(nH, *P.add_at(mm[b_], d, s_)))
    R[nH] = H
    t.step("g.join", [G, H], f"join {nG}{nH}")
    # the angle GBH is right: it is the angle UBH, the other angle UB makes with the straight line VH
    s = t.step("I.13", [U, B, V, H], f"{u_}{b_} stands on the straight line {v_}{nH} at {b_}: the angles {u_}{b_}{v_} and {u_}{b_}{nH} together make two right angles")
    rUBH = t.step("ax.subtract", [s, rX], f"take the right angle {u_}{b_}{v_}: the angle {u_}{b_}{nH} is a right angle",
                  result=eq([ang(u_, b_, nH)], ["R"]))
    a1 = t.step("fig.same_angle", [U, B, H, G], f"{nG} is on {b_}{u_}: the angle {nG}{b_}{nH} is the angle {u_}{b_}{nH}")
    rB = t.step("ax.trans", [a1, rUBH], f"so the angle {nG}{b_}{nH} is a right angle")
    if U is A and perpA is not None:
        W, pW = perpA(rUBH)
    elif U is A:
        W = Y
        pW = t.step("def.parallelogram", [pg], f"{a_}{b_}{x_}{y_} is a parallelogram: {a_}{y_} is parallel to {b_}{x_}",
                    result=P.par(a_ + y_, b_ + x_))
    else:
        W = Y
        pAB = t.step("def.parallelogram", [pg], f"{a_}{b_}{x_}{y_} is a parallelogram: {x_}{y_} is parallel to {a_}{b_}",
                     result=P.par(a_ + b_, x_ + y_))
        pW = t.step("fig.par_on_line", [pAB, A, B, H], f"{nH} is on {a_}{b_} produced: {b_}{nH} is parallel to {x_}{y_}")
    hG = pick(G, eq([seg(u_, nG)], [seg(nF, nG)]))
    e5 = ii5(t, R, U, F, G, B, hG, H, rB, (W, pW), V)
    q47 = t.step("I.47", [rB], f"the triangle {nG}{b_}{nH} is right-angled at {b_}: the square on {nG}{nH} is the squares on {nG}{b_} and {b_}{nH}")
    eH = t.step("def.circle", [circ, G, F, H], f"{nH} is on the circle: {nG}{nH} equals {nG}{nF}")
    q47 = t.step("ax.subst", [q47, t.step("lem.sq_of_equal", [eH], f"so the squares on {nG}{nH} and {nG}{nF} are equal")],
                 f"so the square on {nG}{nF} is the squares on {nG}{b_} and {b_}{nH}", out="S:" + "".join(sorted(nG + nH)))
    e = t.step("ax.trans", [e5, q47], f"both equal the square on {nG}{nF}: the rectangle {u_}{b_}, {b_}{nF} with the square on {nG}{b_} equals the squares on {nG}{b_} and {b_}{nH}")
    e = t.step("ax.cancel", [e], f"take the square on {nG}{b_} from both: the rectangle {u_}{b_}, {b_}{nF} equals the square on {b_}{nH}")
    r2 = t.step("def.II.1", [pg, rX, pick(F, eq([seg(b_, nF)], [seg(b_, v_)]))],
                f"{a_}{b_}{x_}{y_} is right-angled at {b_}: it is contained by {u_}{b_}, {b_}{v_}, and {b_}{v_} equals {b_}{nF}, "
                f"so it is the rectangle {u_}{b_}, {b_}{nF}")
    return H, t.step("ax.trans", [e, r2], f"which is {a_}{b_}{x_}{y_}: the square on {b_}{nH} equals it")


@solver("square_equal_to_figure")
def square_equal_to_figure(params):
    """A square equal to a given rectilineal figure ABCD: apply to a side, in a
    right angle, the parallelogram equal to the figure (I.45), then make the
    square equal to it (II.14, ii14). The side is the method's free choice
    (note 64 J6), as for the triangle: the one whose rectangle keeps its
    readings furthest from their boundaries, the least of its two sides and of
    half their difference (II.14's middle point read against the corner)."""
    pts = [(k, (params[k + "x"], params[k + "y"])) for k in "ABCD"]
    g = {k: pt(k, *xy) for k, xy in pts}
    g.update(segs("AB", "BC", "CD", "DA"))
    t, (A, B, C, D) = setup(g, *"ABCD")
    R = {"A": A, "B": B, "C": C, "D": D}
    m = dict(pts)
    area = abs(sum(m[p][0] * m[q][1] - m[q][0] * m[p][1] for p, q in zip("ABCD", "BCDA"))) / 2

    def clear(o):
        s_ = P.dist(m[o[0]], m[o[1]])
        h = area / s_
        return min(abs(s_ - h) / 2, s_, h)
    o = max(("ABCD", "BCDA", "CDAB", "DABC"), key=clear)
    a_, b_ = o[0], o[1]
    Ap, Bp = R[a_], R[b_]
    ab = P.dist(m[a_], m[b_])
    bx = area / ab
    u = ((m[b_][0] - m[a_][0]) / ab, (m[b_][1] - m[a_][1]) / ab)
    # where II.5's parallel through h meets AK, so that K is taken apart from it
    k_at = (m[a_][0] - u[1] * bx, m[a_][1] + u[0] * bx)
    K = free_point(t, "c.I11", [Ap, Ap, Bp], "K", f"at {a_} draw {a_}K at right angles to {a_}{b_}", avoid=[k_at])
    t.step("g.join", [Ap, K], f"join {a_}K")
    r = t.tool("c.I45", [Ap, Bp, K, Ap, Bp] + [R[x] for x in o], "XY",
               f"to the straight line {a_}{b_} apply, in the right angle K{a_}{b_}, the parallelogram {a_}{b_}XY equal to the figure {o}")
    X, Y = t.points["X"], t.points["Y"]
    for x, y in ((b_, "X"), ("X", "Y"), ("Y", a_)):
        if not t.drawn(x, y):
            t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    R.update(K=K, X=X, Y=Y)
    rA = pick(K, eq([ang(b_, a_, "K")], ["R"]))
    rX = t.step("ax.trans", [pick(r, eq([ang(a_, b_, "X")], [ang("K", a_, b_)])), rA],
                f"its angle {a_}{b_}X equals the right angle K{a_}{b_}, so it is a right angle")

    def perpA(rABH):
        # YA produced beyond A runs along AK, drawn already: the parallel at A is AK itself
        s3 = t.step("ax.add", [rA, rABH], f"the angles K{a_}{b_} and {a_}{b_}H together make two right angles",
                    result=eq([ang("K", a_, b_), ang(a_, b_, "H")], ["R", "R"]))
        return K, t.step("I.28", [s3, Ap, K, Bp, R["H"], Ap, Bp],
                         f"{a_}{b_} falls on {a_}K and {b_}H making the interior angles on one side two right angles: {a_}K is parallel to {b_}H")
    H, e = ii14(t, R, Ap, Bp, X, Y, pick(r, ["pg", P.fig_name("pg", a_ + b_ + "XY")]), rX, perpA)
    e = t.step("ax.trans", [e, pick(r, eq([P.quad(a_, b_, "X", "Y")], [P.quad(*o)]))], f"which equals the figure ABCD: the square on {b_}H equals the figure")
    n1, n2 = fresh_names(t, 2)
    sq = t.tool("c.I46", [Bp, H], n1 + n2, f"on {b_}H describe the square {b_}H{n1}{n2}")
    for x, y in (("H", n1), (n1, n2), (n2, b_)):
        if not t.drawn(x, y):
            t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", b_ + "H" + n1 + n2)])
    f3 = t.step("lem.square_figure", [sqf, Bp, H], f"the figure {b_}H{n1}{n2} is the square on {b_}H")
    e = t.step("ax.trans", [f3, e], f"both equal the square on {b_}H: the square {b_}H{n1}{n2} equals the figure ABCD")
    t.step("g.state", [sqf, e], f"so {b_}H{n1}{n2} is a square, and it is equal to the given rectilineal figure ABCD")
    return g, [("rectangle_then_square", t)]


# ---------------------------------------------------------------- square_equal_to_triangle (aux:c.I42)

@solver("square_equal_to_triangle")
def square_equal_to_triangle(params):
    """A square equal to a given triangle ABC: in a right angle, the
    parallelogram LECM equal to the triangle (I.42 on a side, E its middle),
    right-angled at its end as at E, then the square equal to it (II.14, ii14,
    on that end, whose sides produced beyond it run clear of the drawn figure).
    The side is the method's free choice (note 64 J6): the one whose
    rectangle keeps its readings furthest from their boundaries, the least of
    its two sides (the far side read against E) and of half their difference
    (II.14's middle point read against the corner)."""
    pts = [(k, (params[k + "x"], params[k + "y"])) for k in "ABC"]
    g = {k: pt(k, *xy) for k, xy in pts}
    g.update(segs("AB", "BC", "CA"))
    t, (A, B, C) = setup(g, *"ABC")
    R = {"A": A, "B": B, "C": C}
    m = dict(pts)
    area = abs((m["B"][0] - m["A"][0]) * (m["C"][1] - m["A"][1]) - (m["C"][0] - m["A"][0]) * (m["B"][1] - m["A"][1])) / 2
    def clear(o):
        # the rectangle's sides are half the base and the height; II.14 reads its middle point at half their
        # difference from the corner, and I.29 reads the far side at the height
        half = P.dist(m[o[1]], m[o[2]]) / 2
        h = area / half
        return min(abs(half - h) / 2, half, h)
    a_, b_, c_ = max(("ABC", "BCA", "CAB"), key=clear)
    Ap, Bp, Cp = R[a_], R[b_], R[c_]
    K = free_point(t, "c.I11", [Bp, Bp, Cp], "K", f"at {b_} draw {b_}K at right angles to {b_}{c_}")
    t.step("g.join", [Bp, K], f"join {b_}K")
    r = t.tool("c.I42", [Ap, Bp, Cp, K, Bp, Cp], "ELM",
               f"in the right angle K{b_}{c_} construct the parallelogram LE{c_}M equal to the triangle {a_}{b_}{c_}, E the middle of {b_}{c_}")
    E, L, M = t.points["E"], t.points["L"], t.points["M"]
    for x, y in (("L", "E"), (c_, "M"), ("M", "L")):
        if not t.drawn(x, y):
            t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    R.update(K=K, E=E, L=L, M=M)
    pg = pick(r, ["pg", P.fig_name("pg", "LE" + c_ + "M")])
    rK = pick(K, eq([ang(c_, b_, "K")], ["R"]))
    rE = t.step("ax.trans", [pick(r, eq([ang(c_, "E", "L")], [ang("K", b_, c_)])), rK],
                f"its angle {c_}EL equals the right angle K{b_}{c_}, so it is a right angle")
    p = t.step("def.parallelogram", [pg], f"the opposite sides LE and M{c_} of the parallelogram are parallel",
               result=P.par("EL", c_ + "M"))
    s = t.step("I.29.int", [p, E, L, Cp, M, E, Cp], f"E{c_} falls on the parallels EL and {c_}M: the angles LE{c_} and E{c_}M together equal two right angles")
    s = t.step("ax.subst", [s, rE], f"the angle LE{c_} is a right angle", out=ang("L", "E", c_))
    rC = t.step("ax.cancel", [s], f"take a right angle from both: the angle E{c_}M is a right angle")
    H, e = ii14(t, R, E, Cp, M, L, pg, rC)
    e = t.step("ax.trans", [e, pick(r, eq([P.quad("L", "E", c_, "M")], [P.tri(a_, b_, c_)]))],
               f"which equals the triangle {a_}{b_}{c_}: the square on {c_}H equals the triangle")
    n1, n2 = fresh_names(t, 2)
    sq = t.tool("c.I46", [Cp, H], n1 + n2, f"on {c_}H describe the square {c_}H{n1}{n2}")
    for x, y in (("H", n1), (n1, n2), (n2, c_)):
        if not t.drawn(x, y):
            t.step("g.join", [t.points[x], t.points[y]], f"join {x}{y}")
    sqf = pick(sq, ["sq", P.fig_name("sq", c_ + "H" + n1 + n2)])
    f3 = t.step("lem.square_figure", [sqf, Cp, H], f"the figure {c_}H{n1}{n2} is the square on {c_}H")
    e = t.step("ax.trans", [f3, e], f"both equal the square on {c_}H: the square {c_}H{n1}{n2} equals the triangle ABC")
    t.step("g.state", [sqf, e], f"so {c_}H{n1}{n2} is a square, and it is equal to the given triangle ABC")
    return g, [("rectangle_then_square", t)]


# ---------------------------------------------------------------- parallels_cut_equal_segments (aux:I.37)

@solver("parallels_cut_equal_segments")
def parallels_cut_equal_segments(params):
    """Triangles ABC, ABD on one base with C, D on a parallel to AB; a second
    parallel cuts CA, CB at E, F and DA, DB at G, H: EF equals GH. I.37 makes
    ABC equal to ABD and ABE equal to ABG; cut each into its pieces at the
    second parallel and take ABE, ABG away: EBF with EFC equals GBH with GHD.
    Were EF the greater, the part of it equal to GH would give, by I.38, pieces
    equal to GBH and GHD and less than EBF and EFC; likewise were GH the
    greater; so they are equal."""
    ab, cx, h, k, gap = params["AB"], params["C_x"], params["h"], params["k"], params["gap"]
    dx = cx + (ab * (1 - k) + gap * ab) / k
    at = {"A": (0, 0), "B": (ab, 0), "C": (cx, h), "D": (dx, h)}
    for n, (p_, q_) in (("E", "AC"), ("F", "BC"), ("G", "AD"), ("H", "BD")):
        a_, c_ = at[p_], at[q_]
        at[n] = (a_[0] + k * (c_[0] - a_[0]), a_[1] + k * (c_[1] - a_[1]))
    g = place(list(at.items()), params["turn_deg"])
    g.update(segs("AB", "CA", "CB", "DA", "DB", "CD", "EH"))
    g.update(h1=P.par("AB", "CD"), h2=P.par("AB", "EH"))
    t, refs = setup(g, *"ABCDEFGH")
    A, B, C, D, E, F, G, H = refs
    R = dict(zip("ABCDEFGH", refs))
    s1 = t.step("I.37", [t.g("h1"), A, B, C, D], "the triangles ABC and ABD are on the same base AB and between the same parallels AB and CD: they are equal")
    s2 = t.step("I.37", [t.g("h2"), A, B, E, G, H], "the triangles ABE and ABG are on the same base AB and between the same parallels AB and EH: they are equal")
    for x_, y_ in (("B", "E"), ("E", "F"), ("B", "G"), ("G", "H")):
        if not t.drawn(x_, y_):
            t.step("g.join", [R[x_], R[y_]], f"join {x_}{y_}")
    a = t.step("fig.area_split_tri", [B, A, C, E], "E is on AC: the triangle BAC is made up of BAE and BEC")
    b = t.step("fig.area_split_tri", [E, B, C, F], "F is on BC: the triangle EBC is made up of EBF and EFC")
    a = t.step("ax.subst", [a, b], "put EBF and EFC for EBC", out=tri("B", "E", "C"))
    c = t.step("fig.area_split_tri", [B, A, D, G], "G is on AD: the triangle BAD is made up of BAG and BGD")
    d = t.step("fig.area_split_tri", [G, B, D, H], "H is on BD: the triangle GBD is made up of GBH and GHD")
    c = t.step("ax.subst", [c, d], "put GBH and GHD for GBD", out=tri("B", "G", "D"))
    x = t.step("ax.trans", [s1, c], "ABC equals ABD, which is ABG, GBH and GHD together")
    x = t.step("ax.trans", [a, x], "so ABE, EBF and EFC together equal ABG, GBH and GHD together")
    x = t.step("ax.subtract", [x, s2], "take the equal triangles ABE and ABG away: EBF and EFC together equal GBH and GHD together")
    pL = t.step("I.30", i30(t, t.g("h2"), t.g("h1")), "EH and CD are both parallel to AB, so they are parallel to one another")
    m = t.coords

    def figure(big):
        # the supposed figure (note 51): the line supposed the greater drawn so, its far end moved along it
        f_ = {n: pt(n, *m[n]) for n in "ABCDEFGH"}
        p, q = ("E", "F") if big == "EF" else ("G", "H")
        d = P.sub(m[q], m[p])
        f_[q] = pt(q, m[p][0] + 1.4 * d[0], m[p][1] + 1.4 * d[1])
        f_.update(segs("AB", "CA", "CB", "DA", "DB", "CD", "EH"))
        return f_

    def greater(big, small, apex_big, apex_small):
        b0, b1 = big
        s0, s1_ = small

        def argue(sub, sup, args):
            eq_, par2, parL = args
            Rs = {n: sub.g(n) for n in "ABCDEFGH"}
            K = sub.tool("c.I3.on", [Rs[b1], Rs[b0], Rs[s0], Rs[s1_], sup], "K",
                         f"{b0}{b1} is the greater: from {b0}{b1} cut off {b0}K equal to {s0}{s1_}")
            eK = pick(K, eq([seg(b0, "K")], [seg(s0, s1_)]))
            for x_ in ("B", apex_big, apex_small):
                if not sub.drawn(x_, "K") and x_ != apex_small:
                    sub.step("g.join", [Rs[x_], K], f"join {x_}K")
            e1 = sub.step("I.38", [eK, parL, Rs[b0], K, Rs[s0], Rs[s1_], Rs[apex_big], Rs[apex_small]],
                          f"{b0}K equals {s0}{s1_}, on one straight line, and {apex_big}, {apex_small} are on the parallel to it: "
                          f"the triangles {b0}K{apex_big} and {s0}{s1_}{apex_small} are equal")
            e2 = sub.step("I.38", [eK, par2, Rs[b0], K, Rs[s0], Rs[s1_], Rs["B"], Rs["B"], Rs["A"]],
                          f"and B is on the parallel AB: the triangles {b0}KB and {s0}{s1_}B are equal")
            w1 = sub.step("fig.area_split_tri", [Rs["B"], Rs[b0], Rs[b1], K], f"K is on {b0}{b1}: the triangle B{b0}{b1} is made up of B{b0}K and BK{b1}")
            w2 = sub.step("fig.area_split_tri", [Rs[apex_big], Rs[b0], Rs[b1], K],
                          f"K is on {b0}{b1}: the triangle {apex_big}{b0}{b1} is made up of {apex_big}{b0}K and {apex_big}K{b1}")
            v1 = sub.step("ax.whole_part_sum", [w1], f"the whole triangle B{b0}{b1} is greater than its part B{b0}K")
            v2 = sub.step("ax.whole_part_sum", [w2], f"the whole triangle {apex_big}{b0}{b1} is greater than its part {apex_big}{b0}K")
            u = sub.step("ax.add_unequal", [pick(v1, gt([tri("B", b0, b1)], [tri("B", b0, "K")])),
                                            pick(v2, gt([tri(apex_big, b0, b1)], [tri(apex_big, b0, "K")]))],
                         f"adding: B{b0}{b1} and {apex_big}{b0}{b1} together are greater than B{b0}K and {apex_big}{b0}K together")
            u = sub.step("ax.subst", [u, e1], f"put {s0}{s1_}{apex_small} for its equal {b0}K{apex_big}", out=tri(apex_big, b0, "K"))
            u = sub.step("ax.subst", [u, e2], f"put {s0}{s1_}B for its equal {b0}KB", out=tri("B", b0, "K"))
            sub.step("ax.absurd", [u, eq_], f"but B{b0}{b1} with {apex_big}{b0}{b1} equals B{s0}{s1_} with {apex_small}{s0}{s1_}: impossible")
        return t.suppose(gt([seg(b0, b1)], [seg(s0, s1_)]), figure(big), [x, t.g("h2"), pL],
                         f"suppose {b0}{b1} were greater than {s0}{s1_}", argue)

    n1 = greater("EF", "GH", "C", "D")
    n2 = greater("GH", "EF", "D", "C")
    t.step("ax.trichotomy", [n1, n2], "EF is neither greater nor less than GH: they are equal")
    return g, [("areas", t)]


# ---------------------------------------------------------------- equal_bars_crossed_triangles (pick:=:a:I.26.asa)

@solver("equal_bars_crossed_triangles")
def equal_bars_crossed_triangles(params):
    """Bars AD, BC equal and AC, BD equal, AC and BD crossing at O: the
    triangles AOD and BOC are equal in all respects. I.8 on the triangles on
    AB and on DC gives the angles at D and C, and at A and B; then I.26 (two
    angles and the side between) gives the rest, the angles at O among them."""
    ab, dc, h = params["AB"], params["DC"], params["height"]
    off = (ab - dc) / 2
    a, b, c, d = (0.0, 0.0), (ab, 0.0), (off + dc, h), (off, h)
    o = _line_meet(a, c, b, d)[0]
    g = place([("A", a), ("B", b), ("C", c), ("D", d), ("O", o)], params["turn_deg"])
    g.update(segs("AD", "BC", "AC", "BD", "AB", "DC"))
    g.update(h1=eq([seg("A", "D")], [seg("B", "C")]), h2=eq([seg("A", "C")], [seg("B", "D")]))
    t, (A, B, C, D, O) = setup(g, *"ABCDO")
    cAB = t.step("ax.common", [A, B], "AB is a side of both the triangles ABD and BAC")
    k1 = t.step("I.8", [t.g("h1"), t.g("h2"), cAB],
                "the triangles ABD and BAC have AD, DB equal to BC, CA, and the base AB common: the angles ADB and BCA are equal")
    cDC = t.step("ax.common", [D, C], "DC is a side of both the triangles DCA and CDB")
    k2 = t.step("I.8", [t.g("h1"), t.g("h2"), cDC],
                "the triangles DCA and CDB have DA, AC equal to CB, BD, and the base DC common: the angles DAC and CBD are equal")
    s1 = t.step("fig.same_angle", [B, D, A, O], "O is on DB, so the angle ADB is the angle ADO")
    s2 = t.step("fig.same_angle", [A, C, B, O], "O is on CA, so the angle BCA is the angle BCO")
    s3 = t.step("fig.same_angle", [C, A, D, O], "O is on AC, so the angle DAC is the angle DAO")
    s4 = t.step("fig.same_angle", [D, B, C, O], "O is on BD, so the angle CBD is the angle CBO")
    xD = t.step("ax.trans", [s1, k1], "so the angle ADO equals the angle BCA")
    xD = t.step("ax.trans", [xD, s2], "and so equals the angle BCO")
    xA = t.step("ax.trans", [s3, k2], "so the angle DAO equals the angle CBD")
    xA = t.step("ax.trans", [xA, s4], "and so equals the angle CBO")
    k = t.step("I.26", [xA, xD, t.g("h1"), A, D, O, B, C, O],
               "the triangles AOD and BOC have the angles at A and D equal to those at B and C, and the sides AD, BC between them equal: "
               "so AO equals BO, DO equals CO, and the angle AOD equals the angle BOC")
    t.step("g.state", [k], "so AO equals BO, DO equals CO, and the angle AOD equals the angle BOC")
    return g, [("angles_then_asa", t)]


# ---------------------------------------------------------------- one_equilateral_on_a_side (pick:any:I.7, pick:any:ax.absurd)

@solver("one_equilateral_on_a_side")
def one_equilateral_on_a_side(params):
    """ABC equilateral, D another point on the same side of AB with AD equal to
    AB: BD is not equal to AB, so no second equilateral triangle stands on AB on
    that side. Were it, AC and AD would both equal AB, and BC and BD too: two
    pairs of equal lines from the ends of AB meeting at two points on one side,
    which I.7 refuses."""
    d, dd = params["AB"], params["D_angle_deg"]
    A0, B0 = (0, 0), (d, 0)
    C0 = _circ_polar(A0, d, 60)
    D0 = _circ_polar(A0, d, dd)
    g = place([("A", A0), ("B", B0), ("C", C0), ("D", D0)], params["turn_deg"])
    g.update(segs("AB", "AC", "BC", "AD"))
    g.update(h1=eq([seg("A", "C")], [seg("A", "B")]), h2=eq([seg("B", "C")], [seg("A", "B")]),
             h3=eq([seg("A", "D")], [seg("A", "B")]))
    t, (A, B, C, D) = setup(g, *"ABCD")
    t.step("g.join", [B, D], "join BD")
    s1 = t.step("ax.trans", [t.g("h1"), t.g("h3")], "AC and AD each equal AB, so AC equals AD")
    sup = eq([seg("B", "D")], [seg("A", "B")])
    fig = {"A": pt("A", 0, 0), "B": pt("B", 0.6, 0), "C": pt("C", 0.3, 0.52), "D": pt("D", 0.42, 0.45)}

    def argue(sub, s_, args):
        A_, B_, C_, D_ = (sub.g(x) for x in "ABCD")
        s2 = sub.step("ax.trans", [args[1], s_], "BC equals AB, and BD would equal AB: so BC would equal BD")
        sub.step("I.7", [args[0], s2, A_, B_, C_, D_],
                 "then on AB the straight lines AC, BC from its ends, meeting at C, would equal AD, BD meeting at D on the same side of it, which I.7 shows impossible")
    t.suppose(sup, fig, [s1, t.g("h2")], "suppose BD also equalled AB, so that ABD too were equilateral", argue)
    return g, [("I.7", t)]


# ---------------------------------------------------------------- equilateral_sides_produced_angles (I.5.under)

@solver("equilateral_sides_produced_angles")
def equilateral_sides_produced_angles(params):
    """ABC equilateral, each side produced both ways: AB beyond A to D and
    beyond B to E, BC beyond B to F and beyond C to G, CA beyond C to H and
    beyond A to K. The outer acute angles DAK, EBF, GCH are equal, being
    vertical to the triangle's angles, which I.5 shows equal; the six obtuse
    angles are equal, each pair at two ends of a side being under the base of
    the triangle seen as isosceles on that side (I.5's second conclusion), and
    the pairs joined at the vertices by I.15."""
    a = params["AB"]
    A0, B0 = (0.0, 0.0), (a, 0.0)
    C0 = (a / 2, a * math.sqrt(3) / 2)

    def beyond(p, q, k):
        return (q[0] + k * (q[0] - p[0]), q[1] + k * (q[1] - p[1]))
    pts = [("A", A0), ("B", B0), ("C", C0),
           ("D", beyond(B0, A0, params["AD_over_AB"])), ("E", beyond(A0, B0, params["BE_over_AB"])),
           ("F", beyond(C0, B0, params["BF_over_AB"])), ("G", beyond(B0, C0, params["CG_over_AB"])),
           ("H", beyond(A0, C0, params["CH_over_AB"])), ("K", beyond(C0, A0, params["AK_over_AB"]))]
    g = place(pts, params["turn_deg"])
    g.update(segs("AB", "BC", "CA", "AD", "BE", "BF", "CG", "CH", "AK"))
    g.update(h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "A")]))
    t, (A, B, C, D, E, F, G, H, K) = setup(g, *"ABCDEFGHK")
    i1 = t.step("I.5", [t.g("h1")], "BA equals BC, so the angles BAC and BCA at the base are equal")
    i2 = t.step("I.5", [t.g("h2")], "CB equals CA, so the angles CBA and CAB at the base are equal")
    v1 = t.step("I.15", [D, B, K, C, A], "DB and KC cut at A: the vertical angles DAK and BAC are equal")
    v2 = t.step("I.15", [E, A, F, C, B], "EA and FC cut at B: the vertical angles EBF and ABC are equal")
    v3 = t.step("I.15", [G, B, H, A, C], "GB and HA cut at C: the vertical angles GCH and BCA are equal")
    x1 = t.step("ax.trans", [v1, i2], "so the angle DAK equals the angle CBA")
    k1 = t.step("ax.trans", [x1, v2], "and so equals the angle EBF")
    x2 = t.step("ax.trans", [v1, i1], "the angle DAK also equals the angle BCA")
    x3 = t.step("ax.trans", [x2, v3], "and so equals the angle GCH")
    k2 = t.step("ax.trans", [k1, x3], "so the angle EBF equals the angle GCH")
    eAB = t.step("ax.trans", [t.g("h1"), t.g("h2")], "AB and CA each equal BC, so AB equals CA")
    u1 = t.step("I.5.under", [t.g("h1"), D, G, A, B, C],
                "BA, BC produced beyond A and C to D and G: the angles CAD and ACG under the base are equal")
    u2 = t.step("I.5.under", [t.g("h2"), F, K, A, B, C],
                "CB, CA produced beyond B and A to F and K: the angles ABF and BAK under the base are equal")
    u3 = t.step("I.5.under", [eAB, E, H, A, B, C],
                "AB, AC produced beyond B and C to E and H: the angles CBE and BCH under the base are equal")
    w1 = t.step("I.15", [D, B, C, K, A], "DB and CK cut at A: the vertical angles DAC and BAK are equal")
    w2 = t.step("I.15", [A, E, F, C, B], "AE and FC cut at B: the vertical angles ABF and EBC are equal")
    t.step("g.state", [k1, k2, u1, w1, u2, w2, u3],
           "so the outer acute angles DAK, EBF, GCH are equal, and the obtuse angles ACG, CAD, BAK, ABF, EBC, BCH are equal")
    return g, [("under_the_base", t)]


# ---------------------------------------------------------------- quadrilateral_longest_opposite_shortest (aux:I.18)

@solver("quadrilateral_longest_opposite_shortest")
def quadrilateral_longest_opposite_shortest(params):
    """ABCD a four-sided figure, AD its longest side and BC its shortest: the angle ABC exceeds ADC, and BCD
    exceeds BAD. Join BD: in the triangle ABD the greater side AD has the greater angle ABD opposite it, and
    in BCD the greater side CD has the greater angle CBD (I.18); added, the angle ABC exceeds ADC. Join AC
    for the other pair the same way. Each I.18 is applied where several sides are known unequal, so which
    triangle and which pair it takes is chosen for the sum the goal needs."""
    ad, ab, cd = 1.0, params["AB_over_AD"], params["CD_over_AD"]
    al, de = math.radians(params["angle_A_deg"]), math.radians(params["angle_D_deg"])
    A0, D0 = (0.0, 0.0), (ad, 0.0)
    B0 = (ab * math.cos(al), ab * math.sin(al))
    C0 = (ad - cd * math.cos(de), cd * math.sin(de))
    bc = math.dist(B0, C0)
    quad = [A0, B0, C0, D0]
    turns = [(quad[(i + 1) % 4][0] - quad[i][0]) * (quad[(i + 2) % 4][1] - quad[(i + 1) % 4][1])
             - (quad[(i + 1) % 4][1] - quad[i][1]) * (quad[(i + 2) % 4][0] - quad[(i + 1) % 4][0]) for i in range(4)]
    if not (bc < ab and bc < cd and (all(x > 0 for x in turns) or all(x < 0 for x in turns))):
        raise OutsideBox("BC is not the shortest side, or the figure has a re-entrant angle")
    s = params["AD"]
    sc = lambda p: (p[0] * s, p[1] * s)
    g = place([("A", sc(A0)), ("B", sc(B0)), ("C", sc(C0)), ("D", sc(D0))], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=gt([seg("A", "D")], [seg("A", "B")]), h2=gt([seg("A", "D")], [seg("C", "D")]),
             h3=gt([seg("A", "D")], [seg("B", "C")]), h4=gt([seg("A", "B")], [seg("B", "C")]),
             h5=gt([seg("C", "D")], [seg("B", "C")]))
    t, (A, B, C, D) = setup(g, *"ABCD")
    t.step("g.join", [B, D], "join BD, cutting the figure into the triangles ABD and BCD")
    k1 = t.step("I.18", [t.g("h1")], "in the triangle ABD the side AD is greater than AB, so the angle ABD is greater than ADB")
    k2 = t.step("I.18", [t.g("h5")], "in the triangle BCD the side CD is greater than BC, so the angle CBD is greater than CDB")
    s1 = t.step("ax.add_unequal", [k1, k2], "add the greater to the greater: ABD and CBD together exceed ADB and CDB together")
    wB = t.step("fig.ang_sum", [A, B, C, D], "BD lies inside the angle ABC, so that angle is made up of ABD and DBC")
    wD = t.step("fig.ang_sum", [A, D, C, B], "DB lies inside the angle ADC, so that angle is made up of ADB and BDC")
    s1 = t.step("ax.subst", [s1, wB], "put the angle ABC for ABD and DBC together", out=ang("A", "B", "D"))
    r1 = t.step("ax.subst", [s1, wD], "and the angle ADC for ADB and BDC: the angle ABC is greater than ADC", out=ang("A", "D", "B"))
    t.step("g.join", [A, C], "join AC, cutting the figure into the triangles ABC and ACD")
    k3 = t.step("I.18", [t.g("h4")], "in the triangle ABC the side AB is greater than BC, so the angle BCA is greater than BAC")
    k4 = t.step("I.18", [t.g("h2")], "in the triangle ACD the side AD is greater than CD, so the angle DCA is greater than DAC")
    s2 = t.step("ax.add_unequal", [k3, k4], "add the greater to the greater: BCA and DCA together exceed BAC and DAC together")
    wC = t.step("fig.ang_sum", [B, C, D, A], "CA lies inside the angle BCD, so that angle is made up of BCA and ACD")
    wA = t.step("fig.ang_sum", [B, A, D, C], "AC lies inside the angle BAD, so that angle is made up of BAC and CAD")
    s2 = t.step("ax.subst", [s2, wC], "put the angle BCD for BCA and ACD together", out=ang("B", "C", "A"))
    r2 = t.step("ax.subst", [s2, wA], "and the angle BAD for BAC and CAD: the angle BCD is greater than BAD", out=ang("B", "A", "C"))
    t.step("g.state", [r1, r2], "so the angles ABC and BCD next to the shortest side exceed the angles ADC and BAD next to the longest")
    return g, [("join_the_diagonals", t)]


# ---------------------------------------------------------------- lines_from_a_point_within (aux:I.24)

@solver("lines_from_a_point_within")
def lines_from_a_point_within(params):
    """F a point within a circle with centre E, not at it, on the diameter AD, with A on the far side of E;
    B, C, G on the circumference on one side of AD, the angles BEF, CEF, GEF in that order of size. Of the
    lines from F: FA, through the centre, is greater than FB; FB than FC; FC than FG; FG than FD, the rest of
    the diameter. FA: BE, EF together exceed BF (I.20), and BE equals AE. Between two of the lines: the
    triangles on EF and the radii have two sides equal and the angles at E unequal (I.24), applied where two
    such inequalities are known, so which pair it takes is chosen for the comparison wanted. FD: GF, FE
    together exceed GE, which equals ED, made up of EF and FD; take EF away."""
    r, ef = params["EA"], params["EF_over_EA"] * params["EA"]
    pol = lambda d: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
    circ = {"circle": ["E", "A"]}
    g = place([("E", (0.0, 0.0)), ("A", (-r, 0.0)), ("D", (r, 0.0)), ("F", (ef, 0.0)),
               ("B", pol(params["B_deg"])), ("C", pol(params["C_deg"])), ("G", pol(params["G_deg"]))], params["turn_deg"])
    for x in "DBCG":
        g[x] = dict(g[x], on=[circ])
    g.update(segs("AD", "FB", "FC", "FG", "EB", "EC", "EG"))
    g.update(k=circ, h1=gt([ang("B", "E", "F")], [ang("C", "E", "F")]), h2=gt([ang("C", "E", "F")], [ang("G", "E", "F")]))
    t, (E, A, D, F, B, C, G) = setup(g, *"EADFBCG")
    eB = t.step("def.circle", [t.g("k"), E, A, B], "B is on the circle with centre E, so EB equals EA")
    eC = t.step("def.circle", [t.g("k"), E, A, C], "C is on the circle, so EC equals EA")
    eG = t.step("def.circle", [t.g("k"), E, A, G], "G is on the circle, so EG equals EA")
    eD = t.step("def.circle", [t.g("k"), E, A, D], "D is on the circle, so ED equals EA")
    # the greatest
    s = t.step("I.20", [B, E, F], "in the triangle BEF the sides BE, EF together are greater than BF")
    s = t.step("ax.subst", [s, eB], "put EA for its equal EB: AE, EF together are greater than BF", out=seg("B", "E"))
    wA = t.step("fig.seg_sum", [A, E, F], "E is on AF: AF is AE and EF together")
    r1 = t.step("ax.subst", [s, wA], "so FA is greater than FB", out=seg("A", "E"))
    # the order
    cEF = t.step("ax.common", [E, F], "EF is common to the triangles on it")
    eBC = t.step("ax.trans", [eB, eC], "EB and EC each equal EA, so EB equals EC")
    eCG = t.step("ax.trans", [eC, eG], "EC and EG each equal EA, so EC equals EG")
    r2 = t.step("I.24", [cEF, eBC, t.g("h1")],
                "the triangles BEF and CEF have EF common and EB equal to EC, and the angle BEF greater than CEF: so FB is greater than FC")
    r3 = t.step("I.24", [cEF, eCG, t.g("h2")],
                "the triangles CEF and GEF have EF common and EC equal to EG, and the angle CEF greater than GEF: so FC is greater than FG")
    # the least
    s = t.step("I.20", [G, F, E], "in the triangle GFE the sides GF, FE together are greater than GE")
    eGD = t.step("ax.trans", [eG, eD], "EG and ED each equal EA, so EG equals ED")
    s = t.step("ax.subst", [s, eGD], "put ED for its equal EG: GF, FE together are greater than ED", out=seg("E", "G"))
    wD = t.step("fig.seg_sum", [E, F, D], "F is on ED: ED is EF and FD together")
    s = t.step("ax.subst", [s, wD], "so GF, FE together are greater than EF, FD together", out=seg("D", "E"))
    r4 = t.step("ax.subtract_unequal", [s, cEF], "take the common EF away: FG is greater than FD")
    t.step("g.state", [r1, r2, r3, r4], "so FA is the greatest, FD the least, and of the others the nearer to FA is the greater")
    return g, [("radii_and_two_sides", t)]


# ---------------------------------------------------------------- perpendicular_off_the_middle (def.I.23)

@solver("perpendicular_off_the_middle")
def perpendicular_off_the_middle(params):
    """A straight line YP at right angles to AB at Y, Y not its middle: no point X of YP is as far from A as
    from B. Bisect AB at M. Were XA equal to XB, the triangles AMX, BMX would have their sides equal each to
    each, so the angles at M equal (I.8) and right (Def. 10); MX and YP, falling on AB with the interior
    angles on one side two right angles, would be parallel (I.28), and X on both of them, which parallels
    never have (Def. 23)."""
    L, u, h, x, turn = (params[k] for k in ("AB", "Y_at", "YP", "X_at", "turn_deg"))
    g = place([("A", (0.0, 0.0)), ("B", (L, 0.0)), ("Y", (u * L, 0.0)), ("P", (u * L, h)), ("X", (u * L, x * h))], turn)
    g.update(segs("AB", "YP"))
    g.update(h1=eq([ang("B", "Y", "P")], ["R"]), l1=P.norm(["line", "AYB"]), l2=P.norm(["line", "YXP"]))
    t, (A, B, Y, Pp, X) = setup(g, *"ABYPX")
    t.step("g.join", [A, X], "join AX")
    t.step("g.join", [B, X], "join BX")
    M = t.tool("c.I10", [A, B], "M", "bisect AB at M")
    hM = pick(M, P.facts_of(M.value)[0])
    m = t.coords
    fig = {k: pt(k, *m[k]) for k in "ABYPXM"}
    fig.update(segs("AB", "YP", "AX", "BX"))

    def argue(sub, s_, args):
        A_, B_, Y_, P_, X_, M_ = (sub.g(k) for k in "ABYPXM")
        sub.step("g.join", [X_, M_], "join XM")
        c = sub.step("ax.common", [M_, X_], "MX is common to the triangles AMX and BMX")
        e = sub.step("I.8", [args[0], c, s_],
                     "AM equals MB, MX is common, and XA would equal XB: the angles AMX and BMX would be equal")
        r = sub.step("def.right", [e, A_, M_, B_, X_], "equal adjacent angles: each would be a right angle")
        a1 = sub.step("fig.same_angle", [A_, M_, X_, Y_], "Y is on MA: the angle XMY is the angle XMA")
        a1 = sub.step("ax.trans", [a1, pick(r, P.facts_of(r.value)[0])], "so the angle XMY would be right")
        a2 = sub.step("fig.same_angle", [B_, Y_, P_, M_], "M is on YB: the angle MYP is the angle BYP")
        a2 = sub.step("ax.trans", [a2, args[1]], "so the angle MYP is right")
        s2 = sub.step("ax.add", [a1, a2], "the angles XMY and MYP together would be two right angles",
                      result=eq([ang("X", "M", "Y"), ang("M", "Y", "P")], ["R", "R"]))
        pr = sub.step("I.28", [s2, M_, X_, Y_, P_, M_, Y_],
                      "MY falls on MX and YP making the interior angles on one side two right angles: MX would be parallel to YP")
        sub.step("def.I.23", [pr, X_, Y_, P_],
                 "and X would be on both of them, which parallel straight lines never are: impossible")
    t.suppose(eq([seg("A", "X")], [seg("B", "X")]), fig, [hM, t.g("h1")],
              "suppose XA were equal to XB", argue)
    return g, [("parallel_to_the_bisector", t)]
